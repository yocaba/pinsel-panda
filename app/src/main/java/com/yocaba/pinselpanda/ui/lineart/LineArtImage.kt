package com.yocaba.pinselpanda.ui.lineart

import android.graphics.RectF
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.graphics.nativeCanvas
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.role
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.yocaba.pinselpanda.domain.model.LineArt

/** Paper white, also in dark theme: the page looks as it will print. */
private val Paper = Color.White

/** Portrait A4, for the empty sheet while artwork loads. */
private const val A4_RATIO = 1f / 1.414f

/**
 * A coloring page on a sheet of paper. The sheet has the artwork's aspect ratio unless
 * [fixedRatio] is given; while [art] is still loading it is empty. Without [paper], the artwork
 * is drawn straight onto the background, e.g. for colored thumbnails.
 */
@Composable
fun LineArtImage(
    art: LineArt?,
    contentDescription: String,
    modifier: Modifier = Modifier,
    padding: Dp = 8.dp,
    fixedRatio: Float? = null,
    paper: Boolean = true,
) {
    val renderer = remember(art) { art?.let(::LineArtRenderer) }
    Box(
        modifier
            .aspectRatio(fixedRatio ?: art?.let { it.width / it.height } ?: A4_RATIO)
            .then(if (paper) Modifier.clip(RoundedCornerShape(12.dp)).background(Paper) else Modifier)
            .semantics {
                this.contentDescription = contentDescription
                role = Role.Image
            },
    ) {
        if (renderer != null) {
            Canvas(Modifier.fillMaxSize().padding(padding)) {
                drawIntoCanvas { renderer.draw(it.nativeCanvas, RectF(0f, 0f, size.width, size.height)) }
            }
        }
    }
}
