<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# 2026-12-16 — A price and member transfers allowed; analysis of a token redeemable at pool ÷ tokens

**Role(s):** finance, business-dev

**Path:** new path [pool-price token](../../token-system-design/paths/pool-price-token/README.md) (open, analysis). Also changes the binding constraints on the [path map](../../token-system-design/README.md).

**Status:** One design decision accepted ([ADR 2026-12-16](../decisions/2026-12-16_member-transfer-and-price-allowed-when-needed.md)). The system is analysed, not adopted. Design input, not a ruling and not advice.

**Prevention rules applied:** [unit price on a growing pool](../mistakes/2026-09-03_unit-price-on-growing-pool.md) (relaxed by the ADR, risks measured); [multiple on the effort base](../mistakes/2026-09-14_10x-on-the-effort-base.md) (the €100 reference and the 20× cap publish it); [second instrument publishing the comparable](../mistakes/2026-09-14_second-instrument-publishes-the-comparable.md); [art. 53, 10° for the excess test](../mistakes/2026-09-14_wrong-article-for-excess-test.md).

## What the founder asked

1. Allow, if needed, tokens that members can trade among themselves, and tokens that have a price, because the current rules block a large multiple.
2. Analyse a system: 100 tokens per accepted month; profit into a pool; price = pool ÷ tokens; tokens as a debt of the CV at their current value, so (the question) the pool is not profit and no tax is paid; holders sell back to the CV at any time and the tokens are burned; the pool capped at 20 × €100 per token held by contributors; part cash, part tokens; tokens accepted for Refaqt services. Check whether the BDO document's "vorderingen en schulden" still holds.

## What was done

- **ADR 2026-12-16** allows transfer between members, a price from a formula on money already in a pool, and redemption from that pool, for any path that needs them. It names the consequences a path must handle. Option 2 is unchanged. The path map and the 2026-09-03 mistake note now point to it.
- **Path note** with the full analysis and a monthly model ([pool_token_sim.py](../../token-system-design/paths/pool-price-token/pool_token_sim.py)).
- **BDO document found** in the shared Drive: *To The Point* 03/2019. Checked against the later CBN advice 2021/16 (6 December 2021).

## Findings

1. **The pool money is taxed once, either at the CV or at the holders.** If the token money is a cost for services, the CV deducts it when it books the debt (art. 49 WIB 92), and the holders are taxed when they collect. If the token counts as a profit right ("winstbewijs hoe ook genaamd", art. 18, 1°), it is a dividend: company tax at the CV (art. 185 §1) and 30% withholding. That reading is the one question that decides the design.
2. **Holders are taxed when they sell, with limits.** *Corrected the same day after the founder's challenge:* a self-employed natural person is taxed on collection (cash rule, art. 27; parliamentary question 853 of 2026), and a contributor BV probably on redemption (art. 24, 2°). The cash is professional income (~63% for a natural person), not a capital gain. Tokens received while the price is above zero are taxed at receipt. Directors and employees never get tokens (founder decision, second round), so the "granted" rule for wages does not matter. Quotes: [path note §12](../../token-system-design/paths/pool-price-token/README.md#12-rules-quoted-checked-2026-12-16).
3. **BDO, then and now.** The holder side still holds: other receivables, write-downs, no revaluation gains (CBN 2021/16). No advice covers an issuer's own redeemable token. Under general rules the duty to buy back is a debt of the CV that grows with the pool. Booking it is allowed only once money is in the pool (forbidden feature 5).
4. **The price moves toward pooled profit per month ÷ tokens issued per month.** A 20× needs about €200,000 of pooled profit per full-time month of work, or work that stops while profit goes on. New work lowers the price for everyone. Redemptions raise it for those who wait. The pool must stay in cash.
5. **The cash part is large:** `t ÷ (1 − t)` times the token value, so 1.5× at a 60% tax rate, plus VAT.
6. **Member trading adds nothing here** (the CV always buys at the price) and adds dividend and investment-law risk. Recommendation: keep the tokens non-transferable.
7. **Second round with the founder.** Decided: tokens are non-transferable; never for directors, employees or their companies; contributors invoice at grant and at sale. Tested: a certain debt meets the timing part of art. 49 but does not decide cost versus profit share; selling back to the issuer does not avoid art. 18, 1° ("uit welken hoofde en op welke wijze ook verkregen"); a BV changes nothing for tax; the low-chance argument is the right defence under art. 53, 10°, if the risk file is kept from the start.
8. **Regulation.** With non-transferable tokens given only for work, in Refaqt's own register, MiCA and FSMA approval appear not to apply. It is mainly a commercial contract plus token rules, an accounting policy, a VAT procedure and an advance ruling ([path note §13](../../token-system-design/paths/pool-price-token/README.md#13-implementation-and-regulation)). The full MiCA text could not be read from EUR-Lex this session.

## Decisions

- [ADR 2026-12-16](../decisions/2026-12-16_member-transfer-and-price-allowed-when-needed.md): transfer between members and a price are allowed when a path needs them.

## Open Questions

- The eight questions for the accountant and counsel in [path note §11](../../token-system-design/paths/pool-price-token/README.md#11-questions-for-the-accountant-and-counsel).
- How to write the cap without a published euro value per token or per month.
- Whether this path should replace the √ split of option 2, or stay a comparison.

## Next Steps

1. Founder: decide whether the path is worth an accountant's time, given findings 1 and 2.
2. If yes: send the §11 questions with the path note to the accountant before any design change to option 2.
