# 2026-12-15 — Growing euro containers: compared with the live design

**Role(s):** finance, business-dev

**Path:** [option 2](../../token-system-design/paths/option-2-contingent-fee/README.md) (live). Also touches [docs/governance.md](../governance.md) §7 (acceptance of contribution-months).

**Status:** Reviewed. The payout part of the container model is **not adopted**: it pays more than the work is worth even in a company that never misses a payment. The review part is **better** than the live rules and is added as a proposal ([ADR random reviewer and monthly check](../decisions/2026-12-15_random-reviewer-and-monthly-pairwise-check.md), Proposed). Design input, not a ruling and not advice.

**Prevention rules applied:** [no euro price on a unit](../mistakes/2026-09-03_unit-price-on-growing-pool.md) (a container has a euro size); [no multiple from day one](../mistakes/2026-09-03_immediate-multiple-gold-rush.md) (containers grow from month 1); [no large multiple on the effort base](../mistakes/2026-09-14_10x-on-the-effort-base.md) (the lid is 10×); [cap not as a balance times `(1 + r)`](../mistakes/2026-09-14_cap-as-balance-times-one-plus-r.md) (passes: growth is linear on the container's start size); [art. 53, 10° WIB 92 for the excess test](../mistakes/2026-09-14_wrong-article-for-excess-test.md).

## The proposal

1. Each contribution gives the contributor a number of **containers**. A new container holds €100. It grows by €10 every month, up to €1,000.
2. A contributor asks for a number of containers per month: a base number times a factor. The default is 100 containers per month at factor 1.
3. At the end of each year, the pool is split over all contributors by `√(total container size)`.
4. Each person's share then fills their containers, **newest first**. A full container is exchanged at once: the contributor invoices one full container.
5. Every contribution is a pull request (PR). A member drawn **at random** from the same circle, close to the work, checks and approves it.
6. Every month, all contributions of all members are summarised and **compared at random, member against member**. The number of containers is then approved or adjusted.

## Result in one table

| Part | Compared with the live design | Verdict |
| --- | --- | --- |
| 1. Container grows €10 a month to €1,000 | An opening of 120% a year from month 1, lid 10×. Live: 25% a year after a 12-month gate, lid 3× (illustrative values) | **Worse.** Not adopted |
| 2. Base × factor, 100 per month at factor 1 | The same as contribution-months × part-time factor × monthly band | Already in the design |
| 3. Split by √ of total size | The same as the live √ split of the remaining ceiling | Already in the design |
| 4a. Fill newest first | The live design has one row, so the order does not exist | **Worse.** Not adopted |
| 4b. Invoice per full container | Live: invoice the whole allocation in the same year | **Worse.** Not adopted |
| 5. Random reviewer from the same circle, per PR | Live: a circle that does **not** include the contributor accepts | **Better.** Added (Proposed) |
| 6. Monthly random comparison | Live: objection window, guardian sample audits | **Better.** Added (Proposed) |

## Why the payout part is worse

### It pays more than 1× in a company that never misses a year

A container that waits one month is already worth 1.1× its start size. At the year-end split, this year's containers are on average about 6 months old, so about 1.6×. A company that pays out exactly the euro value of the year's documented work can therefore never fill them. The rest keeps growing.

The simulation below gives both models the same work and the same pools for 20 years. One full-time month is 100 containers of €100 in the container model and €10,000 of documented effort in option 2. That figure is an illustration, not a chosen band.

| Pool scenario | Option 2: paid / documented effort | Option 2: still open | Containers (newest first): paid | Containers: still open |
| --- | ---: | ---: | ---: | ---: |
| Pays 1× the year's work, every year | 1.00 for everyone | 0 | 1.19 to 2.14 | 0 to 4.37 |
| Nothing for 4 years, then 1.5× | 1.16 to 1.75 | 0 | 1.26 to 7.90 | 0 to 5.46 |
| Pays 0.3× every year | 0.31 to 1.00 | 0 to 2.69 | 0.29 to 3.13 | 0.34 to 8.39 |

In the first row the company is healthy. Option 2 pays each contributor exactly their documented effort and closes every row. The container model pays up to 2.1× and still leaves up to 4.4× open after 20 years. That extra is not a reward for risk, because no risk happened. Under art. 53, 10° WIB 92, the tax administration tests exactly that excess.

The same comparison on one piece of work that stays fully unpaid until it is paid in full:

| Paid in full after | 1 year | 2 years | 5 years | 9 years | never |
| --- | ---: | ---: | ---: | ---: | ---: |
| Containers: paid / start size | 2.20 | 3.40 | 7.00 | 10.00 | 0 |
| Option 2: paid / documented effort | 1.00 | 1.25 | 2.00 | 3.00 | 0 |

With the three risk profiles of the [earlier log](2026-12-15_months-sqrt-split-and-risk-in-the-rising-ceiling.md), the expected payout is 2.0× to 4.1× for containers, and 0.6× to 1.25× for option 2. The live defence is "expected value near 1× over all outcomes". The container model cannot use it.

### Newest first creates waiting that is not risk

When new containers are filled first, a person who keeps contributing never gets their old containers filled. Those grow to 10×. They wait because the person's own new work is paid before them, not because the company could not pay. In the healthy scenario, a quarter-time contributor who works for 12 years is paid 1.78× and still has 1.67× open. The live design measures waiting on one row: as soon as everything documented is paid, the opening stops. Filling the oldest first does not help: it leaves even more open (up to 8.3× in the healthy scenario), because new containers then grow while they wait.

### Each container is a lot with a euro price on it

- **A euro size per unit.** "A container holds €100" is a euro value per unit. 100 containers per full-time month states euros per contribution-month. Both are on the [forbidden-features list](../../token-system-design/README.md#forbidden-features-every-contribution-row) (a price, a fixed euro value) and break the rule that no document states euros per contribution-month.
- **The rate and the multiple are in the unit.** "+€10 a month, up to €1,000" publishes the opening rate and 10× on every container. The live design only states a person's own ceiling, under the limits of the [annex terms](../../token-system-design/paths/option-2-contingent-fee/annex-terms.md) clauses 24–27.
- **No 12-month gate.** Growth starts in month 1. This is close to the "8% a month from month 1" sketch that the [dead-ends page](../../token-system-design/dead-ends/README.md) already rejects: a large multiple at the first pool, so people would rush to contribute before a good year.
- **Lots come back.** Each container is a lot with its own clock. The live spec chose one row per person so that a contributor can check their ceiling with a calculator ([§5.1](../../token-system-design/paths/option-2-contingent-fee/README.md)).
- **Half-full containers.** If only full containers are invoiced, a half-full container holds money that the company has allocated but nobody has invoiced. That is an account the holder can draw on (forbidden feature 5), and the fee is no longer a cost in the same year as the pool (option-2 spec §3).

## Why the review part is better

The live rule says that a circle that does not include the contributor accepts their months. At the start there is only one circle, so that rule cannot work yet. And a circle far from the work cannot judge it well.

The proposal splits the job in two:

- **Per PR, one reviewer drawn at random from the same circle.** This person knows the work. Because the draw is random, the contributor cannot choose a friendly reviewer, and two friends cannot plan to review each other. The PR keeps the evidence and the decision in one place.
- **Every month, a random comparison across all members.** Two members' monthly summaries are shown side by side to a third member, drawn at random. That person says whether the sizes asked for match the work shown. This gives the outside view that the "other circle" rule was meant to give, and it is the guard the [√-split ADR](../decisions/2026-12-15_split-by-square-root-of-remaining-ceiling.md) asked for against friends who accept each other's months.

One limit is added: the comparison judges the **size of the effort**, not the value of the result. A value score was dropped with the royalty path ([ADR one system](../decisions/2026-12-15_one-time-based-system-no-royalty.md)). The comparison changes contribution-months only, never the band and never the split.

## Decisions

- The container payout (growing euro containers, newest first, invoice per full container) is **not adopted**. It is recorded as a dead-end on the [dead-ends page](../../token-system-design/dead-ends/README.md).
- The random reviewer per PR and the monthly random comparison are **added as Proposed**: [ADR 2026-12-15](../decisions/2026-12-15_random-reviewer-and-monthly-pairwise-check.md). They are written into [docs/governance.md](../governance.md) §7 and the [option-2 spec](../../token-system-design/paths/option-2-contingent-fee/README.md) §1.

## Open Questions

- How many comparisons each month, and how many must flag a request before it goes back for adjustment.
- The minimum circle size for a random draw. Below it, the draw comes from the general circle.
- Whether a contributor may object to the drawn reviewer (for example a family link), and who then draws again.

## Next Steps

1. The general circle tests the two review steps by consent, with a review date.
2. Build the monthly summary from the PR records, so the comparison costs a few minutes per member.

<details>
<summary>How the numbers were made</summary>

Script: [token-system-design/analysis/container_model_sim.py](../../token-system-design/analysis/container_model_sim.py). Run it with `python3 token-system-design/analysis/container_model_sim.py`.

- Four contributors: A full-time in years 1–5; B quarter-time in years 1–12; C a one-off of 0.1 month in year 1; D full-time in years 3–12.
- Pools are a multiple of the work documented in that year. After year 12 the pool stays at the year-12 level.
- Both models split by √ of the remaining ceiling and re-split what a row cannot take.
- Containers: 100 × φ per month, €100, +€10 a month, lid €1,000, filled at the year end, newest first (FIFO variant also run). Part-filled containers are treated as partly paid; in the proposal as written they would hold allocated money that is not invoiced.
- Option 2: spec §5 with `r = 0.25`, `k = 3`, illustrative values only.
- Expected values use the three profiles of the earlier log, where "paid in full after n years" is valued at its year-n size.

</details>
