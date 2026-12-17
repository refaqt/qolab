<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# 2026-12-17 — Pool-price token: containers instead of one price per token

**Role(s):** finance, business-dev

**Path:** [pool-price token](../../token-system-design/paths/pool-price-token/README.md), new [container variant](../../token-system-design/paths/pool-price-token/containers-variant.md).

**Status:** Analysed. Not adopted. Design input, not a ruling and not advice.

**Prevention rules applied:** [multiple on the effort base](../mistakes/2026-09-14_10x-on-the-effort-base.md); [cap as a balance times `(1 + r)`](../mistakes/2026-09-14_cap-as-balance-times-one-plus-r.md); [board-decided pool](../mistakes/2026-12-16_board-decided-pool-is-a-profit-participation.md); [art. 53, 10°](../mistakes/2026-09-14_wrong-article-for-excess-test.md).

## What the founder asked

Tokens of different ages are too complicated. Replace them with containers, keeping the other decisions of this session: 100 containers per accepted month, each holding 100 tokens at first and growing by 10 a month to 1,000; 10% of revenue makes tokens; tokens fill the newest containers first; a full container must be sold to Refaqt at the end of that month.

## What was done

- Checked the variant against the tax findings of 2026-12-16 and 2026-12-17, and against the two main objections of the earlier container review (2026-12-15).
- Wrote a monthly model ([containers_sim.py](../../token-system-design/paths/pool-price-token/containers_sim.py)) with two revenue scenarios and three fill orders.

## Findings

1. **Better for tax than one price per token.** An empty container is worth €0, so there is no tax at receipt. Tokens placed stay placed, so nobody loses value when someone joins. Each container is one month of one person's work, and the forced sale fixes the invoice and tax moment.
2. **Routine work is paid 1×** when revenue covers new containers. This answers the earlier objection that containers pay more than 1× in a healthy company.
3. **The order matters a lot, the total does not.** Newest first pays current work at 1× and can leave the founding work unpaid for 20 years with modest revenue (then near 10× when paid). Oldest first does the opposite. Spreading over all containers never fills one, so nobody is paid. Refaqt pays 10% of revenue in every case.
4. **Part-full containers** must be owed for sure, with a latest payment date; otherwise Refaqt can deduct only when a container is full.
5. **The euro size and the 10× lid** are visible, which the binding constraints forbid; an ADR would be needed.

## Decisions

Later the same day the founder answered the four questions: €1 per token; placed tokens owed for sure, paid when the container is full or earlier on request; half oldest first, half newest first; size and lid published. Recorded in [ADR 2026-12-17](../decisions/2026-12-17_container-variant-rules-and-published-size.md), with its consequences. The mix in the model: the founding work is paid early; current work is paid 1× only when the newest half covers new containers; the middle years wait longest ([variant §9](../../token-system-design/paths/pool-price-token/containers-variant.md#9-founder-decisions-2026-12-17-and-what-they-change)).

## Open Questions

The four questions in [containers-variant §8](../../token-system-design/paths/pool-price-token/containers-variant.md#8-open-questions-for-the-founder-answered-2026-12-17-9).

## Next Steps

1. ~~Founder: answer the four questions.~~ Done. ~~Confirm that a sold container is closed.~~ Confirmed. The founder then changed the order to **newest first only**; the ADR was amended the same day.
2. If the variant is chosen: an ADR for the published size and lid, then update the framework agreement checklist.
