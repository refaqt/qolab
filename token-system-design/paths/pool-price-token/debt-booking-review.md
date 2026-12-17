<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# Pool-price token — can the rise in price be booked as a debt, so the pool is not profit? (review)

**Status: review, 2026-12-16.** A second, deeper check of one question in the [pool-price token](README.md) note: "If the CV books the rising token value as a debt, is the money in the pool still profit?" It is design input for the accountant and counsel. It is not a ruling and not advice that the founder can act on alone.

**Prevention rules applied:** [art. 53, 10° for the excess test](../../../docs/mistakes/2026-09-14_wrong-article-for-excess-test.md); [name the income category before the timing rule](../../../docs/mistakes/2026-12-16_wage-timing-test-applied-to-self-employed.md) (§5); [a board-decided pool is a profit participation](../../../docs/mistakes/2026-12-16_board-decided-pool-is-a-profit-participation.md) (written with this review).

**Word used in this note:** a *top-up* is money that goes into the pool (since [ADR 2026-12-17](../../../docs/decisions/2026-12-17_pool-fed-by-revenue-share-by-contract.md): the fixed share of revenue).

---

## 1. Short answer

1. **Yes, the CV must show what it owes the holders as a debt.** Once money is in the pool and holders can sell tokens back at any time, the CV owes them the whole pool. The accounts must show that.
2. **No, that does not make the pool money untaxed.** A debt is not the same as a cost. In Belgian accounts a debt can come from two places:
   - from a **cost** (it lowers the profit), or
   - from a **share-out of profit** (*resultaatverwerking*; the profit was made first and is then given away). A dividend the members have voted is also a debt.
   Only the first lowers the taxable profit. So the question is not "is it a debt?" but "is the top-up a cost or a share-out of profit?".
3. **As designed, the top-up is most likely a share-out of profit.** The board decides each year how much profit goes into the pool. The Belgian accounting standards body (CBN/CNC) wrote in its draft advice of 20 May 2026 that a profit share is a distribution, not pay, when its grant depends on the profit **and on the company's choice of how much profit to share out** (§3). That is exactly how the pool is fed.
4. **Then the CV pays company tax on the pool money.** The tax code turns a share-out of profit into a cost for **directors only** (art. 195 §1 WIB 92). For employees' profit shares under the 2001 law it says the opposite: not deductible (art. 198 WIB 92). There is no rule that makes a contributor's profit share a cost.
5. **There is no separate "rise in price" to book.** The price is pool ÷ tokens. It rises only when money goes into the pool, and it falls when new tokens are granted. Booking the rise as a debt is the same as booking each top-up as a debt. New tokens do not add to the CV's debt at all (§4).
6. **The worst case is tax twice, and it is realistic.** If the tax office refuses the deduction at the CV, but the contributor has already declared the money as their professional income, the same euro is taxed at the CV and again at the contributor (§6).
7. **The cost reading can be made much stronger, but only by changing the design** (§7): the amount must be fixed by a formula in each contributor's agreement at the time of the work, which the board only applies; ideally a share of revenue, not of profit; and paid to the person for their own work, not as one price for every token. That moves the design back toward [option 2](../option-2-contingent-fee/README.md). *Update 2026-12-17: the founder chose a share of revenue that the board cannot stop; after that choice the third condition is not needed (§10).*

## 2. Two kinds of debt in Belgian accounts

The CV's accounts have two places where an amount owed to holders can start:

| Where it starts | Booking | Effect on accounting profit | Examples |
| --- | --- | --- | --- |
| A cost (class 6 of the chart of accounts) | cost → debt | lower | supplier invoice, wages, a fee whose amount a contract fixes, a bonus that depends on profit but is pay |
| A share-out of profit (codes 694–697 in the profit-appropriation part) | appropriation → debt (code 47, debts from the appropriation of the result) | none: the profit stays the same; part of it is given away | dividend (694), directors' profit share or *tantièmes* (695), employees' profit share (696), other people with a right to profit (697) |

The CBN draft shows the dividend booking: "694 Vergoeding van de inbreng aan 471 Dividenden over het boekjaar". So "the tokens are a debt" is true in both rows. It answers nothing about tax. The account codes must be confirmed by the accountant.

The founder's bookkeeping in the [path note §3.1](README.md#31-at-the-cv) assumes the first row: "cost +X". The rest of this review asks whether that is allowed.

## 3. The test: pay, or a share of profit?

### 3.1 What the accounting standards body says

The CBN draft advice of 20 May 2026 on distributions in the BV and the CV (third public consultation; earlier drafts 2020 and 2024) says in §6:

> "Daarnaast zijn de uitkeringstesten ook van toepassing bij de uitkeringen aan anderen dan aandeelhouders of bestuurders, wat m.n. het geval kan zijn bij de conventionele, dan wel statutaire, toekenning van winstdeelnemingen of -premies aan het personeel van de vennootschap. Van belang hierbij is dat de (variabele) verloning van het personeel niet onderhevig is aan de uitkeringstesten. Dit is echter wel het geval bij de eigenlijke winstdeelnemingen, waarvan de toekenning niet alleen in functie staat van de behaalde winsten, maar ook van de winstbestemmingspolitiek van de vennootschap."

In plain words:

- **Variable pay** is a cost, even when it goes up and down with the profit.
- **A real profit share** (*eigenlijke winstdeelneming*) is a distribution. Its sign: the amount depends on the profit **and** on the company's choice of how much profit to share out (*winstbestemmingspolitiek*).
- The CBN writes this for payments "aan anderen dan aandeelhouders of bestuurders" (to people who are neither members nor directors). It names staff as the main example ("m.n.", in particular); the wording itself is wider.

The draft is not final. But it rests on older company-law writing (R. Tas, 2003, cited in the draft) and on the structure of the law itself: the section of the Companies Code (WVV) on distribution tests is called "Uitkeringen aan de aandeelhouders en tantièmes" (art. 6:114–6:117 for the CV).

### 3.2 The pool-price token against that test

| Feature of the design | Points to |
| --- | --- |
| The board decides each year how much profit goes into the pool, after a solvency check ([path note §10](README.md#10-what-would-make-it-workable)) | **share of profit**: the amount depends on the board's choice of how much profit to share out |
| One price per token, the same for every token, whoever did the work and when | **share of profit**: a return on something held, not pay for one person's work |
| The price rises with profit made after the work was done | **share of profit** |
| The holders are also members of the CV (governance shares follow contribution) | **share of profit**, weakly; the pool rules must never refer to membership |
| Tokens only for accepted, documented work; non-transferable; never for directors or employees; the contributor invoices | **pay**: helps, but does not change the source of the amount |

Four features point to a share of profit; one points to pay. The deciding one is the first: as long as the board chooses the size of the pool from the profit, the top-up is a profit share in the CBN's sense.

### 3.3 What the tax code does with a profit share

Belgian taxable profit starts from the accounts: "De belastbare winst wordt […] vastgesteld overeenkomstig de Belgische wetgeving met betrekking tot de boekhoudkundige verplichtingen van ondernemingen" (art. 24 WIB 92, applied to companies by art. 183). Companies are taxed on "het totale bedrag van de winst, uitgekeerde dividenden inbegrepen" (art. 185 §1). So a share-out of profit stays in the taxable profit, unless a rule of the tax code says otherwise.

The code has such rules for two groups, and they point in opposite directions:

| Group | Rule | Result |
| --- | --- | --- |
| Directors (*bedrijfsleiders*) | Art. 195 §1: "Bedrijfsleiders worden voor de toepassing van de bepalingen inzake beroepskosten met werknemers gelijkgesteld en hun bezoldigingen […] worden als beroepskosten aangemerkt." | A director's profit share (*tantième*) is booked as a share-out of profit, but is deductible. Courts still test it against art. 49 (the conditions for deduction) and art. 344 §1 (the anti-abuse rule) ([KBC](https://www.kbc.be/private-banking/nl/nieuws/ondernemen/aftrekbaarheid-kosten-managementdiensten.html); [Jubel](https://www.jubel.be/tantieme-niet-steeds-aftrekbaar-als-beroepskost)). |
| Employees, under the law of 22 May 2001 | Art. 198 lists among non-deductible items "de deelnames in het kapitaal of in de winst […] overeenkomstig de bepalingen van de wet van 22 mei 2001" (point 12° in the version read; check the current number). | Not deductible. |
| Outside contributors | No rule. | The general rule applies: a share-out of profit is not a cost. |

Directors and employees never get tokens (founder decision of 2026-12-16), so the director rule cannot help. A contributor's profit share has no rule of its own, so it follows the accounts.

### 3.4 Is it then also a dividend for the holder?

That is a second, separate question. Art. 18, 1° WIB 92 makes a payment a dividend if it is a benefit granted "aan aandelen en winstbewijzen hoe ook genaamd, uit welken hoofde en op welke wijze ook verkregen". A token issued by the CV, entered in the CV's register, with the same right to the pool for every unit, is close to a profit certificate (*winstbewijs*) in company law. The CV may issue such securities. If it is one:

- the payment is a dividend: 30% withholding tax at payment (rate to be confirmed), and
- the sale back to the CV does not change that: art. 18, 1° covers income "op welke wijze ook verkregen". Art. 186 (a buyback of own shares above paid-in capital is a dividend) names only shares, but shows the same logic.

If it is **not** a profit certificate, the payment is professional income of the contributor (§5), and the CV still cannot deduct it (§3.3). That is the case of §6, tax twice.

## 4. The rise in price, step by step

The price is `v = pool ÷ tokens`. Three events change the pool or the tokens:

| Event | Pool | Tokens | Price | CV's total debt to holders |
| --- | --- | --- | --- | --- |
| Top-up of `X` | +X | same | up | **+X** |
| New grant of 100 tokens for a month of work | same | +100 | down | **same** |
| Redemption of `n` tokens | −n·v | −n | same | −n·v (cash paid) |

What follows:

1. **Only the top-up increases the debt.** "Booking the rise in price as a debt" is booking each top-up. There is nothing else to book.
2. **The token part of new pay costs the CV nothing.** When `v > 0`, a new grant gives the new holder a claim of `100 · v`, and takes the same amount from all earlier holders, because their price falls. The CV's total debt does not move. The contributor invoices `100 · v` at grant (founder decision), but the CV has no matching new debt. If the CV books that invoice as a cost and a new debt, its accounts show more debt than it owes. The honest booking is the cost, a debt to the new holder, and an equal gain on the debt to the old holders: zero in profit. So **only the top-ups and the cash part of the pay can ever be deducted**, never the token part.
3. **The top-up pays every token alike.** A euro put in the pool in year 10 raises the claim of a token from year 1 exactly as much as one from year 9. That is how a share of profit works. It is the main fact the tax office would use.
4. **The CV cannot revalue the debt upward on its own.** The debt follows the pool. There is no market price to book and no gain to defer.

## 5. The holder side: one reading must hold at both ends

The [path note §3.2](README.md#32-at-the-holders-taxed-once-when-they-collect) says a contributor's BV is "probably" taxed only when it sells tokens back, because a rise in value of an asset is taxed only when it is realised or booked (art. 24, 2°). That does not fit the reading the CV needs.

- **The CV can deduct only if the top-up is pay for the contributor's services** (§3).
- **If it is pay for services, the contributor's BV earns it when its claim becomes certain and fixed.** Company profit follows the rule of "het bestaan van een zekere en vaststaande schuldvordering" (parliamentary question 853, answered 27 February 2026, quoted in [path note §12](README.md#12-rules-quoted-checked-2026-12-16)). Once the board has put money in the pool and the holder can claim it at any time, the claim is certain and fixed. So the BV is taxed **at the top-up**, not at the sale.
- **The deferral works only if the rise is a gain on an asset the BV holds.** But a gain on an asset held is a return on capital, not pay. Then the CV cannot deduct it.

So the two ends cannot both win. In the reading where the CV deducts, a holder BV is taxed in the same year. In the reading where the holder BV defers, the CV does not deduct.

*Correction 2026-12-17:* this argument overlooked dilution (§4). Each new grant lowers the price, so a holder's claim can fall after the money entered the pool. The CV's total debt is certain; **each holder's share of it is not**. That supports taxing a holder BV when it sells, not when money enters the pool. The accountant must decide (§11).

**Self-employed natural person.** The income category is *baten* (art. 27 WIB 92). Its timing rule is the cash rule: "De baten blijven dus belastbaar op het ogenblik van hun inning" (same parliamentary answer). So a self-employed holder is taxed when they sell tokens back, as the path note says. One point for the accountant: whether an amount that the holder can collect at any moment, but leaves in the pool, still counts as not yet collected. No Belgian source on this for *baten* was found in this session; do not assume either way.

## 6. The outcomes side by side

Rough totals come from [analysis §4](../../analysis/belgian-tax-and-company-law.md#4-option-1-vs-option-2--tax-burden); all rates must be checked by the accountant.

| Outcome | At the CV | At a self-employed holder | Total, roughly |
| --- | --- | --- | --- |
| A. Pay (the founder's hope) | deducts the top-up when booked | professional income when collected | ~63% (only at the holder, later) |
| B. Profit share and profit certificate (dividend) | no deduction: company tax | 30% withholding at payment, final | ~44% |
| C. Profit share, not a profit certificate | no deduction: company tax | professional income when collected | company tax **plus** ~63% on the same money |
| D. Pay, but part too high (art. 53, 10°) | the part that is unreasonably high is added back | full professional income | A plus company tax on the excess |

Outcome C is the trap. It happens when the CV books the top-up as a cost, the contributor declares it as fees, and the tax office later moves it below the line at the CV. Nothing in the law corrects the contributor's side automatically. [Option 2's disallowance clause](../option-2-contingent-fee/annex-terms.md) puts that cost on the pool; it would do the same here.

## 7. What would make the cost reading strong

In order of effect. Each item needs a decision by the founder, and items 1 and 2 need an ADR.

1. **Fix the amount in the contract, not by the board.** Each contributor agreement, signed before the work, states the formula that feeds the pool. The board applies it and has no choice about the size. A limit for cash and solvency is fine if it is part of the formula (for example "never more than the cash above a reserve of N months of costs"), not a yearly choice. This is the line between variable pay and a profit share in the CBN draft.
2. **Use a share of revenue, not of profit.** A fixed share of invoiced revenue, added to the pool when the CV invoices, is variable pay or a royalty-like fee, not a share of profit. Trade-off: the CV then pays in a loss year too, so the cash limit of item 1 matters. This also changes the rule that the board decides each year ([forbidden feature 5](../../README.md#forbidden-features-every-contribution-row) still holds: nothing is owed before money enters the pool).
3. **Pay each person for their own work, not one price for every token.** A payout tied to the contributor's own documented work, with their own ceiling, is pay. One price for all tokens is the shape of a profit certificate. This is what option 2's one-row ceiling does. *Reassessed 2026-12-17 (§10): with a contractual revenue share, non-transferable tokens issued only for accepted work already tie each payout to the holder's own work. One price per token is then not a problem.*
4. **Keep membership out of the pool rules.** Contributors may hold governance shares, but the pool rules must never refer to being a member.
5. **Keep what is already decided:** non-transferable; never for directors or employees; the contributor invoices.
6. **Ask the advance ruling the right question.** Not "is it a debt?" but "is a contingent fee, fixed by a formula in each contributor agreement and fed from a share of revenue, a cost (art. 49) and not a distribution (art. 185, art. 18)?".

If items 1–3 are done, what is left of the pool-price token is a contractual contingent fee per person with a pool fed by formula, plus a right to collect at any time. That is option 2 with a redemption window. The features that make the pool-price token different (one visible price, the same for every token) are the features that make the pool look like a share of profit.

**Mission note.** The founder's question was framed as "so this revenue does not count as profit". A design whose story is a tax result fails the [mission rule](../../../docs/mission.md), and the anti-abuse rule (art. 344 §1) looks for the same thing. The pool must be explained as the way contributors are paid for risky early work. The tax result follows from that, or it does not.

## 8. The same question for option 2

Option 2 feeds its yearly pool `P_t` with "policy % of profit or EBITDA", capped by cash, and the annex says the board "shall" open the pool unless solvency forbids ([annex clause 6](../option-2-contingent-fee/annex-terms.md)). That is closer to a fixed formula than the pool-price token. But annex clause 8b says "the board decides how much is distributed". Under the CBN test, that sentence points to a profit share. The accountant should read option 2 against §3 too. The fix is the same as item 1 above.

## 9. Questions for the accountant and counsel

1. Under Belgian accounting rules, and the CBN draft of 20 May 2026, is a pool top-up that the board chooses each year from the profit a cost or an appropriation (code 697)? Does the answer change if the formula is fixed in each contributor agreement and the board has no choice?
2. Is a share of revenue, fixed by contract and paid into a pool that holders can claim at any time, variable pay (a cost) in the CBN's sense?
3. Is a registered, non-transferable token with an equal right per unit to a pool fed from profit a profit certificate (*winstbewijs*) under the WVV and art. 18, 1° WIB 92?
4. If the top-up is an appropriation but the token is not a profit certificate, how is the contributor's income taxed, and is there any relief against outcome C (§6)?
5. In the reading where the CV deducts, is a holder BV taxed at the top-up (certain and fixed claim) rather than at the sale (§5)?
6. For a self-employed holder, does an amount that can be collected at any moment, but is left in the pool, count as collected (*geïnd*) under art. 27?
7. Do the distribution tests (net-asset test and liquidity test, art. 6:115–6:116 WVV) apply to each top-up, and who must decide it (general meeting, or the board with a power in the articles)?

## 10. Founder decisions, third round (2026-12-17), and what they change

Decided ([ADR 2026-12-17](../../../docs/decisions/2026-12-17_pool-fed-by-revenue-share-by-contract.md)): the pool is fed by a fixed share of revenue, written in the contract; the board cannot stop money entering the pool. The founder also challenged item 3 of §7: tokens are already given per accepted unit of work, the price per token is simply the same for everyone, and a company could agree exactly that with subcontractors.

**What changes:**

| Point | Before (board chooses a share of profit) | After (fixed share of revenue by contract) |
| --- | --- | --- |
| Cost or share-out of profit (§3) | most likely a share-out of profit | variable pay for services: a cost |
| Distribution tests of company law | apply to each top-up | do not apply |
| Profit certificate, art. 18, 1° (§3.4) | close | weak: a right to revenue is not a right to profit |
| Tax twice, outcome C (§6) | realistic | unlikely, as long as the booking follows the contract |
| Size test, art. 53, 10° | applies | still applies; keep the risk file |

**On one price for every token: the founder is right.** The concern in §3.2 and §4.3 was that one euro in the pool pays every token alike, which looks like a return on something held. That mattered because the board chose the euro from profit. With a contract, the picture is different:

- Tokens are issued only for accepted work and cannot be transferred. So each top-up splits, by the number of tokens each person holds, into amounts that trace back to each person's own work. Holder *i* earns `tokens_i ÷ all tokens × top-up` each time money enters the pool.
- That is a normal commercial deal: a revenue pool shared among contractors by units of work, agreed in advance. Royalty points on a film, or a collecting society that splits fees by registered works, work the same way, and the paying company deducts them.
- So one price per token is a way to express each person's share. It is not a profit right in itself.

**Three points remain:**

1. **Cash.** The CV now pays in loss years too, and holders can claim the pool at any time. Protect cash by a written pacing rule for payouts (a notice period, or a maximum share of the pool per month), never by stopping top-ups. This is what "a cash limit inside the formula" in §7 means.
2. **Invoice base.** Example: the pool holds €10,000 and there are 100 tokens, so the price is €100. A new contributor gets 100 tokens for a month of work. Now there are 200 tokens and the price is €50: the new tokens are worth €5,000, and the old holder lost €5,000. Refaqt paid nothing. An invoice of €5,000 + VAT at that moment would bill Refaqt for money it never pays. When €5,000 of revenue share later goes into the pool, that €5,000 is Refaqt's real cost. A new grant when `v > 0` takes value from the other holders, not from the CV (§4). Each holder's share keeps moving with later grants, so the only amount that is final per person is the cash at sale. Recommended: no invoice for tokens at grant; one invoice at sale (§11). *Corrected 2026-12-17: an earlier version also offered an invoice for each holder's share of each top-up; dilution makes those amounts not final.*
3. **Units of work.** The design gives 100 tokens per accepted full-time month ([ADR 2026-12-15](../../../docs/decisions/2026-12-15_effort-in-contribution-months.md)), not per hour. Keep it per month: no document may state euros per hour.

## 11. Who does what, when (recommended flow, to be confirmed by the accountant)

Example numbers: the contributor agreement says 10% of revenue goes into the pool.

| When | Who does what | Refaqt books | Contributor invoices | Contributor's tax |
| --- | --- | --- | --- | --- |
| **Once, at the start** | Board adopts the token rules. Each contributor signs the framework agreement (10% formula, 100 tokens per accepted full-time month, non-transferable, pacing rule, invoice at sale). Refaqt opens a separate bank account for the pool. The accountant writes the accounting policy. | nothing | nothing | nothing |
| **A month of work is accepted** | Reviewer accepts. Refaqt pays the cash part (the euro part of the month's pay, §12) and enters 100 tokens in the register. | Cash part: a cost for services, VAT deductible. Tokens: **nothing** (register only; the total debt does not change, §4). | The cash part, with VAT, as today. **No invoice for the tokens.** | Cash part: income now. Tokens: nothing yet (open point 1 below). |
| **Refaqt earns revenue** | Refaqt moves 10% of that revenue (excluding VAT) to the pool account. The register shows the new price. Nobody decides anything. | Revenue as usual. **10% as a cost, and the same amount as a debt "owed to token holders".** The move to the pool account is between Refaqt's own accounts. This lowers Refaqt's taxable profit now. | nothing | nothing (the price rises; no cash) |
| **The contributor sells tokens back** | Contributor asks; Refaqt pays tokens × price on that day, within the pacing rule, and burns the tokens. | Debt down, cash down. **No new cost** (it was booked when the money entered the pool). VAT on the invoice deductible. | **One invoice: the cash received, plus VAT.** Refaqt may draw it up for them (self-billing, by prior agreement). | Professional income in the year of the sale, also after they stop working (art. 28). |
| **The contributor pays Refaqt for a service with tokens** | As a sale of tokens back, paid with the service instead of cash. | Service: revenue with VAT. Tokens: debt down. | As a sale: invoice the token value plus VAT. Refaqt invoices its service. The two offset. | As a sale. |
| **Year end** | Refaqt checks that the debt equals the pool account and the register; writes the yearly risk note. | Debt = pool balance. | nothing | nothing for unsold tokens |

**Check:** over the years, the invoices for all sales add up to all the money that entered the pool. So every euro Refaqt deducts comes back as a contributor's invoiced income.

**Open points for the accountant:**

1. **Tokens received while the price is above zero.** They can be sold at once, so the tax office may see a payment in kind at that moment: VAT and income tax on their value at grant (art. 27, 2° for a self-employed person). If so, the grant needs an invoice after all, and the sale invoice covers only the difference, with a credit note if the price fell.
2. **VAT timing.** Confirm that VAT on the token part is due at sale, when the amount per person is first known.
3. **Contributor's BV.** Confirm that it is taxed at sale, not when money enters the pool (§5 correction).
4. **Revenue:** counted when Refaqt invoices, or when the customer pays. When the customer pays is safer for cash.
5. **Self-billing** set-up, if Refaqt draws up the sale invoices.

## 12. Worked example in euros, VAT, the pacing rule and the risk note (2026-12-17)

All euro amounts are **illustrative**, not proposals. VAT at 21%, the Belgian standard rate for services (accountant to confirm per case). The pool gets 10% of what customers pay, without VAT.

**The cash part.** Each accepted month is paid partly in euros (the cash part) and partly in tokens. With invoicing at sale (§11), tax on the tokens arrives together with their cash, so the cash part no longer has to cover tax on tokens, unless open point 1 of §11 applies. The cash part is a normal fee; it is not a reference value for tokens.

| Step | What happens | Pool | Tokens | Price | VAT |
| --- | --- | ---: | ---: | ---: | --- |
| Year 1 | A works 2 months: €3,000 cash part per month and 100 tokens per month. A invoices €6,000 + €1,260 VAT. | €0 | 200 | €0 | A charges €1,260; Refaqt pays it and deducts it |
| Year 2 | Customers pay €60,000 + VAT. €6,000 goes to the pool. | €6,000 | 200 | €30 | none on the pool move |
| | B works 1 month: €3,000 + €630 VAT, and 100 tokens. A's tokens fall from €6,000 to €4,000; B's are worth €2,000. Refaqt pays nothing extra. | €6,000 | 300 | €20 | B charges €630 on the cash part only |
| | Customers pay €30,000 + VAT. €3,000 goes to the pool. | €9,000 | 300 | €30 | none |
| | A sells 100 tokens: €3,000. A invoices €3,000 + €630 VAT. | €6,000 | 200 | €30 | A charges €630; Refaqt pays it from its main account and deducts it |
| | B pays for machine time (€600 + €126 VAT) with 20 tokens. Refaqt invoices B €726; B invoices Refaqt €600 + €126 for the tokens. Both owe €726: offset, no money moves. €600 moves from the pool account to Refaqt's main account. | €5,400 | 180 | €30 | each side charges €126; B can deduct Refaqt's €126 only if the machine time is for B's business |

Refaqt's costs for the pool: €9,000 (booked when the money entered). Money out of the pool: €3,000 + €600, and €5,400 still owed. €9,000 in total.

**Pacing rule, as an example text:** "Sale requests received by the 1st of a month are paid on the 15th, at the price of the 14th. In one month Refaqt pays out at most 25% of the pool. If requests are higher, each request is paid the same share; the rest is paid the next month." With a separate pool account that always holds the full pool, the 25% limit is only a safety valve; the monthly date keeps it to one invoice a month per seller.

**Risk note, once a year, internal (never published):**

1. Work accepted this year: contributor-months, and the cash part paid per month.
2. What the same work would cost on the market per month, with a dated source. The difference with the cash part is what contributors gave up.
3. The chance of any payout, as the board sees it that year, with reasons: stage of the product, revenue forecast, months of cash left. A range, for example 10–25%.
4. The fair range that follows: a payout up to about (what was given up ÷ chance of payout) is a fair expected price. Example: €4,000 given up per month at a 20% chance gives up to about €20,000 per month of work.
5. Results so far, per year of work: months, cash part, token cash paid out, value still in tokens, including the years that got nothing.

This is the evidence for the size test (art. 53, 10°): only the part that is unreasonably high can be refused, judged with what was known when the work was done.

**Law or choice:**

| Item | Law or choice |
| --- | --- |
| VAT on the cash part and on the cash at sale; the rate; the invoice and its deadline | law (unless the contributor uses the small-business VAT exemption; the threshold must be checked) |
| When VAT on the token part becomes due | law; interpretation needed (§11 point 2) |
| Whether tokens received at a price above zero are a payment in kind | law; interpretation needed, ask a ruling (§11 point 1) |
| Booking the cost when money enters the pool; no booking at grant | accounting law, once the contract fixes the formula |
| When a self-employed holder or a holder BV is taxed | law |
| Self-billing | allowed only with a prior written agreement |
| The size of the cash part and of the revenue share; the pacing rule; revenue counted at payment or at invoice; a separate pool account; the format of the risk note | choices, written in the contract and the token rules |

## 13. Paying with tokens, launching without a ruling, and what the payout at sale is (2026-12-17)

**Paying Refaqt with tokens: no money needs to move.** Both invoices are made and both VAT amounts are declared, but the two debts are set off against each other (*schuldvergelijking*). Write the right to set off in the framework agreement, and note on both invoices "settled by set-off with invoice no. …". Refaqt books its claim on the contributor against its debt to the contributor. In the register the tokens are cancelled, and the same euro amount moves from the pool account to Refaqt's main account, so the pool account keeps matching the debt.

**Without an advance ruling.** Launching without one is a normal Belgian choice ([2026-09-14 no-ruling log](../../../docs/log/2026-09-14_no-ruling-reserve-and-lookback.md)). For this path the possible failures are:

| If the tax office later says … | Who pays what | Can a reserve cover it? |
| --- | --- | --- |
| part of the pool payments was unreasonably high (art. 53, 10°) | Refaqt: company tax on that part, plus late interest; contributors unchanged | yes: this is what a reserve is for |
| tokens received at a price above zero were already pay (§11 point 1) | contributors: income tax earlier; both sides: VAT earlier, which Refaqt can reclaim, so mainly late interest and possible fines | partly; mostly a timing cost |
| the pool money is a dividend after all | Refaqt: no deduction on all of it, and 30% withholding tax | not realistically; this is a shape problem, made unlikely by the revenue share by contract |
| a contributor was in fact an employee | social security for both sides, years back | no; prevent it with real independence |

**Reserve.** Keep it as ordinary cash, not as a booked provision (it is not deductible). Size it to the first row only, for the years the tax office can still reopen (normally the last 3): company tax on the pool payments that fall above the fair range in the yearly risk note, plus about 3 years of late interest. In years with no pool payments it is zero. If the risk note shows all payouts inside the fair range, it can stay small.

**Fines.** Yes, possible: a tax increase of 10% to 200% of the extra tax (art. 444 WIB 92), depending on good faith and repeats; a first offence in good faith can be waived. Late interest runs from the original due date (in 2026: 4% a year on income tax, 8% a year on VAT; check the current rates). An increase also blocks the use of carried-forward losses against the extra tax (art. 206/3). A position that is openly documented and arguable is not fraud; fraud needs intent. Sources: the 2026-09-14 log.

**What the payout at sale is.** There are two ways to describe the money Refaqt pays when a contributor sells tokens:

| | A. The rest of the price for past work (recommended) | B. The price for buying back an asset |
| --- | --- | --- |
| What the token is | a record that Refaqt still owes part of the price for accepted work, and that this part depends on revenue | an asset the contributor owns, like a claim or a security |
| The invoice says | "Deferred fee for work accepted in [months], under framework agreement art. …, settled by redemption of N tokens at €X: €…; VAT 21%: €…" | "Sale of N tokens at €X", possibly without VAT |
| Refaqt's deduction | consistent: Refaqt deducted a cost for services when money entered the pool, and the invoice is for services | inconsistent: a rise in the value of an asset is a return on capital. The tax office then asks why Refaqt deducted it as pay. It becomes interest (limited by art. 55) or a dividend (art. 18) |
| Contributor's tax | professional income | for a self-employed person, a gain on an asset used in the work is still professional income (art. 27, 3°); no gain |
| VAT | 21%, but it costs nobody: the contributor passes it on, Refaqt reclaims it | perhaps exempt, but saving VAT that costs nobody is no gain |

So B saves nothing and puts Refaqt's deduction at risk. Choose A, and make the register record which month each token came from, so each sale invoice can name the work it pays for.

## 14. If tokens are taxed when received: double tax, losses, and a design fix (2026-12-17)

The founder asked: if the tax office says tokens received at a price above zero are taxed at receipt (§11 point 1), is that double tax at sale, and what if the price then falls?

**Not double tax, if done right, but the law is not clear.** Example: 100 tokens received at €20, so €2,000 taxed at receipt (and VAT on €2,000). Later sold at €30, so €3,000 received. Done right, only the extra €1,000 is taxed at sale, so the total taxed is €3,000, the cash received. But the extra €1,000 can be read three ways for a self-employed person: as more fee (taxed), as a gain on an asset used in the work (taxed, art. 27, 3°), or as a gain on a private asset (usually not taxed). The third reading helps the contributor, but it means the later pool money is a return on the contributor's own asset, and then Refaqt cannot deduct it. So tax at receipt splits the story that §13 keeps together.

**If the price falls.** 100 tokens received at €20 (€2,000 taxed), sold at €12 (€1,200 received). The contributor was taxed on €800 they never got. A self-employed person can probably set that loss against other professional income only if the tokens count as an asset used in the work; a contributor's BV can write the tokens down. VAT already paid on the €800 might be corrected with a credit note. All three points are for the accountant. And the contributor has to pay the tax at receipt without cash, so either the cash part must be larger, or they must sell tokens at once, at a price they think is too low.

**The cause is in the design.** One price for all tokens means a new token takes, the moment it is issued, a share of money that is already in the pool. That share is real value at receipt, which is why the tax office could tax it. It is also why earlier holders lose value each time someone new joins (§4).

**Fix options:**

| Option | How it works | Tax at receipt | Old holders lose value when someone joins | One price for all |
| --- | --- | --- | --- | --- |
| 1. New tokens share only in **future** pool money (recommended) | Each time money enters the pool, it is split over the tokens that exist at that moment and credited to each holder's balance in the register. A new token gets nothing from money already there. | no: a new token is worth €0 until new money comes in | no | no: each holder sees their own balance; tokens from different months are worth different amounts |
| 2. Lock-up | New tokens cannot be sold for, say, 3 years | possibly still, on a lower value | yes | yes |
| 3. Keep the design, ask a ruling | If the answer is yes: a larger cash part to pay the tax, and the risk of tax on value later lost | possibly | yes | yes |

**Option 1 in numbers.** Every payment into the pool is split over **all** tokens that exist at that moment, old and new alike; nobody's earlier balance is touched. A has 200 tokens; €6,000 comes in, so A's balance is €6,000. B gets 100 tokens: B's balance is €0, A's stays €6,000. Then €3,000 comes in, split over 300 tokens (€10 each): A +€2,000 = €8,000, B +€1,000. (With one price for all tokens it was A €6,000 and B €3,000; the €9,000 total is the same.) Every token earns the same amount per payment from the day it is received; only the history differs.

**Selling and cancelling tokens, in a set order (founder question, 2026-12-17).** This works and raises no tax issue: the register keeps tokens in lots by month, each token has its own balance, and a sale pays out the balance of the tokens sold and cancels them. The invoice names the months those tokens came from. The order only changes how much future earning the seller gives up. Example: A has 200 tokens from year 1 (balance €37.50 each) and 100 from year 2 (€7.50 each), €8,250 in total, and wants €750 in cash:

| Rule | A cancels | A keeps earning on |
| --- | --- | ---: |
| Newest first | the 100 year-2 tokens | 200 tokens |
| Oldest first | 20 year-1 tokens | 280 tokens |
| Take out balance, keep tokens | none | 300 tokens |

Cancelled tokens stop earning, so the other holders get a larger share of later money.

**Two choices that follow, open:** (a) when a holder takes money out, do they take only their balance and keep the tokens (which keep earning), or are tokens cancelled? (b) a lifetime limit per token (it stops earning once it has been credited a set amount), which replaces the pool cap and keeps each payout tied to a bounded price for the work (art. 53, 10°).

Option 1 also makes each holder's euro amount final at each pool payment, so an invoice per pool payment becomes possible again (§11), and it ties every euro to the work of the person who receives it. It needs a founder decision, because it drops one price for all tokens.

## Sources (checked 2026-12-16)

- CBN/CNC, draft advice 2026/XX "Winstuitkering: de uitkeringstesten voor de BV en CV", draft of 20 May 2026, §5–7 and §21: [PDF](https://www.cnc-cbn.be/sites/default/files/2026/draft/Winstuitkering_ED.pdf).
- WIB 92, art. 18, 186, 195 and 198: consolidated text on [Codex Vlaanderen](https://codex.vlaanderen.be/PrintDocument.ashx?id=1015331). The version served there is older (it still refers to the old Companies Code); the wording of art. 18, 1° and art. 186 matches the FisconetPlus text quoted in [path note §12](README.md#12-rules-quoted-checked-2026-12-16). The current numbering of the art. 198 point must be checked.
- Art. 24, 27, 49, 185 and parliamentary question 853: quoted with links in [path note §12](README.md#12-rules-quoted-checked-2026-12-16).
- Tantièmes booked as a share-out of profit but deductible under art. 195 §1, and still tested against art. 49 and art. 344 §1: [KBC Private Banking](https://www.kbc.be/private-banking/nl/nieuws/ondernemen/aftrekbaarheid-kosten-managementdiensten.html); [Jubel, 20 September 2018](https://www.jubel.be/tantieme-niet-steeds-aftrekbaar-als-beroepskost); [Jubel, points of attention](https://www.jubel.be/aandachtspunten-bij-het-toekennen-van-tantiemes/).
