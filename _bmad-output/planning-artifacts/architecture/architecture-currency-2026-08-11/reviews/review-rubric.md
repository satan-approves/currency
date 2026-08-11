# Rubric Review — ARCHITECTURE-SPINE.md (currency, 2026-08-11)

Reviewed against the good-spine checklist, point by point. Inputs read for grounding: the spine, the PRD (`prd-currency-2026-08-10/prd.md`).

## Verdict: CONDITIONAL PASS

The spine is a genuine consistency contract: eleven ADs each name a real divergence and fix it with an enforceable rule, the Deferred list is clean, the mermaid is valid, and all 13 FRs land in the capability map. One high finding (rate-display precision is an unfixed divergence point, and the one rounding rule that exists misbehaves if applied to it literally) plus four mediums block an unconditional pass. All are one-to-three-sentence fixes; no AD needs rework.

---

## Checklist walk

| # | Checklist point | Result |
| --- | --- | --- |
| 1 | Fixes the real divergence points, misses none | **Near pass** — one missed: rate-display precision (H-1); one under-acknowledged: FR-13 reorder vs the dependency allowlist (M-4) |
| 2 | Every Rule enforceable and prevents its divergence | **Near pass** — AD-7's rounding rule is ambiguous in scope (H-1); AD-5's hard-coverage rule has an unowned permanent-failure mode (M-1) |
| 3 | Nothing under Deferred lets two units diverge | **Pass** — all eight entries are either single-decision gates (font licensing → AD-10 gate 4), rules already fixed elsewhere (FR-8 locale edges → conventions), or genuinely out of v1 |
| 4 | Named tech current | **Pass** — versions assumed web-verified 2026-08-11; internally consistent (OkHttp 5.1 post-5.0-stable, targetSdk 36 matches the cited Play mandate date, Pixel 7a matches the PRD's "three-year-old mid-range" spec). No self-contradictions found |
| 5 | Covers the PRD's capabilities; map complete; governing ADs right | **Near pass** — all FR-1..FR-13 present; PRD open question 3 explicitly resolved (AD-5); three governing-AD omissions in the map (M-3); NFRs bound via frontmatter/ADs but absent as map rows (L-5) |
| 6 | Every owned dimension decided/deferred/open | **Near pass** — deployment/release (AD-10), provider strategy (AD-5), environments (none, no remote config), error policy, testing, i18n all decided. Silent: schemaVersion read policy (M-2), observability posture (L-6), coroutine/threading convention (L-7) |
| 7 | Stays a consistency contract | **Pass** — invariants first, seed minimal (one tree, one flow), no restated requirements (AD texts add rules, they don't recap FRs), Prevents lines are one sentence, both mermaid blocks parse |

---

## Findings

### Critical

None.

### High

**H-1 — Rate-display precision is an unfixed divergence point, and AD-7's rounding rule breaks if applied to it. (AD-7; Capability map FR-5, FR-6, FR-11 quote card)**
AD-7 fixes rounding for *amounts*: "Display rounding uses the currency's ISO-4217 decimal digits." But three surfaces display *rates*, not amounts: the FR-5 Favourites-row Rate column, the FR-6 Add Currency rows, and the quote card's unit rate ("1 EUR = 0.85 GBP"). The spine never says which rule governs them. Applied literally, ISO-4217 digits produce degenerate output — 1 JPY = 0.0061 EUR renders as "0.01" (a ~64% error) and any sub-cent rate against a 0-digit currency renders as "0". These surfaces plausibly land in different stories, so two builders will invent two precision rules — exactly the class of drift AD-7 exists to prevent. Fix: one sentence in AD-7 scoping the ISO-digits rule to converted amounts and fixing a rate-display rule (e.g., N significant digits) for rate and unit-rate surfaces.

### Medium

**M-1 — AD-5's full-coverage-or-fail rule has a permanent-silent-freeze failure mode nobody owns. (AD-5, AD-4)**
"A response not covering the full pinned list is a failed fetch" is the right atomicity rule, but the pinned list is frozen at release time. If either provider drops a single currency post-release (currencies do get retired), every fetch from that provider fails forever; if both drift, the app silently serves an aging cache with no detection or degradation path — and the error convention ("network failure is silent") hides it. This may be an acceptable v1 ceiling, but the spine should own it explicitly: one line deciding it (accepted risk, re-pin on next release) or one Deferred entry. Right now it is silent, which reads as unconsidered rather than decided.

**M-2 — `schemaVersion` exists but its read policy doesn't. (AD-6, Consistency Conventions "Serialized data")**
The DataStore document carries `schemaVersion: Int`, but no rule says what the app does on encountering an unknown or older version — migrate, reset to defaults, or crash. For the first release only the write path exists, but the field's presence implies a read contract, and the first v1.x update will hit it. One sentence in AD-6 (e.g., "unknown schemaVersion → reset to first-launch defaults; migrations are a spine change") or a Deferred entry closes it.

**M-3 — Capability map has three governing-AD omissions. (Capability → Architecture Map)**
(a) FR-1 lists AD-6, AD-10 but not AD-1, yet the keypad-up-on-launch rule — the heart of "open ready to type" — lives in AD-1's rule text. (b) FR-6 lists AD-8, AD-5, AD-11 but not AD-2, yet Add Currency rows display rates against the current Base, which AD-2 says must come from the single conversion function ("UI never reads raw snapshot data"). (c) FR-9 lists AD-4, AD-5 but not AD-6, which owns the `lastSuccessfulFetchAt` persistence the freshness rule depends on. A builder navigating by the map for those stories misses binding rules.

**M-4 — FR-13 reorder collides with AD-9 and the spine doesn't acknowledge it. (AD-9; Capability map FR-5/7/13)**
Jetpack Compose ships no first-party reorderable-list; the standard community answer is a third-party library, which AD-9's allowlist (AndroidX/Jetpack, OkHttp, kotlinx.serialization) forbids. The consistent outcomes are hand-rolled drag-reorder or a spine change — but the spine should say which, in one line, so the FR-13 story neither stalls on the wall nor sneaks a dependency in as a "story-level call." This is precisely the collision AD-9 exists to force to the surface; surface it here, not mid-sprint.

### Low

**L-1 — "16:30 CET" literal vs Europe/Berlin convention. (AD-4 vs Consistency Conventions "Dates")**
AD-4 says "16:30 CET"; the conventions row correctly says all publication math runs at `Europe/Berlin` (CET/CEST). A builder reading only AD-4 could hardcode UTC+1 and be an hour off all summer. Say "16:30 Europe/Berlin" in AD-4 itself.

**L-2 — Change-indicator formatting unspecified. (AD-2, FR-12)**
Decimal places and the ±0.00% threshold for the signed percentage are unfixed. Contained — one pure function computes it (AD-2), so no cross-unit divergence — but the display format is a ui-side choice; worth a word if the row and any future surface both render it.

**L-3 — Seed-pair provenance unstated. (AD-5, AD-3)**
AD-3 requires every snapshot pair to record same-provider provenance; the bundled seed asset (AD-5's script output) should state its provenance source (presumably Frankfurter) so the seed satisfies AD-3's invariant on first launch. One word in AD-5.

**L-4 — AD-11's ≥2 floor extends FR-7's contract. (AD-11)**
FR-7 only forbids unstarring the active Base; AD-11 additionally no-ops any unstar breaking the two-favourite floor. Correctly marked `[ADOPTED]` from the UX package, so this is a note, not a defect — but the PRD should eventually absorb it so the requirements contract and spine agree.

**L-5 — NFRs bound but not mapped. (Capability → Architecture Map)**
The map covers FR-1..FR-13 only. NFRs are bound in frontmatter and clearly owned (cold-start/footprint → AD-10, privacy → AD-9 + conventions, client-only → AD-5/AD-9, accessibility → conventions), so nothing is orphaned — but four map rows would make the coverage checkable at a glance.

**L-6 — Observability posture is implicit. (AD-9, Consistency Conventions "Logging / config")**
"No analytics, no persisted logs" plus the AD-9 allowlist implicitly forbids crash SDKs, leaving Play Console vitals as the only production signal. That is a fine posture for this product — but stating it in one line ("crash/ANR visibility = Play vitals only") turns an inference into a decision.

**L-7 — No coroutine/threading convention. (Consistency Conventions)**
Where fetch and DataStore IO run (scope, dispatcher) is unfixed. Low risk in a single-module app where `data` is likely one story, but one convention row (e.g., "all IO on `Dispatchers.IO` inside `data`; `ui` never launches IO") is cheap drift insurance.

---

## Checklist points confirmed clean (for the record)

- **Point 3 (Deferred):** Font licensing is deferred as a *decision* but hard-gated at AD-10 gate 4, so no build story can diverge on it. FR-8 locale edges are deferred only for *verification* — the rule itself is fixed in conventions. iOS/KMP, nav library, CI, git init, system-IME: none creates a choice two v1 builders could make differently.
- **Point 7 (contract quality):** Both mermaid blocks are syntactically valid (checked node/edge syntax including the `DS[(...)]` cylinder and multi-word edge labels; the `TRY` node label avoids unbracketed parentheses). ADs cite FRs without restating them; the only near-restatement (AD-3's header-date sentence) is a disambiguation, not a recap. Rationale is confined to one-sentence Prevents lines and two load-bearing parentheticals (AD-3, AD-5).
- **Point 4 (tech):** Kotlin 2.3.20 / AGP 9.2.0 / Compose BOM 2026.06.01 / DataStore 1.2.1 / OkHttp 5.1 / kotlinx.serialization 1.9.0 / minSdk 26 / targetSdk 36 — mutually consistent and consistent with the stated 2026-08-31 Play mandate; assumed web-verified per review ground rules. Provider endpoints (api.frankfurter.dev, jsDelivr currency-api, Cloudflare Pages fallback) match the brief-addendum lineage the spine cites.

## Conditions to convert to PASS

1. Fix H-1 (rate-display precision rule in AD-7).
2. Address M-1..M-4 — each is a one-to-three-sentence edit (AD-5 failure-mode ownership, AD-6 schemaVersion read policy, three map-row corrections, FR-13/AD-9 collision resolution).

Lows are at the author's discretion.
