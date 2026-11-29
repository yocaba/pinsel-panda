package com.yocaba.pinselpanda.data.svg

import com.yocaba.pinselpanda.domain.model.Clip
import com.yocaba.pinselpanda.domain.model.Geometry
import com.yocaba.pinselpanda.domain.model.LineArt
import com.yocaba.pinselpanda.domain.model.LineCap
import com.yocaba.pinselpanda.domain.model.LineJoin
import com.yocaba.pinselpanda.domain.model.Shape
import org.w3c.dom.Element
import java.io.InputStream
import javax.xml.parsers.DocumentBuilderFactory
import kotlin.math.cos
import kotlin.math.sin

/**
 * Reads the SVG subset the bundled artwork uses: `g`, `path`, `circle`, `ellipse`, `rect`, `line`,
 * `polyline` and `polygon`, with presentation attributes (inherited), `transform` and
 * `clip-path="url(#id)"` referencing a `clipPath` of basic shapes.
 * Anything else fails loudly so authoring mistakes surface in tests, not on paper.
 */
object SvgParser {

    fun parse(input: InputStream): LineArt {
        val root = DocumentBuilderFactory.newInstance().newDocumentBuilder().parse(input).documentElement
        require(root.tagName == "svg") { "Root element must be <svg>, was <${root.tagName}>" }
        val viewBox = root.attr("viewBox")?.let(::numbers)
        val width = viewBox?.get(2) ?: root.number("width")
        val height = viewBox?.get(3) ?: root.number("height")
        val origin = viewBox?.let { translate(-it[0], -it[1]) }
        val clipDefs = root.getElementsByTagName("clipPath").let { list ->
            (0 until list.length).map { list.item(it) as Element }.associateBy { requireNotNull(it.attr("id")) { "<clipPath> without id" } }
        }
        val shapes = mutableListOf<Shape>()
        Reader(clipDefs, shapes).children(root, Style().inherit(root), origin, emptyList())
        return LineArt(width, height, shapes)
    }

    private class Reader(private val clipDefs: Map<String, Element>, private val out: MutableList<Shape>) {

        fun children(parent: Element, style: Style, transform: FloatArray?, clips: List<Clip>) {
            val nodes = parent.childNodes
            for (i in 0 until nodes.length) {
                val element = nodes.item(i) as? Element ?: continue
                if (element.tagName in IGNORED) continue
                val childStyle = style.inherit(element)
                val childTransform = element.attr("transform")?.let { concat(transform, parseTransform(it)) } ?: transform
                val childClips = element.attr("clip-path")?.let { clips + clip(it, childTransform) } ?: clips
                when (element.tagName) {
                    "g" -> children(element, childStyle, childTransform, childClips)
                    else -> out += childStyle.toShape(pathData(element), childTransform, childClips)
                }
            }
        }

        /** Clip content is in the user space of the element that references it. */
        private fun clip(reference: String, transform: FloatArray?): Clip {
            val id = requireNotNull(CLIP_REFERENCE.matchEntire(reference.trim())) { "Unsupported clip-path '$reference'" }
                .groupValues[1]
            val def = requireNotNull(clipDefs[id]) { "Unknown clipPath '$id'" }
            val nodes = def.childNodes
            val parts = (0 until nodes.length).mapNotNull { nodes.item(it) as? Element }.map { e ->
                val t = e.attr("transform")?.let { concat(transform, parseTransform(it)) } ?: transform
                Geometry(pathData(e), t)
            }
            require(parts.isNotEmpty()) { "Empty clipPath '$id'" }
            return Clip(parts)
        }
    }

    private val IGNORED = setOf("title", "desc", "defs", "clipPath")
    private val CLIP_REFERENCE = Regex("""url\(#([^)]+)\)""")

    private fun pathData(e: Element): String = when (e.tagName) {
        "path" -> requireNotNull(e.attr("d")) { "<path> without d" }
        "circle" -> ellipse(e.number("cx", 0f), e.number("cy", 0f), e.number("r"), e.number("r"))
        "ellipse" -> ellipse(e.number("cx", 0f), e.number("cy", 0f), e.number("rx"), e.number("ry"))
        "rect" -> rect(e)
        "line" -> "M${e.number("x1", 0f)},${e.number("y1", 0f)}L${e.number("x2", 0f)},${e.number("y2", 0f)}"
        "polyline", "polygon" -> {
            val p = numbers(requireNotNull(e.attr("points")) { "<${e.tagName}> without points" })
            require(p.size >= 4 && p.size % 2 == 0) { "Odd or too few points in <${e.tagName}>" }
            buildString {
                append("M${p[0]},${p[1]}")
                for (i in 2 until p.size step 2) append("L${p[i]},${p[i + 1]}")
                if (e.tagName == "polygon") append('Z')
            }
        }
        else -> throw IllegalArgumentException("Unsupported element <${e.tagName}>")
    }

    private fun ellipse(cx: Float, cy: Float, rx: Float, ry: Float) =
        "M${cx - rx},${cy}A$rx,$ry 0 1,0 ${cx + rx},${cy}A$rx,$ry 0 1,0 ${cx - rx},${cy}Z"

    private fun rect(e: Element): String {
        val x = e.number("x", 0f)
        val y = e.number("y", 0f)
        val w = e.number("width")
        val h = e.number("height")
        val rx = (e.attr("rx") ?: e.attr("ry"))?.let(::parseNumber)?.coerceAtMost(w / 2) ?: 0f
        val ry = (e.attr("ry") ?: e.attr("rx"))?.let(::parseNumber)?.coerceAtMost(h / 2) ?: 0f
        if (rx == 0f || ry == 0f) return "M$x,${y}H${x + w}V${y + h}H${x}Z"
        return "M${x + rx},${y}H${x + w - rx}A$rx,$ry 0 0,1 ${x + w},${y + ry}" +
            "V${y + h - ry}A$rx,$ry 0 0,1 ${x + w - rx},${y + h}" +
            "H${x + rx}A$rx,$ry 0 0,1 $x,${y + h - ry}" +
            "V${y + ry}A$rx,$ry 0 0,1 ${x + rx},${y}Z"
    }

    private data class Style(
        val fill: Int? = BLACK,
        val stroke: Int? = null,
        val strokeWidth: Float = 1f,
        val lineCap: LineCap = LineCap.BUTT,
        val lineJoin: LineJoin = LineJoin.MITER,
        val evenOdd: Boolean = false,
    ) {
        fun inherit(e: Element) = Style(
            fill = e.attr("fill")?.let(::color) ?: fill,
            stroke = e.attr("stroke")?.let(::color) ?: stroke,
            strokeWidth = e.attr("stroke-width")?.let(::parseNumber) ?: strokeWidth,
            lineCap = e.attr("stroke-linecap")?.let { enumOf<LineCap>(it) } ?: lineCap,
            lineJoin = e.attr("stroke-linejoin")?.let { enumOf<LineJoin>(it) } ?: lineJoin,
            evenOdd = e.attr("fill-rule")?.let { it == "evenodd" } ?: evenOdd,
        )

        // "none" parses to NONE so it can override an inherited color.
        fun toShape(pathData: String, transform: FloatArray?, clips: List<Clip>) = Shape(
            pathData = pathData,
            transform = transform,
            clips = clips,
            fill = fill.takeIf { it != NONE },
            stroke = stroke.takeIf { it != NONE },
            strokeWidth = strokeWidth,
            lineCap = lineCap,
            lineJoin = lineJoin,
            evenOdd = evenOdd,
        )
    }

    private const val BLACK = 0xFF000000.toInt()
    private const val WHITE = 0xFFFFFFFF.toInt()
    private const val NONE = 0

    private fun color(value: String): Int = when (val v = value.trim().lowercase()) {
        "none", "transparent" -> NONE
        "black" -> BLACK
        "white" -> WHITE
        else -> {
            require(v.startsWith("#") && (v.length == 4 || v.length == 7)) { "Unsupported color '$value'" }
            val hex = if (v.length == 4) v.drop(1).map { "$it$it" }.joinToString("") else v.drop(1)
            (0xFF000000 or hex.toLong(16)).toInt()
        }
    }

    private inline fun <reified T : Enum<T>> enumOf(value: String): T =
        enumValues<T>().firstOrNull { it.name.equals(value.trim(), ignoreCase = true) }
            ?: throw IllegalArgumentException("Unsupported value '$value' for ${T::class.simpleName}")

    private val NUMBER = Regex("""[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?""")

    private fun numbers(value: String): List<Float> = NUMBER.findAll(value).map { it.value.toFloat() }.toList()

    private fun parseNumber(value: String): Float =
        value.trim().removeSuffix("px").toFloatOrNull() ?: throw IllegalArgumentException("Not a number: '$value'")

    private fun Element.attr(name: String): String? = getAttribute(name).takeIf { it.isNotEmpty() }

    private fun Element.number(name: String, default: Float? = null): Float =
        attr(name)?.let(::parseNumber) ?: default ?: throw IllegalArgumentException("<$tagName> without $name")

    private val TRANSFORM = Regex("""(\w+)\s*\(([^)]*)\)""")

    private fun parseTransform(value: String): FloatArray? =
        TRANSFORM.findAll(value).fold(null as FloatArray?) { acc, match ->
            val (name, args) = match.destructured
            val n = numbers(args)
            concat(acc, when (name) {
                "matrix" -> n.toFloatArray().also { require(it.size == 6) { "matrix() needs 6 values" } }
                "translate" -> translate(n[0], n.getOrElse(1) { 0f })
                "scale" -> floatArrayOf(n[0], 0f, 0f, n.getOrElse(1) { n[0] }, 0f, 0f)
                "rotate" -> {
                    val rad = Math.toRadians(n[0].toDouble())
                    val r = floatArrayOf(cos(rad).toFloat(), sin(rad).toFloat(), -sin(rad).toFloat(), cos(rad).toFloat(), 0f, 0f)
                    if (n.size == 3) concat(concat(translate(n[1], n[2]), r), translate(-n[1], -n[2])) else r
                }
                else -> throw IllegalArgumentException("Unsupported transform '$name'")
            })
        }

    private fun translate(x: Float, y: Float) = floatArrayOf(1f, 0f, 0f, 1f, x, y)

    /** [outer] applied after [inner]; `null` is identity. */
    private fun concat(outer: FloatArray?, inner: FloatArray?): FloatArray? {
        if (outer == null) return inner
        if (inner == null) return outer
        val (a, b, c, d, e) = outer
        val f = outer[5]
        return floatArrayOf(
            a * inner[0] + c * inner[1],
            b * inner[0] + d * inner[1],
            a * inner[2] + c * inner[3],
            b * inner[2] + d * inner[3],
            a * inner[4] + c * inner[5] + e,
            b * inner[4] + d * inner[5] + f,
        )
    }
}
