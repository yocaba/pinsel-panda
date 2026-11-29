package com.yocaba.pinselpanda.domain.repository

import com.yocaba.pinselpanda.domain.model.Category
import com.yocaba.pinselpanda.domain.model.LineArt
import com.yocaba.pinselpanda.domain.model.Picture
import kotlinx.coroutines.flow.Flow

interface PictureRepository {
    val pictures: List<Picture>
    fun picture(id: String): Picture?
    fun pictures(category: Category): List<Picture>
    suspend fun lineArt(picture: Picture): LineArt

    /** Colored thumbnail shown on the category tile. */
    suspend fun thumbnail(category: Category): LineArt
}

interface FavoritesRepository {
    /** Ids of favorite pictures. */
    val favorites: Flow<Set<String>>
    suspend fun setFavorite(id: String, favorite: Boolean)
}
