package com.yocaba.pinselpanda.ui.components

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.material3.Card
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.yocaba.pinselpanda.domain.model.LineArt
import com.yocaba.pinselpanda.domain.model.Picture
import com.yocaba.pinselpanda.ui.lineart.LineArtImage

/** A picture with its artwork, `null` while loading. */
data class PictureItem(val picture: Picture, val art: LineArt?)

@Composable
fun PictureGrid(
    items: List<PictureItem>,
    onPictureClick: (Picture) -> Unit,
    modifier: Modifier = Modifier,
    contentPadding: PaddingValues = PaddingValues(16.dp),
) {
    LazyVerticalGrid(
        columns = GridCells.Adaptive(minSize = 150.dp),
        modifier = modifier,
        contentPadding = contentPadding,
        horizontalArrangement = Arrangement.spacedBy(12.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        items(items, key = { it.picture.id }) { item ->
            PictureCard(item, onClick = { onPictureClick(item.picture) })
        }
    }
}

@Composable
private fun PictureCard(item: PictureItem, onClick: () -> Unit) {
    val title = stringResource(item.picture.title)
    Card(onClick = onClick) {
        Column(Modifier.padding(8.dp)) {
            // Uniform cell height for portrait and landscape pages; the artwork centers inside.
            LineArtImage(item.art, contentDescription = title, modifier = Modifier.fillMaxWidth(), fixedRatio = 1f)
            Text(
                text = title,
                style = MaterialTheme.typography.titleMedium,
                textAlign = TextAlign.Center,
                maxLines = 1,
                modifier = Modifier.fillMaxWidth().padding(top = 8.dp),
            )
        }
    }
}
