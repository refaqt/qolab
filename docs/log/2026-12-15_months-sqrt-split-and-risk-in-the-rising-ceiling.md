# 2026-12-15 — Months instead of hours, a √ split, one system; does the rising ceiling already price risk?

**Role(s):** finance, business-dev

**Path:** [option 2](../../token-system-design/paths/option-2-contingent-fee/README.md) (live). Also touches the [governance leg](../../token-system-design/paths/governance-voting/README.md), the [scoped royalty](../../token-system-design/paths/scoped-royalty-cred-q/README.md) (now not pursued) and the binding constraints on the [path map](../../token-system-design/README.md).

**Status:** Four design decisions accepted (ADRs below). The risk question is analysed here and stays open for counsel. Design input, not a ruling and not advice.

**Prevention rules applied:** [multiple on the effort base](../mistakes/2026-09-14_10x-on-the-effort-base.md) (still stands; see part 2); [immediate multiple](../mistakes/2026-09-03_immediate-multiple-gold-rush.md) (the 12-month gate stays); [unburned `p`](../mistakes/2026-09-08_unburned-p-after-cap.md) (solved by construction); [cap as balance × `(1 + r)`](../mistakes/2026-09-14_cap-as-balance-times-one-plus-r.md) (the opening still multiplies unrecovered effort); [art. 53, 10° for the excess test](../mistakes/2026-09-14_wrong-article-for-excess-test.md).

## Part 1 — What changed

After the [Web3 research](2026-12-15_web3-answers-to-five-token-problems.md), the founder chose:

| Choice | Decision record |
| --- | --- |
| Count **months × a part-time factor** (1.0 / 0.75 / 0.5 / 0.25 / 0.1, declared per quarter), not hours. One-off tasks get a size in months when they are accepted. | [ADR effort in contribution-months](../decisions/2026-12-15_effort-in-contribution-months.md) |
| Split the yearly pool by the **square root of each person's remaining ceiling**, so small contributions are paid out faster. This replaces the weights `p`, their mint curve and their burn. | [ADR √ split](../decisions/2026-12-15_split-by-square-root-of-remaining-ceiling.md) |
| **One time-based system for everyone.** No royalty and no product graph, because work that cannot be linked to a product must be rewarded too. | [ADR one system](../decisions/2026-12-15_one-time-based-system-no-royalty.md) |
| A **forbidden-features list** for every contribution row; **no internal market**; **no offshore wrapper** (Marshall Islands dropped). | [ADR forbidden features](../decisions/2026-12-15_forbidden-features-no-market-no-offshore.md) |

The √ split in one example (pool €10,000 a year, no opening): a €1,000 row is paid in full in year 2 instead of year 13. A €100,000 row still gets the most every year, and its last euro arrives in year 13 either way.

## Part 2 — "How do you calculate the probability of success? Doesn't the rising ceiling already take the risk into account?"

### Short answer

You cannot calculate the probability of success for Refaqt, and you do not need to. **Yes, the rising ceiling already takes the risk into account, and in a better way than an estimate.** It does not guess the risk in advance. It measures risk afterwards, by how long the work actually waited. Two things are still needed: a reason for the size of `r` and `k`, and evidence that payment of zero is a real outcome. Both are needed once, for the whole scheme, not once per person.

### Why nobody can calculate it

A probability needs many similar cases. Refaqt is one company, early, in open hardware, with a cooperative form. No data set has enough companies like it. Venture investors do not calculate it either. They use **base rates** (how often companies of a broad type fail) and a target return over a whole portfolio. Ghosh's study of more than 2,000 venture-backed companies found that up to 75% never return cash to investors ([research notes](../../token-system-design/analysis/2026-12-15_web3-research/risk-premium-deferred-pay.md)). That is a fact about a group, not about Refaqt.

The research report suggested a "risk file at each grant". That advice is withdrawn here: a per-grant probability would be invented every time, and an invented number in a tax file is worse than none.

### Why the rising ceiling already prices risk

The ceiling opens by `r` for every year that documented work stays unpaid, up to the lid `k`. It stops opening the moment the work is paid (`U = 0`).

- If Refaqt does well, the pool pays early. The work waits little, the ceiling opens little, and the payout is close to the documented effort. Low risk in practice, low uplift.
- If Refaqt struggles, the pool pays late. The ceiling opens further, and the payout is larger. High risk in practice, high uplift.
- If Refaqt fails, nothing is paid. That is the risk itself.

So the uplift follows the **risk that really happened**, not a forecast. This answers the hardest objection: if Refaqt becomes safe, new contributors take less risk, and the ceiling automatically gives them less. Nobody has to change a parameter.

Since the √ split, waiting time also depends on the size of the row. Large rows wait longer and open further. That is acceptable: a person with a large unpaid row also carries more of their own money-equivalent in one company.

### What the rising ceiling does not cover

The ceiling pays nothing in the branch where Refaqt never pays. The only reward for that risk is the higher ceiling in the branches where Refaqt does pay. So the tax administration will still ask: why this `r`, why this `k`? The honest answer is an **expected value across outcomes**, and that needs a rough idea of how often the "never paid" branch happens. A range from public base rates is enough. A point estimate is not needed.

Illustration only. `r = 0.25` and `k = 3` are the spec's worked numbers, not chosen values. A row is fully unpaid until it is paid in full:

| Paid in full after | 1 year | 2 years | 5 years | 9+ years | never |
| --- | ---: | ---: | ---: | ---: | ---: |
| Paid / documented effort | 1.00 | 1.25 | 2.00 | 3.00 | 0 |

Three invented risk profiles, to show the shape:

| Profile | Paid by year 2 | Paid in year 5 | Paid in year 9 | Never paid | Expected paid / documented |
| --- | ---: | ---: | ---: | ---: | ---: |
| Doing well | 60% | 20% | 0% | 20% | 1.15 |
| Typical early start-up | 20% | 20% | 20% | 40% | 1.25 |
| High risk | 10% | 10% | 10% | 70% | 0.63 |

Over very different risk profiles, the expected payout stays near 1× documented effort. The rising ceiling does this by itself: more risk means longer waits, longer waits mean larger payouts in the branches that pay. This is the "ex-ante expected value near 1×" argument of DVB **(p)**, and it is the strongest form of it, because it does not rest on any single probability.

### Where the founder's wish for a large multiple stands

Without the royalty, a large upside for time-based work can only come from a larger `k` on the rising ceiling (fallback B), or from cash shares whose count is not `f(p)`. The [2026-09-14 prevention rule](../mistakes/2026-09-14_10x-on-the-effort-base.md) still applies. The larger `k`, the more the defence relies on a high "never paid" share, and the more the tax administration compares the payout with months × band. The table shows the trade: with `k = 3` the expected value stays near 1× only if a large share of outcomes pays nothing. Under a much larger `k`, the "doing well" profile would land well above 1×, and that excess is what art. 53, 10° WIB 92 tests. The cost of a partial disallowance falls on the CV, not on the contributor (pool absorbs, [annex](../../token-system-design/paths/option-2-contingent-fee/annex-terms.md) clause 10).

## Decisions

- The four ADRs above.
- No probability of success is estimated per grant. The per-grant "risk file" suggested in the research report is withdrawn.

## Open Questions

- Values of `r` and `k`. The rising ceiling gives the form; the numbers still need a reason.
- Is a large `k` on the effort base (fallback B) wanted, now that the royalty base is gone? If yes, it needs the scheme-level file below, and counsel must accept the disallowance risk.
- Monthly band values, and the objection window for a declared part-time factor.
- Does the √ split need a guard against many small rows created by friends accepting each other's months, beyond the acceptance rules?

## Next Steps

1. Write one **scheme-level ex-ante file** before launch: the tariff table, public base rates for start-up failure, a scenario table like the one above, and the rule that `r` and `k` cannot be raised for opening already accrued. Update it when `r` or `k` change. Not per grant, never published.
2. From launch, keep the evidence the argument needs: every year with `P_t = 0`, every row that lapsed unpaid, and how long each paid euro waited.
3. Take `r`, `k` and the file to counsel together with DVB **(a)–(d)** and **(p)**.
