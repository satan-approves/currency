package com.maxivanov.currency.model

import java.math.BigDecimal
import java.math.MathContext
import java.math.RoundingMode
import java.util.Currency

/**
 * The one shared BigDecimal-path formatter (AD-7): converted amounts and displayed rates
 * become plain decimal strings here, and nowhere else, so all three surfaces that show
 * them agree. Locale-free by design — locale display formatting is a later ui-edge concern.
 */
object MoneyFormat {
    private val ratePrecision = MathContext(4, RoundingMode.HALF_UP)

    /** [amount] rounded to [currencyCode]'s ISO-4217 fraction digits, HALF_UP, as a plain decimal string. */
    fun formatAmount(amount: BigDecimal, currencyCode: String): String =
        amount.roundedToFractionDigits(currencyCode).toPlainString()

    /** [rate] rounded to 4 significant digits, HALF_UP, as a plain decimal string. */
    fun formatRate(rate: BigDecimal): String = rate.round(ratePrecision).toPlainString()
}

/**
 * [this] rounded to [currencyCode]'s ISO-4217 fraction digits, HALF_UP. Shared by
 * [MoneyFormat.formatAmount] and [convertedAmount] so the rounding rule for converted
 * amounts lives in exactly one place. `coerceAtLeast(0)` guards pseudo-currencies (e.g.
 * XAU, XDR, and the reserved "no currency" code XXX) whose `defaultFractionDigits` is -1,
 * which `setScale(-1, ...)` would otherwise silently round to the nearest ten.
 */
internal fun BigDecimal.roundedToFractionDigits(currencyCode: String): BigDecimal {
    val fractionDigits = Currency.getInstance(currencyCode).defaultFractionDigits.coerceAtLeast(0)
    return setScale(fractionDigits, RoundingMode.HALF_UP)
}
