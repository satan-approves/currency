# Addendum — currency product brief

Depth that informs downstream work (PRD, architecture) but doesn't belong in the 1–2 page brief.

## Free rate-API landscape (researched 2026-08-10)

**Ranked shortlist for a client-only mobile app (no backend):**

1. **Frankfurter** (frankfurter.dev) — no key, no signup, no quota, open-source and self-hostable. Central-bank reference rates (≈ mid-market) from 84 central banks, 201 currencies, history to 1948, any base currency. Updates once per business day (~16:00 CET, no weekends/intraday). No attribution required. Solid multi-year track record; the default free choice in 2026 roundups.
2. **fawazahmed0/exchange-api** (currency-api via jsDelivr CDN) — no key, explicitly no rate limits, CC0 license. 200+ currencies incl. crypto/metals, daily updates, historical via date-versioned URLs. Primary on cdn.jsdelivr.net with documented Cloudflare Pages fallback. Risk: single-maintainer data pipeline (aggregated rates, not authoritative).
3. **open.er-api.com** (ExchangeRate-API open endpoint) — no key, any base, ~160 currencies, daily updates, strong commercial-provider uptime. Trade-offs: visible attribution link required, IP rate-limited (429s if hammered), no historical data.

**Rejected / cautionary:**
- **exchangerate.host** — was free/no-key until late 2023, now APILayer-owned, key required, 100 req/mo free. Unusable client-only. Cautionary tale: many apps broke when it flipped.
- **Open Exchange Rates free tier** — hourly updates (best freshness) but 1,000 req/mo + key + USD-locked base; only works behind a backend cache. Poor fit.
- **HexaRate** — no key/limits but unknown operator, no track record. Fallback candidate only.
- **CurrencyBeacon** — 5,000 req/mo keyed free tier; relevant only if a backend ever appears.
- **freecurrencyapi.com** — rejected during discovery as a rate source: key ships in binary, 1k req/mo shared across all installs, 32 currencies.

**Recommended pattern (per multiple 2026 roundups):** primary Frankfurter or currency-api, fallback to the other, cache last-known rates locally. All viable free feeds update ~daily — "LIVE" in the UI realistically means "today's mid-market rate", not tick-by-tick.

## Competitor context

- **XE** — proprietary mid-market rates from 100+ providers; recent App Store sentiment heavily negative (~90% negative reviews cited), driven by the pivot into money transfer plus sluggish UI. Validates the "platform apps got bloated" thesis.
- **Currency by Jeffrey Grossman** (now MWM-owned, subscription added) — visible review backlash around v4.0 / iOS 26 "Liquid Glass" redesign. Data point: minimalist-converter users punish both redesigns and monetization changes.
- Simple indie converters typically ride free daily feeds (ECB/Frankfurter-style); a converter only needs daily mid-market rates.

## Stack feasibility vs the 500 ms cold-start bar (for architecture phase)

Decision deliberately left open in the brief; feasibility facts on record:

- **Native Kotlin** — a lean single-screen app (local cache read + render) cold-starts ~300–500 ms on mid-range Android — clears the bar with headroom, more so with a baseline profile.
- **React Native** (current leaning, keeps deferred-iOS door open) — fixed startup tax (JS engine + bundle load) typically pushes cold start past 1 s on mid-range devices even with Hermes — must be measured against the bar before being locked in.
- **Kotlin Multiplatform** — middle path: Kotlin-shared logic, near-native startup, iOS door stays cheap to open; setup complexity vs plain Kotlin is the trade to weigh.

## Sources

frankfurter.dev, github.com/fawazahmed0/exchange-api, exchangerate-api.com/docs/free, openexchangerates.org, exchangerate.host/pricing, hexarate.paikama.co, currencybeacon.com, allratestoday.com 2026 roundup, unirateapi.com comparison, App Store review pages (XE, Currency).
