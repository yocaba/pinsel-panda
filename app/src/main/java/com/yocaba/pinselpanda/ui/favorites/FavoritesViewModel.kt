package com.yocaba.pinselpanda.ui.favorites

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.yocaba.pinselpanda.domain.repository.FavoritesRepository
import com.yocaba.pinselpanda.domain.repository.PictureRepository
import com.yocaba.pinselpanda.ui.components.PictureItem
import com.yocaba.pinselpanda.ui.components.pictureItems
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.flatMapLatest
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.stateIn
import javax.inject.Inject

/** [items] is `null` until the stored favorites arrive, so the empty state doesn't flash. */
data class FavoritesUiState(val items: List<PictureItem>? = null)

@OptIn(ExperimentalCoroutinesApi::class)
@HiltViewModel
class FavoritesViewModel @Inject constructor(
    pictures: PictureRepository,
    favorites: FavoritesRepository,
) : ViewModel() {

    val uiState: StateFlow<FavoritesUiState> = favorites.favorites
        // Catalog order; ids no longer in the catalog are skipped.
        .flatMapLatest { ids -> pictures.pictureItems(pictures.pictures.filter { it.id in ids }) }
        .map { FavoritesUiState(it) }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), FavoritesUiState())
}
