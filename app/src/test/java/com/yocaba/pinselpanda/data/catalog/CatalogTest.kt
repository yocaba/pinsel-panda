package com.yocaba.pinselpanda.data.catalog

import androidx.compose.ui.graphics.vector.PathParser
import com.yocaba.pinselpanda.data.svg.SvgParser
import com.yocaba.pinselpanda.domain.model.Category
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File

class CatalogTest {

    // Unit tests run with the module directory as working directory.
    private val assets = File("src/main/assets")

    @Test
    fun `ids are unique`() {
        val ids = Catalog.pictures.map { it.id }
        assertEquals(ids.size, ids.toSet().size)
    }

    @Test
    fun `every category has pictures`() {
        Category.entries.forEach { category ->
            assertTrue("$category is empty", Catalog.pictures.any { it.category == category })
        }
    }

    @Test
    fun `every picture has artwork that parses`() {
        Catalog.pictures.forEach { picture ->
            val file = File(assets, Catalog.assetPath(picture))
            assertTrue("Missing ${file.path}", file.isFile)
            val art = file.inputStream().use(SvgParser::parse)
            assertTrue("${picture.id} has no shapes", art.shapes.isNotEmpty())
            art.shapes.forEach { shape ->
                // Throws on malformed path data.
                PathParser().parsePathString(shape.pathData)
            }
        }
    }

    @Test
    fun `every category has a thumbnail that parses`() {
        Category.entries.forEach { category ->
            val file = File(assets, Catalog.thumbnailPath(category))
            assertTrue("Missing ${file.path}", file.isFile)
            assertTrue(file.inputStream().use(SvgParser::parse).shapes.isNotEmpty())
        }
    }

    @Test
    fun `every artwork file is in the catalog`() {
        val listed = Catalog.pictures.map { File(Catalog.assetPath(it)).name }.toSet()
        val files = File(assets, "pictures").listFiles().orEmpty().map { it.name }.toSet()
        assertEquals(emptySet<String>(), files - listed)
    }
}
