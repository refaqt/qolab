<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# ADR — The container design is the live path; the pool gets 10% of sales of goods and licences

- **Date:** 2026-12-26
- **Changed the same day:** the founder set the start size of one container at €1,000 (decision 4), confirmed the growth, set steps of 0.1 month (decision 5), and decided how cash and containers combine (decisions 6 to 9).
- **Status:** Accepted (design) by the founder. A lawyer and an accountant must check it before anyone signs.
- **Replaces:** the status of [option 2](../../token-system-design/paths/option-2-contingent-fee/README.md) as the live path. Option 2 is now paused, not rejected.
- **Amends:** decision 1 of [ADR 2026-12-17 revenue share](2026-12-17_pool-fed-by-revenue-share-by-contract.md). The percentage is now 10%, and it counts for part of the revenue only.
- **Amends:** decision 1 of [ADR 2026-12-17 container variant](2026-12-17_container-variant-rules-and-published-size.md): fewer and larger containers.
- **Amends:** decision 2 of [ADR 2026-12-15 effort in months](2026-12-15_effort-in-contribution-months.md): the part-time factor goes in steps of 0.1.
- **Keeps:** all other rules of [ADR 2026-12-17 container variant](2026-12-17_container-variant-rules-and-published-size.md): €1 per token, owed for sure when placed, newest first, size and lid published.

## Context

This repository describes more than ten designs, and none is ready to sign. Refaqt needs one deal to attract contributors in 2027. The founder chose which design to finish.

Refaqt also starts to sell engineering work to machine builders. That income must keep the company running.

## Decision

1. **The container design is the live path.** New work goes into finishing it. The other designs wait.
2. **10% of the revenue from sales of goods and licences goes into the pool,** without VAT.
3. **Revenue from engineering work does not go into the pool.**
4. **A new container has room for €1,000.** One accepted full-time month gives **10 containers**, so €10,000 in total at the start. Before, it was 100 containers of €100. The total does not change.

Growth and lid change in the same proportion (confirmed by the founder). A container grows by €100 a month while it is not full, up to €10,000. The containers of one month keep the same maximum as before: €100,000.
5. **Work is counted in steps of 0.1 month.** The part-time factor is 0.1, 0.2, 0.3 and so on, up to 1.0. One step gives one container, so there are only whole containers.
6. **Cash and containers share the €10,000 of a full-time month.** Each step of 0.1 month gives either €1,000 in cash or one container with room for €1,000, never both. An empty container is not a debt.
7. **Refaqt pays cash only when it has the liquidity** (enough free money in the bank). If not, the whole month is paid in containers.
8. **Refaqt announces the cash part before each quarter,** with the same percentage for everyone. Agreed cash is then owed. Without an announcement, the quarter is paid in containers. The steps of one contributor in a quarter are added up, and the cash is rounded down to whole steps.
9. **Six months of running costs must stay in the bank.** Refaqt announces cash only if this reserve is still there after it pays that cash.

## Consequences

- **The pool stays empty until Refaqt sells goods or licences.** With engineering orders only, containers fill with nothing. Contributors must hear this before they join.
- **"Goods", "licences" and "engineering work" need exact definitions in the contract.** Otherwise Refaqt could choose per order what counts. That would bring back the board choice that ADR 2026-12-17 removed, and it could weaken the reading of the pool as a cost. See also the [mistake on board-decided pools](../mistakes/2026-12-16_board-decided-pool-is-a-profit-participation.md).
- **Mixed orders need a fixed rule.** Example: a pilot axis with a licence and design hours in one price. The rule must be written before the first such order.
- **Fewer containers to follow and to invoice:** 10 per full-time month, not 100.
- **Refaqt never owes cash that it does not have,** as long as the split is fixed before the work starts.
- **The first quarters are probably paid only in containers,** until Refaqt has built the reserve.
- **A month can bring nothing.** If it is paid only in containers and Refaqt sells no goods or licences, the contributor gets no money. Contributors must accept this in writing before they start.
- **The more cash, the smaller the later payment.** This fits the risk note: container payouts are justified by what a contributor gave up.
- **It takes longer to fill one container.** A new container of €1,000 needs €10,000 of sales of goods and licences. Before, it needed €1,000 of sales.
- **Asking for money early can cost more.** The container closes, and its empty part lapses. That part can now be larger. The rule itself does not change.
- **The simulations of 2026-12-17 count all revenue.** Read their amounts as revenue from goods and licences only.
- **Directors and their companies get no containers.** This rule already existed. It includes the founder, through the company that is the director of Refaqt BV. Their reward needs another agreement.
- The analysis of option 2 stays useful, for example its rules on exit and its contract checklist.

## Open

- **What counts as running costs and as money in the bank.** Proposal: running costs include all salaries and director fees. Money in the pool account does not count, because Refaqt already owes it to contributors.
- **A lawyer must check** if work paid only in containers is allowed, also for work that looks like employment.
- What happens to empty containers when someone stops, dies or is excluded.
- Who may change the rules, and how.
- Whether the deal can start with the BV, before a CV exists.
- The questions for the accountant in [containers-variant §10](../../token-system-design/paths/pool-price-token/containers-variant.md#10-the-full-flow-in-euros-and-vat-2026-12-17-newest-first).
