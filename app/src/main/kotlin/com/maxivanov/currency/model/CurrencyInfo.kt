package com.maxivanov.currency.model

/**
 * One entry of the bundled `currencies.json` (AD-12): a supported currency's
 * ISO-4217 code and display name. `code` is always uppercase.
 */
data class CurrencyInfo(val code: String, val name: String)
