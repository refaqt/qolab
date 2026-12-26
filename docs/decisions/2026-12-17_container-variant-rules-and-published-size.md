<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# ADR — Container variant: €1 tokens, owed for sure, filled newest first, size and lid published

- **Date:** 2026-12-17
- **Amended the same day:** the founder changed decision 3 from "half oldest, half newest" to **newest first only**, and confirmed that a container sold before it is full is closed.
- **Amended 2026-12-26:** one full-time month gives 10 containers of €1,000, not 100 of €100, and this variant is now the live path ([ADR](2026-12-26_container-design-is-the-live-path.md)).
- **Status:** Accepted (design), at the founder's request, for the [container variant](../../token-system-design/paths/pool-price-token/containers-variant.md) of the pool-price token only. The path is still an analysis, not adopted, and the live [option 2](../../token-system-design/paths/option-2-contingent-fee/README.md) is unchanged.
- **Builds on:** [ADR 2026-12-17 revenue share by contract](2026-12-17_pool-fed-by-revenue-share-by-contract.md); [ADR 2026-12-16 price allowed](2026-12-16_member-transfer-and-price-allowed-when-needed.md).
- **Amends, for this variant only:** two binding constraints on the [path map](../../token-system-design/README.md#binding-constraints-all-paths): "no document states euros per contribution-month" and "do not publish 10×"; and the reading of forbidden feature 4 (no fixed euro value), because a token is €1. It relaxes, for this variant, the prevention rule of [mistake 2026-09-14 multiple on the effort base](../mistakes/2026-09-14_10x-on-the-effort-base.md). Feature 7 (no return language in public material) is **not** amended.

## Context

The founder chose containers instead of one price per token ([analysis](../../token-system-design/paths/pool-price-token/containers-variant.md)) and answered its four open questions.

## Decision

1. **1 token = €1** of money in the pool. A full-time month gives 100 containers of 100 tokens: €10,000 at the start, growing by €1,000 a month while not full, up to €100,000.
2. **Tokens placed in a container are owed for sure.** Refaqt must pay a container when it is full (at the end of that month), or earlier when the contributor asks. A container that is sold before it is full is closed; the part that is not filled lapses (confirmed by the founder).
3. **Fill order: newest containers first.** (Earlier the same day: half oldest, half newest; changed by the founder.)
4. **The container rules are published:** start size, growth, lid and fill order may appear in the token rules, the framework agreement and the explanation for contributors.

## Consequences

**Tax and law**

- **Every payout can be compared with €10,000 per month of work.** The size test (art. 53, 10° WIB 92) will look at the multiple of each container. A container paid at 10× after 90 months is an average growth of roughly 36% a year. The defence must show that, when the work was done, the chance of being paid was low enough to justify it. The [yearly risk note](../../token-system-design/paths/pool-price-token/debt-booking-review.md#12-worked-example-in-euros-vat-the-pacing-rule-and-the-risk-note-2026-12-17) is therefore required from the first month. The cash reserve should be sized to payouts above the fair range in those notes.
- **No unknown multiple to hide behind.** The defence can no longer say that nobody can compute the multiple. It rests only on the real risk that a container stays empty.
- **Refaqt deducts when tokens are placed.** Because they are owed for sure, the cost and the debt arise when the revenue share comes in. The money must be moved to the pool account at once, because contributors can ask for it at any time.
- **A contributor's company (BV) is taxed when tokens are placed** in its containers, not when it sells (a certain, payable claim). The accountant confirms.
- **A self-employed contributor:** the rule for self-employed income is that it is taxed when collected. Because a contributor can ask for placed tokens at any time, the tax office could argue that the money is already available. No source on this was found; the accountant must say whether payment on request changes the timing.
- **Not a share-out of profit:** the decisions keep the fee reading (fixed revenue share by contract, pay for each person's own month of work).

**Rules of the repository**

- Public promotion still may not use return language: no "earn up to 10×", no yield or interest. The rules describe a ceiling on deferred pay for work, not a return (feature 7).
- **Before an investor bond is issued,** the pair check of [mistake 2026-09-14 second instrument](../mistakes/2026-09-14_second-instrument-publishes-the-comparable.md) must be done again: the containers now publish a size and a lid for work, so the bond documents must not make the two directly comparable.
- The [√ split](2026-12-15_split-by-square-root-of-remaining-ceiling.md) and the one-row ceiling do not apply to this variant. Spreading tokens over all containers would never fill one, so an order is needed.

**How it behaves** (model: [containers_sim.py](../../token-system-design/paths/pool-price-token/containers_sim.py))

- **Current work is paid 1× quickly** whenever the revenue share of a month covers the start size of that month's new containers (€10,000 per full-time month). If it does not, the newest containers sit part-full; contributors choose between selling early (less than 1×, the container closes) or waiting.
- **The oldest work is paid last.** Old containers are reached only with money left after all newer containers are full. With modest revenue, the founding work can stay unpaid for 20 years (model, scenario S1); when revenue grows or the work slows down, it is paid near 10× (scenario S2).
- **Waiting caused by the order, not only by risk.** A contributor who keeps working has their old containers wait behind their own new work, and those grow to 10×. The tax office may say this part of the multiple comes from the order, not from risk. The answer is that Refaqt's total cost is fixed at 10% of revenue whatever the order; the risk note must still justify the multiples that are paid.
- **Closing a container on early sale** stops it growing. This keeps payouts bounded: a contributor cannot take money out and keep the container growing.
- Total payout follows revenue: Refaqt pays 10% of revenue as long as there are containers that are not full.
