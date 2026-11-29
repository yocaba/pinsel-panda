package com.yocaba.pinselpanda.di

import android.content.Context
import android.content.res.AssetManager
import androidx.datastore.core.DataStore
import androidx.datastore.core.handlers.ReplaceFileCorruptionHandler
import androidx.datastore.preferences.core.PreferenceDataStoreFactory
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.emptyPreferences
import androidx.datastore.preferences.preferencesDataStoreFile
import com.yocaba.pinselpanda.data.repository.AssetPictureRepository
import com.yocaba.pinselpanda.data.repository.DataStoreFavoritesRepository
import com.yocaba.pinselpanda.domain.repository.FavoritesRepository
import com.yocaba.pinselpanda.domain.repository.PictureRepository
import dagger.Binds
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.android.qualifiers.ApplicationContext
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
object DataModule {

    @Provides
    fun assets(@ApplicationContext context: Context): AssetManager = context.assets

    @Provides
    @Singleton
    fun preferences(@ApplicationContext context: Context): DataStore<Preferences> =
        PreferenceDataStoreFactory.create(
            // A corrupt file falls back to defaults instead of crashing every start.
            corruptionHandler = ReplaceFileCorruptionHandler { emptyPreferences() },
        ) { context.preferencesDataStoreFile("settings") }
}

@Module
@InstallIn(SingletonComponent::class)
abstract class RepositoryModule {
    @Binds abstract fun pictures(impl: AssetPictureRepository): PictureRepository
    @Binds abstract fun favorites(impl: DataStoreFavoritesRepository): FavoritesRepository
}
