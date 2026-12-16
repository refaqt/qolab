<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# 2026-12-16 — A pool whose size the board chooses was treated as a possible cost

## What happened

The first analysis of the [pool-price token](../../token-system-design/paths/pool-price-token/README.md) said the CV could "possibly" deduct the money it puts in the pool, and recommended that the board feed the pool each year with a share of profit after a solvency check. A deeper review the same day ([debt-booking review](../../token-system-design/paths/pool-price-token/debt-booking-review.md)) found that this recommendation makes the deduction weaker, not stronger. The Belgian accounting standards body (CBN) treats a profit share as a distribution, not as pay, when the amount depends on the profit **and** on the company's choice of how much profit to share out. A board choosing the pool each year is that choice.

## Why it went wrong

The analysis asked whether the debt was "certain and fixed" (art. 49 WIB 92) and whether it was a profit right for the holder (art. 18). It did not first ask where the debt starts in the accounts: as a cost, or as a share-out of profit. Both create a debt. Only a cost lowers the taxable profit, because taxable profit follows the accounts (art. 24, art. 183) and includes distributed profit (art. 185 §1). The tax code turns a share-out of profit into a cost only for directors (art. 195 §1).

## Prevention rule

Before you say a payment to contributors lowers the CV's profit, decide where it starts in the accounts: a cost, or a share-out of profit (codes 694–697). Test it against the CBN line: variable pay is a cost; a profit share whose size depends on the company's choice of how much profit to share out is a distribution. "It is a debt" or "it is certain" never answers this. Never recommend that the board choose the size of a contributor pool if the design needs the pool to be a deductible cost; fix the formula in the contributor agreement instead.

## Related

- [Debt-booking review §2–3](../../token-system-design/paths/pool-price-token/debt-booking-review.md#2-two-kinds-of-debt-in-belgian-accounts)
- [Pool-price token §3.1 and §10](../../token-system-design/paths/pool-price-token/README.md#31-at-the-cv)
- [Option 2 annex clause 8b](../../token-system-design/paths/option-2-contingent-fee/annex-terms.md) ("the board decides how much is distributed")
