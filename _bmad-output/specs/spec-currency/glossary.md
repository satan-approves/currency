# Glossary — currency

Terms used verbatim across SPEC.md and its companions (ARCHITECTURE-SPINE.md, DESIGN.md, EXPERIENCE.md).

- **Base currency** — the currency the amount is typed in ("YOU SEND"). Exactly one at a time.
- **Quote currency** — the second half of the Converter pair ("THEY GET").
- **Converter pair** — the top-of-screen Base → Quote display with one-tap swap.
- **Favourite** — a currency the user has starred; appears as a row in the Favourites list.
- **Favourites list** — all Favourites, each row showing the currency, its Rate, its Change indicator, and the converted amount of the current input.
- **Rate** — daily mid-market exchange rate from the Rate provider, expressed against the Base currency.
- **Rate date** — the date the current Rates were published; always visible in the header's rate-date block.
- **Change indicator** — per-row percentage change of a Favourite's Rate vs the previous Rate date, rendered as inline signed text.
- **Rate provider** — the primary free, keyless rate source (Frankfurter); currency-api is used automatically as fallback when the primary fails.
- **Add Currency screen** — the second (and only other) surface: searchable full currency list with **+** to star. Presents as a full-height slide-up sheet over the main screen, not a pushed screen.
