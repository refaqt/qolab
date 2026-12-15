# ADR — One time-based system for everyone; the scoped royalty is not pursued

- **Date:** 2026-12-15
- **Status:** Accepted (design).
- **Amends:** [ADR 2026-09-14 two bases](2026-09-14_two-bases-10x-off-effort.md) (Proposed), decision point 2. The scoped royalty is no longer a candidate base for the large upside. Cash shares whose count is not `f(p)` stay open.
- **Changes the status of:** the [scoped-royalty path](../../token-system-design/paths/scoped-royalty-cred-q/README.md), from "viable; proposed base" to **not pursued**. The path note stays as a record.
- **Does not decide:** the value of `k`, or whether the large upside moves back onto the effort base (fallback B). That is open; see the [2026-12-15 log](../log/2026-12-15_months-sqrt-split-and-risk-in-the-rising-ceiling.md).

## Context

The two-bases ADR put the large upside on a royalty scoped to the products that embody the contribution. The [2026-12-15 Web3 research](../log/2026-12-15_web3-answers-to-five-token-problems.md) suggested a product graph to split such a royalty. The founder rejected both, for a reason of principle: every accepted contribution is useful, and much useful work (organising, admin, research that failed, helping new members) cannot be linked to a product. A royalty would leave that work without the upside and would create two classes of contributor.

## Decision

1. **One system.** Every accepted contribution is rewarded through the same mechanism: contribution-months on one row per person, a rising ceiling, and a share of the yearly pool.
2. **No royalty base.** No royalty, product graph or Cred score is used to split contributor money.
3. **The upside question stays open.** With the royalty gone, the only bases left for a large upside are the rising ceiling on effort (fallback B) and cash shares whose count is not `f(p)`. Which one, and how large, is not decided here.

## Consequences

- The design is easier to explain: one rule for everyone.
- The [prevention rule of 2026-09-14](../mistakes/2026-09-14_10x-on-the-effort-base.md) still stands. A large `k` on the effort base must be defended as a contingent fee with an ex-ante expected-value file, evidenced, with the disallowance borne by the pool. The 2026-12-15 log works out what that file needs.
- DVB item **(s)** (scoped royalty) is no longer filed.
- The Cred-based split also disappears as a governance input. The governance leg already uses contribution, not Cred.
