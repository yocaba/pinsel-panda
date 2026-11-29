package com.yocaba.pinselpanda.ui.category

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.yocaba.pinselpanda.domain.model.Category
import com.yocaba.pinselpanda.domain.repository.PictureRepository
import com.yocaba.pinselpanda.ui.components.PictureItem
import com.yocaba.pinselpanda.ui.components.pictureItems
import dagger.assisted.Assisted
import dagger.assisted.AssistedFactory
import dagger.assisted.AssistedInject
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.stateIn

@HiltViewModel(assistedFactory = CategoryViewModel.Factory::class)
class CategoryViewModel @AssistedInject constructor(
    @Assisted category: Category,
    repository: PictureRepository,
) : ViewModel() {

    private val pictures = repository.pictures(category)

    val items: StateFlow<List<PictureItem>> = repository.pictureItems(pictures)
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), pictures.map { PictureItem(it, null) })

    @AssistedFactory
    interface Factory {
        fun create(category: Category): CategoryViewModel
    }
}
