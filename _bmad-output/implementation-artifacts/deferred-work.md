# Deferred Work

Append-only log of real issues surfaced during review that are not the current story's problem to fix. Do not modify existing entries or look for duplicates.

- source_spec: `_bmad-output/specs/spec-currency/stories/2-model-conversion-core.md`
  summary: `RateSnapshot.rates` uses `Map<String, BigDecimal>`, and `BigDecimal.equals()` is scale-sensitive (`BigDecimal("1") != BigDecimal("1.0")`), so two numerically-identical snapshots parsed from differently-scaled decimal strings compare unequal under the generated `data class` `equals()`.
  evidence: Verified via direct BigDecimal comparison. Story 3 (state holder) is the next consumer of `RateSnapshot` equality — if it ever relies on `==` to skip a refresh/recomposition when a new snapshot is numerically identical to the cached one, it will recompute every time instead. Flag for that story's implementer; no fix needed in story 2 since `model` has no equality-dependent logic yet.

- source_spec: `_bmad-output/specs/spec-currency/stories/2-model-conversion-core.md`
  summary: `CurrencyInfo`/`RateSnapshot` will need hand-written `KSerializer`s for `BigDecimal` and `LocalDate` when a later story adds `@Serializable` — kotlinx-serialization has no built-in support for either type.
  evidence: AD-12 requires these exact model types to become "the only schema" for the DataStore document, `seed-rates.json`, and the pipeline's output. Story 2 correctly deferred `@Serializable` entirely (nothing to serialize yet), so this wasn't discovered until review. Flag for story 3 (DataStore) or story 4 (rates pipeline), whichever adds the annotations first, so it isn't a surprise mid-story.
