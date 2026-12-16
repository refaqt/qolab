# Glossary

Symbols and terms used across the design notes. Where two notes use the same letter for different objects, this page says so.

## Ledger (option 2)

Since 2026-12-15 effort is counted in contribution-months and the pool is split by `√rem`; `c`, `p`, the mint curve and the burn are retired ([ADR contribution-months](../docs/decisions/2026-12-15_effort-in-contribution-months.md), [ADR √ split](../docs/decisions/2026-12-15_split-by-square-root-of-remaining-ceiling.md)). Their rows below stay for reading older notes.

| Symbol | Meaning | Not |
| --- | --- | --- |
| `μ` (contribution-months) | `months × φ`, accepted per quarter; a one-off task gets an agreed size in months. The one input per person. | Hours; a size derived from euros |
| `φ` (part-time factor) | 1.0 / 0.75 / 0.5 / 0.25 / 0.1, declared per quarter, accepted by a circle without the contributor. | A precise hour count |
| monthly band | A rate-card line per full-time month, frozen at join / accept. | A live market rate |
| hours | **Retired 2026-12-15** as the input. Was the one input per accepted item. | |
| `c` | **Retired 2026-12-15.** Was contribution points, `c = hours × 100`. The governance leg now uses contribution-months. | A wage |
| `p` | **Retired 2026-12-15.** Was non-transferable weights minted on `p = c0 · c^k` that split `P_t`. | A euro claim |
| `k` (mint) | **Retired 2026-12-15** with the mint curve. | The fee-cap multiple below |
| `f`, `E` | Documented effort: accepted contribution-months × the **frozen monthly band**. The base of the invoice **ceiling** at cash-out. (Before 2026-12-15: hours × an hourly band.) | An unissued invoice; “fees he would normally have invoiced”; the letter `f` is **not** fees paid |
| `e_i(n)`, `E_i(n)` | Documented effort accepted in year `n` (a flow), and its cumulative total. | A payment |
| `a_i(n)`, `A_i(n)` | Allocation in vintage `n` (= `alloc_i`, counted whether or not invoiced) and its cumulative total. | Cash only; a forfeited slice counts too |
| `U_i(n)` | **Unrecovered effort:** `max(0, E_i(n−1) − A_i(n))`. The part of the documented work that is still at risk. The base the opening multiplies. | A principal; a debt |
| `O_i(n)` | Accumulated opening: `min(O_i(n−1) + r · U_i(n), (k−1) · E_i(n))`. | Accrued interest |
| band | A rate-card line (junior / senior / specialist, or a project rate) frozen at join / accept; since 2026-12-15 stated per full-time month. | A live market rate |
| lot `L` | **Retired for option 2** since [ADR 2026-09-14 one-row cap](../docs/decisions/2026-09-14_simplified-cap-one-row.md). The cap is one row per contributor. The term survives only in the [parked vintage note](parked/vintage-pools.md). | The live option-2 cap |
| `f_j` | The project entity's row: admitted contribution-months × the project band. Inside the project the subpool is split by `√` of each person's remaining project ceiling. (`p_j`, `c_j` retired 2026-12-15.) | A claim of the project's people on parent `P_t` |
| `A_{t,j}`, `B_{t,j}` | Contribution-months the parent admits to project `j`'s row per period (was: points / mint budget). | A euro valuation of the project |

## Pool and payout (option 2)

| Symbol | Meaning |
| --- | --- |
| `P_t` | This year’s budget: `min(policy % of profit or EBITDA, optional revenue cap, cash after reserves)`. A **flow**, set under bound discretion. May be zero. Where an investor leg exists it is **split first** into `P^C_t` and `P^I_t` by `θ`, and only `P^C_t` is split by `√rem`. |
| vintage | The year-`t` pool and its one split / invoice round. |
| `gross_i` | `P^C_t · √rem_i / Σ √rem` over rows with `rem > 0`; what a row cannot absorb is split again by the same rule (`P_t` where there is no investor leg). |
| `rem_i` | Remaining **opened** cap before this vintage’s allocation: `max(0, cap_i − A_i)`. The one number a contributor needs. |
| `alloc_i` | `min(gross_i, max(0, rem_i))`. Assigned whether or not invoiced. Uninvoiced slices forfeit to operating reserves. |
| opened cap | `cap_i(n) = E_i(n) + O_i(n)`, one row per contributor. Work opens only after it has survived one full vintage unpaid; opening stops on its own when `U = 0`; `cap ≤ k · E` for life. |
| `k` (cap) | Lifetime multiple lid on the row, GA/board policy. Under the [two-bases ADR](../docs/decisions/2026-09-14_two-bases-10x-off-effort.md) the default for time-based work is at or near 1×. Not a return. Without it the ceiling is unbounded. |
| `r` | Cap-opening parameter per unpaid year. It multiplies **unrecovered effort** `U`, never a balance: `O += r · U`, linear, not compound. Not interest, not a yield, never published as one — the argument is in the [spec §5.2](paths/option-2-contingent-fee/README.md). |
| burn | **Retired 2026-12-15.** Was `p_i ← p_i · (rem_i − alloc_i) / rem_i`. A paid-off row now has weight `√0 = 0` by itself. |
| freeze | Opening stops because `U = 0`, not because a separate rule fired. Not “only 1× ever”; not forfeiture of opened headroom. |
| sunset `T` | Optional bound on **duration**: after `T` years the opening stops (`O` frozen) while `rem` stays invoiceable. Under one row there is no lot to lapse. The lid `k` bounds the amount. DVB **(g)**. |
| default-in | Everyone eligible is allocated; opting out forfeits the slice, which still counts against the row. |

## Investor leg (capped participating bond)

The [capped-participating-bond path](paths/capped-participating-bond/README.md). Deliberately **not** the same letters as the contributor row, because the two instruments must never be described by one parameter ([2026-09-14 mistake](../docs/mistakes/2026-09-14_second-instrument-publishes-the-comparable.md)).

| Symbol | Meaning | Not |
| --- | --- | --- |
| `I_i(n)` | **Cumulative** principal advanced by holder `i` up to and including year `n`. Cash only; never issued for work. Mirrors `E_i(n)` | An amount set by hours, `c`, `p`, or the contribution ledger; title to a machine |
| `ΔI_i(n)` | The year's advance, a flow. Mirrors `e_i(n)` | |
| `U^I_i(n)` | **Principal still outstanding** — the base the uplift accrues on. An amortising balance | **Not the contributor's `U`.** Contributor `U` is *unrecovered effort* and falls to zero when the work has been paid for; `U^I` falls as principal is repaid and drives no freeze |
| `O^I_i(n)` | Accrued but **unpaid** uplift. Reduced proportionally by every payment | |
| `Ocum^I_i(n)` | Uplift **ever accrued**, never reduced by a payment. What the lid binds | A balance; a receivable |
| `rem^I_i(n)` | `U^I_i(n) + O^I_i(n)` — the one number a holder needs | **Not `S`.** `S` stays retired on the rejected 2026-09-07 euro-par burn sketch |
| `d_i(n)`, `D_i(n)` | Paid on the instrument in year `n`, and cumulative. Covers **principal and uplift together**, so `D = I + Ocum^I` at close-out | A dividend; the instrument is debt |
| `r_I` | Accrual factor per year on outstanding principal. Simple, not compound | `r`. Same value is allowed; the same **name** is not, and the two never appear in one document |
| `k_I` | Lifetime lid: `D ≤ k_I · I`. GA policy, and rate-capped in practice by art. 55 WIB 92 because the uplift is deducted | `k`; a target; a promised multiple |
| freeze | **Does not exist on this leg.** Work stops being at risk once it has been paid for; money stays at risk while it is still in the company | The lid, which does exist. The two are different objects — [path note §3.1](paths/capped-participating-bond/README.md) |
| close-out | `d = rem^I` sets the haircut to zero and ends the position. A de-minimis threshold pays out the tail rather than amortising asymptotically | |
| loan for use | The CV owns equipment and lends it for an accepted experiment. Separate from the bond: the bond is money lent **to** the CV; the tool is a machine lent **by** the CV. Dutch wording is counsel's (*bruikleen*). [path note §8.1](paths/capped-participating-bond/README.md#81-hardware-for-experiments) | A hardware-bond class; an in-kind subscription; reimbursement from `P^C_t` |

## Two-leg waterfall

| Symbol | Meaning |
| --- | --- |
| `θ(n)` | Contributors' share of the year's outflow: `Σ rem^C_i(n) / ( Σ rem^C_i(n) + Σ rem^I_i(n) )`. **Formulaic, not discretionary** — the board decides how much is distributed, nobody votes on the split |
| `P^C_t`, `P^I_t` | The two legs of `P_t`: `θ · P_t` to contributors, `(1 − θ) · P_t` to holders. `P_t` itself keeps its existing waterfall, computed before either leg |
| `rem^C` | `rem_i` of the option-2 row, written with a superscript where both legs appear in one formula |
| carry ledger | The running record of deviation between the paid split and `θ`, corrected in the following year. Deviation arises only where a leg is cap-constrained |
| within-leg re-pass | Unabsorbed allocation is redistributed **inside** a leg, never across legs — `θ` has already priced the relative remaining claims, so cross-leg spill double-counts |

## Governance leg

The [governance-voting path](paths/governance-voting/README.md). Nothing here is a claim on `P_t`; nothing here is minted from `p`.

| Symbol | Meaning | Not |
| --- | --- | --- |
| `V_i(n)` | Decayed stock of accepted contribution: `V_i(n+1) = (1 − δ) · V_i(n) + c_i(n)`. Sets the share entitlement only | A claim on `P_t`; a weight in the fee split; a euro amount |
| `δ` | Yearly decay of `V` (the share of `V` that drops off). GA parameter, 0.25 at the start | A return; the option-2 `r` |
| `N_i(n)` | Governance shares member `i` may hold: `max(1, ⌊√(V_i / 1000)⌋)`. One share, one vote | A profit share; a count minted from `p` |
| governance share | Vote-only share at €1, non-transferable, no dividend, returned at €1. One class | The reward; a labour-quota share |
| `s_i^l`, `S_l`, `G_l` | Shares member `i` puts on proposal `l`; total on `l`; share of the budget `S_l / Σ S_l` | Quadratic funding (`(Σ√)²`) or quadratic voting; nothing is spent |
| `cap(N)` | Vote cap per member: `max(10%, k / N)` of votes present, `k = 2` at the start | A recognition condition |
| class G share | One veto share held by a foundation or non-profit; approval required on reserved matters; no dividend, €1 at liquidation | A golden share with economic rights |
| asset lock | Statutory rules: no dividend on the governance share, *scheidingsaandeel* at paid-in, no capital reduction to members, liquidation surplus to a like-purpose entity, IP proceeds stay locked; entrenched by class G | Recognition as *sociale onderneming* (not sought) |
| mission lock | The *doel* in the statutes plus "designs stay open under CERN-OHL" | A tax box |

## Three objects that get confused

| Object | What it is | Used? |
| --- | --- | --- |
| **Unit FX** | A conversion rate in euros per token, the same for every outstanding token at a date (`w = dc/dp`, `v = pool / N`, 1 `p` = €1, `S − €`). | **Never.** It prices the mint (tax at grant). |
| **Effort ceiling** | `pay ≤` opened cap on documented effort. Independent of how many `p` the work minted. | Yes (option 2). Arm’s-length brake: art. 53, 10° WIB 92 for the excess, art. 49 for the conditions. |
| **Ex-post return** | Cash actually received ÷ effort, after the fact. | Always exists. Never a target, never published. |

## Other paths

| Term | Meaning |
| --- | --- |
| Cred | A value-based allocation key (SourceCred-style graph score), not hours. Governance of the split, not a tax box. |
| Q (euro-par) | `1 Q = €1` coupon minted from a pool, Cred-weighted, redeemed by invoice or self-billing. Accepts priced consideration. [scoped-royalty path](paths/scoped-royalty-cred-q/README.md). |
| access token | A **different** object sketched under the same letter Q: a ticket to place supplier orders, no par. [q-supplier-access](paths/q-supplier-access/README.md). Must be renamed before any spec draft. |
| scoped royalty | A royalty on the products that embody the contribution, not on all Refaqt revenue. The base on which a large multiple is an ordinary outcome. |
| structure A | Two instruments: option-2 fee for labour beside cash-subscribed shares (count not `f(p)`) for residual upside. DVB **(q)**. |
| option 1 | Dividend box: after-tax profit, GA distribution, 30% RV (18% VVPRbis if eligible), not deductible, no VAT. Needs a share whose count does not track work. |
| option 2 | Fee box: professional service / royalty, deductible for the CV, VAT 21%, PIT + social or BV VenB. The box for anything allocated by contribution. |
| `S` | Weight in the rejected 2026-09-07 sketch that burned at euro par. Dead-end, and the letter stays retired — the investor leg's remaining amount is `rem^I`, never `rem_S`. |
| `w`, `v` | Rejected euro rates: withdrawal rate `dc/dp` and payout-time `pool / N`. |

## Belgian references used most

| Reference | Role in the design |
| --- | --- |
| art. 49 WIB 92 | Conditions of deductibility (incurred to obtain or retain taxable income, justified). |
| art. 53, 10° WIB 92 | Excess test: costs that unreasonably exceed professional needs. Burden on the administration; partial rejection only. |
| art. 26 WIB 92 | Abnormal or benevolent advantage; §1 carve-out where the Belgian recipient is taxed on it — largely neutral here. |
| art. 206/3 §1 WIB 92 | No offset of losses, DBI, innovation deduction against a supplement carrying a tax increase ≥ 10%. |
| art. 344 §1 WIB 92 | General anti-abuse rule. DVB **(q)**, and **(t)** for the coupled waterfall. |
| art. 55 WIB 92 | Interest deductible only up to market rate. The test that rate-caps `k_I` once the uplift is deducted. DVB **(u)**. |
| art. 18, 4° WIB 92 | Interest requalified into dividends above market rate, for interest to directors / shareholders. DVB **(u)**. |
| art. 198 §1, 11° WIB 92 | Thin capitalisation (5:1) on interest to certain related parties. DVB **(u)**. |
| art. 44 §3, 5° WBTW | Interest is VAT-exempt, unlike the 21% on a contributor fee. Keeps `P_t` VAT-exclusive on both legs. |
| art. 18 / 269 WIB 92 | Dividend definition; VVPRbis conditions. |
| arts. 22, 22bis, 26 WBTW | VAT taxable event, chargeability backstop, taxable amount. |
| art. 1:8, 6:8, 6:19, 6:39, 6:110, 6:121–6:122 WVV | Inbreng in nijverheid; CV reports; CV securities (art. 6:19 also permits **bonds**, the investor leg's instrument); issuance only for inbreng; *uittreding van rechtswege*. |
| arts. 7:170 ff. WVV | Bondholders' meeting — the **NV** machinery, cited as the model for binding dissenting holders by qualified majority. Whether it reaches a CV bond issue is an unverified counsel item. |
| Wet 3 juli 2005 | Volunteer law — a poor fit for a profit-distributing CV. |
| Arbeidsrelatiewet | Subordination test (contractor vs employee). |
