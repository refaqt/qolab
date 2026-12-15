# ADR — Split the contributor pool by the square root of each remaining ceiling; retire `p`

- **Date:** 2026-12-15
- **Status:** Accepted (design). Tax characterisation remains a DVB hypothesis.
- **Supersedes:** the mint `p = c0 · c^k` and the split `P^C_t · p_i / Σ p` of the [option-2 spec](../../token-system-design/paths/option-2-contingent-fee/README.md) §2 and §4; the fractional burn of `p` of [ADR 2026-09-08](2026-09-08_p-burn-remaining-cap.md) (no `p` is left to burn).
- **Amends:** [ADR 2026-09-08 nested mint budgets](2026-09-08_nested-mint-budgets.md) and [ADR 2026-09-09 project-as-contractor](2026-09-09_project-as-contractor.md): the parent admits contribution-months to the project entity's row instead of minting root `p`, and the subpool is split by the same √ rule.
- **Does not change:** the one-row cap and its opening, the lid `k`, `P_t`, default-in and forfeiture, the leg split `θ` against the [investor leg](../../token-system-design/paths/capped-participating-bond/README.md) (it stays linear).

## Context

The pool was split by weights `p`, minted on a curve and burned as the ceiling was paid. A split in proportion to the claim makes everyone wait the same number of years. A contributor with a small ceiling waits as long as the largest one before the last euro arrives. The founder asked that small contributions are paid out faster.

## Decision

Each year, inside the contributor leg:

```
gross_i  = P^C_t · √rem_i / Σ_j √rem_j        # rows with rem_j > 0
alloc_i  = min(gross_i, rem_i)
```

The part of `P^C_t` that a row cannot absorb (because `gross_i > rem_i`) is split again over the rows that still have `rem > 0`, by the same rule, until the pool is used or every row is at zero. What is left after that goes to operating reserves.

- **One number per person.** `rem_i` (the remaining ceiling) is the only input. There is no `p`, no mint curve and no burn. A row whose ceiling is used up has `√0 = 0` and drops out by itself. That fixes the [unburned-`p` mistake](../mistakes/2026-09-08_unburned-p-after-cap.md) by construction.
- **One row per beneficial owner.** A person and any company they control are one row. A project entity is one row. The square root rewards splitting one claim over several rows, so splitting is not allowed.
- **√ inside the leg only.** The split between the contributor leg and the holder leg (`θ`) stays linear in `Σ rem`. The √ is a rule among contributors, not a bargain between constituencies.
- **Sub-projects.** The parent admits a budget of contribution-months per period to the project entity's row, at the project band. That is the old mint gate in new units. Inside the project, the subpool is split by `√` of each person's remaining project ceiling, by the same rule.

Worked example (no opening, nothing new added, pool €10,000 a year):

| Row | Ceiling | Year 1, √ split | Year 1, linear split | Fully paid, √ | Fully paid, linear |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | €1,000 | €646 | €83 | year 2 | year 13 |
| B | €20,000 | €2,890 | €1,653 | year 9 | year 13 |
| C | €100,000 | €6,463 | €8,264 | year 13 | year 13 |

The largest row still gets the most euros every year, and its last euro arrives in the same year as before. Small rows just stop waiting for the large ones.

## Consequences

- **No early-bird bonus.** The curve `c^k` gave early work more weight per hour. That is gone. The only uplift is the opening `r` on work that stayed unpaid for a full year. The binding constraint "early-bird lives in the mint" becomes "there is no early-bird bonus; uplift only through the opening".
- **Large rows wait longer and open further.** They receive less than their linear share, so more of their effort stays unrecovered and the opening grows. The lid `k` bounds this. This is consistent with the rising ceiling: the people who wait longest get the largest uplift.
- **Collusion surface.** Friends who accept each other's months can create many small rows. The guards are the acceptance rules (nobody accepts their own factor; an objection window) and one row per beneficial owner.
- **Simpler statements.** The contributor statement already shows the remaining ceiling. Nothing new is published. No euros per unit exist, because no unit exists.
- **Specs to rewrite:** option-2 §1, §2, §4, §6, §7; the annex terms that name `p`; the glossary; the nested-budget note (units only).
