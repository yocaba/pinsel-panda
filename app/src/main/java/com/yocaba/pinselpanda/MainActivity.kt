package com.yocaba.pinselpanda

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import com.yocaba.pinselpanda.ui.PinselpandaApp
import com.yocaba.pinselpanda.ui.theme.PinselpandaTheme
import dagger.hilt.android.AndroidEntryPoint

@AndroidEntryPoint
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)
        setContent {
            PinselpandaTheme {
                PinselpandaApp()
            }
        }
    }
}
