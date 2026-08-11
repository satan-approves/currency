// Root build file — resolves plugin versions once (via the version catalog) so
// `app/build.gradle.kts` can apply them without repeating the version.
// AGP 9 has Kotlin language support built in, so no separate Kotlin Android plugin
// is declared — the Compose compiler plugin is still required (Kotlin 2.0+ rule).
plugins {
    alias(libs.plugins.android.application) apply false
    alias(libs.plugins.kotlin.compose) apply false
}
