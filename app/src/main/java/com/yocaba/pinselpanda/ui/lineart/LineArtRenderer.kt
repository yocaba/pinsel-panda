package com.yocaba.pinselpanda.ui.lineart

import android.graphics.Canvas
import android.graphics.Matrix
import android.graphics.Paint
import android.graphics.Path
import android.graphics.RectF
import androidx.compose.ui.graphics.asAndroidPath
import androidx.compose.ui.graphics.vector.PathParser
import com.yocaba.pinselpanda.domain.model.Clip
import com.yocaba.pinselpanda.domain.model.LineArt
import com.yocaba.pinselpanda.domain.model.LineCap
import com.yocaba.pinselpanda.domain.model.LineJoin
import java.util.IdentityHashMap
import kotlin.math.min

/** Draws [LineArt] as vectors onto any canvas: the screen or a PDF page for printing. */
class LineArtRenderer(private val art: LineArt) {

    private class Prepared(val path: Path, val matrix: Matrix?, val clips: List<Path>, val fill: Paint?, val stroke: Paint?)

    // Groups share their Clip instances, so each clip path is built once.
    private val clipPaths = IdentityHashMap<Clip, Path>()

    private val shapes = art.shapes.map { shape ->
        val path = parsePath(shape.pathData).apply {
            fillType = if (shape.evenOdd) Path.FillType.EVEN_ODD else Path.FillType.WINDING
        }
        Prepared(
            path = path,
            // Applied to the canvas, not the path, so stroke widths scale as in SVG.
            matrix = shape.transform?.let(::matrix),
            clips = shape.clips.map { clip -> clipPaths.getOrPut(clip) { clipPath(clip) } },
            fill = shape.fill?.let { Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.FILL; color = it } },
            stroke = shape.stroke?.let {
                Paint(Paint.ANTI_ALIAS_FLAG).apply {
                    style = Paint.Style.STROKE
                    color = it
                    strokeWidth = shape.strokeWidth
                    strokeCap = when (shape.lineCap) {
                        LineCap.BUTT -> Paint.Cap.BUTT
                        LineCap.ROUND -> Paint.Cap.ROUND
                        LineCap.SQUARE -> Paint.Cap.SQUARE
                    }
                    strokeJoin = when (shape.lineJoin) {
                        LineJoin.MITER -> Paint.Join.MITER
                        LineJoin.ROUND -> Paint.Join.ROUND
                        LineJoin.BEVEL -> Paint.Join.BEVEL
                    }
                }
            },
        )
    }

    private fun parsePath(pathData: String): Path = PathParser().parsePathString(pathData).toPath().asAndroidPath()

    private fun matrix(t: FloatArray) = Matrix().apply { setValues(floatArrayOf(t[0], t[2], t[4], t[1], t[3], t[5], 0f, 0f, 1f)) }

    private fun clipPath(clip: Clip) = Path().apply {
        clip.parts.forEach { part ->
            addPath(parsePath(part.pathData).apply { part.transform?.let { transform(matrix(it)) } })
        }
    }

    /** Draws the artwork as large as fits into [bounds], centered, keeping its aspect ratio. */
    fun draw(canvas: Canvas, bounds: RectF) {
        val scale = min(bounds.width() / art.width, bounds.height() / art.height)
        val save = canvas.save()
        canvas.translate(
            bounds.left + (bounds.width() - art.width * scale) / 2,
            bounds.top + (bounds.height() - art.height * scale) / 2,
        )
        canvas.scale(scale, scale)
        canvas.clipRect(0f, 0f, art.width, art.height)
        for (shape in shapes) {
            val needsSave = shape.matrix != null || shape.clips.isNotEmpty()
            val shapeSave = if (needsSave) canvas.save() else null
            shape.clips.forEach(canvas::clipPath)
            shape.matrix?.let(canvas::concat)
            shape.fill?.let { canvas.drawPath(shape.path, it) }
            shape.stroke?.let { canvas.drawPath(shape.path, it) }
            shapeSave?.let(canvas::restoreToCount)
        }
        canvas.restoreToCount(save)
    }
}
