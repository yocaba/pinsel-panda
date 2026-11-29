package com.yocaba.pinselpanda.ui.picture

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.wrapContentSize
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.ExtendedFloatingActionButton
import androidx.compose.material3.FabPosition
import androidx.compose.material3.Icon
import androidx.compose.material3.IconToggleButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.unit.dp
import androidx.hilt.lifecycle.viewmodel.compose.hiltViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.yocaba.pinselpanda.R
import com.yocaba.pinselpanda.ui.components.BackButton
import com.yocaba.pinselpanda.ui.lineart.LineArtImage
import com.yocaba.pinselpanda.ui.print.printLineArt

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PictureScreen(
    pictureId: String,
    onBack: () -> Unit,
    viewModel: PictureViewModel = hiltViewModel<PictureViewModel, PictureViewModel.Factory>(
        creationCallback = { it.create(pictureId) },
    ),
) {
    val picture = viewModel.picture
    if (picture == null) {
        LaunchedEffect(Unit) { onBack() }
        return
    }
    val state by viewModel.uiState.collectAsStateWithLifecycle()
    val title = stringResource(picture.title)
    val jobName = stringResource(R.string.print_job_name, title)
    val context = LocalContext.current

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(title) },
                navigationIcon = { BackButton(onBack) },
                actions = {
                    IconToggleButton(checked = state.isFavorite, onCheckedChange = viewModel::setFavorite) {
                        Icon(
                            painterResource(if (state.isFavorite) R.drawable.ic_favorite else R.drawable.ic_favorite_border),
                            stringResource(R.string.action_favorite),
                        )
                    }
                },
            )
        },
        floatingActionButtonPosition = FabPosition.Center,
        floatingActionButton = {
            val art = state.art
            if (art != null) {
                ExtendedFloatingActionButton(
                    onClick = { printLineArt(context, art, jobName) },
                    icon = { Icon(painterResource(R.drawable.ic_print), contentDescription = null) },
                    text = { Text(stringResource(R.string.action_print)) },
                )
            }
        },
    ) { innerPadding ->
        Box(
            Modifier
                .padding(innerPadding)
                .fillMaxSize()
                // Keeps the page clear of the print button.
                .padding(start = 16.dp, end = 16.dp, top = 8.dp, bottom = 88.dp),
            contentAlignment = Alignment.Center,
        ) {
            LineArtImage(
                art = state.art,
                contentDescription = title,
                padding = 16.dp,
                modifier = Modifier.wrapContentSize(),
            )
        }
    }
}
