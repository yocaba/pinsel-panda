package com.yocaba.pinselpanda.ui.components

import com.yocaba.pinselpanda.domain.model.Picture
import com.yocaba.pinselpanda.domain.repository.PictureRepository
import kotlinx.coroutines.async
import kotlinx.coroutines.awaitAll
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flow

/** The pictures right away as empty sheets, then with their artwork. */
fun PictureRepository.pictureItems(pictures: List<Picture>): Flow<List<PictureItem>> = flow {
    emit(pictures.map { PictureItem(it, null) })
    emit(coroutineScope { pictures.map { async { PictureItem(it, lineArt(it)) } }.awaitAll() })
}
