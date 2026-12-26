<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# ADR — The container design is the live path; the pool gets 10% of sales of goods and licences

- **Date:** 2026-12-26
- **Status:** Accepted (design) by the founder. A lawyer and an accountant must check it before anyone signs.
- **Replaces:** the status of [option 2](../../token-system-design/paths/option-2-contingent-fee/README.md) as the live path. Option 2 is now paused, not rejected.
- **Amends:** decision 1 of [ADR 2026-12-17 revenue share](2026-12-17_pool-fed-by-revenue-share-by-contract.md). The percentage is now 10%, and it counts for part of the revenue only.
- **Keeps:** all other rules of [ADR 2026-12-17 container variant](2026-12-17_container-variant-rules-and-published-size.md): €1 per token, owed for sure when placed, newest first, size and lid published.

## Context

This repository describes more than ten designs, and none is ready to sign. Refaqt needs one deal to attract contributors in 2027. The founder chose which design to finish.

Refaqt also starts to sell engineering work to machine builders. That income must keep the company running.

## Decision

1. **The container design is the live path.** New work goes into finishing it. The other designs wait.
2. **10% of the revenue from sales of goods and licences goes into the pool,** without VAT.
3. **Revenue from engineering work does not go into the pool.**

## Consequences

- **The pool stays empty until Refaqt sells goods or licences.** With engineering orders only, containers fill with nothing. Contributors must hear this before they join.
- **"Goods", "licences" and "engineering work" need exact definitions in the contract.** Otherwise Refaqt could choose per order what counts. That would bring back the board choice that ADR 2026-12-17 removed, and it could weaken the reading of the pool as a cost. See also the [mistake on board-decided pools](../mistakes/2026-12-16_board-decided-pool-is-a-profit-participation.md).
- **Mixed orders need a fixed rule.** Example: a pilot axis with a licence and design hours in one price. The rule must be written before the first such order.
- **The simulations of 2026-12-17 count all revenue.** Read their amounts as revenue from goods and licences only.
- **Directors and their companies get no containers.** This rule already existed. It includes the founder, through the company that is the director of Refaqt BV. Their reward needs another agreement.
- The analysis of option 2 stays useful, for example its rules on exit and its contract checklist.

## Open

- **The cash part per month of work.** The founder named €10,000 per month of work on 2026-12-26. It must be confirmed whether this is the cash part, or the start size of the containers (which is already €10,000).
- What happens to empty containers when someone stops, dies or is excluded.
- Who may change the rules, and how.
- Whether the deal can start with the BV, before a CV exists.
- The questions for the accountant in [containers-variant §10](../../token-system-design/paths/pool-price-token/containers-variant.md#10-the-full-flow-in-euros-and-vat-2026-12-17-newest-first).
