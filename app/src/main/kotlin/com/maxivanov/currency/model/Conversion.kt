package com.maxivanov.currency.model

import java.math.BigDecimal
import java.math.MathContext

// The single conversion core (AD-2). Every displayed amount, unit rate, and change
// indicator is derived from a RateSnapshot as `amount × rate[to] / rate[from]`, in
// BigDecimal — UI never reads raw snapshot data.

/**
 * Rate to convert 1 unit of [from] into [to] under [snapshot], at full working precision
 * (display rounding to 4 significant digits happens in [MoneyFormat.formatRate]).
 * Throws [NoSuchElementException] if either code is missing from the snapshot — AD-11
 * keeps this unreachable via the UI, so it fails fast rather than silently.
 */
fun crossRate(snapshot: RateSnapshot, from: String, to: String): BigDecimal {
    val fromRate = snapshot.rates.getValue(from)
    val toRate = snapshot.rates.getValue(to)
    return toRate.divide(fromRate, MathContext.DECIMAL128)
}

/**
 * [amount] of [from] converted to [to] under [snapshot], rounded to [to]'s ISO-4217
 * fraction digits, HALF_UP. Computes [crossRate] first so a code missing from [snapshot]
 * always throws the documented [NoSuchElementException], never an unrelated exception
 * from resolving [to] as a currency.
 */
fun convertedAmount(snapshot: RateSnapshot, amount: BigDecimal, from: String, to: String): BigDecimal =
    amount.multiply(crossRate(snapshot, from, to)).roundedToFractionDigits(to)

/**
 * Percentage change of the [from]→[to] rate between [previous] and [current]. Null when
 * there is no previous snapshot, [from]/[to] is missing from either snapshot's rates, or
 * the previous rate is zero (would divide by zero) — hidden rather than wrong (AD-3),
 * never computed across a gap.
 */
fun changePercent(current: RateSnapshot, previous: RateSnapshot?, from: String, to: String): BigDecimal? {
    if (previous == null) return null
    if (from !in current.rates || to !in current.rates || from !in previous.rates || to !in previous.rates) {
        return null
    }
    val currentRate = crossRate(current, from, to)
    val previousRate = crossRate(previous, from, to)
    if (previousRate.signum() == 0) return null
    return currentRate.minus(previousRate)
        .divide(previousRate, MathContext.DECIMAL128)
        .multiply(BigDecimal(100))
}
