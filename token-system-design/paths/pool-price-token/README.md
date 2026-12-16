<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# Pool-price token — redeem at money in the pool ÷ tokens (analysis)

**Status: open (analysis, 2026-12-16).** A founder sketch, analysed once. It is design input for an accountant and counsel, not a ruling and not advice. It uses [ADR 2026-12-16](../../../docs/decisions/2026-12-16_member-transfer-and-price-allowed-when-needed.md) (a price per unit, and redemption from a funded pool). It does **not** need transfer between members (§8). It is not adopted: the live path is still [option 2](../option-2-contingent-fee/README.md).

**Prevention rules applied:** [unit price on a growing pool](../../../docs/mistakes/2026-09-03_unit-price-on-growing-pool.md) (relaxed by the ADR; its risks are measured in §5); [multiple on the effort base](../../../docs/mistakes/2026-09-14_10x-on-the-effort-base.md) (the €100 reference and the 20× cap publish exactly that comparable, §9); [a second instrument publishing the comparable](../../../docs/mistakes/2026-09-14_second-instrument-publishes-the-comparable.md) (§9); [art. 53, 10° for the excess test](../../../docs/mistakes/2026-09-14_wrong-article-for-excess-test.md).

Working notes: [2026-12-16 log](../../../docs/log/2026-12-16_pool-price-token.md). Model: [pool_token_sim.py](pool_token_sim.py).

---

## 1. The system as proposed

1. A contributor gets **100 tokens per accepted full-time month** of contribution, through the [random-reviewer process](../../../docs/decisions/2026-12-15_random-reviewer-and-monthly-pairwise-check.md) (part-time months give 100 × the part-time factor).
2. Revenue or profit goes into a **pool**.
3. **Price per token** `v = money in the pool (€) ÷ total number of tokens`.
4. The tokens are booked on the **liability side** of the CV's balance sheet at their current value. When money enters the pool, the debt to the holders rises by the same amount. The founder's question: is the pool therefore not profit, so no tax is paid?
5. A holder can **sell tokens back to the CV at any time** at `v`. The CV pays cash and burns the tokens: cash goes down on the asset side, the debt goes down on the liability side.
6. **Cap:** the pool never exceeds `20 × tokens still held by contributors × €100`.
7. With no money in the pool, `v = 0`.
8. Once there is money in the pool, contributors are paid **partly in cash** (to cover VAT and tax) and **partly in tokens**.
9. Tokens can also **pay Refaqt for services**, at their euro value.

**Reading of the cap used here.** €100 is a reference value per token. With 100 tokens per month, that is **€10,000 per full-time month**. The cap keeps `v ≤ €2,000` (20 × €100) while all tokens are with contributors. Money above the cap stays with the CV as ordinary profit. If a different reading was meant, §5 and §6 change in scale, not in shape.

## 2. Short answers

| Claim or question | Answer |
| --- | --- |
| The pool is not profit, so no tax is paid. | **No.** At best the CV's profit tax on that money **moves to the holders**. It does not disappear. For a holder who is a natural person the total tax is likely **higher** than if the CV paid profit tax and a dividend (§3.2). |
| The CV can deduct the money it puts in the pool. | **Possible, not certain.** Only if the payment is a cost for services and not a share of profit, and only up to what is not unreasonably high (art. 49 and art. 53, 10° WIB 92). A share of profit, paid per unit and readable as a profit right, is a dividend: not deductible, 30% withholding (§3.1). |
| Holders pay tax only when they sell. | **Probably not.** A token they can redeem at any time at a known price is likely "at their free disposal". Tax can then be due each time the price rises, without a sale (§3.2). |
| Tokens are booked as a debt ("vorderingen en schulden", BDO). | **Partly still true.** The 2019 BDO article was an opinion on a draft. The later CBN advice 2021/16 (6 December 2021) confirms the **holder** side: crypto used as payment goes under *other receivables*, write-downs when the value falls, **no** revaluation gains. Neither covers an issuer whose own token is redeemable for a share of a pool. Under general rules a duty to buy back for cash at a known amount is a debt of the CV (§4). |
| The price only goes up with revenue. | **No.** Every new month of work adds 100 tokens without money and **lowers** `v`. Over time `v` moves toward **profit put in the pool per month ÷ tokens issued per month** (§5). |
| This gives a large multiple. | **Only if the business earns much more than the work costs.** A 20× needs about €200,000 of pooled profit per full-time month of contribution, or work that stops while profit goes on (§5). The formula passes profit through; it does not create a multiple. |
| Cash part to cover VAT and tax. | Needed, and large. To cover a tax rate `t` on the whole pay, the cash part must be `t ÷ (1 − t)` times the token value: 0.33× at 25%, 1× at 50%, 1.5× at 60% (§6). |
| Tokens may pay Refaqt for services. | Workable. For Refaqt it is a sale paid in kind (VAT on the value). For the holder it is a redemption: the same tax event as cash (§7). |
| Members may trade tokens. | Allowed by the ADR, but **not useful here**: the CV always buys at `v`, so nobody needs a buyer. Trading only adds investment-law and dividend risk (§8). |

## 3. Tax: is the pool untaxed?

### 3.1 At the CV

The founder's bookkeeping, in words:

| Event | Asset side | Liability side | Profit and loss |
| --- | --- | --- | --- |
| Revenue `R` received | cash +`R` | — | income +`R` |
| Board puts `X` into the pool | (cash set aside, `X`) | debt to holders +`X` | cost +`X` |
| Holder redeems `n` tokens | cash −`n·v` | debt −`n·v` | none |

So taxable profit falls by `X` **if the cost `X` is deductible**. Three tests decide that:

1. **Conditions of deduction (art. 49 WIB 92).** The cost must be made to earn taxable income, be certain and fixed at year end, and be proven. A pool allocation that the board cannot take back, and that holders can redeem, meets "certain and fixed". The proof is the [PR history](../../../docs/decisions/2026-12-15_random-reviewer-and-monthly-pairwise-check.md).
2. **Fee or share of profit.** This is the real test. Under [option 2](../option-2-contingent-fee/README.md) a contributor invoices a contingent fee for **their own** documented work. Here the money is paid **per unit**, to whoever holds the unit, out of profit. That is the shape of a profit right. Payments on profit rights are dividends (art. 18 WIB 92): not deductible, and the CV owes 30% withholding ([analysis §2](../../analysis/belgian-tax-and-company-law.md#2-dividend-tax-at-cash-out--and-the-revenue-pool-fork)). Three features make the fee reading weaker:
   - Once `v > 0` at grant, the pay for the work is the cash plus the token value **at grant**. A later rise in `v` is not pay for work. It is a return on something the holder owns. If it is read as interest on a debt, art. 55 WIB 92 limits the deduction to a market rate, and art. 18, 4° can turn the excess into a dividend when the holder is a director or member ([bond path §5](../capped-participating-bond/README.md)).
   - Transfer between members: a buyer is paid without having worked (§8).
   - The holders are members of the CV, and the allocation follows units, not this year's work.
3. **Size (art. 53, 10° WIB 92).** Even as a fee, the part that is unreasonably above professional needs is not deductible. With a published reference of €10,000 per full-time month, the administration can compare every payout with it. A payout near 20× of that needs a strong risk file ([2026-12-15 log, part 2](../../../docs/log/2026-12-15_months-sqrt-split-and-risk-in-the-rising-ceiling.md)).

**Mission note.** If *all* profit goes into the pool until the cap, the CV keeps nothing to invest in its [mission](../../../docs/mission.md) until `v` reaches €2,000. The pool money must also stay in cash, because holders can claim it at any time. Feed the pool with a share of profit set by the board each year (as `P_t` does today), not with all revenue.

### 3.2 At the holders: the tax moves, it does not disappear

Whatever the CV deducts, the holders must declare. The CV's deduction and the holders' income are two sides of one payment.

| Holder | When taxed (working hypothesis, must be checked) | Rough total tax on €10,000 of pool money ([analysis §4](../../analysis/belgian-tax-and-company-law.md#4-option-1-vs-option-2--tax-burden)) |
| --- | --- | --- |
| Natural person, self-employed | Professional income is taxed when it is paid or made available. The administration reads "made available" as: the person can collect at once ([tax-timing research](../../analysis/2026-12-15_web3-research/tax-timing-illiquid-tokens.md)). A token redeemable on demand at a known `v` fits that test. **Risk: tax on each rise of `v`, without a sale.** Whether self-employed income (art. 27 WIB 92) is taxed on collection or on acquisition is still open. | ~63% (income tax + social contributions) |
| Contributor's own company (BV) | The BV books the token at its cost (value at grant) and may not book a revaluation gain. On a plain reading it is taxed on redemption. But a receivable that is certain, fixed and payable on demand can be income when it arises. Which reading applies to a rise in `v` is a question for the accountant. | ~34% (company tax, then ≈18% on extraction) |
| For comparison: CV pays profit tax and a dividend | Taxed when the dividend is paid | ~44% |

So for a natural person this design costs **more** tax than a plain dividend, and it may come **earlier** than the cash. That is the reverse of "no tax is paid".

### 3.3 The mismatch the administration will see

If the CV deducts each rise of the debt now, and a holder BV books nothing until it redeems, the money is deducted at one end and taxed years later at the other. The administration will look for a way to close that gap: no deduction at the CV until payment, a dividend reading, or the general anti-abuse rule (art. 344 §1 WIB 92). Plan for symmetric timing: the CV deducts when the holder is taxed.

### 3.4 VAT

A contributor who invoices services and is paid in cash plus tokens owes VAT on the **whole value**: cash plus the token value at the moment of the supply or payment. At `v = 0` the token part has no value; when a token later pays out, VAT may be due on that payment, in the year it is paid. The contributor must pay that VAT to the state in cash, so the CV must pay at least the VAT in cash. The CV can usually deduct it again if all its own sales are taxed.

## 4. Accounting: the BDO document, then and now

**What the BDO article says** (BDO, *To The Point* edition 03, 2019, in the shared Drive; authors from BDO Accountancy and BDO Tax):

- A company that creates its own coin and uses it to pay inside its group records it under **receivables and debts** (*vorderingen en schulden*), "like ordinary money".
- Receivables and debts are booked at **nominal value**. Write-downs are booked when the realisable value is lower at year end, and reversed when no longer needed.
- Revaluation gains may **not** be booked (royal decree of 29 April 2019 carrying out the WVV). So there is no taxable base for them.
- It was written while the CBN (Belgian accounting standards body) had only a **draft** advice out (May 2019), limited to security tokens without periodic income.

**What holds today (checked 2026-12-16):**

- The CBN published **advice 2021/16 of 6 December 2021**, "Valuing and booking cryptocurrencies used as a means of payment". It puts such crypto under **other receivables** (not cash, not investments), requires write-downs when the value falls, and forbids revaluation gains. It does not deal with tax. ([CNC/CBN](https://www.cnc-cbn.be/fr/taxonomy/term/1745); summary by [Forum for the Future](https://blog.forumforthefuture.be/nl/article/nieuw-advies-cryptomunten-gebruik-als-betaalmiddel/13016).)
- No later CBN advice on an issuer's **own** token was found. The 2021 advice is written from the holder's side.
- So the holder side of the BDO article still holds. The issuer side ("debts at nominal value") follows from the general rules, not from a crypto advice: a duty to buy back for cash at a known amount is a debt. But the amount here changes with the pool. Prudence makes the CV book the full amount it would owe today, so the debt grows with the pool. That is the founder's bookkeeping in §3.1, and the accountant must confirm it.
- Two limits: the token here is not crypto (the register is off-chain), and the BDO "group" case was about payment inside a group, not about pay for work. The analogy helps for the booking; it does not decide the tax.
- **Forbidden feature 5 still applies:** nothing may be booked as a debt **before** the board puts money in a pool. Booking the debt when, and as far as, money enters the pool fits that rule.

## 5. How the price moves

Model: [pool_token_sim.py](pool_token_sim.py), monthly steps, 20 years, cap as read in §1.

**The rule behind all results.** Each month the pool grows by the pooled profit `P` and the token count grows by `T` (100 per full-time month). Then

`change in v per month ≈ (P − v · T) ÷ N`

so `v` always moves toward **`P ÷ T`**, the pooled profit per token issued. `N` (all tokens outstanding) sets the speed: the more tokens already exist, the slower `v` moves.

| Pooled profit per full-time month of contribution | Long-run price `v` | Multiple of the €100 reference |
| ---: | ---: | ---: |
| €5,000 | €50 | 0.5× |
| €10,000 | €100 | 1× |
| €50,000 | €500 | 5× |
| €200,000 | €2,000 | 20× (the cap) |

**Scenarios** (price at the end of each year, × the €100 reference):

| Scenario | Year 5 | Year 10 | Year 20 |
| --- | ---: | ---: | ---: |
| S1: team grows from 3 to 20 full-time; pooled profit 1.5× the reference per month from year 3 | 0.83× | 1.29× | 1.42× |
| S2: 5 full-time build for 4 years, then a product hit: €300,000 pooled per month, 8 full-time | 1.07× | 2.65× | 3.24× |
| S2b: as S2, and 2% of tokens redeemed each month | 1.55× | 3.35× | 3.72× |
| S3: 10 full-time for 5 years, then 2 full-time upkeep; €200,000 pooled per month from year 4 | 0.80× | 2.33× | 4.25× |

The cap did not bind in any scenario. What the model shows:

1. **A large multiple needs a very profitable business, or work that stops while profit goes on.** In S3 the long-run price is €1,000 (10×), but with 60,000 tokens already out it takes decades to get there.
2. **All tokens have the same price on the same day.** A token from year 1 and one from year 10 are worth the same. Early contributors gain only because they got their tokens while `v` was 0 (no tax at grant) and then shared all later profit.
3. **New work is paid by the existing holders, not by the CV.** A grant of 100 tokens lowers `v` for everyone. The CV's only cost is what it puts in the pool.
4. **Redemption raises the price for those who wait** (S2b above S2). A redemption at `v` does not change `v` that day, but later pool money is spread over fewer tokens. That rewards waiting, which is the [2026-09-03 finding](../../../docs/mistakes/2026-09-03_unit-price-on-growing-pool.md) in numbers.
5. **The pool is idle cash.** Every euro in the pool can be claimed at any time, so the CV cannot invest it.

## 6. The cash part of the pay

If a contributor gets token value `V` and cash `C`, and pays tax rate `t` on the whole pay `C + V`, the cash covers the tax only if `C = t ÷ (1 − t) × V`:

| Tax rate on the pay | Cash needed per €1 of token value |
| ---: | ---: |
| 25% (contributor BV, company tax) | €0.33 |
| 50% | €1.00 |
| 60% (natural person, income tax + social) | €1.50 |

On top of that, the CV pays the VAT on the whole value in cash (§3.4); it can usually deduct it again. The cash comes from the CV's operating budget and is an ordinary cost. When `v` is high, a month of work at €10,000 reference is worth 100 × `v` in tokens, so the cash part can become far larger than a normal pay. The board must be able to lower the token part, or the CV cannot pay the cash.

## 7. Tokens paid to Refaqt for services

- For the CV this is a sale paid in kind. VAT is due on the euro value of the service. The CV gets its own tokens back and burns them: its debt to holders falls by `n · v`, which works like a redemption paid with a service instead of cash.
- For the holder it is a disposal at `v`, the same tax event as a cash redemption.
- This is not e-money as long as the tokens are issued for work, not for money, and only Refaqt accepts them. That must be confirmed if outside parties ever accept them.

## 8. Transfer between members

The ADR allows it. This path does not need it:

- The CV always buys back at `v`, paid from money already in the pool. Nobody needs another member as a buyer.
- A member would only pay more than `v` if they expect `v` to rise. That is a speculative market inside the cooperative.
- A buyer receives profit without having done the work. That is the strongest fact for a dividend reading (§3.1).
- A transferable unit with a price and a profit link must be screened as an investment instrument (FSMA, prospectus rules). Members-only helps but does not settle it. On a blockchain it would also fall under MiCA.

**Recommendation:** keep the tokens non-transferable in this path.

## 9. Conflicts with the rest of the design

| Rule or record | Conflict | Status |
| --- | --- | --- |
| Forbidden features 1 and 3 | Price and redemption | Relaxed by [ADR 2026-12-16](../../../docs/decisions/2026-12-16_member-transfer-and-price-allowed-when-needed.md) |
| [Mistake 2026-09-03](../../../docs/mistakes/2026-09-03_unit-price-on-growing-pool.md) | `v = pool ÷ N` | Relaxed by the ADR; risks measured in §5 |
| No published euros per hour or per contribution-month; no published 10×, `r` or ROI | The cap states €100 per token and 20×, so €10,000 per month and a multiple. This is the comparable of the [2026-09-14 mistake](../../../docs/mistakes/2026-09-14_10x-on-the-effort-base.md) | **Open.** Write the cap without a euro base, for example as a share of yearly profit, or keep it internal |
| [√ split](../../../docs/decisions/2026-12-15_split-by-square-root-of-remaining-ceiling.md) and [one-row ceiling](../../../docs/decisions/2026-09-14_simplified-cap-one-row.md) | Replaced by an equal price per token | Would need an ADR if this path replaces option 2 |
| [Investor leg](../../../docs/decisions/2026-09-14_investor-leg-capped-participating-bond.md) | The pool split `θ` assumes the √ split; a priced token beside the bond is a second instrument with a price | Pair check needed before both exist |
| [Governance leg](../governance-voting/README.md) | None: votes follow contribution-months, not tokens | — |

## 10. What would make it workable

1. **Feed the pool by board decision**, with a share of profit after a solvency check, not with all revenue. This keeps money for the mission and fits forbidden feature 5.
2. **Keep tokens non-transferable** (§8).
3. **Do not publish the €100 reference or the 20×.** Express the cap in a way that does not state euros per month.
4. **Match the timing:** the CV deducts when the holder is taxed. Ask the accountant whether a rise in `v` is income for the holder at once; if yes, the cash part must cover it every year.
5. **Let the board set the cash-to-token mix** each year, so the cash part stays payable.
6. Compare honestly with option 2: it already splits a yearly pool by remaining ceiling without a price. What this path adds is cash on demand and a visible price. Both cost tax timing.

## 11. Questions for the accountant and counsel

1. Is the money the CV puts in a redeemable pool a deductible cost (art. 49) or a profit distribution (art. 18)? Does the answer change once the token has a value at grant?
2. Is a later rise in `v` interest on a debt (art. 55, art. 18, 4°), a fee, or a dividend?
3. When is a holder taxed: at grant, at each rise of `v` (available on demand), or at redemption? For a natural person, and for a BV.
4. How must the CV book the debt: at the full redemption value at year end? And the holder BV: at cost, without the rise?
5. VAT: base and timing for pay in cash plus tokens; for tokens later redeemed; for tokens used to pay Refaqt.
6. Is a redeemable unit with a profit-linked price an investment instrument under Belgian law, even if it is not transferable?
7. Can the CV's company law (distribution tests, art. 6:115–6:116 WVV) be avoided because this is a debt, or will a court read it as an equity right?

## Sources

- BDO, "Hoe moeten cryptovaluta boekhoudkundig en fiscaal worden verwerkt?", *To The Point* edition 03, 2019 (in the shared Drive).
- CBN/CNC advice 2021/16, 6 December 2021: [CNC/CBN list](https://www.cnc-cbn.be/fr/taxonomy/term/1745); [Forum for the Future summary](https://blog.forumforthefuture.be/nl/article/nieuw-advies-cryptomunten-gebruik-als-betaalmiddel/13016). The advice text itself was not read; the summary above rests on these secondary sources.
- Tax rates and boxes: [analysis/belgian-tax-and-company-law.md](../../analysis/belgian-tax-and-company-law.md). Tax timing: [2026-12-15 research](../../analysis/2026-12-15_web3-research/tax-timing-illiquid-tokens.md).
