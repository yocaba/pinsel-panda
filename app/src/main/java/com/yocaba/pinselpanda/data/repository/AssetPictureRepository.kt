package com.yocaba.pinselpanda.data.repository

import android.content.res.AssetManager
import com.yocaba.pinselpanda.data.catalog.Catalog
import com.yocaba.pinselpanda.data.svg.SvgParser
import com.yocaba.pinselpanda.domain.model.Category
import com.yocaba.pinselpanda.domain.model.LineArt
import com.yocaba.pinselpanda.domain.model.Picture
import com.yocaba.pinselpanda.domain.repository.PictureRepository
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.util.concurrent.ConcurrentHashMap
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class AssetPictureRepository @Inject constructor(
    private val assets: AssetManager,
) : PictureRepository {

    private val byId = Catalog.pictures.associateBy { it.id }
    private val cache = ConcurrentHashMap<String, LineArt>()

    override val pictures: List<Picture> = Catalog.pictures

    override fun picture(id: String): Picture? = byId[id]

    override fun pictures(category: Category): List<Picture> = pictures.filter { it.category == category }

    override suspend fun lineArt(picture: Picture): LineArt = load(Catalog.assetPath(picture))

    override suspend fun thumbnail(category: Category): LineArt = load(Catalog.thumbnailPath(category))

    private suspend fun load(path: String): LineArt = cache[path] ?: withContext(Dispatchers.IO) {
        assets.open(path).use(SvgParser::parse)
    }.also { cache[path] = it }
}
