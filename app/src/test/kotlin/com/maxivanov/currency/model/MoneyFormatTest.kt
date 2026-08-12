package com.maxivanov.currency.model

import org.junit.Assert.assertEquals
import org.junit.Test
import java.math.BigDecimal

class MoneyFormatTest {

    @Test
    fun `formats a rate to exactly 4 significant digits`() {
        assertEquals("1.155", MoneyFormat.formatRate(BigDecimal("1.15547")))
    }

    @Test
    fun `formats an amount to its currency's ISO fraction digits, padding with zeros`() {
        assertEquals("11.50", MoneyFormat.formatAmount(BigDecimal("11.5"), "USD"))
    }

    @Test
    fun `formats a zero-decimal currency amount with no decimal point`() {
        assertEquals("184", MoneyFormat.formatAmount(BigDecimal("183.72"), "JPY"))
    }

    @Test
    fun `formats a rate of 1000 or more, dropping to 4 significant digits with a trailing zero`() {
        assertEquals("1630", MoneyFormat.formatRate(BigDecimal("1629.64")))
    }

    @Test
    fun `formatAmount rounds an exact half-cent tie HALF_UP, not HALF_EVEN`() {
        // 11.505 is exactly between 11.50 and 11.51 -- HALF_EVEN would keep 11.50.
        assertEquals("11.51", MoneyFormat.formatAmount(BigDecimal("11.505"), "USD"))
    }

    @Test
    fun `formatRate rounds an exact tie on the 5th significant digit HALF_UP, not HALF_EVEN`() {
        // 1.1545's 5th significant digit is exactly 5 -- HALF_EVEN would keep 1.154.
        assertEquals("1.155", MoneyFormat.formatRate(BigDecimal("1.1545")))
    }
}
