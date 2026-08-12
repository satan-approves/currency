package com.maxivanov.currency.model

import java.math.BigDecimal
import java.time.LocalDate

/**
 * One dated set of rates, all quoted against EUR = 1 (AD-2). Matches one
 * `latest`/`previous` entry of the bundled `seed-rates.json` (AD-3, AD-12).
 * Keys are uppercase ISO-4217 codes.
 */
data class RateSnapshot(val date: LocalDate, val rates: Map<String, BigDecimal>)
