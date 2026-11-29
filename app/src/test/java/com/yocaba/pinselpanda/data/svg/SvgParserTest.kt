package com.yocaba.pinselpanda.data.svg

import com.yocaba.pinselpanda.domain.model.LineArt
import com.yocaba.pinselpanda.domain.model.LineCap
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertSame
import org.junit.Assert.assertTrue
import org.junit.Test

class SvgParserTest {

    private fun parse(body: String, root: String = """viewBox="0 0 100 50""""): LineArt =
        SvgParser.parse("""<svg xmlns="http://www.w3.org/2000/svg" $root>$body</svg>""".byteInputStream())

    @Test
    fun `reads size from viewBox`() {
        val art = parse("")
        assertEquals(100f, art.width)
        assertEquals(50f, art.height)
    }

    @Test
    fun `reads size from width and height without viewBox`() {
        val art = parse("", root = """width="30px" height="40"""")
        assertEquals(30f, art.width)
        assertEquals(40f, art.height)
    }

    @Test
    fun `applies SVG defaults`() {
        val shape = parse("""<path d="M0,0 L1,1"/>""").shapes.single()
        assertEquals(BLACK, shape.fill)
        assertNull(shape.stroke)
        assertEquals(1f, shape.strokeWidth)
        assertEquals(LineCap.BUTT, shape.lineCap)
    }

    @Test
    fun `inherits presentation attributes and lets children override them`() {
        val shapes = parse(
            """<g fill="none" stroke="#000" stroke-width="6" stroke-linecap="round">
                 <path d="M0,0 L1,1"/>
                 <circle cx="5" cy="5" r="2" fill="#fff" stroke-width="2"/>
               </g>""",
        ).shapes
        assertNull(shapes[0].fill)
        assertEquals(BLACK, shapes[0].stroke)
        assertEquals(6f, shapes[0].strokeWidth)
        assertEquals(LineCap.ROUND, shapes[0].lineCap)
        assertEquals(WHITE, shapes[1].fill)
        assertEquals(2f, shapes[1].strokeWidth)
        assertEquals(LineCap.ROUND, shapes[1].lineCap)
    }

    @Test
    fun `converts basic shapes to path data`() {
        val shapes = parse(
            """<rect x="1" y="2" width="3" height="4"/>
               <line x1="0" y1="0" x2="5" y2="6"/>
               <polygon points="0,0 10,0 5,8"/>
               <polyline points="0 0 1 1 2 0"/>""",
        ).shapes
        assertEquals("M1.0,2.0H4.0V6.0H1.0Z", shapes[0].pathData)
        assertEquals("M0.0,0.0L5.0,6.0", shapes[1].pathData)
        assertEquals("M0.0,0.0L10.0,0.0L5.0,8.0Z", shapes[2].pathData)
        assertEquals("M0.0,0.0L1.0,1.0L2.0,0.0", shapes[3].pathData)
    }

    @Test
    fun `composes nested transforms outer after inner`() {
        val shape = parse(
            """<g transform="translate(600,0) scale(-1,1)"><path transform="translate(10,20)" d="M0,0"/></g>""",
        ).shapes.single()
        // x' = 600 - (x + 10), y' = y + 20
        assertArrayEquals(floatArrayOf(-1f, 0f, 0f, 1f, 590f, 20f), shape.transform, 1e-4f)
    }

    @Test
    fun `rotates around a center`() {
        val m = parse("""<path transform="rotate(90 10 10)" d="M0,0"/>""").shapes.single().transform!!
        // (0,0) rotated 90° clockwise around (10,10) lands on (20,0).
        assertEquals(20f, m[4], 1e-4f)
        assertEquals(0f, m[5], 1e-4f)
    }

    @Test
    fun `offsets a viewBox origin`() {
        val shape = parse("""<path d="M0,0"/>""", root = """viewBox="5 7 10 10"""").shapes.single()
        assertArrayEquals(floatArrayOf(1f, 0f, 0f, 1f, -5f, -7f), shape.transform, 0f)
    }

    @Test
    fun `none overrides an inherited color`() {
        assertNull(parse("""<g fill="#fff"><path fill="none" d="M0,0"/></g>""").shapes.single().fill)
    }

    @Test
    fun `clips group children in the group's user space`() {
        val shapes = parse(
            """<defs><clipPath id="c"><circle cx="5" cy="5" r="5"/><rect width="1" height="1"/></clipPath></defs>
               <g transform="translate(10,0)" clip-path="url(#c)"><path d="M0,0"/><path d="M1,1"/></g>
               <path d="M2,2"/>""",
        ).shapes
        assertEquals(3, shapes.size)
        val clip = shapes[0].clips.single()
        assertSame(clip, shapes[1].clips.single())
        assertEquals(2, clip.parts.size)
        assertEquals(10f, clip.parts[0].transform!![4])
        assertTrue(shapes[2].clips.isEmpty())
    }

    @Test(expected = IllegalArgumentException::class)
    fun `rejects unknown clip references`() {
        parse("""<path clip-path="url(#missing)" d="M0,0"/>""")
    }

    @Test(expected = IllegalArgumentException::class)
    fun `rejects unsupported elements`() {
        parse("""<text>Hi</text>""")
    }

    @Test(expected = IllegalArgumentException::class)
    fun `rejects unsupported colors`() {
        parse("""<path fill="url(#gradient)" d="M0,0"/>""")
    }

    private companion object {
        const val BLACK = 0xFF000000.toInt()
        const val WHITE = 0xFFFFFFFF.toInt()
    }
}
