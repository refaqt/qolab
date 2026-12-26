# ADR — Effort is counted in months × a part-time factor, not in hours

- **Date:** 2026-12-15
- **Status:** Accepted (design). Tax characterisation remains a DVB hypothesis.
- **Amends:** the ledger of the [option-2 spec](../../token-system-design/paths/option-2-contingent-fee/README.md) §1 (hours → contribution-months); the governance entitlement on the [governance leg](../../token-system-design/paths/governance-voting/README.md) §2 (`c` → contribution-months, same shares for the same work).
- **Retires:** contribution points `c = hours × 100`. They existed only to mint `p`, and `p` is retired by [ADR 2026-12-15 √ split](2026-12-15_split-by-square-root-of-remaining-ceiling.md).
- **Amended 2026-12-26:** the part-time factor goes in steps of 0.1, from 0.1 to 1.0. The factors 0.25 and 0.75 no longer exist ([ADR](2026-12-26_container-design-is-the-live-path.md)).
- **Does not change:** the one-row cap, the opening `r`, the lid `k`, the pool `P_t`, default-in and forfeiture, exit and death defaults.

## Context

Hour logging is heavy, and it invites the question "what is one hour worth?", which is the comparable the design tries not to publish. The [2026-12-15 Web3 research](../log/2026-12-15_web3-answers-to-five-token-problems.md) found that the longest-running time-based split in Web3, Protocol Guild, counts **months in the role times a part-time factor**, with peer acceptance. It does not count hours. Many Refaqt contributors work a few hours a week, so a full-time / half-time scale alone would leave most of them out.

## Decision

1. **Contribution-months.** The effort unit is a contribution-month: `μ = months × φ`.
2. **Part-time factor `φ`.** One of 1.0 / 0.75 / 0.5 / 0.25 / 0.1. The contributor declares it **per quarter**. A circle that does not include the contributor accepts it. Nobody accepts their own factor.
3. **One-off tasks.** A task that is not part of an ongoing role gets a size in months (for example 0.1 month) when the task is accepted. It is booked on the same row as role months.
4. **Documented effort in euros.** `e_i(n)` is the accepted contribution-months of year `n`, each at the **monthly band** frozen at accept. A monthly band is a rate-card line stated per full-time month. The band is frozen at join or accept, as before. `E`, `U`, `O`, `cap` and `rem` are unchanged.
5. **Never the other way round.** Months are never derived from euros (`μ = budget / band`), and a band is never chosen to reach a target amount. Same rule as before for hours.
6. **Governance.** The governance entitlement uses contribution-months: `c_i(n) := μ_i(n)`, and `N_i = max(1, ⌊√(15 · V_i)⌋)`. One full-time month counts as 150 hours on the old scale (1,800 hours / 12), so the same work gives the same number of shares. The old yearly ceiling of 1,800 hours becomes 12 contribution-months, and `φ ≤ 1` enforces it by itself.

## Consequences

- A contributor answers one question per quarter ("about how much of my time?") instead of logging hours.
- Precision falls. Someone who works 6 hours a week and someone who works 12 can both declare 0.1 or 0.25. The coarse steps are deliberate: they keep the record cheap and make padding visible in a circle.
- Acceptance carries more weight, because `φ` is a judgement, not a log. The acceptance rules of the governance leg apply: nobody accepts their own factor, and members have an objection window.
- Contributor statements, the annex and the contract speak of contribution-months and a monthly band, never of hours or an hourly rate.

## Open

- The monthly band values, and whether the old hourly bands convert one to one.
- The objection window length for a declared factor.
