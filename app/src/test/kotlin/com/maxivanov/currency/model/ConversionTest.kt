package com.maxivanov.currency.model

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertThrows
import org.junit.Test
import java.math.BigDecimal
import java.time.LocalDate

class ConversionTest {

    private val latest = RateSnapshot(
        date = LocalDate.parse("2026-08-11"),
        rates = mapOf(
            "EUR" to BigDecimal("1"),
            "USD" to BigDecimal("1.154"),
            "JPY" to BigDecimal("183.72"),
        ),
    )

    @Test
    fun `converts amount using the ISO fraction digits of the target currency`() {
        assertEquals(BigDecimal("11.54"), convertedAmount(latest, BigDecimal("10"), "EUR", "USD"))
    }

    @Test
    fun `rounds zero-decimal currencies to whole units`() {
        assertEquals(BigDecimal("184"), convertedAmount(latest, BigDecimal("1"), "EUR", "JPY"))
    }

    @Test
    fun `converts a genuine cross-rate between two non-EUR currencies`() {
        // 183.72 / 1.154 = 159.2027... -- exercises the real division, not a divide-by-1 shortcut.
        assertEquals(BigDecimal("159"), convertedAmount(latest, BigDecimal("1"), "USD", "JPY"))
    }

    @Test
    fun `converting an unknown currency code throws instead of failing silently`() {
        assertThrows(NoSuchElementException::class.java) {
            convertedAmount(latest, BigDecimal("10"), "EUR", "XXX")
        }
    }

    @Test
    fun `change percent is null when there is no previous snapshot`() {
        assertNull(changePercent(latest, null, "EUR", "USD"))
    }

    @Test
    fun `change percent is null when the code is missing from the previous snapshot`() {
        val previous = RateSnapshot(
            date = LocalDate.parse("2026-08-10"),
            rates = mapOf("EUR" to BigDecimal("1")),
        )
        assertNull(changePercent(latest, previous, "EUR", "USD"))
    }

    @Test
    fun `change percent is null when the code is missing from the current snapshot`() {
        val current = RateSnapshot(
            date = LocalDate.parse("2026-08-11"),
            rates = mapOf("EUR" to BigDecimal("1")),
        )
        val previous = RateSnapshot(
            date = LocalDate.parse("2026-08-10"),
            rates = mapOf("EUR" to BigDecimal("1"), "USD" to BigDecimal("1.1")),
        )
        assertNull(changePercent(current, previous, "EUR", "USD"))
    }

    @Test
    fun `change percent is null instead of throwing when the previous rate is zero`() {
        val previous = RateSnapshot(
            date = LocalDate.parse("2026-08-10"),
            rates = mapOf("EUR" to BigDecimal("1"), "USD" to BigDecimal("0")),
        )
        assertNull(changePercent(latest, previous, "EUR", "USD"))
    }

    @Test
    fun `change percent computes the signed percentage move between snapshots`() {
        val current = RateSnapshot(
            date = LocalDate.parse("2026-08-11"),
            rates = mapOf("EUR" to BigDecimal("1"), "USD" to BigDecimal("1.1")),
        )
        val previous = RateSnapshot(
            date = LocalDate.parse("2026-08-10"),
            rates = mapOf("EUR" to BigDecimal("1"), "USD" to BigDecimal("1")),
        )
        // (1.1 - 1) / 1 * 100 = 10%.
        assertEquals(BigDecimal("10.0"), changePercent(current, previous, "EUR", "USD"))
    }
}
