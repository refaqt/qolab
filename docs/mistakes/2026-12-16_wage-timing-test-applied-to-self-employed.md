<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# 2026-12-16 — A wage timing test applied to self-employed income

## What happened

The first analysis of the [pool-price token](../../token-system-design/paths/pool-price-token/README.md) told the founder that holders would "probably not" be taxed only when they sell, because a token they can redeem at any time is "at their free disposal". The founder challenged it. The check against the code showed that self-employed income (*baten*, art. 27 WIB 92) follows the cash rule: it is taxed when collected. The answer was corrected the same day.

## Why it went wrong

The "free disposal" (*toekenning*) test comes from the withholding-tax rules for wages and directors' pay (art. 273, art. 31–32 WIB 92). It was applied to every holder without first asking which income category the holder falls in. The repository's own research had marked the timing for *baten* as "must be checked", and that flag was not followed before a conclusion was given.

## Prevention rule

Before you say when income is taxed, name the income category first (profit of a company or a bookkeeping business, *winst* art. 24; self-employed *baten* art. 27; wages or directors' pay art. 31–32; miscellaneous art. 90) and quote that category's timing rule from the code or an official answer. Do not carry the "toekenning" test of wages over to *winst* or *baten*.

## Related

- [Pool-price token §3.2 and §12](../../token-system-design/paths/pool-price-token/README.md#12-rules-quoted-checked-2026-12-16)
- [Tax-timing research](../../token-system-design/analysis/2026-12-15_web3-research/tax-timing-illiquid-tokens.md)
