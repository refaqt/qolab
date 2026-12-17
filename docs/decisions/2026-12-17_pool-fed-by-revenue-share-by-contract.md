<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# ADR — Pool-price token: a fixed share of revenue goes into the pool by contract; the board cannot stop it

- **Date:** 2026-12-17
- **Status:** Accepted (design), at the founder's request, for the [pool-price token](../../token-system-design/paths/pool-price-token/README.md) path only. The path is still an analysis, not adopted.
- **Amends, for this path:** item 1 of [path note §10](../../token-system-design/paths/pool-price-token/README.md#10-what-would-make-it-workable) (the board feeds the pool with a share of profit) and the reading of forbidden feature 5 in [ADR 2026-12-15](2026-12-15_forbidden-features-no-market-no-offshore.md): money enters the pool by the contract formula, not by a board decision. Feature 5 still holds in substance: nothing is owed before money enters the pool.
- **Does not change:** [option 2](../../token-system-design/paths/option-2-contingent-fee/README.md) and its annex; [ADR 2026-12-16](2026-12-16_member-transfer-and-price-allowed-when-needed.md).

## Context

The [debt-booking review](../../token-system-design/paths/pool-price-token/debt-booking-review.md) found that a pool whose size the board chooses from profit is most likely a share-out of profit, not a cost. The Belgian accounting standards body draws the line there: variable pay is a cost; a profit share whose size depends on the company's choice of how much profit to share out is a distribution. The founder agreed that the pool should be a share of revenue, and that the board must not be able to stop money entering the pool.

## Decision

1. **Formula.** The token rules and every contributor agreement state the same rule: a fixed percentage of the CV's revenue, excluding VAT, goes into the pool. The value of the percentage is open.
2. **No board choice.** The board applies the formula. It cannot skip a period, lower the share, or decide the amount. The percentage can change only for future revenue, by the procedure the agreements set, never back in time.
3. **The cap stays a formula.** Money that would take the pool above the cap stays with the CV. How the cap is written without a euro value per token is still open ([path note §9](../../token-system-design/paths/pool-price-token/README.md#9-conflicts-with-the-rest-of-the-design)).
4. **Cash protection by pacing payouts, not by stopping top-ups.** Money always enters the pool. To keep the CV able to pay its suppliers and staff, the rules may limit how fast the pool is paid out, for example a notice period or a maximum share of the pool per month. That rule is written in advance and applies to everyone alike.

## Consequences

- The top-up becomes variable pay under a contract, not a profit share. The CV can deduct it in the period it becomes due (art. 49 WIB 92), subject to the size test (art. 53, 10°). The distribution tests of company law (art. 6:115–6:116 WVV) then do not apply to it. A right to a share of revenue is much harder to read as a profit certificate (art. 18, 1°).
- The CV also pays in a loss year. The pool is a real debt that can be larger than the CV's free cash, so the pacing rule in point 4 is needed, and the directors must watch solvency.
- The accountant must still confirm the booking, the invoice and VAT base (each holder's share of each top-up, rather than the token value at grant), and whether revenue counts when invoiced or when collected.
- An advance ruling is still advised, now on a narrower question: is a contractual share of revenue, split over non-transferable tokens issued only for accepted work, a cost for services?
