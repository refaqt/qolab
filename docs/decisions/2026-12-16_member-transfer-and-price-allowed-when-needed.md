# ADR — Transfer between members and a price per unit are allowed when a path needs them

- **Date:** 2026-12-16
- **Status:** Accepted (design), at the founder's request. A path may use this only when its own note says why it needs it and how it handles the consequences in point 4.
- **Amends:** forbidden features 1 (transferable) and 3 (a price), and decision point 2 (no internal market), in [ADR 2026-12-15 forbidden features](2026-12-15_forbidden-features-no-market-no-offshore.md); the matching lines of the [path map](../../token-system-design/README.md#binding-constraints-all-paths) ("No unit FX … no `v = pool / N`" and "Non-transferable … no internal market").
- **Relaxes, for a path that uses this ADR:** the prevention rule of [mistake 2026-09-03 unit price on a growing pool](../mistakes/2026-09-03_unit-price-on-growing-pool.md). The risks that note names (waiting, an idle pool, tax at two levels) stay real; the path must handle them.
- **Does not change:** features 2 (off-chain register), 4 (no fixed value or floor), 5 (nothing booked as a liability before the board puts money in a pool), 6 (no share form) and 7 (no return language in public documents); the ban on an offshore wrapper; the live [option 2](../../token-system-design/paths/option-2-contingent-fee/README.md), which stays non-transferable and without a price, and its annex section F.
- **First path that uses it:** [pool-price token](../../token-system-design/paths/pool-price-token/README.md) (analysis, 2026-12-16).

## Context

The founder wants a large multiple to be possible for contributions. The 2026-12-15 list forbids two features that such designs usually need: a unit that a contributor can sell, and a euro price per unit. With both forbidden, a contributor can only wait for the yearly pool, and nobody can see what their units are worth. The founder asked to allow both "if needed".

The list was made because each forbidden feature tends to pull the tax point forward to the grant, can bring prospectus or MiCA rules, and opens routes to gaming. Allowing a feature does not remove those effects. This ADR allows the features and names the effects, so each path must deal with them openly.

## Decision

1. **Transfer between members is allowed when a path needs it.** Only to another member of the CV. The CV records each transfer in its own off-chain register. No transfer to non-members, no public order book, no listing, no pledge to a third party. The existing exceptions (to treasury, on death, to a successor vehicle of the same beneficial owner) stay.
2. **A price per unit is allowed when a path needs it.** The price comes from a published formula on money the CV has **already** put aside for the holders, for example `money in the pool ÷ units outstanding`. The CV may buy units back at that formula, paid from that money. Still not allowed: a price on money that is not yet in the pool, a minimum price, or a promised payment date (feature 4).
3. **Redemption from a funded pool is allowed** under point 2. This replaces "no redemption window" in decision point 2 of the 2026-12-15 ADR, for a path that uses this ADR. Before the board puts money in a pool, there is still nothing to redeem.
4. **Consequences a path must handle in its own note before it can go live:**
   - **Tax point.** A unit that can be sold or redeemed at a known price is likely "at the holder's free disposal" (*toegekend*). Tax and VAT can then be due at grant, or each time the price rises, before any cash. The path says how holders get cash for that tax.
   - **Fee or dividend.** A buyer who did not do the work receives the payout. That weakens the argument that the payout is a fee for services, and strengthens a reading as a profit right (a dividend, not deductible for the CV, with withholding tax).
   - **Financial rules.** A transferable unit with a price and a profit link must be screened as an investment instrument (FSMA, prospectus rules). The register stays off-chain, so MiCA does not apply; putting it on a blockchain would need a new ADR.
   - **Visible multiple.** With a price, anyone can divide it by a reference value. The art. 53, 10° WIB 92 defence must then rest on the real risk that the price is zero, not on the multiple being unknown.
   - **Pool behaviour.** A price on a growing pool rewards waiting, and money that holders can claim at any time cannot be invested by the CV.
5. **Each path that uses this ADR states which of points 1–3 it uses and why it cannot work without them.** A path that works without a feature does not use it.

## Consequences

- The founder can test designs with a price and member transfers without a new ADR each time. The tests are recorded as paths, each with its own analysis.
- Option 2 is unchanged. Moving option 2 to a price or to transfers needs its own ADR.
- The DVB file must describe the features as operated. A path that uses this ADR cannot rely on the questions already drafted for non-transferable rows without a price ((a), (h), (i) in [dvb-questions.md](../../token-system-design/analysis/dvb-questions.md)).
- The first analysis under this ADR found that member transfers add nothing to the pool-price token and only add risk, because the CV always buys back at the formula price ([path note §8](../../token-system-design/paths/pool-price-token/README.md#8-transfer-between-members)).
