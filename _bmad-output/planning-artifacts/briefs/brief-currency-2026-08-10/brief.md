---
title: currency — fast, simple multi-currency converter
status: final
created: 2026-08-10
updated: 2026-08-10
---

# Product Brief: currency

## Executive Summary

**currency** is a mobile currency converter that does one thing at native speed: you pick the currencies you care about, type an amount in one, and instantly see it in all the others. No money transfers, no accounts, no upsell — a converter, not a platform.

The market leader class (XE and friends) has abandoned this job. Those apps are fronts for money-transfer businesses: slow to launch, flooded with features nobody asked for, and steering every session toward a transaction. XE's own recent reviews are overwhelmingly negative for exactly these reasons. The people who loved the old, simple XE — travelers, expats, online shoppers, remote workers paid in foreign currency — have nowhere clean to go. currency is that place: the pre-decline XE experience, but opening even faster.

This is a passion project with a sharp thesis: in a category ruined by feature creep, restraint is the product.

## The Problem

Checking "how much is 250 EUR in GBP" is a five-second job that today's apps turn into a thirty-second one. Platform-owned converters launch slowly, interrupt with promotions, bury the converter under transfer flows, rate alerts, news feeds, and account prompts — because converting is not their business; moving your money is.

The evidence is public: XE pivoted into a money-transfer app and its recent App Store sentiment collapsed (~90% negative). Currency by Jeffrey Grossman, the minimalist alternative, was acquired, paywalled, and redesigned into review backlash. The minimalist-converter audience demonstrably punishes bloat, redesigns, and monetization grabs — and right now it is homeless.

## The Solution

One screen does the whole job:

- **Converter pair** at the top — "you send / they get", with one-tap swap.
- **Favourites list** below — every starred currency shows the live-converted amount for whatever you typed. Tap any favourite to make it the source.
- **Open ready to type** — the app launches straight into the amount field, keypad up. Zero taps from icon to conversion.
- **Honest freshness** — rates are daily mid-market (sourced free from central-bank data); the header shows the actual rate date from the API rather than a fake "LIVE" pulse.
- **Works offline** — last-known rates are cached and clearly stamped, so airplane mode gets an answer, not a spinner.

Rates come from free, keyless public APIs (primary: Frankfurter, 201 currencies from central-bank reference data; automatic fallback: currency-api on CDN). No backend, no API key to protect, no per-user quota to outgrow.

The visual design is near-final: a dark, tactile, brass-and-leather aesthetic that reads more like a fine instrument than a fintech dashboard.

## What Makes This Different

Honestly: no technical moat, and none is claimed. The differentiators are discipline and speed —

1. **Restraint as a feature.** No wallet, no transfers, no news, no accounts. The competition cannot copy this without abandoning their business model — bloat is structural for them.
2. **Speed as the bar.** Cold start to typed digit is the metric that matters. The old XE was good; the goal is faster.
3. **Nothing to sell you.** No analytics, no tracking, no accounts — stated in the app, not just the privacy policy. The target audience actively shops for this.

## Who This Serves

People who convert currencies often enough to want an app, not a Google search: travelers mid-trip, expats juggling home and local currency, online shoppers on foreign stores, freelancers and remote workers billing across borders. Success for them is measured in seconds: icon → amount typed → answer read → phone pocketed.

Primary user in v1 is Max — this replaces XE on his home screen. It ships publicly on Google Play; an iOS build exists (cross-platform), but App Store publication is deferred until the app proves worth the developer-program fee.

## Success Criteria

- currency fully replaces XE in Max's daily use — no fallback opens.
- Cold start to ready-to-type keypad under **500 ms** on a mid-range phone — a first-class constraint on the stack choice (see Scope).
- Conversion updates across all favourites feel instantaneous while typing (no visible lag).
- Offline launch shows cached rates with their date — never a blocking spinner or error screen.
- App size stays "light" — a fraction of the platform apps' footprint.

## Scope

**v1 (in):**
- Converter pair with swap; favourites list with tap-to-rebase
- Star/unstar currencies from the full currency list
- Daily rates from Frankfurter with currency-api CDN fallback; local cache with rate-date display
- Open-ready-to-type launch behavior
- No accounts, no analytics, no tracking
- Android build for Google Play; current leaning is React Native (keeps the deferred iOS door open) — final stack decided in the architecture phase, where it must prove itself against the 500 ms cold-start bar (known risk: React Native's typical cold-start overhead; native Kotlin clears it comfortably); native Kotlin and Kotlin Multiplatform are the evaluated alternatives if it can't

**Parked (post-v1, in this order of interest):**
- Rate alerts (wanted, but not at the cost of v1 simplicity)
- Home-screen widget for a pinned pair
- Custom margin toggle (show real card cost, mid-market +X%)

**Out (permanently):**
- Wallet, money transfers, accounts, news, promotions — the moment these appear, the thesis is dead.

## Vision

If this works, it stays small — that is the point. The two-year picture is the same one screen, opening instantly, with alerts and a widget added only if they survive the same restraint filter. The app earns a reputation in the niche XE abandoned: the converter that respects your five seconds. Growth, if any, comes from being recommended in the "which currency app doesn't suck now?" threads its competitors keep generating.
