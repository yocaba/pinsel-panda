package com.yocaba.pinselpanda.ui.categories

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.yocaba.pinselpanda.domain.model.Category
import com.yocaba.pinselpanda.domain.model.LineArt
import com.yocaba.pinselpanda.domain.model.Picture
import com.yocaba.pinselpanda.domain.repository.PictureRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.async
import kotlinx.coroutines.awaitAll
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.stateIn
import javax.inject.Inject

/** A category with its thumbnail, `null` while loading. */
data class CategoryItem(val category: Category, val thumbnail: LineArt?)

@HiltViewModel
class CategoriesViewModel @Inject constructor(
    private val repository: PictureRepository,
) : ViewModel() {

    private val categories = Category.entries.filter { repository.pictures(it).isNotEmpty() }

    val items: StateFlow<List<CategoryItem>> = flow {
        emit(coroutineScope { categories.map { async { CategoryItem(it, repository.thumbnail(it)) } }.awaitAll() })
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), categories.map { CategoryItem(it, null) })

    fun randomPicture(): Picture = repository.pictures.random()
}
