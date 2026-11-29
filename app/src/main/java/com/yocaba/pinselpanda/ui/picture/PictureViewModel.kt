package com.yocaba.pinselpanda.ui.picture

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.yocaba.pinselpanda.domain.model.LineArt
import com.yocaba.pinselpanda.domain.model.Picture
import com.yocaba.pinselpanda.domain.repository.FavoritesRepository
import com.yocaba.pinselpanda.domain.repository.PictureRepository
import dagger.assisted.Assisted
import dagger.assisted.AssistedFactory
import dagger.assisted.AssistedInject
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

data class PictureUiState(
    val art: LineArt? = null,
    val isFavorite: Boolean = false,
)

@HiltViewModel(assistedFactory = PictureViewModel.Factory::class)
class PictureViewModel @AssistedInject constructor(
    @Assisted pictureId: String,
    pictures: PictureRepository,
    private val favorites: FavoritesRepository,
) : ViewModel() {

    /** `null` if the id is unknown, e.g. a picture removed by an app update. */
    val picture: Picture? = pictures.picture(pictureId)

    val uiState: StateFlow<PictureUiState> = combine(
        flow { emit(picture?.let { pictures.lineArt(it) }) },
        favorites.favorites.map { pictureId in it },
    ) { art, isFavorite -> PictureUiState(art, isFavorite) }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), PictureUiState())

    fun setFavorite(favorite: Boolean) {
        val id = picture?.id ?: return
        viewModelScope.launch { favorites.setFavorite(id, favorite) }
    }

    @AssistedFactory
    interface Factory {
        fun create(pictureId: String): PictureViewModel
    }
}
