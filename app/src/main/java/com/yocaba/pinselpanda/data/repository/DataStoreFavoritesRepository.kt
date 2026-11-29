package com.yocaba.pinselpanda.data.repository

import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.stringSetPreferencesKey
import com.yocaba.pinselpanda.domain.repository.FavoritesRepository
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import javax.inject.Inject

class DataStoreFavoritesRepository @Inject constructor(
    private val dataStore: DataStore<Preferences>,
) : FavoritesRepository {

    override val favorites: Flow<Set<String>> = dataStore.data.map { it[KEY].orEmpty() }

    override suspend fun setFavorite(id: String, favorite: Boolean) {
        dataStore.edit { prefs ->
            val current = prefs[KEY].orEmpty()
            prefs[KEY] = if (favorite) current + id else current - id
        }
    }

    private companion object {
        val KEY = stringSetPreferencesKey("favorites")
    }
}
