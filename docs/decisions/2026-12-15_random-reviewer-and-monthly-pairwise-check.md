# ADR — A random reviewer from the same circle per contribution, and a monthly random comparison

- **Date:** 2026-12-15
- **Status:** Proposed. The general circle tests it by consent, with a review date.
- **Amends:** the acceptance rule "a circle that does not include the contributor accepts" in [ADR 2026-12-15 contribution-months](2026-12-15_effort-in-contribution-months.md) point 2, [docs/governance.md](../governance.md) §7 and the [option-2 spec](../../token-system-design/paths/option-2-contingent-fee/README.md) §1.
- **Does not change:** contribution-months, the part-time factor steps, the monthly band, the one-row ceiling, the √ split, the objection window, the guardian circle's sample audits, one row per beneficial owner.
- **Source:** the container-model proposal, reviewed in the [2026-12-15 log](../log/2026-12-15_container-model-review.md). Only its review steps are taken; its growing euro containers are not.

## Context

Accepted contribution-months set each person's ceiling and their governance shares. So acceptance is where gaming would happen. The live rule asks a circle that does not include the contributor to accept. Two problems: at the start there is only one circle, so no such circle exists; and a circle far from the work cannot judge it well. The [√-split ADR](2026-12-15_split-by-square-root-of-remaining-ceiling.md) also named a gap: friends who accept each other's months can create many small rows.

## Decision

1. **Every contribution is a pull request.** A PR (a change request in the register repository) records the work, the evidence, and the size asked for: the part-time factor for role work, or a size in months for a one-off task. Work that is not code (a meeting, a sale, a test) is a PR that adds a short record.
2. **One reviewer, drawn at random from the same circle.** The draw is among the circle members closest to the work, never the contributor, and never someone the contributor reviewed in the same month. The reviewer approves, changes the size, or rejects. If the circle has too few eligible members, the draw is from the general circle.
3. **A monthly random comparison across all members.** Each month, the approved PRs of each member are summarised in one short entry. Pairs of entries are drawn at random. A third member, drawn at random and not one of the two, says whether the sizes asked for match the work shown. A request that is flagged goes back to its circle, which approves it or adjusts it by consent. The contributor may object in the objection window.
4. **Size, not value.** Both steps judge the size of the effort. They do not score the value of the result and do not change the band or the split. A value score was dropped with the royalty path ([ADR one system](2026-12-15_one-time-based-system-no-royalty.md)).
5. **Kept.** Nobody accepts their own work. The register is published to members. The objection window before the yearly cut-off and the guardian circle's sample audits stay.

## Consequences

- Review is done by someone who knows the work, and the outside view comes from the monthly comparison instead of from a second circle. This works with one circle.
- A contributor cannot pick a friendly reviewer. Two friends cannot arrange to approve each other, because the draw decides and reciprocal reviews in one month are excluded.
- The monthly comparison makes over-sized requests visible early, not only at the yearly cut-off.
- Cost: one review per PR and a few comparisons per member per month. The summary must be generated from the PR records, or the comparison will not be done.
- The PR history is the evidence file for the tax administration: what was done, who checked it, and what was changed.

## Open

- The number of comparisons per month, and how many flags send a request back.
- The minimum circle size for a draw inside the circle.
- How a contributor can refuse a drawn reviewer for a conflict of interest, and who draws again.
