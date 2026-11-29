package com.yocaba.pinselpanda.domain.model

/** Vector artwork of a coloring page, in its own coordinate space of [width] × [height]. */
class LineArt(val width: Float, val height: Float, val shapes: List<Shape>) {
    val isLandscape: Boolean get() = width > height
}

/**
 * One outline, drawn fill first, then stroke.
 *
 * @param pathData SVG path data, already in artwork coordinates except for [transform].
 * @param transform affine matrix `[a, b, c, d, e, f]` as in SVG, or `null` for identity.
 * @param clips drawing is limited to the intersection of these.
 * @param fill / [stroke] ARGB color, or `null` for none.
 */
class Shape(
    val pathData: String,
    val transform: FloatArray?,
    val clips: List<Clip>,
    val fill: Int?,
    val stroke: Int?,
    val strokeWidth: Float,
    val lineCap: LineCap,
    val lineJoin: LineJoin,
    val evenOdd: Boolean,
)

/** Union of [parts]. */
class Clip(val parts: List<Geometry>)

/** Path data with an optional affine matrix `[a, b, c, d, e, f]`. */
class Geometry(val pathData: String, val transform: FloatArray?)

enum class LineCap { BUTT, ROUND, SQUARE }

enum class LineJoin { MITER, ROUND, BEVEL }
