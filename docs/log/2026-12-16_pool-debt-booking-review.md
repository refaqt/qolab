<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# 2026-12-16 — Pool-price token: can the rising price be booked as a debt, so the pool is not profit?

**Role(s):** finance, business-dev

**Path:** [pool-price token](../../token-system-design/paths/pool-price-token/README.md) (open, analysis). Also touches [option 2](../../token-system-design/paths/option-2-contingent-fee/README.md) (how `P_t` is decided).

**Status:** Review done. No design decision taken. Design input for the accountant and counsel, not a ruling and not advice.

**Prevention rules applied:** [art. 53, 10° for the excess test](../mistakes/2026-09-14_wrong-article-for-excess-test.md); [name the income category before the timing rule](../mistakes/2026-12-16_wage-timing-test-applied-to-self-employed.md).

## What the founder asked

Check the pool-price token with buyback. Can the rise in token price be booked as a rise in Refaqt's debt, so that this money does not count as profit? A thorough check, as a Belgian tax lawyer would do it.

## What was done

- Read the path note, the ADR of 2026-12-16 and the related mistake notes.
- Found and read the CBN draft advice of 20 May 2026 on distributions in the BV and CV.
- Checked art. 18, 186, 195 and 198 WIB 92 in a consolidated text, and sources on how directors' profit shares (*tantièmes*) are booked and taxed.
- Wrote the [debt-booking review](../../token-system-design/paths/pool-price-token/debt-booking-review.md) and corrected the path note in three places.

## Findings

1. **A debt is not a cost.** Belgian accounts have two sources of a debt to holders: a cost, or a share-out of profit (a voted dividend is a debt too). Only a cost lowers profit. "The tokens are a debt" is true but does not answer the tax question.
2. **As designed, the pool is most likely a share-out of profit.** The CBN draft says a profit share is a distribution, not pay, when its size depends on the profit and on the company's choice of how much profit to share out. The board choosing the pool each year is that choice.
3. **The tax code does not rescue it.** Taxable profit follows the accounts and includes distributed profit. Only directors' profit shares are made deductible by law (art. 195 §1); employees' profit shares under the 2001 law are made non-deductible (art. 198). Contributors have no rule.
4. **There is no separate rise to book.** The price rises only with a top-up and falls with each new grant. New tokens do not change the CV's total debt, so the token part of new pay is never a cost for the CV.
5. **The holder side must match.** If the CV deducts the top-up as pay, a contributor's BV is taxed at the top-up, not at the sale. A self-employed person stays on the cash rule.
6. **Worst case: tax twice.** If the CV's deduction is refused but the contributor has declared fees, the same money is taxed at both ends.
7. **The fix moves back toward option 2:** a formula fixed in each contributor agreement (ideally a share of revenue), a cash limit inside the formula, and pay tied to each person's own work instead of one price for every token. Option 2's annex sentence "the board decides how much is distributed" has the same weakness.

## Decisions

None. The [mistake note](../mistakes/2026-12-16_board-decided-pool-is-a-profit-participation.md) records why the earlier recommendation was wrong.

## Open Questions

- The seven questions in [review §9](../../token-system-design/paths/pool-price-token/debt-booking-review.md#9-questions-for-the-accountant-and-counsel).
- Whether to change option 2's annex clause 8b so the board applies a formula instead of choosing the amount.

## Follow-up, 2026-12-17

The founder decided that the pool is a fixed share of revenue by contract, which the board cannot stop ([ADR 2026-12-17](../decisions/2026-12-17_pool-fed-by-revenue-share-by-contract.md)). The founder also challenged finding 7's "one price for every token". Reassessed in [review §10](../../token-system-design/paths/pool-price-token/debt-booking-review.md#10-founder-decisions-third-round-2026-12-17-and-what-they-change): with a contract, non-transferable tokens issued only for work tie each payout to the holder's own work, so one price per token is not a problem. The top-up now reads as a cost. Open: a payout pacing rule for cash, the invoice and VAT base, and the size of the revenue share.

## Next Steps

1. Founder: decide whether the pool-price token is still worth pursuing, given that its own features (one price for every token, a board-chosen pool) are what make it a share of profit.
2. Send review §9 to the accountant together with the path note, before the ruling request is drafted.
