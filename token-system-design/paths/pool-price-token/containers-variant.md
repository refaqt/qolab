<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# Pool-price token — container variant (analysis, 2026-12-17)

**Status: open (analysis); founder decisions taken 2026-12-17 ([ADR](../../../docs/decisions/2026-12-17_container-variant-rules-and-published-size.md), §9).** A founder alternative to the tokens of this path. It keeps the other decisions of 2026-12-16 and 2026-12-17: the pool is a fixed share of revenue by contract and the board cannot stop it ([ADR 2026-12-17](../../../docs/decisions/2026-12-17_pool-fed-by-revenue-share-by-contract.md)); a cash part each month; invoice when tokens are sold; the yearly risk note and the reserve ([debt-booking review §11–14](debt-booking-review.md)). Design input, not a ruling and not advice.

**Prevention rules applied:** [multiple on the effort base](../../../docs/mistakes/2026-09-14_10x-on-the-effort-base.md) (the container lid is 10×, §5); [cap as a balance times `(1 + r)`](../../../docs/mistakes/2026-09-14_cap-as-balance-times-one-plus-r.md) (passes: growth is linear on the start size); [board-decided pool](../../../docs/mistakes/2026-12-16_board-decided-pool-is-a-profit-participation.md) (passes: the pool is fed by contract); [art. 53, 10°](../../../docs/mistakes/2026-09-14_wrong-article-for-excess-test.md).

An earlier container model was reviewed on 2026-12-15 (commit `eed3131`, log later removed at the founder's request). Its two main objections are checked against this version in §4.

## 1. The design as proposed

1. A contributor receives **100 containers per accepted full-time month** (part-time: 100 × the part-time factor).
2. A new container can hold **100 tokens**. Its size grows by **10 tokens a month** while it is not full, up to **1,000** (reached after 90 months).
3. **10% of revenue** goes into the pool by contract. Tokens are made from that money.
4. The tokens fill containers, **newest containers first**.
5. At the end of the month in which a container becomes full, the contributor **must sell it to Refaqt**.

**Reading used here:** 1 token = €1 of money in the pool. The text also says "for every euro of revenue, 1 token"; with 10% set aside, that would make 1 token = €0.10 and every size ten times smaller in euros. The founder must confirm which is meant. With €1 tokens, a full-time month starts at 10,000 tokens (€10,000) and can grow to 100,000 (€100,000).

## 2. Short verdict

The container variant is **better for tax than the tokens with one price**, and simpler to show. Three points must be fixed: what happens to tokens in a container that never becomes full (§6.1), whether newest first is the order wanted, given that it can leave the founding work unpaid for a very long time (§6.2), and the published euro size and 10× lid (§6.3).

## 3. What it solves

| Problem found earlier | With containers |
| --- | --- |
| Tax when tokens are received at a price above zero ([review §14](debt-booking-review.md)) | **Solved.** A new container is empty: worth €0 when received. |
| Earlier holders lose value when someone joins | **Solved.** Tokens placed in a container stay there. |
| Pay for each person's own work | **Solved.** Each container comes from one month of one person's work. The sale invoice names that month. |
| When is the payout taxed, and what does the invoice cover | **Clear.** The sale is forced at the end of the month the container is full. The amount is known: the number of tokens in it. |
| Idle cash in the pool; pacing rule | **Mostly gone.** Money is placed in containers when it comes in and paid out when they are full. A pacing rule is no longer needed. |
| Cost or share-out of profit | Unchanged: a fixed share of revenue by contract, so a cost. |

## 4. The 2026-12-15 objections, checked again

1. *"It pays more than 1× even in a company that pays every year."* That came from a yearly split: containers were six months old on average when filled. With **monthly** filling and newest first, this month's containers are filled at their start size. In the simulation (§7), work done while revenue covers new containers is paid **1.0×**. **Largely answered.**
2. *"Newest first creates waiting that is not risk."* Still partly true. A contributor who keeps working has their old containers wait behind their own new work, and those old containers grow to 10×. But the total Refaqt pays does not change with the order: it is always 10% of revenue. The order only decides who is paid first and at what multiple. **A choice, not a defect** (§6.2).

## 5. Who does what, when

| When | Who does what | Refaqt books | Contributor invoices | Contributor's tax |
| --- | --- | --- | --- | --- |
| Month of work accepted | Refaqt pays the cash part and registers the containers | cash part as a cost; containers: nothing | cash part + VAT | cash part: income now; containers: nothing |
| Customer pays | 10% goes to the pool account; tokens fill containers, newest first | 10% as a cost, and a debt to the named contributors whose containers received tokens (if §6.1 makes that debt certain) | nothing | nothing |
| Contributor asks to sell a part-full container (since 2026-12-17) | Refaqt buys it: tokens in it × €1; the container is closed | debt down, cash down; VAT deductible | same invoice, for the tokens in it | professional income now |
| End of a month with full containers | Each full container is sold to Refaqt: tokens × €1 | debt down, cash down; VAT deductible | "Deferred fee for work accepted in [month], [n] full containers, [tokens] × €1" + VAT | professional income now |

A contributor's own company (BV) is probably taxed when tokens are placed in its containers, if they are owed for sure (§6.1). The accountant decides.

## 6. Points to fix

### 6.1 Containers that never become full

In the simulation, tokens stay in part-full containers for years (§7). The rules must say whether those tokens are owed for sure:

- **If they are owed for sure,** Refaqt deducts them when they are placed. The rules then need a latest payment date: for example when the contributor stops, after 24 months, or when Refaqt is dissolved.
- **If they are paid only when the container is full,** they are not a certain debt. Refaqt can then deduct them only in the month the container is full, not when the money comes in.

Recommended: owed for sure, with a latest payment date.

### 6.2 The order: newest first, oldest first, or spread

From the simulation (§7):

- **Newest first** pays current work at 1×, which helps to attract contributors. The founding work waits behind all later work. With modest revenue it can stay unpaid for 20 years; when it is paid, it is paid near 10×.
- **Oldest first** pays the founding work first, near 7–10×. Later work can get nothing for many years.
- **Spread over all containers** does not work with "sell only when full": no container ever becomes full, so nobody is paid in 20 years. Containers need an order.

The total paid is the same in both orders (about 3× the start size in these scenarios), because Refaqt always pays 10% of revenue. A mix is possible, for example half of each month's tokens newest first and half oldest first.

### 6.3 The euro size and the 10× lid are visible

"A container holds 100 tokens of €1, grows by 10 a month to 1,000" states €10,000 per full-time month and a lid of 10×. The growth starts in month 1, at 10% of the start size a month. The repository rules say no document may state euros per contribution-month or a multiple ([path map, binding constraints](../../README.md#binding-constraints-all-paths)). Two consequences:

- Using this variant needs an ADR that accepts a published size and lid, as [ADR 2026-12-16](../../../docs/decisions/2026-12-16_member-transfer-and-price-allowed-when-needed.md) did for a price.
- The size test (art. 53, 10°) will compare each payout with the €10,000 start size. A container paid at 10× after 7.5 years must be defended by the risk that it would never be paid. The yearly risk note ([review §12](debt-booking-review.md)) is the evidence.

### 6.4 Smaller points

- **Paying Refaqt with tokens.** Tokens sit in containers, so this works only with the cash from a sale, or by allowing a full container to be used for a service before the sale. Simplest: drop it, and pay services from the cash.
- **Same-age containers.** When tokens run out during one month's containers, split them over those containers by size, so contributors of the same month are treated alike.

## 7. Simulation

Model: [containers_sim.py](containers_sim.py). Monthly steps, 20 years, 1 token = €1. A works full-time in years 1–5; B full-time in years 3–10. No revenue in years 1–3. Figures are paid ÷ start size per year of work (in brackets: tokens waiting in part-full containers). Illustrative only.

**S1:** €15,000 a month into the pool in years 4–10, €30,000 a month in years 11–20.

| Year of work | A1 | A2 | A3 | A4 | A5 | B3 | B4 | B5 | B6–B10 | All |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Newest first | 0 | 0 | 9.2 (+0.6) | 1.0 | 1.0 | 9.2 | 9.9 | 4.6 | 1.0 | 3.07 |
| Oldest first | 6.6 | 9.9 | 10.0 | 1.7 (+0.7) | 0 | 10.0 | 1.7 | 0 | 0 | 3.06 |
| Spread | 0 (+4.2) | 0 (+3.9) | 0 (+3.7) | 0 (+3.4) | 0 (+3.1) | 0 (+3.7) | 0 (+3.4) | 0 (+3.1) | 0 (+2.0–2.9) | 0 |

**S2:** €25,000 a month from year 4.

| Year of work | A1 | A2 | A3 | A4 | A5 | B3 | B4 | B5 | B6–B10 | All |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Newest first | 10.0 | 10.0 | 6.3 | 1.0 | 1.0 | 6.6 | 1.0 | 1.0 | 1.0 | 3.23 |
| Oldest first | 5.3 | 7.1 | 9.8 | 5.0 (+0.5) | 0 | 9.8 | 5.0 | 0 | 0 | 3.23 |

## 8. Open questions for the founder (answered 2026-12-17, §9)

1. 1 token = €1 of pool money, or €0.10 (1 token per euro of revenue)?
2. Are tokens in a part-full container owed for sure, with a latest payment date (§6.1)?
3. Newest first, oldest first, or a mix (§6.2)?
4. Accept a published size and lid by ADR, or write them so that only each contributor's own statement shows them (§6.3)?

## 9. Founder decisions (2026-12-17) and what they change

Recorded in [ADR 2026-12-17](../../../docs/decisions/2026-12-17_container-variant-rules-and-published-size.md), which lists all consequences.

1. **1 token = €1.** A full-time month starts at €10,000 and can grow to €100,000.
2. **Tokens placed are owed for sure.** Refaqt pays a container when it is full, or earlier when the contributor asks. Refaqt deducts when tokens are placed; a contributor's BV is taxed then too. A sold container is closed.
3. ~~Half oldest first, half newest first.~~ **Newest first only** (changed by the founder later the same day). The mix results below are kept for comparison; the newest-first results are in §7.
5. **A container sold before it is full is closed**; its unfilled part lapses (confirmed).
4. **The size and the lid are published**, by ADR.

**The mix in the model (not chosen; for comparison)** (same scenarios as §7; in brackets: tokens placed in containers not yet full, which the contributor may now take out at any time):

| Year of work | A1 | A2 | A3 | A4 | A5 | B3 | B4 | B5 | B6 | B7 | B8 | B9 | B10 | All |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S1 (€15k, later €30k a month) | 8.7 | 10.0 | 0.8 | 0 (+0.8) | 0 (+0.8) | 0 (+0.8) | 0 | 0 | 0 (+0.8) | 0 (+0.8) | 9.0 (+0.8) | 5.5 | 2.0 | 2.77 |
| S2 (€25k a month) | 7.3 | 10.0 | 1.7 (+0.6) | 1.0 | 1.0 | 1.7 | 5.8 (+0.8) | 7.6 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 3.16 |

What it shows:

- **The founding work is paid early** (A1–A2 at 7–10×), which newest first alone did not do in S1.
- **Current work is paid 1× only when revenue is high enough.** In S2 the newest half (€12,500 a month) covers one full-time month of new containers (€10,000), so B6–B10 are paid 1×. In S1 it does not (€7,500 a month): new containers stay about three quarters full. With decision 2, those contributors can take that money out at once (about 0.75×), or wait.
- **The middle waits longest.** Containers from the middle years (A4–B7 in S1) are reached by neither half for a long time. Their placed tokens can be taken out on request.

The model does not simulate contributors choosing to sell early; it shows what is placed.
