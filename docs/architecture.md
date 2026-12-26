# Architecture

Refaqt’s mission is to make manufacturing use less resources and energy by making it more decentralized and local, more on-demand, and by democratizing access to manufacturing and manufacturing tools. Canonical text: [`mission.md`](mission.md). QOLAB is an instrument of that mission ([ADR 2026-09-14](decisions/2026-09-14_refaqt-mission-design-constraint.md)).

QOLAB is a **contribution-credit and governance system** for work on Refaqt projects. Several distinct token systems have been sketched; **the founder chose the container design as the live path on 2026-12-26; a lawyer and an accountant have not checked it yet.** The working design lives in [`token-system-design/`](../token-system-design/), organised by path. Start at the **path map**: [token-system-design/README.md](../token-system-design/README.md).

| Path | Status | Entry |
| --- | --- | --- |
| Container design: containers per accepted month, filled newest first by 10% of revenue from sales of goods and licences | **Live** ([ADR 2026-12-26](decisions/2026-12-26_container-design-is-the-live-path.md)) | [containers-variant.md](../token-system-design/paths/pool-price-token/containers-variant.md) |
| Option 2 — contingent invoiced fee, split by √ of the remaining ceiling (contribution-months × part-time factor; one-row rising ceiling; no `p`, no mint, no burn; project entity as one row; one system for every accepted contribution) | **Paused** (2026-12-26) | [paths/option-2-contingent-fee/](../token-system-design/paths/option-2-contingent-fee/README.md) |
| Scoped royalty / Cred-weighted euro-par Q | **Not pursued** ([ADR 2026-12-15](decisions/2026-12-15_one-time-based-system-no-royalty.md)) | [paths/scoped-royalty-cred-q/](../token-system-design/paths/scoped-royalty-cred-q/README.md) |
| Capped participating bond + two-leg waterfall (hardware for experiments: bond, then company purchase, then loan for use) | **Open (proposed)** ([ADR 2026-09-14](decisions/2026-09-14_investor-leg-capped-participating-bond.md), [ADR 2026-09-14 hardware](decisions/2026-09-14_hardware-via-bond-and-loan.md)) | [paths/capped-participating-bond/](../token-system-design/paths/capped-participating-bond/README.md) |
| Governance leg — √-count vote-only shares at €1, vote cap, class G veto share, asset lock (pays nobody; investors stay on the bond with no vote) | **Open (proposed)** ([ADR 2026-09-15](decisions/2026-09-15_votes-off-the-reward.md)) | [paths/governance-voting/](../token-system-design/paths/governance-voting/README.md); operating model in [governance.md](governance.md) |
| Cash-subscribed shares, count not `f(p)`; contract tokens; supplier-network access token | **Open** | [paths/](../token-system-design/README.md#paths) |
| Vintage pools + time-opened lot cap | **Parked (complexity)** | [parked/vintage-pools.md](../token-system-design/parked/vintage-pools.md) |
| Cheap shares (all variants), bonding-curve shares, *inbreng in nijverheid*, euro-par burns, `v = pool / N`, offshore DAO wrapper for profit and IP | **Dead-end / withdrawn** | [dead-ends/](../token-system-design/dead-ends/README.md) |

Cross-cutting: [Belgian tax and company law](../token-system-design/analysis/belgian-tax-and-company-law.md); [DVB questions **(a)–(s)**](../token-system-design/analysis/dvb-questions.md); [glossary](../token-system-design/glossary.md). What a ruling can and cannot settle, and launching without one (consequences, cash reserve, look-back clocks): [2026-09-10 review](log/2026-09-10_arms-length-10x-and-repo-review.md), [2026-09-14 no-ruling log](log/2026-09-14_no-ruling-reserve-and-lookback.md). What the website may say before counsel drafts: [publication-surfaces.md](../token-system-design/paths/option-2-contingent-fee/publication-surfaces.md).

**Accepted (design):** effort in contribution-months, months × part-time factor ([ADR 2026-12-15](decisions/2026-12-15_effort-in-contribution-months.md)); the contributor pool split by the square root of each remaining ceiling, which retires `p` and its burn ([ADR 2026-12-15](decisions/2026-12-15_split-by-square-root-of-remaining-ceiling.md)); one time-based system for everyone, no royalty ([ADR 2026-12-15](decisions/2026-12-15_one-time-based-system-no-royalty.md)); forbidden features for every contribution row, no internal market, no offshore wrapper ([ADR 2026-12-15](decisions/2026-12-15_forbidden-features-no-market-no-offshore.md)); nested mint budgets, now in contribution-months ([ADR 2026-09-08](decisions/2026-09-08_nested-mint-budgets.md)); project-as-contractor cash path ([ADR 2026-09-09](decisions/2026-09-09_project-as-contractor.md)); the mission as a binding constraint ([ADR 2026-09-14](decisions/2026-09-14_refaqt-mission-design-constraint.md)). **Proposed:** two bases for the multiple ([ADR 2026-09-14](decisions/2026-09-14_two-bases-10x-off-effort.md)); exit / death / disallowance contract defaults ([ADR 2026-09-14](decisions/2026-09-14_exit-death-and-disallowance-defaults.md)); the option-2 cap as one row per contributor, replacing lots ([ADR 2026-09-14](decisions/2026-09-14_simplified-cap-one-row.md)); the investor leg as a capped participating bond ([ADR 2026-09-14](decisions/2026-09-14_investor-leg-capped-participating-bond.md)); hardware for experiments funded by that bond, then lent by the company ([ADR 2026-09-14](decisions/2026-09-14_hardware-via-bond-and-loan.md)); votes off the reward — √-count vote-only shares, veto share, asset lock, no *sociale onderneming* recognition ([ADR 2026-09-15](decisions/2026-09-15_votes-off-the-reward.md)). How decisions are made day to day (circles, consent, escalation, hour acceptance): [governance.md](governance.md).

**Adoption constraint.** For a natural person option 2 lands near 63% combined levies, through a BV near 34%; the design effectively requires every contributor to run a company. Product finding, not a tax error — [path map](../token-system-design/README.md#adoption-constraint).

Stack is not chosen yet. Default is an off-chain ledger.

## Repository layout

| Path | Role |
| --- | --- |
| `.agents/` | Shared agent rules and skills (`refaqt/refaqt-agents` submodule) |
| `doqs/` | Documentation tooling (`refaqt/doqs` submodule) |
| `.agents-local/` | Repo-specific agent rules and skills |
| `docs/` | Living documentation (this overview, mission, ADRs, log, mistakes) |
| `docs/mission.md` | Refaqt mission (binding constraint on token/legal design) |
| `docs/governance.md` | Operating model: circles, consent, escalation ladder, decision rights, hour acceptance |
| `token-system-design/README.md` | Path map: every token system, its status, its entry document |
| `token-system-design/analysis/` | Belgian tax / company-law analysis; DVB questions |
| `token-system-design/paths/<path>/` | One folder per token system (live, viable, open) |
| `token-system-design/parked/`, `dead-ends/`, `spreadsheets/` | Parked packaging; rejected sketches; calculation sheets |
| `AGENTS.md` | Agent entry point |
