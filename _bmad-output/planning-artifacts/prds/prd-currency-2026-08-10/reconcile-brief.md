# Reconciliation: brief + addendum → PRD

Source: `_bmad-output/planning-artifacts/briefs/brief-currency-2026-08-10/brief.md` + `addendum.md`
Target: `_bmad-output/planning-artifacts/prds/prd-currency-2026-08-10/prd.md`
Pass date: 2026-08-10

Referencing (market case, API research detail, stack feasibility facts) is per-contract and not flagged. Findings below are silent drops, weakenings, or contradictions only.

---

## F1 — Privacy statement relocated out of the app — **CONTRADICTION**

- **Source says** (brief, "What Makes This Different" #3): "No analytics, no tracking, no accounts — **stated in the app**, not just the privacy policy."
- **PRD does** (§5 Privacy): "…no tracking… **Stated in the Play listing as a feature.**"
- **Gap:** The brief explicitly demands an in-app statement and explicitly rules out "external-document-only" as sufficient. The PRD keeps only an external statement (store listing) and drops the in-app requirement entirely — the exact failure mode the brief named. Downstream UX/dev reading the PRD alone will not build any in-app privacy statement.
- **Fix:** Add to §5: privacy stance stated in-app (e.g., on the Add Currency screen footer or an about affordance) **and** in the Play listing.

## F2 — FR-9 freshness logic ignores the on-record publication cadence — **GAP**

- **Source says** (addendum, "Free rate-API landscape" #1): Frankfurter "updates once per business day (~16:00 CET, **no weekends/intraday**)". This fact was put on record explicitly "for downstream work".
- **PRD does** (FR-9): refresh "when opened and **the cache is not from today**"; testable consequence "Cache already current for today → no network request made."
- **Gap:** With business-day-only publication, the cache can never be "from today" on weekends/holidays (and on weekdays before ~16:00 CET the latest published date is yesterday). Result: the no-refetch consequence is unsatisfiable for most of the week, and the app re-fetches on every open — harmless but wasteful, and the acceptance test as written will fail against real provider behavior.
- **Fix:** Re-key freshness to the provider's rate date, e.g. "cache is not the latest published Rate date" or "no successful fetch attempt today", and reword the consequence accordingly.

## F3 — Unstar from the full currency list dropped — **WEAKENED**

- **Source says** (brief, Scope v1): "**Star/unstar** currencies **from the full currency list**."
- **PRD does**: FR-6 (Add Currency screen) specifies only "+" to star; FR-7 places unstar solely on the Favourites-row star.
- **Gap:** Unstarring from the full list is silently gone — the Add Currency screen as specified has no starred-state indication or unstar affordance. Minor UX behavior, but a downstream reader of the brief would expect it.
- **Fix:** Either add to FR-6 (already-starred rows show starred state; tapping toggles) or explicitly scope it out with a tagged decision.

## F4 — "No backend / no API key" not stated as an explicit constraint — **WEAKENED (low)**

- **Source says** (brief, Solution): "**No backend, no API key to protect**, no per-user quota to outgrow."
- **PRD does**: glossary calls the Rate provider "free, keyless"; §5 Privacy says "the only network traffic is to the two Rate providers" — which *implies* client-only, no backend.
- **Gap:** The client-only/no-backend architecture constraint is first-class in the brief but only inferable in the PRD. The architecture phase consumes the PRD as contract; one explicit line ("client-only; no backend, no keyed APIs") removes the inference.

## F5 — Vision's "restraint filter" gate on parked items not carried — **WEAKENED (low)**

- **Source says** (brief, Vision): alerts and widget added post-v1 "**only if they survive the same restraint filter**."
- **PRD does** (§7.2): lists them as "first candidate for v1.1" / "v1.1 candidate" with a PM note that Max wants alerts — framing them as expected, not conditional. SM-C1 (time-in-app counter-metric) partially compensates but guards v1, not the v1.1 admission decision.
- **Fix:** One clause in §7.2: parked items re-enter only if they pass the restraint filter (no growth in session length, no nav/bloat cost beyond the stated re-opening of the nav question).

---

## Verified carried (no findings)

- Converter pair / swap / tap-to-rebase / favourites live-convert → FR-3/4/5, glossary.
- Open ready to type, zero taps, no splash/onboarding → FR-1.
- Honest freshness, no "LIVE" badge, rate date in header → FR-11, §6.
- Offline from cache, stamped date, never a spinner → FR-10, SM-3 (PRD strengthens with seed-rates assumption).
- Frankfurter primary / currency-api fallback / local cache → glossary, FR-9 (F2 aside).
- Cold start < 500 ms as first-class stack constraint → §5, SM-2 (strengthened to p90).
- Instantaneous recompute → FR-2 (strengthened to one-frame).
- Light footprint → §5 (quantified ≤ 15 MB as tagged assumption).
- Permanent exclusions (wallet/transfers/accounts/news/promos) → §6, quotes brief verbatim.
- Parked-item ordering preserved: alerts → widget → margin toggle (§7.2, same order).
- iOS deferred until the app earns the fee → §6, §7.2.
- Tone/feel: "brass-and-leather instrument" aesthetic carried as the design spec (§5); anti-engagement thesis carried as SM-C1 counter-metric.
- XE-replacement success criterion → SM-1 (strengthened: two weeks, zero fallback opens).

## Verdict

No wholesale drops; the PRD is a faithful, mostly-strengthening expansion. One genuine contradiction (F1) and one acceptance test that will fail against documented provider behavior (F2) need fixing before the PRD is treated as final.
