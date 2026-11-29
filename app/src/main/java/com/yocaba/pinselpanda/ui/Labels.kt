package com.yocaba.pinselpanda.ui

import androidx.annotation.StringRes
import com.yocaba.pinselpanda.R
import com.yocaba.pinselpanda.domain.model.Category

@get:StringRes
val Category.label: Int
    get() = when (this) {
        Category.FARM -> R.string.category_farm
        Category.WILD -> R.string.category_wild
        Category.OCEAN -> R.string.category_ocean
        Category.DINOSAURS -> R.string.category_dinosaurs
        Category.VEHICLES -> R.string.category_vehicles
        Category.SPACE -> R.string.category_space
        Category.FANTASY -> R.string.category_fantasy
        Category.NATURE -> R.string.category_nature
        Category.HOLIDAYS -> R.string.category_holidays
        Category.EVERYDAY -> R.string.category_everyday
    }
