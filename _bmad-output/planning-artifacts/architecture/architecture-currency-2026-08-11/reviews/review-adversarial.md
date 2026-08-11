---
review: adversarial
target: ARCHITECTURE-SPINE.md (currency, 2026-08-11, draft)
reviewer-lens: adversarial (two-units-one-level-down attack)
date: 2026-08-11
verdict: 7 exploitable holes — 3 critical (crash or silent architecture violation on day one), 4 medium. All closable with tightened wording on AD-1/4/5/6 plus one new shape-binding AD.
---

# Adversarial Review — currency Architecture Spine

Method: assume four builder agents — (a) converter/main screen, (b) add-currency sheet, (c) rates pipeline + persistence, (d) first-launch/bootstrap — each reading only the spine + the PRD/UX contracts it cites. For each attack: two units that obey every AD to the letter yet build incompatibly, and the AD that closes the hole. Ranked by likelihood × damage.

---

## A1 — `rate[EUR]` does not exist: the base-currency hole in the snapshot map — CRITICAL

**Units:** (c) rates pipeline vs (a) converter screen (and (b) sheet, same lookup).

**The attack.** AD-2: "Snapshots store rates against EUR only … `amount × rate[to] / rate[from]`." AD-5: providers "normalize to the internal `RateSnapshot` shape at the fetch boundary." Nothing says whether **EUR itself is a key in the rates map**. Frankfurter with `base=EUR` omits EUR from its response (standard ECB-API behavior); currency-api's `eur.json` includes `eur: 1`. So:

- Builder (c), normalizing "faithfully," stores the map exactly as Frankfurter returns it — no `EUR` key.
- Builder (a) implements the AD-2 formula literally. First launch pre-stars EUR (conventions, FR-8), so `rate["EUR"]` is looked up on the very first frame — null → crash, or a silently blank row. If the user's base is EUR (most likely base on the planet for this app), `rate[from]` is the null.

Both builders followed their AD to the letter.

**Second warhead, same hole.** AD-5: "A response not covering the full pinned list is a failed fetch." The pinned list (intersection of both catalogues) contains EUR. A literal coverage check `pinned ⊆ response.rates` run on the **raw** Frankfurter response fails on EUR — permanently. Result: Frankfurter "fails" every single fetch, silently (failures are silent per AD-4), and the app rides the single-maintainer fallback forever — inverting AD-5's "Frankfurter is the authoritative primary" without any AD being visibly broken.

**Close with (tighten AD-5, or new AD-12 "Snapshot shape"):**
> `RateSnapshot = { date: ISO-8601 LocalDate string, rates: Map<ISO-code, BigDecimal> }`. Normalization MUST end with `rates["EUR"] = 1` exactly (insert it if the provider omits it). Coverage validation runs on the **normalized** map: every code in `currencies.json` present, finite, and > 0 — a zero, negative, or non-finite rate is a failed fetch (see A6).

---

## A2 — Two writers of the one DataStore file / the flowchart contradicts AD-1 — CRITICAL

**Units:** (c) rates pipeline vs (a) converter screen.

**The attack.** AD-1 (literal): "every mutation is an event handled by that ViewModel; no other ViewModel, StateFlow … holds app state" — and snapshots are listed as app state. The Structural Seed flowchart says the opposite: `TRY → SWAP → DS(single DataStore file) → SERVE` — i.e., the **repository** writes snapshots into DataStore and the UI serves from it. Two literal builds:

- Builder (c) reads the flowchart: `RatesRepository` commits the snapshot pair straight into DataStore via its own handle and assumes the UI observes DataStore.
- Builder (a) reads AD-1: the ViewModel owns snapshots in memory, expects the refresh to arrive **as an event**, and persists app state itself (prefs *and* snapshots — AD-6 lists them in the same document).

Incompatible outcomes, all reachable: (i) fetch lands mid-session and never reaches the screen (nobody collects the flow); (ii) both persist, and whoever writes last with a stale in-memory copy of the *whole document* clobbers the other — the concrete casualty is a favourites reorder or a sheet-add committed while a refresh was in flight (the sheet mutating favourites during an atomic snapshot swap is exactly the concurrent-write pair AD-3's "atomic" does not govern, because atomicity was only specified for the snapshot pair, not the document).

**Close with (tighten AD-1 + AD-6):**
> The DataStore document has exactly one write API: `AppStore.update(transform)` (DataStore `updateData` — transforms compose on the current value; whole-document blind writes are forbidden). The repository's atomic swap is one transform touching only `latestSnapshot`, `previousSnapshot`, `lastSuccessfulFetchAt`; all other transforms come from the ViewModel and never touch those three fields. Snapshots enter app state in one direction only: ViewModel collects the AppStore flow (fetch results are not events; they surface through the store). Amend the flowchart caption to say so.

---

## A3 — First-run detection vs. who creates the document (and who loads the seed) — CRITICAL

**Units:** (d) first-launch/bootstrap vs (c) rates pipeline.

**The attack.** Capability map: "FR-8 first-launch defaults — first-run init in ViewModel." FR-10: seed rates must serve on first launch. The spine never says (i) how first-run is detected, (ii) who copies `seed-rates.json` into the cache, (iii) who creates the DataStore document. Two literal builds:

- Builder (d): first-run = "DataStore file absent"; ViewModel writes defaults (base, pre-stars) on detecting absence.
- Builder (c): on cold start, `RatesRepository` initializes the document (DataStore requires a default value — the most natural implementation *always* materializes one) and/or loads the seed pair into it so FR-10 holds before any fetch.

If (c)'s initialization runs first — and on the cold-start path it will, both race at launch — (d) sees an existing document, skips FR-8 init, and the app opens with no base, no favourites, quote undefined: AD-11's invariant is violated at frame one and the converter builder's restore path, which is entitled to assume AD-11, crashes or renders garbage. The mirror failure: both assume the *other* loads the seed, and first-launch-offline shows an empty rates table (FR-10 broken).

**Close with (tighten AD-6):**
> First-run is defined as: the DataStore document does not exist. Exactly one unit creates it: the ViewModel's first-run init writes the **complete** initial document in a single transaction — schemaVersion, FR-8 defaults, Quote = first pre-starred non-Base favourite (in pre-star order EUR, USD, GBP), the seed pair parsed from `seed-rates.json`, `lastSuccessfulFetchAt = null`. `RatesRepository` never creates, seeds, or default-initializes the document and does not run before init completes. Name the persisted type (`PersistedState`, in `model`) and enumerate its fields so (c) and (d) serialize the same shape.

(Note the sub-hole closed en passant: **first-launch Quote is currently unbound** — nothing in spine/PRD/UX says which pre-star becomes Quote. Any pick is fine; pick one.)

---

## A4 — The two bundled assets have no bound shape, and "popularity order" has no source — HIGH

**Units:** the `tools/` pin-script (release step, its own story) vs (b) sheet, (a) converter, (d) bootstrap — three consumers, zero producers-consumer contract.

**The attack.** `currencies.json` must carry, per the cited contracts: code (identity), **name** (FR-6 searches on name), **symbol** (converter symbol-prefix + coin faces), and **popularity ordering** (UX: sheet list is "popularity-ordered"). Neither provider's catalogue supplies name-for-display, symbol, or popularity — the script builder must invent all three, and the spine binds none of them. Literal divergence: script emits an alphabetical `["AED","AFN",…]` string array (that *is* the intersection, to the letter); sheet builder expects `[{code, name, symbol}]` in popularity order and treats array order as display order. Runtime JSON parse failure or a sheet that violates its UX contract silently. Same for `seed-rates.json`: "(two dates)" is its entire spec — the script builder invents a shape, (d)'s parser invents another. Bonus divergence: (a) takes symbols from `java.util.Currency.getSymbol()` while (b)'s coins take them from the asset — the same currency shows two different symbols on two surfaces.

**Close with (tighten AD-5):**
> `currencies.json` is an ordered JSON array of `{code, name, symbol?}`; array order is the sheet's display order (popularity: the pinned ordering source is the script's committed static ranking — majors first; document it in the script). Absent `symbol` ⇒ surfaces show the ISO code (PRD §4.1 assumption). `symbol` in the asset is the single symbol source for **all** surfaces. `seed-rates.json` serializes exactly the persisted snapshot-pair type (`PersistedState`'s snapshot fields, same kotlinx serializer) so the app parses it with the production code path, not a bespoke parser.

---

## A5 — "Successful fetch" and "previous business day" each have two literal readings — MEDIUM-HIGH

**Units:** (c) pipeline vs itself across stories, and (c) vs whoever wires the foreground trigger.

**The attack, part 1 — success.** AD-4: fetch only if stale "AND no successful fetch has occurred since that instant." AD-3: "Refresh replaces both atomically or not at all." On an ECB non-publication weekday (Good Friday, May 1, Dec 26 — weekdays with no new data), a fetch succeeds at the network/validation level but returns the **same** latest date already cached. Reader 1: "successful fetch" = a validated pair obtained ⇒ update `lastSuccessfulFetchAt` ⇒ quiet until tomorrow. Reader 2: "success" = an atomic replace happened; same-date data means nothing replaced ⇒ `lastSuccessfulFetchAt` never advances ⇒ **refetch on every single foreground all day**, exactly the "holiday refetch loop" AD-4 exists to prevent. Both readings are faithful to the text.

**Part 2 — previous.** "Previous business day": computed by whom? Reader 1 computes Mon–Fri calendar math and *requests that date*; Frankfurter answers a dated query with the most recent prior publication — so the data may actually be for an earlier date than requested. Store it under the **requested** date and the header/indicator pair lies about its dates; two snapshots can even carry identical numbers under different labels ⇒ phantom 0.00% indicators. Reader 2 stores provider-returned dates. Additionally currency-api publishes every calendar day, so its literal "previous" is Sunday where Frankfurter's is Friday — two builders' pairs disagree on what "previous" even samples (AD-3 stops mixed pairs, not mixed definitions).

**Part 3 — trigger owner.** "On app foreground, compute…" — the capability map puts FR-9 in `RatesRepository`, but a repository has no lifecycle. Does (d) wire `ProcessLifecycleOwner` → `repository.refreshIfStale()`, or does (c) self-observe? Two builds where each assumes the other: no fetch ever fires, silently (all failures are silent by design, so nobody notices until the header date goes stale for a week).

**Close with (tighten AD-4):**
> "Successful fetch" = a full-coverage, same-provider, validated pair was obtained — **even if its latest date equals the cached date**; `lastSuccessfulFetchAt` updates on every such outcome (no-change outcomes skip the swap but still count). Snapshots are always stored under **provider-returned** dates, never requested dates; previous = the pair member whose returned date is strictly before latest's returned date, else previous is absent (indicator hidden per AD-3). The foreground trigger is owned by bootstrap: a `ProcessLifecycleOwner` observer registered in `MainActivity`/Application calling `RatesRepository.refreshIfStale()` — the repository exposes the check, it does not self-trigger.

---

## A6 — A rate of 0 (or negative) passes coverage, then becomes a divisor — MEDIUM

**Units:** (c) pipeline (validates) vs (a) converter (divides).

**The attack.** AD-5's only stated validation is list coverage. A feed glitch (or a seed-script bug) shipping `"XYZ": 0` covers the list fine per (c)'s literal check; (a)'s AD-2 formula computes `rate[to] / rate[from]` — rebase onto XYZ and `rate[from] = 0` ⇒ `ArithmeticException`, app crash from a data problem the architecture promised would stay silent. Low probability per fetch, but the app fetches daily forever, and the failure is a crash in the money path.

**Close with:** folded into A1's shape AD — validation = present ∧ finite ∧ > 0 for every pinned code, applied to both fetched and seed data (the seed goes through the same validator in the release script).

---

## A7 — Rate-line rounding: ISO-4217 digits applied to unit rates prints "1 IDR = 0.00 EUR" — MEDIUM

**Units:** (a) converter (THEY GET rate line, favourites-row rate line) vs (b) sheet (per-row "rate vs current Base" line).

**The attack.** AD-7: "Display rounding uses the currency's ISO-4217 decimal digits." Applied literally to **unit rates** — which AD-2 says the single function also derives — any weak-vs-strong pair collapses: 1 IDR = 0.000053 EUR rounds to "0.00" at EUR's 2 digits. With a ~200-currency pinned list this is guaranteed on day one, not an edge case. Builder (a) applies the rule literally; builder (b), seeing 0.00 is absurd, switches to significant digits — now the same pair reads differently on the two surfaces, and "trust the number" (PRD JTBD) dies either way.

**Close with (tighten AD-7):**
> ISO-4217 digit rounding applies to **converted amounts only**. Unit-rate lines (THEY GET's "1 X = r Y", favourites-row rate lines, sheet-row rate lines) format to 4 significant digits, minimum the target's ISO digits, via the same single formatting function — both surfaces call it, neither invents its own.

---

## Minor ambiguities (one-liners, close opportunistically)

- **Amount string on swap/rebase (AD-7 + FR-3/FR-4):** "preserved" should be pinned as *the raw String, byte-for-byte* — rebasing "12.5" onto JPY keeps the well showing 12.5 (input echo is exempt from ISO-digit rounding; the decimal key stays enabled regardless of base). Two stories (swap vs rebase) could otherwise pick reparse-and-reformat vs verbatim.
- **Stale-cache coverage after an app update:** if a release widens the pinned list, the cached snapshot no longer covers `currencies.json`; offline, the sheet renders a row whose rate lookup misses. One sentence: on launch, if the active snapshot doesn't cover the pinned list, replace the cache with the bundled seed pair (the release script guarantees seed coverage).
- **Seed pair provenance value:** AD-3 requires the pair to record provenance; the seed's is unspecified. Pin it (e.g. `"seed"` — never mixes anyway since refresh replaces both).
- **Base row's rate line content:** "rate line only" on the Base row — against itself that's "1 PLN = 1 PLN". Say what it shows (unit rate vs Quote is the sane pick) so the row builder doesn't render a tautology.

## Attacks attempted that the spine survives

- **Two owners of favourites order (sheet appends, main screen reorders):** closed by AD-1 — both are events into one ViewModel; UX pins append-at-end and drag semantics. (The *persistence* of that order was the live hole — A2.)
- **"First non-Base favourite" ordering (AD-11):** ambiguous in the spine alone, but EXPERIENCE.md (cited, binding) pins "first remaining non-Base Favourite **in list order**". Suggest echoing "in favourites-list order" into AD-11 for self-containment; not a live hole for builders who read the citations.
- **Change-indicator formula (rate-vs-Base across the pair, not rate-vs-EUR):** the PRD glossary ("Rate — expressed against the Base") binds it; single unit computes it. Held.
- **Empty-amount semantics:** UX State Patterns bind the neutral state explicitly for every surface. Held.
- **Mixed-provider snapshot pairs / partial merges:** AD-3 explicitly forbids both. Held — this is the spine's best AD.
- **16:00 vs 16:30 CET discrepancy (PRD vs spine):** spine is authoritative and single-valued; no two-reader divergence. Held.

## Summary

| # | Attack | Units | Likelihood | Damage | Close via |
|---|--------|-------|-----------|--------|-----------|
| A1 | EUR absent from rates map; coverage check kills primary | c × a/b | Near-certain | Crash on first launch / silent fallback-forever | New shape AD (or AD-5) |
| A2 | Two DataStore writers; flowchart vs AD-1 | c × a | High | Lost user mutations, stale UI | Tighten AD-1/AD-6 |
| A3 | First-run detection vs document creation vs seed loading | d × c | High | Broken first launch, AD-11 violated | Tighten AD-6 |
| A4 | Asset shapes + popularity order unbound | tools × a/b/d | High | Parse crash / UX-contract violation | Tighten AD-5 |
| A5 | "Successful fetch" + "previous business day" double readings; trigger owner | c × d | Medium | Refetch loops, phantom indicators, or no fetch ever | Tighten AD-4 |
| A6 | Zero/negative rate passes validation, becomes divisor | c × a | Low-medium | Money-path crash | Fold into A1's AD |
| A7 | ISO-digit rounding on unit rates → "0.00" | a × b | High | Wrong/inconsistent numbers on both surfaces | Tighten AD-7 |
