# DVB questions (a)–(u)

Catalog of questions to put to the **Dienst Voorafgaande Beslissingen** (and counsel / accountant) before anyone is promised QOLAB credits or paid under them. This is **design input**, not a ruling and not a substitute for a filing.

Numbering is stable. **(a)–(d)** are the core option-2 box. **(e)–(h)** were written for parked vintage packaging; they still apply wherever the live spec uses a yearly `P_t`, default-in, forfeiture, or a time-opened cap. **(i)–(j)** bind the next option-2 pass. **(k)–(o)** are nested sub-projects. **(p)** is the 2026-09-10 opening path (`k = 10`, lots, first-year 1×) — a **fallback** since [ADR 2026-09-14 two bases (Proposed)](../../docs/decisions/2026-09-14_two-bases-10x-off-effort.md). **(q)** is the general anti-abuse rule on a two-instrument split. **(r)** is exit / death / succession of an unpaid opened cap. **(s)** is the scoped royalty on the [Cred/Q path](../paths/scoped-royalty-cred-q/README.md). Counsel-only items are listed at the end.

**Since 2026-12-15:** effort is counted in contribution-months and the pool is split by the square root of each remaining ceiling; there is no `p` ([log](../../docs/log/2026-12-15_months-sqrt-split-and-risk-in-the-rising-ceiling.md)). **(i)** and **(j)** lapse with `p`. Read **(k)–(n)** with contribution-months admitted to the project entity's row in place of root `p`. **(s)** is not filed: the scoped royalty is not pursued. The forbidden-features list on the [path map](../README.md#forbidden-features-every-contribution-row) goes into the filing as facts.

**Working hypothesis until a ruling:** VAT and professional income attach at **invoice**, not at mint; cash-out is an option-2 **success fee**, not a dividend; `p` is a dimensionless weight; the effort cap is an invoice ceiling, not a unit FX (`€/p`). Substance beats labels.

**Which article does what** (corrected 2026-09-10 — [review log](../../docs/log/2026-09-10_arms-length-10x-and-repo-review.md)). Earlier notes cite **art. 49 WIB 92** for “not excessive.” Art. 49 sets the **conditions** of deductibility (incurred in the period to obtain or retain taxable income, and justified). The **excess** test is **art. 53, 10° WIB 92** (*kosten in zover zij op onredelijke wijze de beroepsbehoeften overtreffen*): burden of proof on the administration, **partial** rejection only, no review of opportuneness. **Art. 26 WIB 92** (abnormal or benevolent advantage) has an express carve-out where the advantage **is taken into account in determining the taxable income of the Belgian recipient** — so it is largely neutral for a contributor or contributor BV that invoices and is taxed; art. 26 §2 targets related foreign / privileged-regime recipients. Quantum risk therefore runs through **art. 53, 10°** and through **requalification**, not through art. 26.

**What a ruling can and cannot settle.** The DVB rules on the **legal treatment** of a described transaction and issues decisions for **at most five years**, binding only while the stated conditions hold and the facts were completely and correctly described; the KB of 17 January 2003 already excludes tax rates and the calculation of tax. Expect the **box** ((a)–(e)) to be confirmable and the **quantum** (`k`) to come back as a *condition* (“provided the remuneration is at arm’s length”) rather than a confirmation. Prefiling is informal and non-binding; a negative signal there normally ends as *zonder gevolg* and the request is amended or dropped. A formal negative decision cannot be appealed, only refiled in modified form before the transaction is executed. **There is no mechanism by which the DVB orders a cap of 3× or any other multiple.**

Companion analysis: [belgian-tax-and-company-law.md](belgian-tax-and-company-law.md), the [option-2 spec](../paths/option-2-contingent-fee/README.md) and its [annex terms](../paths/option-2-contingent-fee/annex-terms.md), [vintage-pools.md](../parked/vintage-pools.md), [p-burn-remaining-cap.md](../paths/option-2-contingent-fee/p-burn-remaining-cap.md), [nested-mint-budgets.md](../paths/option-2-contingent-fee/nested-mint-budgets.md). Path map: [README.md](../README.md). Session that restated the live opening path: [docs/log/2026-09-10_pt-distribution-and-cap-opening.md](../../docs/log/2026-09-10_pt-distribution-and-cap-opening.md).

---

## Index

| Item | One-line question | Live? |
| --- | --- | --- |
| **(a)** | Is mint of non-transferable `p` a taxable event? | Yes |
| **(b)** | Is cash-out a fee/royalty or a dividend? | Yes |
| **(c)** | When is VAT due (mint, work performed, or invoice)? | Yes |
| **(d)** | Contractor vs employee / RSZ (arbeidsrelatie)? | Yes |
| **(e)** | Same-year deduction of a default-in `P_t` allocation? | Yes if yearly pool |
| **(f)** | Forfeiture of uninvoiced / opt-out slices (and haircut of `p`)? | Yes |
| **(g)** | Opened cap vs sunset as the lifetime bound? | If sunset is used |
| **(h)** | Time-opened cap vs interest / receivable? Plus the accounting treatment | Yes |
| **(i)** | Effort cap vs implied `€/p` at grant? | Yes |
| **(j)** | Proportional `p` burn vs remaining consideration? | Yes |
| **(k)** | Taxable event at local accept, first root `p`, or invoice (nested)? | If nested |
| **(l)** | Is local `p_j` a non-claim on parent `P_t`? | If nested |
| **(m)** | Parent mint budgets vs implied euro value of the project? | If nested |
| **(n)** | Fee-cap clock on `f_j` from first root `p`, not unofficial years? | If nested |
| **(o)** | Project entity invoices `P_t`; people invoice the subpool? | If nested |
| **(p)** | `k = 10` after ~10 unpaid years, 1× in year 1, lots: still a fee? | Fallback only |
| **(q)** | Art. 344 §1 abuse on splitting labour (fee) from residual upside (shares)? | If two instruments |
| **(r)** | Exit / death / succession: is a lapse of an unpaid opened cap a taxable event? | Yes |
| **(s)** | Scoped royalty (Cred-allocated, on products embodying the contribution): deductible fee at arm's length without an hours comparable? | If the Cred/Q path is pursued |
| **(t)** | Art. 344 §1 abuse where one formula **couples** the fee leg and the capital leg of the same pool? | If an investor leg exists |
| **(u)** | Capped participating bond: deductible uplift at arm's length, still debt, with contingent repayment? | If an investor leg exists |

---

## (a) No taxable event at mint

**Question.** Does logging hours, minting contribution points `c`, and minting non-transferable weights `p = c0 · c^k` create Belgian income tax or VAT **at grant**, or only later when an invoice exists?

**Why it exists.** Belgian practice on tokens, warrants and benefits looks at **vesting + ability to dispose**, not at later conversion into cash. VAT (WBTW arts. 22, 26; VAT Directive art. 73) taxes everything received **or to be received**, including non-cash, at value, if there is a direct link (Tolsma, C-16/93). A published euro rate on `p` (`w = dc/dp`, `v = pool / N`, 1 `p` = €1) is the failure mode: then mint looks like consideration **now**.

**Case to file.** Off-chain ledger; `p` non-transferable except treasury / death / successor vehicle of the same beneficial owner; no peer market; no euro quote of `dc/dp`; no dashboard of remaining euros per `p`; pool `P_t` may be zero; contract says compensation is a contingent success fee **if** a pool exists.

**Working hypothesis.** A mere hope (no pool, no claim, no market) can stay untaxed at mint. That is **not** a guarantee. Logging `f` (hours × frozen band) as a **reference ceiling** must not read as an unissued invoice (see **(h)** and **(i)**).

**Ask DVB.** Confirm no PIT/VAT at mint of `c`/`p`/`f` under those facts. If they disagree, ask **which** fact creates the event (the points, the weights, or the euro ceiling).

---

## (b) Cash-out: fee vs dividend

**Question.** When the contributor invoices `a_i` from `P_t`, is that a **professional fee / royalty** (option 2: deductible for the CV, VAT 21%, PIT/social or BV VenB) or a **dividend** (option 1: after-tax profit, WVV tests, 30% roerende voorheffing, not deductible, no VAT on a genuine distribution)?

**Why it exists.** You cannot have both “not a dividend” and “not a fee.” Renaming does not help. Allocation by **contribution points** is the smoking gun that the cause is **labour**, not a return on a small membership share. A normal CV that pays those people from surplus is not volunteer work (Wet 3 juli 2005). VVPRbis does not apply to work-minted “profit certificates.”

**Case to file.** Option 2 wrapper: dienstenovereenkomst + IP/CLA + QOLAB annex; `P_t = min(policy % of profit or EBITDA, optional revenue cap, cash after reserves)`; GA/board **shall** open that pool when the waterfall is positive **unless** solvency forbids (bound discretion); named persons then have a payable; invoice same fiscal year; leftover to **operating reserves**, not a certificate pot; membership share is **separate** and does not set the payout.

**Tightrope.**

| Too automatic | Too discretionary |
| --- | --- |
| “`P_t` **is** x% of profit every year, split by `p`.” Looks like a **right on surplus** → dividend facts, or an unconditional debt (grant-time / receivable). | “We pay if we feel like it.” No certain liability → cannot provision → VenB first; later payment may be after-tax or another year. |

**Working hypothesis.** Points-minted `p` is a **fee story**. Option 1 is the weaker characterisation. A mix (FPS treat the excess as hidden profit distribution) is the worst case: deduction denied, WHT and/or PIT, VAT may still be claimed, increases.

**Ask DVB.** Characterise `a_i` as a contractual success fee. Confirm it is **not** a distribution on capital, including if the CV is or becomes a social enterprise. Ask what would flip it (automatic %, membership as the key, ROI language, unbounded claim on all future surplus).

---

## (c) VAT time of supply

**Question.** If option 2 holds, is VAT due (i) when work is performed, (ii) when `p` or `f` is logged, or (iii) when the success-fee invoice is issued because `P_t` crystallised?

**Why it exists.** Art. 22 WBTW: a service is taxable when performed. Art. 26: taxable amount includes what is to be received. A **genuine** contingent fee can wait until the fee exists. An arrangement that is **in substance this year’s hours × rate, billed in December** is a delayed ordinary invoice → VAT as the work was done.

**Case to file.** Contract: no hourly invoice; `f` is quoted effort for a **ceiling**; pay only if a pool exists; pool specified **VAT-exclusive**. Some years `P_t` can be zero. Same-year invoice when a vintage **does** run (needed for **(e)**).

**The backstop to argue against (art. 22bis WBTW).** For a B2B service, VAT is chargeable when the invoice is issued **and in any case on the fifteenth day of the month following the month in which the art. 22 taxable event occurred**, if no invoice was issued before that date. “We invoice when `P_t` exists” therefore defers nothing **by itself**. The defence must be that the **service is not yet completed** (continuous / staged supply) or that the **consideration is genuinely conditional and undetermined**, so no chargeable amount exists yet — the line supported by CJEU *baumgarten sports & more* (C-548/17) on conditional successive payments. File it that way; do not let counsel find the backstop first.

**Working hypothesis.** VAT on the **invoice** in the year of `P_t` if contingency is real. `Y+1` record date does **not** move VAT to next year if FPS recharacterise as ordinary 2026 services. Rates are the same either way; **timing** changes.

**Ask DVB.** Time of supply for the success fee. Confirm logging `f` is not a supply. Confirm a year with `P_t = 0` creates no VAT.

---

## (d) RSZ / arbeidsrelatie

**Question.** Are QOLAB contributors **self-employed contractors** (or a BV) invoicing a success fee, or **employees** (loonbeschermingswet: salary in euro; tokens as benefit in kind; employer + employee RSZ + PIT)?

**Why it exists.** Arbeidsrelatiewet looks at **subordination** (time, place, tools, hierarchy, exclusivity), not at monthly vs yearly logging. Freelancers may invoice monthly. A timesheet plus a December payment of hours × band inside a CV that directs the work is classic wage, whatever the contract is called. Volunteer-member labour in a profit-distributing CV is a poor fit.

**Case to file.** Employees on euro payroll; QOLAB is not wages in kind. Contractors genuinely independent (other clients, no subordination). Monthly **internal** hours ledger is the input to `c` and `f`, not an employment contract.

**Working hypothesis.** Genuine freelance + one yearly success-fee invoice + monthly credits on an internal ledger can be option 2. Staff-like people must be on payroll. A monthly ledger does **not** by itself create employment; subordination does.

**Ask DVB / social counsel.** Confirm the contractor pattern. Ask where the line is if someone works near-full-time only for Refaqt.

---

## (e) Same-year deduction of a default-in vintage

**Question.** If the regulation allocates `a_i` by default and the person invoices in the **same fiscal year** as the profit that funded `P_t`, may the CV deduct that amount as a professional expense of **that** year (art. 49 WIB 92)?

**Why it exists.** Option 2 avoids stacked VenB **only** if the fee is a same-year deductible cost. If money sits as retained earnings and is paid later, Refaqt pays VenB first; later deduction may miss. Parked `Y+1` (work in `Y` invoices from `P_{Y+1}`) **hurts** this: 2026 profit may be taxed before the 2027 invoice. The 2026-09-10 discussion chose **work in `Y` can sit in `P_Y`** and **invoice in the same fiscal year** as `P_t`.

**Case to file.** Bound waterfall (see **(b)**); default-in; invoice deadline in year `t`; leftover to reserves. Illustrative numbers: €10,000 profit before the fee, €5,000 invoiced in year `t` → deduction in `t`.

**Working hypothesis.** Same-year invoice is the correct option-2 timing. It does **not** change the tax **rate** vs `Y+1`; it changes **when** the CV deducts. It also makes “mere hope until a future vintage” weaker for **this year’s** work (see **(c)**).

**Ask DVB.** Deductibility in year `t` of default-in allocations that are invoiced in year `t`. What if the invoice arrives after year-end but before the filing date?

---

## (f) Forfeiture of opt-out / uninvoiced slices

**Question.** If a person is defaulted-in, allocated `a_i`, and does **not** invoice by the deadline, that slice goes to **operating reserves** and nobody can claim it later. Must `p` (and remaining cap) still be reduced as if they had taken it? Is the forfeited amount income to the CV, a waived receivable, or never a payable?

**Why it exists.** If leftover of `P_t` recycled into a certificate pot, holders wait for a fatter `v` (idle pool). If uninvoiced slices **do not** haircut `p`, sitting out a thin year preserves weight for a fat year. If `Fr`/`O` are not reduced, skipping also **grows opening** (`O += Fr × r`).

**Worked case (haircut on allocation, not on cash).** Two people, equal `P = 100`, `cap = €5,000`. Year 1 `P_t = €2,000` → `a = €1,000` each. Alice invoices. Bob does not; €1,000 → reserves.

| | Bob’s `P` not burned | Both burned on `a` |
| --- | ---: | ---: |
| After year 1 | Alice 80, Bob **100** | Both 80 |
| Year 2 `P_t = €50,000` | Bob takes a larger share | Same weight |

**Working hypothesis.** Default-in plus forfeiture to reserves is required for the flow (not stock) model. Haircut `p` **and** apply `a_i` to remaining cap whether or not cash is paid. Tax characterisation of the forfeit (never a payable vs waived income) needs a ruling.

**Ask DVB.** Treatment at the CV and at the contributor. Confirm the haircut is not a taxable disposal of `p` at a euro par (see **(j)**).

---

## (g) Opened cap vs sunset as the bound

**Question.** If lots lapse after `T` vintages unpaid (sunset), is that the lifetime bound for tax, or is the **opened effort cap** the bound that matters? Does sunset create a forfeiture event?

**Why it exists.** Unlimited lifetime share of every future `P_t` is equity-like. A fat year inside `T` would still fill a **static** `k×` if opening were not time-gated. Sunset does not replace the opened cap.

**Case to file.** Only if the spec keeps a sunset `T` on top of the opened cap. The 2026-09-10 path uses lots + freeze + `k`; sunset is optional.

**Working hypothesis.** The invoice ceiling is the opened cap. Sunset is a second, contractual lapse, not a unit price.

**Ask DVB.** If sunset is in the regulation, whether lapse is a taxable event or simply no invoice. Under the one-row cap ([spec §5.1](../paths/option-2-contingent-fee/README.md)) there is no lot to lapse: a sunset stops the **opening** and leaves the remaining ceiling invoiceable, so the question is about the stop, not about a disposal.

---

## (h) Time-opened fee cap vs interest / receivable

**Question.** Opening extra cap while documented work is still unrecovered (`O += r · U`, `r` a parameter, only while `U > 0`) — is that **interest on a balance**, a **growing receivable**, or still only a **ceiling** on a future contingent invoice?

**Why it exists.** WBTW art. 26: taxable amount includes what is to be received. Booking `cap` as a CV liability or contributor receivable crystallises euros without cash. Describing `r` as interest invites roerende voorheffing on the `O` slice. Opening after the work has been paid at 1× is the rejected trailing coupon / gold rush and looks like interest on a repaid balance.

**Cases.**

| Construction | Interest / receivable optics |
| --- | --- |
| `r` as “yield”; dashboard “€X still owed”; book debt | Strong — avoid |
| Proportional paydown of remaining principle `F` and `O` like a loan | Strong — **discarded** 2026-09-09 |
| `O += Fr × 0.08` **per month** from month 1 (~2× at first `P_t`) | Strong yield path — not the filing version |
| `cap ← cap × (1 + r) + effort − paid`: one running number, compounding, no lid, no freeze | **Strongest of all** — it is literally the arithmetic of a loan; rejected [2026-09-14](../../docs/mistakes/2026-09-14_cap-as-balance-times-one-plus-r.md) |
| One row: `O += r · U` where `U` is documented effort already on the books at the start of the year and still unrecovered at its end; `cap ≤ k · E`; do not book a receivable; do not call `r` interest | Intended filing version ([spec §5](../paths/option-2-contingent-fee/README.md)) |

**Working hypothesis.** A ceiling is not consideration to be received while `P_t` may be zero. FPS look at substance, not the word “cap.” Four facts carry the argument, in this order: there is **no principal** (work was supplied, not money, so there is no sum whose use is being paid for); there is **no claim** (`P_t` may be zero and the row may lapse); the opening **stops when the work stops being at risk** (`U = 0`), which is what ties it to contingency rather than to the calendar; and it is **bounded** by `k`. The object multiplied matters: `r · U` prices unrecovered work, `cap × (1 + r)` prices money. Full argument: [spec §5.2](../paths/option-2-contingent-fee/README.md).

**Ask DVB.** Two things, not one.

1. The one-row cap with the one-round gate on new work, the automatic stop at `U = 0`, and the lid `k`: ceiling or interest / receivable? Confirm no income as `O` accrues.
2. **The accounting treatment, explicitly.** Is any provision, liability or financial charge required at the CV as `O` accrues, and is anything recognised at the contributor? This is where the characterisation is decided in practice: if a bookkeeper puts the ceiling on a balance sheet, the tax analysis follows the books whatever the annex says. Asking a question that might be lost here is cheaper than an auditor raising it in year six.

---

## (i) Effort fee cap vs implied `€/p` at grant

**Question.** Does `pay ≤` opened cap on documented effort `E` (hours × frozen band) imply a grant-time unit price `(k × E) / Δp`, so VAT/PIT attach at mint?

**Why it exists.** If that quotient were a unit FX (euros per token, the same for every outstanding `p` at a date), it would be the same class of fact as `w`, `v = P/N`, and 1 `p` = €1. The design claim: the cap is on the **invoice versus work**, not on minted `p`. Same work, different mint dates, same cap, different `Δp` — the quotient is not a property of `p`. A maximum is not value: if `P_t` is zero, nothing is owed. Static `k×` open on day one plus a forecasted fat pool looks more like ascertainable consideration of ~`k×E`.

**Working hypothesis.** An effort-tied fee cap is **not** a unit FX. Lead with the **ceiling** argument — a maximum is not consideration “to be received” while `P_t` may be zero — and use the non-uniformity of the quotient (same work, different mint dates, different `Δp`) as **support**, not as the case; an auditor can simply decline to be impressed by the algebra, and the `p` burn has since made remaining `p` linear in remaining opened cap ([p-burn-remaining-cap.md](../paths/option-2-contingent-fee/p-burn-remaining-cap.md)). Do **not** publish `(k × E) / Δp` or `rem / p`. Do not mint `p` from `f` (that reconstructs `w = df/dp` in €/`p`). Logging `f` is safe only as a **contractual ceiling document**, not “fees he would normally have invoiced.”

**Ask DVB.** Effort-tied cap vs implied `€/p` at grant. Cover uniform 100 points/hour (hours renamed, not €100/hour). Cover **`k = 10`** as still a fee bound (see **(p)**).

---

## (j) Proportional burn of `p` vs remaining consideration

**Question.** Each vintage: `alloc_i = min(P_t · p_i / Σ p, rem_i)`; `p_i ← p_i · (rem_i − alloc_i) / rem_i`; `rem_i = 0 ⇒ p_i = 0`. Operationally remaining `p` is **linear** in remaining opened cap. Is remaining `p` remaining **consideration**, or still a dimensionless weight plus an invoice ceiling?

**Why it exists.** Euro-par burns (`cash / w`, `v = P/N`, 1 `p` = €1, `S ← S − €`) price the mint. This fraction does not convert tokens at one rate for everyone; implied €/`p` is `rem_i / p_i`, which differs by person and mint date. It is still **stronger grant-time evidence** than never burning `p`. Do not publish `rem / p`. Do not book remaining `p` as remaining euros. Haircut on **`alloc_i`**, including forfeited slices.

**Working hypothesis.** The burn amortizes **weight** as the ceiling is consumed. It is not a unit FX. Accepted as design ([p-burn-remaining-cap.md](../paths/option-2-contingent-fee/p-burn-remaining-cap.md)); tax characterisation open.

**Ask DVB.** Remaining `p` after the fraction: still not a euro claim? Confirm the haircut is not a disposal at par.

---

## (k) Delayed root-`p` mint after unofficial nested work

**Question.** Sub-project `j` may log local hours/`c_j`/`p_j` before the parent admits any root `p`. Is there a taxable event at **local accept**, at **first `B_{t,j} > 0`** (parent mint budget spent; entity becomes a contractor on `P_t`), or still only at **invoice**?

**Why it exists.** Recognition is a more sensitive grant-time moment than ordinary mint: “we now believe this project.” Still a hope until `P_t` exists. Unofficial calendar time must not open the euro cap (**(n)**).

**Working hypothesis.** No tax until invoice, even at first root `p`, if there is no euro par and no receivable. First `B_{t,j} > 0` is the moment FPS might disagree.

**Ask DVB.** Three-point timeline: local accept / first root `p` / invoice.

---

## (l) Local `p_j` is not a claim on `P_t`

**Question.** Is `p_j` only a **split key for euros already in `j`’s subpool**, with no claim on parent `P_t`, or do holders of `p_j` have a right on the parent pool?

**Why it exists.** Direction A (distribute parent `p` to people inside `j`) was rejected. If `p_j` is treated as already “worth a share of Refaqt,” that is a priced claim at local mint.

**Working hypothesis.** Only **root** `p` (people or project entities) shares in `P_t`. `p_j` cannot invoice `P_t`.

**Ask DVB.** Confirm `p_j` is not a parent-pool right.

---

## (m) Parent mint budgets vs implied project value

**Question.** The parent chooses how many points to admit (`A_{t,j}` / `B_{t,j}`). Does that choice **imply a euro value** of the project (especially at a commercialisation vote), so tax attaches as if the project were valued?

**Why it exists.** Sizing `B_{t,j}` from a euro valuation of the project, or `c × €1`, is a published par. Admitted hours × **project band** → `Δf_j` is the intended cap object, not a valuation.

**Working hypothesis.** A point budget is a dilution gate, not a price, if it is not derived from euros.

**Ask DVB.** Mint budgets in points vs implied project value.

---

## (n) Fee-cap clock at first root `p`

**Question.** Does opening of `f_j` / remaining cap start at **local accept** (including unofficial years) or only at **first root-`p` eligibility** for the project?

**Why it exists.** A sale year plus years of “unpaid opening” on wilderness hours recreates a day-one lifetime multiple ([gold rush](../../docs/mistakes/2026-09-03_immediate-multiple-gold-rush.md)). Unofficial years do not open the euro cap.

**Working hypothesis.** Clock starts at first root `p`. Catch-up of backlog is an attested hour inventory, then a parent admit at the **project** rate.

**Ask DVB.** Confirm unofficial logging is not already opening a euro claim.

---

## (o) Project entity invoices `P_t`; people invoice the subpool

**Question.** May the **project** (as the contractor at parent level) invoice `P_t` into a euro subpool, with contributors invoicing **that subpool** (split by `p_j`, clipped by their own `f`), not parent `P_t`? What if the “entity” is a **database row** rather than a separate legal person?

**Why it exists.** Parent should not accept individual sub-project tasks or blend contributor rates into a lump. Two invoice hops have VAT and art. 49 consequences. A database label cannot be a VAT debtor; someone legal must invoice.

**Working hypothesis.** Design math: project-as-person at parent, people on the subpool. Implementation must name a legal invoicing party (CV, a BV, or the contributors on a disclosed split). Tax characterisation of the subpool as a mere cost centre vs a supply between entities is open.

**Ask DVB.** Project-entity invoice; contributor invoices to the subpool; what is required if there is no separate company for `j`.

---

## (p) `k = 10`, lots, first-year 1× — fee or equity-like return?

**Question.** Intended opening path after the 2026-09-10 discussion: **per lot**; **cap = 1× `E`** for the first 12 unpaid months; then open so that **~10 unpaid years → 10×**; freeze further opening when that lot’s `paid ≥ E` (already opened remainder stays payable); leftover `P_t` to reserves; option 2 invoice. Is that still a **bounded success fee on documented work**, or an **investment / profit right** (too close to unbounded residual equity, or to a 26%/year compound return on unpaid effort)?

**Why it exists.** `k = 3` in older examples was a conservative illustration, not a legal maximum. `k = 10` after a long dry period is a **startup-equity-shaped** upside. 8% **per month** from month 1 already gives ~2× at the first `P_t` and looks like a yield (**(h)**). An **uncapped** share of all future `P_t` is residual claimant ≈ shareholder, unlike a salesperson’s 10% of **their** subscriptions. A cap that is so high it never binds can be ignored as decoration → mix of option 1 and 2 (deduction denied on the excess, WHT, possible VAT still on the “fee” story).

**Path vs lid (illustrative, `cap / E`):**

| Unpaid years | 8%/month from month 1 | 1× for 1 year, then linear to 10× at year 10 | Convex `1 + 9 (t/10)^2` |
| ---: | ---: | ---: | ---: |
| 1 | 1.96 | 1.00 | 1.09 |
| 2 | 2.92 | 2.00 | 1.36 |
| 5 | 5.80 | 5.00 | 3.25 |
| 10 | 10 | 10 | 10 |

**Working hypothesis.** Lots + year-1 1× + freeze-after-1×-paid make 10× **defensible as a fee bound** for true long unpaid wait. They do **not** guarantee DVB blesses `k = 10`. Do not publish 10× or `r` as ROI or “beats ETFs.” ETF return is return on **cash already received**; the multiple is catch-up because cash was **not** received. If DVB trims `k`, the same machine still works.

**The argument to actually file (ex ante, not ex post).** Arm’s length is tested on the **bargain at the time it was struck**, not on the winning branch. A ceiling that pays 10× **only** where a lot waited ~10 years **fully unpaid**, and **0** in every branch where `P_t` never arrives, has an **expected value near 1×**. That is a no-cure-no-pay contingent fee, not a 26%/year yield. The pieces are already in the spec (`P_t` may be zero; lots lapse unpaid; freeze after 1× paid; no opening after repayment) — file them as one argument. It must be **evidenced**: real years with `P_t = 0`, real lots that lapsed unpaid, and a regulation that does not promise the multiple. Note the tension with **(e)**: the more reliably the pool pays every year, the weaker this gets.

**Status since 2026-09-14.** Under [ADR 2026-09-14 two bases (Proposed)](../../docs/decisions/2026-09-14_two-bases-10x-off-effort.md) option 2 targets ~1× on documented effort and the large upside moves to a scoped royalty (**(s)**) or cash shares (**(q)**). This item is filed only if that decision is not taken and a large `k` is kept on the effort base. Since [ADR 2026-09-14 one-row cap](../../docs/decisions/2026-09-14_simplified-cap-one-row.md) this fallback also needs the retired per-lot machinery back, so reviving it is two decisions (the packaging and the number), not one.

**Base of the ceiling is the real problem, not the number.** Writing the cap as `k × hours × frozen band` hands FPS the comparable (hours × rate), so every euro above 1× must be defended as a risk premium **on a wage-like benchmark**. A **royalty scoped to the products that embody the contribution** is compared against royalty rates instead, and a 10× lifetime return on the effort is then an ordinary outcome nobody computes. See the [review log](../../docs/log/2026-09-10_arms-length-10x-and-repo-review.md) §1.5 and the [Cred/Q path](../../docs/log/2026-09-10_cred-value-q-euro-par.md).

**If the multiple is later disallowed, the CV pays — not the contributor.** Under **art. 53, 10°** only the **excess** slice is rejected: Refaqt has already paid the cash **and** owes VenB on the add-back, while the contributor’s tax is unchanged (they invoiced, they are taxed either way). Worse, a *belastingverhoging* of 10% or more on that supplement blocks the offset of losses, DBI, innovation deduction and the other deductions listed in **art. 206/3 §1 WIB 92** against it — which matters for a cooperative carrying forward losses. The contributor only pays more if the payment is **requalified** (hidden dividend → 30% RV with the CV as debtor; or wage → RSZ + PIT), and that is driven by **shape** (membership as the key, points as the key, subordination), not by the size of `k`. Who bears a disallowance is now written: the **pool absorbs** it (Proposed default) — [annex-terms.md §C](../paths/option-2-contingent-fee/annex-terms.md), [ADR 2026-09-14 defaults](../../docs/decisions/2026-09-14_exit-death-and-disallowance-defaults.md).

**Ask DVB.** Together with **(h)** and **(i)**: whether this path is still option 2; whether `k = 10` is at arm’s length (**art. 53, 10°**, with art. 49 for the conditions) after a long **unpaid** wait; whether a lower multiple would be required for a short payback (already 1× in year 1 under this path); **and whether they will confirm a quantum at all** or only the characterisation. Ask explicitly what happens to **already-opened** cap if `k` is trimmed later — is the contract still enforceable, and is a clawback expected.

---

## (q) Art. 344 §1 — splitting labour and residual upside across two instruments

**Question.** If labour is paid as an option-2 contingent fee (credits `p`, effort cap, invoice) **beside** a residual 10×-shaped upside on **cash-subscribed shares**, can FPS invoke **art. 344 §1 WIB 92** (*fiscaal misbruik*) to treat the two together as one arrangement — a labour-quota profit right — and tax it accordingly?

**Why it exists.** The general anti-abuse rule is not in any earlier note in this repo. It is the natural attack on structure A from the [tokens-not-shares log](../../docs/log/2026-09-10_tokens-not-shares-avoid-revisor.md): the whole political motive for the two-instrument split is that contributors who work more should also get more of the residual. The moment the share allocation correlates with contribution — in the statutes, in a members’ agreement, in an MoU, or only in practice — the split into two legal boxes starts to look chosen for its tax result. That is the same family of fact as every [cheap-share](../dead-ends/cheap-share-route.md) rejection, one level up.

**Case to file.** The share class count is defensibly **not** `f(p)`: equal per contributing member, or a fixed statutory split against an investor class, with a **non-tax reason** for that shape that would hold even if the tax outcome were reversed. That reason includes Refaqt’s mission as written in the statutes (*doel* / *voorwerp*: local, on-demand manufacturing with less resource and energy use, and democratized access to tools — [docs/mission.md](../../docs/mission.md)), not only governance, one-member-one-vote, or admission policy. Credits never convert into shares. No document ties share count to hours, points, `p`, or a contribution ledger.

**Working hypothesis.** Two genuinely different bases (capital at risk vs documented work), each with its own non-tax rationale, is not abuse. A share count that tracks contribution is the labour quota with an extra step, and art. 344 §1 is how it gets unwound even where company law was respected.

**Ask DVB / counsel.** Whether the two-instrument split survives art. 344 §1 on the facts filed. Ask what correlation between contribution and share count is tolerated (eligibility gate vs quantum).

**Scope note (2026-09-14).** This item is about two instruments sitting **side by side**. Where the two legs are joined by a single split formula — as on the [capped-participating-bond path](../paths/capped-participating-bond/README.md), whose `θ` divides one pool between them — the coupling is a further fact and is asked separately as **(t)**. File (q) and (t) together whenever an investor leg exists.

---

## (r) Exit, death, succession — lapse of an unpaid opened cap

**Question.** A lot has opened cap that is not yet paid. The holder dies, transfers their activity to a successor vehicle of the same beneficial owner, leaves voluntarily, or is excluded. Is the continuation, freeze, or lapse of that cap a **taxable event** (a disposal or a waiver of a receivable) at the CV or at the holder / estate, or simply the absence of an invoice?

**Why it exists.** [ADR 2026-09-02](../../docs/decisions/2026-09-02_tax-aware-contribution-credits.md) allows transfer to treasury, on death, or to a successor vehicle, but the live machinery (`p`, lots, opened cap, freeze, burn) had no rule for the opened cap. That is both a contract gap and the same tax shape as **(g)**: if a lapse were a taxable disposal, the cap would have been a receivable all along.

**Case to file (Proposed default — [option-2 spec §8](../paths/option-2-contingent-fee/README.md#8-exit-death-succession-default-proposed), [annex-terms §D](../paths/option-2-contingent-fee/annex-terms.md)).** Death / successor vehicle: the lot continues as if the holder were present (estate or successor invoices) until exhausted or sunset. Voluntary exit: opening freezes at exit; the opened remainder stays invoiceable. Exclusion: the lot lapses to operating reserves and `p` retires. Same rules one level down for a subpool.

**Working hypothesis.** A ceiling that was never a receivable cannot be “waived”; a lapse is no invoice, not a disposal. Continuation by an estate or successor is the same contingent fee payable to a different creditor, not a new grant. Universal succession on a BV merger is not a transfer.

**Ask DVB.** Confirm no taxable event at freeze or lapse; confirm the estate / successor invoices under the same characterisation; whether exclusion-lapse is income to the CV.

---

## (s) Scoped royalty on the Cred/Q path

**Question.** If contributions of designs and outputs are paid as a **royalty scoped to the products that embody them**, allocated by a value score (Cred) rather than hours, with `1 Q = €1` minted from that product-scoped pool and invoiced (or self-billed) by the contributor BV, is that a **deductible fee / royalty at arm's length** (art. 49 conditions; art. 53, 10° for the excess) when the comparable is a royalty rate and there is no hours benchmark? What scoping and what rate cap does the DVB expect, versus an **uncapped** Cred share of **all** `P_t`?

**Why it exists.** [2026-09-10 review §1.5](../../docs/log/2026-09-10_arms-length-10x-and-repo-review.md): a ceiling written as `k × hours × frozen band` hands FPS the comparable, so a large multiple must be defended as a risk premium on a wage-like benchmark. A royalty on the products that use the contribution is compared against royalty rates, where a 10× lifetime return on the effort is an ordinary outcome. The path already accepts priced consideration at allocation ([scoped-royalty path](../paths/scoped-royalty-cred-q/README.md)); its named weakness — an uncapped share of all revenue is residual-claimant-shaped — is what scoping fixes.

**Case to file.** IP licence or *dienstenovereenkomst* + Cred annex; product → contribution mapping in the annex; pool = policy % of net sales of the products concerned after the solvency waterfall; `1 Q = €1`; invoice or self-billing; VAT and professional income / VenB at allocation; no peer market; Q cancelled on payment; time-based work stays on option 2 (two bases, never mixed on one instrument).

**Working hypothesis.** A product-scoped, rate-capped royalty allocated by an outcome-based key is an ordinary commercial contract. The arm's-length test is the royalty rate, not the hours. An uncapped share of all future `P_t` is the aggressive end and is not filed.

**Ask DVB.** Characterisation (fee / royalty / IP sale) and that it is not a dividend when the key is Cred; time of supply given the published par (art. 22, 22bis, 26 WBTW); deductibility under art. 49 with the scoped royalty as the arm's-length comparable; what correlation between Cred and hours would flip it back to a labour comparable.

---

## (t) Art. 344 §1 — one formula coupling the fee leg and the capital leg

**Question.** The yearly pool `P_t` is divided between a contributor fee leg and a capital leg by `θ = Σ rem^C / (Σ rem^C + Σ rem^I)`, and each leg is then allocated and capped on its own basis. Can FPS invoke **art. 344 §1 WIB 92** to treat the two legs as **one arrangement** — a single profit-sharing scheme split into a deductible box and a debt box — and tax it accordingly?

**Why it exists.** Item **(q)** was written for two instruments standing side by side, each with its own rationale. This is a stronger fact pattern against the taxpayer: the company itself states, in one formula, that the two legs share one pool and that what one leg may still be paid determines what the other receives this year. That is exactly the "chosen for its tax result" shape, one level up from the [cheap-share](../dead-ends/cheap-share-route.md) rejections — and here both legs are also **deductible**, so the coupling has an obvious fiscal effect to point at.

**Case to file.** The non-tax rationale is the shape of the whole structure, not of either leg: **both legs are capped, and the residual belongs to the company and its mission.** Once contributors have reached `k · E` and holders `k_I · I`, the entire pool stays with the CV — the [worked example §4.4](../paths/capped-participating-bond/README.md) shows it from year 8. That is a **steward-ownership** choice written into the *doel* / *voorwerp* (art. 6:1 WVV *coöperatief doel*, [mission.md](../../docs/mission.md)), and it holds if the tax outcome were reversed: it costs both constituencies their upside above the caps. Supporting facts: `θ` is formulaic and nobody votes on it; what a person may advance is never a function of hours, `c`, `p`, or the contribution ledger, and allocation of the fee leg is never a function of their advance; subscription is cash only, never netted against anything the CV owes; and credits never convert into bonds or shares.

**Working hypothesis.** Splitting one pool pro rata between two genuinely different claims — documented work at risk, and money at risk — by reference to what each may still be paid is a **waterfall**, not an abuse. A waterfall is the ordinary way a company with two classes of contingent claimant pays them. The abuse case appears only if the split, or either cap, tracks contribution on the capital side.

**Ask DVB / counsel.** Whether the coupled waterfall survives art. 344 §1 on the facts filed; whether the caps-plus-mission-residual rationale is accepted as a non-fiscal motive; and what, if anything, about the coupling would have to change for it not to be.

---

## (u) Capped participating bond — deductible uplift, and still debt

**Question.** An investor advances cash on a **subordinated, profit-participating bond** with **no fixed maturity**, repayable only out of the pool, non-transferable, carrying no vote. An uplift accrues at `r_I` per year on outstanding principal, payments reduce principal and accrued uplift in the same proportion, and everything ever paid on the instrument is capped at `k_I` times the amount advanced. Is the uplift a **deductible financial charge at arm's length** (art. 49 for the conditions; **art. 55 WIB 92** for the market-rate limit), and does the instrument remain **debt** rather than equity or a profit-sharing arrangement, given that repayment is contingent and may never happen?

**Why it exists.** The instrument was chosen because a per-investor cap cannot ride on a dividend — see [path note §1](../paths/capped-participating-bond/README.md). Choosing debt buys an exact split and a coherent booking instruction, and it buys two new exposures the share route did not have. It also inverts the argument in **(h)**: there, the defence is that there is **no principal**. Here there is, and the accrual is openly simple interest on a declining balance.

**Case to file.** Genuine cash at risk; subordination to all other creditors; no maturity; payment only out of a pool that may be zero; a holder who may be closed out having received less than they advanced; a lifetime lid. The uplift is an ordinary price for subordinated, unsecured, contingent capital, evidenced by a **documented comparable exercise** (what such a loan to a pre-revenue Belgian SME prices at) rather than by mirroring the contributor parameters. Principal is booked as a liability; the uplift is **not accrued** until the board opens the leg ([loan-regulations clauses 22–23](../paths/capped-participating-bond/loan-regulations.md)).

**Working hypothesis.** Contingent repayment is what buys `k_I > 1`: if repayment were mandatory the instrument would be an ordinary loan, the cap could only cover the uplift, and `k_I` would have to fall to a market interest rate. The lid is not the number that will be tested — a realistic payment path closes far below it — the **effective rate actually paid** is.

**Ask DVB / counsel.** Deductibility of the uplift under art. 49 and its ceiling under **art. 55**; whether **art. 18, 4° WIB 92** requalifies any part into a dividend where holders are also *bedrijfsleiders* or shareholders; **art. 198 §1, 11°** thin capitalisation; RV on the uplift and any exemption; whether contingent repayment plus the lid keeps the instrument debt for tax and for the annual accounts; and whether the non-accrual of the uplift before the board opens the leg is accepted.

---

## Counsel items (not numbered DVB items)

Questions the repo has not checked and that belong to counsel or an accountant rather than to a ruling request.

| Item | Why it matters | Where it came from |
| --- | --- | --- |
| Art. 6:1 WVV *coöperatief doel* / *voorwerp* of a CV whose main activity is rewarding contributor labour | The mission is the candidate non-tax rationale (**(q)**); counsel drafts the Dutch wording | [review §4.7](../../docs/log/2026-09-10_arms-length-10x-and-repo-review.md), [ADR 2026-09-14 mission](../../docs/decisions/2026-09-14_refaqt-mission-design-constraint.md) |
| Whether *werkende vennoot* case law is quoted at the right strength | Used in §3 of the analysis and against every labour-quota sketch | review §4.7 |
| Whether the DVB has published anything on contribution-token schemes | Sets expectations for prefiling | review §4.7 |
| Art. 6:19 WVV: QOLAB credits stay off the *effecten* registers and never convert into shares | Keeps the fee box | [tokens-not-shares](../../docs/log/2026-09-10_tokens-not-shares-avoid-revisor.md) |
| Leonine clause (art. 4:2 WVV; BV analogue 5:41) for any class with a bounded profit right | Cash-shares path | [2026-09-11 log](../../docs/log/2026-09-11_cheap-share-ab-classes-sunset.md) |
| *Uittreding van rechtswege* on loss of an “active contributor” *hoedanigheid* (arts. 6:121–6:122) and the distribution tests on paying the *scheidingsaandeel* | Cash-shares path mechanism | 2026-09-11 log |
| VVPRbis *voorkeurrecht* test between classes (art. 269 §2 WIB 92) | Cash-shares path | 2026-09-11 log |
| CV default on *volstorting*; whether a “€0 called” class is nijverheid anyway | Closes the startup-MoU variant | [startup-equity MoU](../../docs/log/2026-09-10_startup-equity-mou.md) |
| RV / RSZ allocation if a payment is requalified; whether the CV may pass RV on | Annex clause | [annex-terms §C](../paths/option-2-contingent-fee/annex-terms.md) |
| ~~Whether to seek *erkend als sociale onderneming* (art. 8:5 ~6% cap)~~ — **not sought** since [ADR 2026-09-15](../../docs/decisions/2026-09-15_votes-off-the-reward.md); the asset lock is statutory. NRC recognition is a separate, still undecided matter | Closed | [mission.md](../../docs/mission.md) |
| Provisioning a default-in allocation so VenB matches the fee year | Accountant | [2026-09-03 log](../../docs/log/2026-09-03_vintage-pools-idle-capital.md) |
| Holders'-meeting machinery for a **CV bond** under art. 6:19: availability, majorities, reserved matters, and whether **per-head** voting can be written into the issue conditions | Uniform terms with no individual veto depend on it; arts. 7:170 ff. are the NV model and are **unverified** for a CV | [capped-participating-bond §5.2](../paths/capped-participating-bond/README.md) |
| Enforceability of **majority amendment** where it reduces an existing entitlement, with future-accrual-only as the protection | Without clause 15 every holder vetoes their own terms; with it, the protection is what makes it stand up | [loan-regulations clauses 15–17](../paths/capped-participating-bond/loan-regulations.md) |
| ~~The article and permitted deviation for one member, one vote~~ — superseded: the GA votes **one share, one vote** on √-count governance shares, the WVV default, with a per-member cap ([ADR 2026-09-15](../../docs/decisions/2026-09-15_votes-off-the-reward.md)) | Closed | [governance-voting §1.4](../paths/governance-voting/README.md) |
| Governance leg: the **entitlement clause** (`N_i = max(1, ⌊√(V_i/1000)⌋)`) and which body issues shares within it without a statute change | Yearly subscription must be cheap | [governance-voting §4.3](../paths/governance-voting/README.md) |
| Governance leg: **automatic partial withdrawal** of shares above the entitlement at the cut-off (art. 6:120 WVV), the six-month withdrawal window, and the distribution tests on paying €1 per share | The only way share counts go down | [governance-voting §4.3](../paths/governance-voting/README.md) |
| Governance leg: the **vote-cap clause** `max(10%, k/N)` of votes present | Bounds veteran dominance; standard cooperative clause | [governance-voting §1.4](../paths/governance-voting/README.md) |
| Governance leg: **leonine minimum** on a vote-only share — is €1 back on withdrawal and at liquidation enough participation (art. 4:2 WVV)? | A share with neither profit nor liquidation right is void | [governance-voting §4.2](../paths/governance-voting/README.md) |
| Governance leg: the **class G veto share** held by a *stichting* or VZW, and the reserved-matters approval clause | Entrenchment of the mission and the locks | [governance-voting §5.1](../paths/governance-voting/README.md) |
| Governance leg: **asset-lock and liquidation-destination clauses** without *sociale onderneming* recognition; the mission lock incl. CERN-OHL | Non-tax rationale for **(q)** and **(t)** that holds if the tax outcome reversed | [governance-voting §5.2](../paths/governance-voting/README.md) |
| Governance leg: a **class ceiling** on votes (≤ 5% of votes present) if a financial share class is ever created; the WVV departure from one-share-one-vote for that class | Only if the cash-shares path is used | [governance-voting §4.1](../paths/governance-voting/README.md) |
| FSMA: *informatienota* or prospectus for a **bond offered beyond members** (Wet 11 juli 2018; €5,000,000 / 12 months), and any recognised-cooperative exemption | This is the first path that cannot stay member-only by design | [loan-regulations clause 24](../paths/capped-participating-bond/loan-regulations.md) |
| Accountant: principal booked as a liability while the **uplift is not accrued** until the board opens the leg | Mirror of clause 27 in the other direction; if the uplift is accrued the contingency is gone | [loan-regulations clauses 22–23](../paths/capped-participating-bond/loan-regulations.md) |
| **Winwinlening** as a wrapper for small Flemish lenders | Attractive, but it requires repayment at term, so it conflicts with contingent repayment and cannot carry `k_I` | [capped-participating-bond §7](../paths/capped-participating-bond/README.md) |
| Loan for use of company equipment after a bond subscription: benefit in kind if used privately; VAT on the purchase and on the loan; hire vs free loan; destruction | The hardware path must not put a machine's price on the labour row, and must not earmark a bond to a serial number | [capped-participating-bond §8.1](../paths/capped-participating-bond/README.md#81-hardware-for-experiments); [ADR 2026-09-14 hardware](../../docs/decisions/2026-09-14_hardware-via-bond-and-loan.md) |

---

## Related screens (not numbered DVB items)

| Topic | Safer pattern |
| --- | --- |
| MiCA | Off-chain, no technical peer transfer (Recital 17) |
| E-money | No euro unit / par |
| FSMA / prospectus | No ROI language; no offer of an investment to non-members. **Live from the moment an investor leg exists** — a bond is an investment instrument, and an offering document must disclose the return terms ([carve-out in the path map](../README.md)) |
| DAC8 | No public crypto rails |

---

## How to file

Put **draft contracts** (dienstenovereenkomst + QOLAB annex), the **waterfall** for `P_t`, and **worked numbers** (including a year with `P_t = 0` and a year that fills opened cap) in the ruling request. Ask **(a)–(d)**, **(e)–(f)**, **(h)–(j)**, and **(r)** on the live path; add **(g)** if sunset is in the spec; add **(k)–(o)** if nested projects are in scope; add **(q)** if a second, share-based instrument is in scope; add **(q)** together with **(t)** and **(u)** if an **investor leg** is in scope; add **(s)** if the scoped-royalty path is in scope; add **(p)** only if a large `k` is kept on the effort base (fallback B).

**File for the box, not for the number.** Start at **prefiling**. The gate before launch is **(a)–(d)**, not **(p)**: those are the expensive risks (tax at mint, dividend, wage, VAT timing) and they are the ones a ruling can actually close. Treat a decision that confirms the mechanism while leaving arm’s length as a condition as a **success**, not a failure — the residual exposure is then a partial disallowance at the CV under art. 53, 10°, which is the cheapest of the failure modes. Do not delay launch waiting for a confirmation of `k = 10` that the service is unlikely to give. Launching with **no ruling at all** is legally available; a cash reserve can cover that cheap disallowance on **open years**, not hidden-dividend or wage requalification, and FPS look-back is a rolling 3/4/7-year clock (RSZ 3/10) — [2026-09-14 log](../../docs/log/2026-09-14_no-ruling-reserve-and-lookback.md).

Until the ruling exists, do not promise a unit price, a target ROI, a pot that “will be worth more if you wait,” or a default `k×` on a short payback. Do not **offer** a bond, a rate, or a multiple to anyone: the investor leg is open, not accepted, and the FSMA question is unanswered.
