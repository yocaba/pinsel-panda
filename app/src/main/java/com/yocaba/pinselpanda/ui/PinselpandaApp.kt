package com.yocaba.pinselpanda.ui

import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.material3.adaptive.currentWindowAdaptiveInfoV2
import androidx.compose.material3.adaptive.navigationsuite.NavigationSuiteScaffold
import androidx.compose.material3.adaptive.navigationsuite.NavigationSuiteScaffoldDefaults
import androidx.compose.material3.adaptive.navigationsuite.NavigationSuiteType
import androidx.compose.runtime.Composable
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.navigation3.runtime.NavKey
import androidx.navigation3.runtime.entryProvider
import androidx.navigation3.ui.NavDisplay
import com.yocaba.pinselpanda.ui.categories.CategoriesScreen
import com.yocaba.pinselpanda.ui.category.CategoryScreen
import com.yocaba.pinselpanda.ui.favorites.FavoritesScreen
import com.yocaba.pinselpanda.ui.navigation.CategoriesRoute
import com.yocaba.pinselpanda.ui.navigation.CategoryRoute
import com.yocaba.pinselpanda.ui.navigation.FavoritesRoute
import com.yocaba.pinselpanda.ui.navigation.PictureRoute
import com.yocaba.pinselpanda.ui.navigation.TopLevelDestination
import com.yocaba.pinselpanda.ui.navigation.rememberNavigationState
import com.yocaba.pinselpanda.ui.navigation.toEntries
import com.yocaba.pinselpanda.ui.picture.PictureScreen

@Composable
fun PinselpandaApp() {
    val navigation = rememberNavigationState()
    // Bar on phones, rail on larger windows; hidden on detail screens.
    val layoutType = if (navigation.isAtTopLevel) {
        NavigationSuiteScaffoldDefaults.calculateFromAdaptiveInfo(currentWindowAdaptiveInfoV2())
    } else {
        NavigationSuiteType.None
    }
    val openPicture = { id: String -> navigation.navigate(PictureRoute(id)) }

    NavigationSuiteScaffold(
        layoutType = layoutType,
        navigationSuiteItems = {
            TopLevelDestination.entries.forEach { destination ->
                item(
                    selected = destination == navigation.topLevel,
                    onClick = { navigation.select(destination) },
                    icon = { Icon(painterResource(destination.icon), contentDescription = null) },
                    label = { Text(stringResource(destination.label)) },
                )
            }
        },
    ) {
        NavDisplay(
            entries = navigation.toEntries(
                entryProvider<NavKey> {
                    entry<CategoriesRoute> {
                        CategoriesScreen(
                            onCategoryClick = { navigation.navigate(CategoryRoute(it)) },
                            onPictureClick = { openPicture(it.id) },
                        )
                    }
                    entry<CategoryRoute> { route ->
                        CategoryScreen(
                            category = route.category,
                            onPictureClick = { openPicture(it.id) },
                            onBack = { navigation.back(from = route) },
                        )
                    }
                    entry<PictureRoute> { route ->
                        PictureScreen(pictureId = route.pictureId, onBack = { navigation.back(from = route) })
                    }
                    entry<FavoritesRoute> { FavoritesScreen(onPictureClick = { openPicture(it.id) }) }
                },
            ),
            onBack = navigation::back,
        )
    }
}
