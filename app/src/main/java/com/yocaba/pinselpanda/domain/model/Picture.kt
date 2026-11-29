package com.yocaba.pinselpanda.domain.model

import androidx.annotation.StringRes

enum class Category {
    FARM, WILD, OCEAN, DINOSAURS, VEHICLES, SPACE, FANTASY, NATURE, HOLIDAYS, EVERYDAY,
}

/** A coloring page; [id] also names its artwork file. */
data class Picture(val id: String, val category: Category, @param:StringRes val title: Int)
