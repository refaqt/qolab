<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# Pool-price token — redeem at money in the pool ÷ tokens (analysis)

**Update 2026-12-26:** the [container variant](containers-variant.md) of this path is now the live path ([ADR](../../../docs/decisions/2026-12-26_container-design-is-the-live-path.md)). The version on this page, with one price per token, is not.

**Status: open (analysis, 2026-12-16).** A founder sketch, analysed once. It is design input for an accountant and counsel, not a ruling and not advice. It uses [ADR 2026-12-16](../../../docs/decisions/2026-12-16_member-transfer-and-price-allowed-when-needed.md) (a price per unit, and redemption from a funded pool). It does **not** need transfer between members (§8). It is not adopted: the live path is still [option 2](../option-2-contingent-fee/README.md).

**Prevention rules applied:** [unit price on a growing pool](../../../docs/mistakes/2026-09-03_unit-price-on-growing-pool.md) (relaxed by the ADR; its risks are measured in §5); [multiple on the effort base](../../../docs/mistakes/2026-09-14_10x-on-the-effort-base.md) (the €100 reference and the 20× cap publish exactly that comparable, §9); [a second instrument publishing the comparable](../../../docs/mistakes/2026-09-14_second-instrument-publishes-the-comparable.md) (§9); [art. 53, 10° for the excess test](../../../docs/mistakes/2026-09-14_wrong-article-for-excess-test.md).

Working notes: [2026-12-16 log](../../../docs/log/2026-12-16_pool-price-token.md). Model: [pool_token_sim.py](pool_token_sim.py).

**Container variant (2026-12-17):** [containers-variant.md](containers-variant.md). Containers that grow from 100 to 1,000 tokens, filled newest first from the revenue share, sold when full. Solves tax at receipt and the loss for earlier holders; three points open.

**Review of the debt question (2026-12-16, later the same day):** [debt-booking-review.md](debt-booking-review.md). Booking the pool as a debt does not make it a cost. As designed (the board chooses the size of the pool from profit), the top-up is most likely a share-out of profit: company tax at the CV, no deduction. It corrects §2, §3.2 (holder BV) and §10 item 1 below.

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

**Founder decisions, second round (2026-12-16):**

- Tokens are **not transferable**, not even between members (§8).
- Tokens go **only to self-employed contributors or their own companies**. They are **never** for directors or employees of the CV, nor for their companies. Directors and employees are paid in euros.
- A contributor **invoices the tokens when they receive them**, and **invoices the CV again when they sell** tokens back.
- It is accepted that a contributor pays tax when they sell tokens back to the CV.

**Founder decisions, third round (2026-12-17):** the pool is fed by a **fixed share of revenue**, written in the contract, and the **board cannot stop** money entering the pool ([ADR 2026-12-17](../../../docs/decisions/2026-12-17_pool-fed-by-revenue-share-by-contract.md)). Cash is protected by a written pacing rule for payouts, not by stopping top-ups. Who does what, books what and invoices what, step by step: [review §11](debt-booking-review.md#11-who-does-what-when-recommended-flow-to-be-confirmed-by-the-accountant). What this changes: [debt-booking review §10](debt-booking-review.md#10-founder-decisions-third-round-2026-12-17-and-what-they-change).

**Reading of the cap used here.** €100 is a reference value per token. With 100 tokens per month, that is **€10,000 per full-time month**. The cap keeps `v ≤ €2,000` (20 × €100) while all tokens are with contributors. Money above the cap stays with the CV as ordinary profit. If a different reading was meant, §5 and §6 change in scale, not in shape. **The cap does not set the price.** The price is always the money actually in the pool ÷ tokens; the cap only limits how much money may be in the pool. The concern in §9 is different: writing the cap as 20 × €100 puts a reference value per token (so per month of work) and a multiple into the rules.

## 2. Short answers

| Claim or question | Answer |
| --- | --- |
| The pool is not profit, so no tax is paid. | **Not at the CV, if the money is a cost for services; but it is taxed once, at the holders, when they collect.** If the token instead counts as a profit right (*winstbewijs hoe ook genaamd*, art. 18), the money is a dividend: the CV pays company tax on it (art. 185 §1) and 30% withholding when it pays. Which reading applies is the one question that decides the design (§3.1). For a natural person the tax at collection is professional income (~63% with social contributions), more than a profit tax plus a dividend (~44%) (§3.2). |
| The CV can deduct the money it puts in the pool. | **Unlikely as designed; possible only after a design change** ([review §3, §7](debt-booking-review.md#3-the-test-pay-or-a-share-of-profit)). A debt can start from a cost or from a share-out of profit; only a cost lowers profit. A pool whose size the board chooses from profit is a profit share in the sense of the CBN draft advice of 20 May 2026. *Earlier text:* **Possible, not certain.** Only if the payment is a cost for services and not a share of profit, and only up to what is not unreasonably high (art. 49 and art. 53, 10° WIB 92). A share of profit, paid per unit and readable as a profit right, is a dividend: not deductible, 30% withholding (§3.1). |
| Holders pay tax only when they sell. | **Yes for a self-employed natural person** (cash basis: taxed when the money is collected, art. 27 and the minister's answer of 27 February 2026), **and probably for a contributor BV** (a rise in value is taxed when realised or booked, art. 24, and booking it is not allowed). One limit: tokens received when `v > 0` are taxed at receipt at their value (art. 27, 2°), which the invoice at grant already covers. The "granted" rule for employees and directors (art. 31, 32) does not matter, because they never get tokens. *Corrected 2026-12-16: an earlier version said "probably not" for everyone* (§3.2). |
| The debt is certain for the CV, so it is a cost. | **Certain, yes; a cost, not yet proven.** Certainty only decides **when** the CV may deduct (art. 49). Whether it may deduct at all depends on whether the payment is pay for work or a share of profit (art. 185, art. 18). Selling back an asset does not avoid art. 18, 1°: it covers profit rights "hoe ook genaamd, uit welken hoofde en op welke wijze ook verkregen" (§3.1). |
| A BV would be better than a CV. | **No difference for tax.** Art. 18, 49, 53 and 185 apply to every company. Keep the CV (§3.1). |
| Do we need MiCA or FSMA approval? | **Probably not, if tokens stay non-transferable and are only given for work.** It is mainly a commercial contract plus token rules, an accounting policy and a VAT procedure. Counsel must confirm the investment-instrument point (§13). |
| Tokens are booked as a debt ("vorderingen en schulden", BDO). | **Partly still true.** The 2019 BDO article was an opinion on a draft. The later CBN advice 2021/16 (6 December 2021) confirms the **holder** side: crypto used as payment goes under *other receivables*, write-downs when the value falls, **no** revaluation gains. Neither covers an issuer whose own token is redeemable for a share of a pool. Under general rules a duty to buy back for cash at a known amount is a debt of the CV (§4). |
| The price only goes up with revenue. | **No.** Every new month of work adds 100 tokens without money and **lowers** `v`. Over time `v` moves toward **profit put in the pool per month ÷ tokens issued per month** (§5). |
| The cap sets the price. | **No.** The price is money in the pool ÷ tokens. The cap only limits the pool (§1, §9). |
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
2. **Fee or share of profit.** This is the real test. Companies are taxed on their whole profit, "uitgekeerde dividenden inbegrepen" (art. 185 §1), and dividends are "alle voordelen toegekend door een vennootschap aan aandelen en winstbewijzen hoe ook genaamd" (art. 18, 1°). In the annual accounts, profit paid to holders of such rights sits under profit appropriation ("Uit te keren winst … Andere rechthebbenden", code 697), not under costs. Under [option 2](../option-2-contingent-fee/README.md) a contributor invoices a contingent fee for **their own** documented work. Here the money is paid **per unit**, to whoever holds the unit, out of profit. That is the shape of a profit right. Payments on profit rights are dividends (art. 18 WIB 92): not deductible, and the CV owes 30% withholding ([analysis §2](../../analysis/belgian-tax-and-company-law.md#2-dividend-tax-at-cash-out--and-the-revenue-pool-fork)). Three features make the fee reading weaker:
   - Once `v > 0` at grant, the pay for the work is the cash plus the token value **at grant**. A later rise in `v` is not pay for work. It is a return on something the holder owns. If it is read as interest on a debt, art. 55 WIB 92 limits the deduction to a market rate, and art. 18, 4° can turn the excess into a dividend when the holder is a director or member ([bond path §5](../capped-participating-bond/README.md)).
   - Transfer between members: a buyer is paid without having worked (§8).
   - The holders are members of the CV, and the allocation follows units, not this year's work.
3. **Size (art. 53, 10° WIB 92).** Even as a fee, the part that is unreasonably above professional needs is not deductible. With a published reference of €10,000 per full-time month, the administration can compare every payout with it. A payout near 20× of that needs a strong risk file ([2026-12-15 log, part 2](../../../docs/log/2026-12-15_months-sqrt-split-and-risk-in-the-rising-ceiling.md)).

**The founder's arguments, tested (2026-12-16).**

- *"The tokens are certain and fixed debts, because the CV cannot refuse to pay on a sale."* Agreed: once the board puts money in the pool and cannot take it back, the CV's debt is "zeker en vaststaand" in the sense of art. 49, so the timing part of the test is met. The uncertainty for the contributor (no revenue, no pool, no payment) sits **before** that moment and does not change it. But art. 49 first asks whether the cost was made "om de belastbare inkomsten te verkrijgen of te behouden". Certainty does not answer the question that decides the design: is it pay for work, or a share of profit?
- *"It is not a profit certificate: a profit certificate pays dividends without end; here you sell an asset, and only that way do you get money."* Art. 18, 1° does not look at the form. It covers "aandelen en winstbewijzen hoe ook genaamd, uit welken hoofde en op welke wijze ook verkregen": whatever the name, and however the money is received. A right that pays once, through a sale back to the issuer, can still be a profit right. The law already treats a company buying back its own shares above paid-in capital as paying a dividend (art. 186). That article names only shares, so it does not apply to tokens directly, but it shows that "sold back to the company" is not a safe form.
- **What helps the fee reading:** each token is issued only for accepted, documented work; it is non-transferable, so only the person who did the work is ever paid; the contributor invoices, at grant and at sale; tokens never go to directors or employees, or to members because they are members; and the pool is capped by reference to the work. **What still hurts it:** the amount per token rises with profit made after the work was done, and is the same for every token, whoever did the work. That is the shape of a return on something owned. Only an advance ruling (§13) can settle this.
- *"A BV would be better than a CV."* For this question the company form does not matter: art. 18, 49, 53 and 185 apply to every company. The CV fits the [mission](../../../docs/mission.md) and the governance designs. There is no tax reason to switch.
- *"If the chance of cash is low, the amount is not unreasonably high; over the years the real multiple will show it."* This is the right defence under art. 53, 10°, and the text helps: only the part "in zover" it is unreasonable can be refused, not the whole cost. Two cautions. First, the CV deducts when it fills the pool, which is when the money is already there; so the file must show that the payment is the deferred price agreed at grant, when the chance was low, not a new decision to pay. Second, the evidence must be kept from the start: a short risk note per year (forecast, chance of revenue, what the contributor gave up), and a running record of what **all** contributors were paid against their work, including those who got nothing. This is the [risk file](../../../docs/log/2026-12-15_months-sqrt-split-and-risk-in-the-rising-ceiling.md) of option 2, applied here.

**Mission note.** If *all* profit goes into the pool until the cap, the CV keeps nothing to invest in its [mission](../../../docs/mission.md) until `v` reaches €2,000. The pool money must also stay in cash, because holders can claim it at any time. Feed the pool with a share of profit set by the board each year (as `P_t` does today), not with all revenue.

### 3.2 At the holders: taxed once, when they collect

If the CV deducts the money as a cost, the holders must declare it as income. The question is when.

| Holder | When taxed | Rough total tax on €10,000 of pool money ([analysis §4](../../analysis/belgian-tax-and-company-law.md#4-option-1-vs-option-2--tax-burden)) |
| --- | --- | --- |
| Natural person, self-employed | **When the money is collected.** Self-employed income (*baten*, art. 27) consists of "de ontvangsten" (receipts). The parliamentary question answered on 27 February 2026 restates the earlier ministerial answers: *baten* follow the cash rule, "De baten blijven dus belastbaar op het ogenblik van hun inning". So a rise in `v` is not taxed until the holder sells tokens back. At that moment the cash is professional income (art. 27, 1°; after the person stops working, art. 28, 2°), not a private capital gain. Tokens received while `v > 0` are a benefit in kind at receipt (art. 27, 2°). | ~63% (income tax + social contributions) |
| Contributor's own company (BV) | *Corrected by the [review §5](debt-booking-review.md#5-the-holder-side-one-reading-must-hold-at-both-ends): if the CV deducts the top-up as pay, the BV's claim is certain and fixed at the top-up, so it is taxed then; it defers only if the rise is a gain on an asset, and then the CV cannot deduct.* *Corrected again 2026-12-17: new grants lower each holder's share after the money entered the pool, so the share is not fixed before the sale; taxing the BV at sale fits better. Accountant to decide ([review §11](debt-booking-review.md#11-who-does-what-when-recommended-flow-to-be-confirmed-by-the-accountant)).* Earlier text: **Probably at redemption.** Company profit follows the accounts (art. 24, last paragraphs). A rise in value of an asset is taxed only "wanneer de desbetreffende meerwaarden … zijn verwezenlijkt of in de boekhouding of jaarrekening zijn uitgedrukt" (art. 24, 2°), and accounting does not allow booking a revaluation of a receivable (CBN 2021/16). Open point: company profit also follows "het bestaan van een zekere en vaststaande schuldvordering" (same parliamentary answer). The accountant must say whether a claim the CV must pay on demand, whose amount rises with the pool, is such a receivable before redemption. | ~34% (company tax, then ≈18% on extraction) |
| Employee or director of the CV | **Not used:** tokens are never for directors or employees, nor for their companies (founder decision). For reference: their pay is taxed when "verleend of toegekend" (art. 32) or "verkregen" (art. 31). | — |
| For comparison: CV pays profit tax and a dividend | When the dividend is paid | ~44% |

So, in the fee reading, the pool is taxed **once, later**: the CV deducts when it books the debt, and the holder pays when they sell. For a natural person that one tax is higher than a profit tax plus a dividend.

### 3.3 The timing gap

The CV deducts when the debt is "zeker en vaststaand" and booked (art. 49). A self-employed holder pays when they collect. This gap is normal in Belgian law: a company that books a lawyer's invoice deducts it before the lawyer, on the cash rule, is taxed. What is new here is the length: a holder can wait years, and the debt keeps rising with each pool top-up. Expect the administration to test first the art. 18 reading (§3.1), then the size (art. 53, 10°). If contributors invoice with VAT, the fiche rule of art. 57 does not apply to those fees; otherwise the CV deducts only fees reported on individual fiches (art. 57, 1°).

### 3.4 VAT

A contributor who invoices services and is paid in cash plus tokens owes VAT on the **whole value**: cash plus the token value at the moment of the supply or payment. At `v = 0` the token part has no value; when a token later pays out, VAT may be due on that payment, in the year it is paid.

The founder's plan is two invoices: one at grant (cash plus the token value at grant) and one at sale. The second invoice must not charge VAT again on the value already invoiced at grant. One way: the sale invoice covers only the amount above the value already invoiced. Whether the part above that is extra pay for the earlier work (VAT due), or the sale of a claim (possibly exempt), is a question for the accountant (§11, Q5). The contributor must pay that VAT to the state in cash, so the CV must pay at least the VAT in cash. The CV can usually deduct it again if all its own sales are taxed.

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

1. ~~Feed the pool by board decision, with a share of profit after a solvency check.~~ *Corrected 2026-12-16:* a board choice of the pool size makes the top-up a share-out of profit, not a cost ([review §3, §7](debt-booking-review.md#7-what-would-make-the-cost-reading-strong)). **Fix the formula in each contributor agreement** (ideally a share of revenue), with a cash and solvency limit that is part of the formula, so the board applies it and has no choice. Never all revenue: the mission needs money too.
2. **Keep tokens non-transferable** (§8). *Decided 2026-12-16.*
3. **Do not publish the €100 reference or the 20×.** Express the cap in a way that does not state euros per month.
4. **Timing:** the CV deducts when it fills the pool; a self-employed holder is taxed when they sell (§3.2, §3.3). The gap is legal, but the administration will look at it. Keep the risk file from the start (§3.1).
5. **Let the board set the cash-to-token mix** each year, so the cash part stays payable.
6. **Set it up as in §13**, and ask for an advance ruling before the first pool payment.
7. Compare honestly with option 2: it already splits a yearly pool by remaining ceiling without a price. What this path adds is cash on demand and a visible price. Both cost tax timing.

## 11. Questions for the accountant and counsel

1. Is the money the CV puts in a redeemable pool a deductible cost (art. 49) or a profit distribution (art. 18)? Does the answer change once the token has a value at grant?
2. Is a later rise in `v` interest on a debt (art. 55, art. 18, 4°), a fee, or a dividend?
3. For a holder BV: is a claim the CV must pay on demand, whose amount rises with each pool top-up, a "zekere en vaststaande schuldvordering" before redemption? The more certain the debt is for the CV, the stronger this argument. (For a self-employed natural person the cash rule applies: taxed on collection. Directors and employees never get tokens.)
4. How must the CV book the debt: at the full redemption value at year end? And the holder BV: at cost, without the rise?
5. VAT: base and timing for pay in cash plus tokens; for tokens later redeemed; for tokens used to pay Refaqt. With an invoice at grant and an invoice at sale: what does the sale invoice cover, so that no value is taxed twice?
8. Labour law: what keeps a contributor clearly self-employed (no authority, own hours, own tools), so that the work is not read as employment, which would bring wage rules and social contributions?
6. Is a redeemable unit with a profit-linked price an investment instrument under Belgian law, even if it is not transferable?
7. Can the CV's company law (distribution tests, art. 6:115–6:116 WVV) be avoided because this is a debt, or will a court read it as an equity right?

## 12. Rules quoted (checked 2026-12-16)

Verbatim Dutch texts from FisconetPlus, the Finance ministry's database (versions "inkomsten 2026" or "inkomsten 2027").

| Rule | Text | What it decides here |
| --- | --- | --- |
| [Art. 49 WIB 92](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/8802b3d4-4453-49cf-a374-e978e4614f43) | "Als beroepskosten zijn aftrekbaar de kosten die de belastingplichtige in het belastbare tijdperk heeft gedaan of gedragen om de belastbare inkomsten te verkrijgen of te behouden […]. Als in het belastbare tijdperk gedaan of gedragen worden beschouwd, de kosten die in dat tijdperk werkelijk zijn betaald of gedragen of het karakter van zekere en vaststaande schulden of verliezen hebben verkregen en als zodanig zijn geboekt." | The CV deducts the pool debt in the year it is booked, **if** it is a cost to earn income. |
| [Art. 185 §1](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/bf1f6e00-f321-4a51-835c-967f4c019b83) | "Vennootschappen zijn belastbaar op het totale bedrag van de winst, uitgekeerde dividenden inbegrepen […]" | A profit distribution does not reduce the CV's taxable profit. |
| [Art. 18, 1°](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/9ab8a978-3b07-4087-9298-b481f4414030) | "Dividenden omvatten: 1° alle voordelen toegekend door een vennootschap aan aandelen en winstbewijzen hoe ook genaamd, uit welken hoofde en op welke wijze ook verkregen;" | The risk: a token worth a share of the profit put in a pool can be a "winstbewijs hoe ook genaamd". |
| [Art. 186](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/fbf31b44-aeb5-4065-a884-e5c941f57a9c) | "Wanneer een vennootschap op enige wijze eigen aandelen verkrijgt, wordt als uitgekeerd dividend aangemerkt het positieve verschil tussen de verkrijgingsprijs […] en het gedeelte van het gerevaloriseerde gestorte kapitaal dat de verkregen aandelen vertegenwoordigen." | Shares only; shows that a sale back to the company can be a dividend. |
| [Art. 53, 10°](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/69b77d81-d360-48f5-a66c-fa9eee78daca) | "alle kosten in zover deze op onredelijke wijze de beroepsbehoeften overtreffen;" | The size test, even in the fee reading. |
| [Art. 55](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/730dd7fd-fd6b-4b77-ac4a-230e1c7a8777) | "Interesten van obligaties, leningen, schulden […] worden slechts als beroepskosten aangemerkt in zover ze niet hoger zijn dan […] de overeenkomstig de marktrente geldende rentevoet, rekening houdende met […] het aan de verrichting verbonden risico […]" | Applies only if the rise in `v` is read as interest on a debt. |
| [Art. 57, 1°](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/0e459b3a-3614-42a4-82e6-de236650e3f9) | "De volgende kosten worden slechts als beroepskosten aangenomen wanneer ze worden verantwoord door individuele fiches […]: 1° commissies, makelaarslonen, […] erelonen, gratificaties, vergoedingen of voordelen van alle aard die voor de verkrijgers […] belastbare beroepsinkomsten zijn […]" (not for supplies invoiced under VAT, third paragraph) | Fees to contributors who do not invoice with VAT need fiches. |
| [Art. 27](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/9460e0ff-d257-4410-b05e-702021e1a930) | "Baten zijn alle inkomsten uit een vrij beroep, een ambt of post en alle niet als winst of als bezoldigingen aan te merken inkomsten uit een winstgevende bezigheid. Zij omvatten: 1° de ontvangsten; 2° de voordelen van alle aard verkregen uit hoofde of naar aanleiding van het uitoefenen van de beroepswerkzaamheid; 3° alle verwezenlijkte meerwaarden op activa die voor het uitoefenen van de beroepswerkzaamheid worden gebruikt; […]" | Self-employed holders: taxed on receipts; tokens received are a benefit in kind. |
| [Parliamentary question 853, answered 27.02.2026](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/ec56a867-0db6-4763-bcf2-1e5929bc130d) | Question, restating answers of 2020: "winst de regel volgt van het bestaan van een zekere en vaststaande schuldvordering […], terwijl baten de zogenoemde regel van het kasstelsel volgen (effectieve inning van de ontvangsten)" and "De baten blijven dus belastbaar op het ogenblik van hun inning". The minister's answer on costs: deductible "in het belastbaar tijdperk waarin ze werkelijk zijn betaald of gedragen, tenzij ze in een vorig belastbaar tijdperk het karakter van zekere en vaststaande schulden of verliezen hebben gekregen", confirmed by Cassation 6 October 2023. | Cash rule for self-employed income; accrual rule for company profit. |
| [Art. 24](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/7f403997-e125-43ef-97d0-c53a4de9780a) | "2° uit enige waardevermeerdering van activa die voor het uitoefenen van de beroepswerkzaamheid worden gebruikt […], wanneer de desbetreffende meerwaarden of minderwaarden zijn verwezenlijkt of in de boekhouding of jaarrekening zijn uitgedrukt;" and "De belastbare winst wordt […] vastgesteld overeenkomstig de Belgische wetgeving met betrekking tot de boekhoudkundige verplichtingen van ondernemingen." | A holder BV is taxed on a rise in value when it is realised or booked. |
| [Art. 28](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/d68b4990-418d-4c72-ac7d-f8ff4ee671f6) | "2° inkomsten die worden verkregen of vastgesteld na de stopzetting en voortkomen uit de vorige beroepswerkzaamheid;" | Selling tokens after the work stopped is still professional income. |
| [Art. 32](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/3686eb81-2e03-48e4-b1f5-f3c0d348fb60) | "Bezoldigingen van bedrijfsleiders zijn alle beloningen verleend of toegekend aan een natuurlijk persoon die: 1° een opdracht als bestuurder, zaakvoerder […] uitoefent;" | Directors: "granted" can come before the sale. |
| CBN advice 2021/16 ([CNC/CBN](https://www.cnc-cbn.be/fr/avis/evaluation-et-comptabilisation-des-cryptomonnaies-utilisees-comme-moyen-de-paiement)) | "la Commission préconise de comptabiliser les cryptomonnaies parmi les Autres créances, à l'actif du bilan"; "la réévaluation des créances, lorsque le prix de la cryptomonnaie est plus élevé, n'est pas autorisée" | Holder side of the BDO article still holds. |

Not found online: the text of the royal decree of 29 April 2019 (Justel blocks automated access) and the administration's own commentary on art. 27. The accountant should confirm both.

## 13. Implementation and regulation

**Short answer.** With non-transferable tokens, given only for work and recorded in Refaqt's own register (not on a blockchain), this is **mainly a commercial contract**. No MiCA authorisation and no FSMA approval appear to be needed. It still needs a few documents and two outside checks.

**Regulation, point by point** (not legal advice; counsel to confirm):

| Regime | Why it probably does not apply | Source and limit |
| --- | --- | --- |
| MiCA (EU crypto-asset regulation) | A MiCA crypto-asset is a digital value or right that "can be transferred and stored electronically" (art. 3(1)(5)). The joint EU supervisors' factsheet lists non-transferable tokens, such as loyalty points, as outside MiCA. A token that only Refaqt accepts would also sit in the "limited network" exclusion (art. 4(3)). | [Web3 research §3](../../analysis/2026-12-15_web3-research/liquidity-without-public-market.md#3-regulated-but-light-eu--belgian-paths-and-which-regime-applies-to-each-mechanism). The full MiCA text could not be read from EUR-Lex this session. Allowing transfers, or moving the register to a blockchain, reopens this. |
| Prospectus rules (FSMA) | They cover a **public offer** of investment instruments. Here nobody buys tokens: each contributor gets them as pay under their own contract. The FSMA also lists offers to fewer than 150 persons among the cases with no prospectus and no information note. | FSMA FAQ on prospectus and information note; [web3 research §3](../../analysis/2026-12-15_web3-research/liquidity-without-public-market.md#3-regulated-but-light-eu--belgian-paths-and-which-regime-applies-to-each-mechanism) for the thresholds. Whether a non-transferable, redeemable unit is an "investment instrument" is still open (§11, Q6). |
| E-money and payment services | E-money is issued against money received; tokens are issued for work, and only Refaqt accepts them (§7). | Not checked against the law text. Recheck if outside parties ever accept tokens. |
| Company law | If the tokens are a debt, the CV's distribution tests do not apply to redemptions; if a court reads them as an equity right, they do. | §11, Q7. |

**Steps to set it up:**

1. **Contributor framework agreement**, one per contributor: self-employed or own company only; how work is accepted (random-reviewer process); 100 tokens per accepted full-time month; the cash-to-token mix; invoices at grant and at sale; non-transferable; what happens when the contributor stops or the CV is dissolved.
2. **Token rules** adopted by the board (and shown to the general meeting if counsel advises it): the price formula `v = pool ÷ tokens`; how the board fills the pool each year (a share of profit after a solvency and liquidity check, never all revenue); the cap, written **without** a euro value per token or per month (§9); the redemption process (request, payment term, a limit per month if the pool is low); tokens that pay Refaqt for services; never for directors, employees or their companies.
3. **Register:** a simple ledger of grants, redemptions and the pool balance, with a change log. Keep the pool money in a separate bank account, so it is always there when holders sell.
4. **Accounting policy**, written and signed off by the accountant: how the CV books grants, pool top-ups, redemptions and the year-end debt.
5. **VAT and invoicing procedure**, agreed with the accountant (§3.4).
6. **Risk file** from the first month (§3.1).
7. **Advance ruling** from the Belgian ruling office (DVB/SDA) on the one question that decides the design: cost for work (art. 49) or profit distribution (art. 18). Ask before the first pool payment.
8. **Counsel check** on three points: investment instrument or not, false self-employment, and the company-law reading.

## Sources

- BDO, "Hoe moeten cryptovaluta boekhoudkundig en fiscaal worden verwerkt?", *To The Point* edition 03, 2019 (in the shared Drive).
- CBN/CNC draft advice "Winstuitkering: de uitkeringstesten voor de BV en CV", 20 May 2026, §6 (profit share vs variable pay): [PDF](https://www.cnc-cbn.be/sites/default/files/2026/draft/Winstuitkering_ED.pdf). Used in [debt-booking-review.md](debt-booking-review.md).
- CBN/CNC advice 2021/16, 6 December 2021: [advice text (French)](https://www.cnc-cbn.be/fr/avis/evaluation-et-comptabilisation-des-cryptomonnaies-utilisees-comme-moyen-de-paiement); [CNC/CBN list](https://www.cnc-cbn.be/fr/taxonomy/term/1745); [Forum for the Future summary](https://blog.forumforthefuture.be/nl/article/nieuw-advies-cryptomunten-gebruik-als-betaalmiddel/13016).
- WIB 92 articles and parliamentary question 853: FisconetPlus, links in §12.
- FSMA, "In welke gevallen moet er een prospectus worden gepubliceerd en in welke gevallen een informatienota?": [FAQ 1](https://www.fsma.be/nl/faq/1-welke-gevallen-moet-er-een-prospectus-worden-gepubliceerd-en-welke-gevallen-een).
- Tax rates and boxes: [analysis/belgian-tax-and-company-law.md](../../analysis/belgian-tax-and-company-law.md). Tax timing: [2026-12-15 research](../../analysis/2026-12-15_web3-research/tax-timing-illiquid-tokens.md).
