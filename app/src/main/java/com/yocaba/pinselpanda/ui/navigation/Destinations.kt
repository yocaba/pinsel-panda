package com.yocaba.pinselpanda.ui.navigation

import androidx.annotation.DrawableRes
import androidx.annotation.StringRes
import androidx.navigation3.runtime.NavKey
import com.yocaba.pinselpanda.R
import com.yocaba.pinselpanda.domain.model.Category
import kotlinx.serialization.Serializable

@Serializable data object CategoriesRoute : NavKey
@Serializable data object FavoritesRoute : NavKey

/** Detail screens, shown on top of a tab. */
@Serializable data class CategoryRoute(val category: Category) : NavKey
@Serializable data class PictureRoute(val pictureId: String) : NavKey

/** Tabs of the navigation bar or rail. The first entry is the start destination. */
enum class TopLevelDestination(
    val route: NavKey,
    @param:StringRes val label: Int,
    @param:DrawableRes val icon: Int,
) {
    PICTURES(CategoriesRoute, R.string.nav_pictures, R.drawable.ic_palette),
    FAVORITES(FavoritesRoute, R.string.nav_favorites, R.drawable.ic_favorite),
}
