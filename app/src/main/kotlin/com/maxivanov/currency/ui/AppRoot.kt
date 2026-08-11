package com.maxivanov.currency.ui

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.text.BasicText
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier

/**
 * Trivial root composable proving Compose renders. Real screens land in later stories.
 * Uses foundation's BasicText, not Material — no Material component belongs on screen yet.
 */
@Composable
fun AppRoot() {
    Box(modifier = Modifier.fillMaxSize()) {
        BasicText("currency")
    }
}
