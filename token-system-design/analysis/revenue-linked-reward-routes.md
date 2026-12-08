# Revenue-linked rewards for contributed information and IP — Belgian legal routes

Date: 2026-12-08. Status: **survey, design input for a lawyer and a tax adviser**. Not legal or tax
advice, not a ruling.

## Question

Which ways does Belgian law allow a company to pay for contributed information or IP (code, text,
drawings, CAD, data, know-how, any copyrighted output) with a fee that:

- depends on the company's **revenue or profit**,
- does **not** depend on the work done, so it can be 10× or 100× the value of the effort,
- is set by an **algorithm**, with no hours recorded?

This survey starts from the law. It does not use earlier logs, decisions (ADRs), mistake notes or local
repository rules. Routes that the repository rejected before are judged again here.

## Fixed inputs

**Payer.** A private limited company (BV/SRL) **or** a cooperative (CV/SC). Every route says which.

**Recipient — two tracks.** Employees are out of scope.

- **Track 1:** a self-employed natural person (*zelfstandige*) who is paid in their own name.
- **Track 2:** a self-employed person who works through their own company, and that company is paid.

**Hard constraints.** A route qualifies only if it meets all five:

1. It works for **continuous** contributions: any number, at any time.
2. It needs **no company auditor (*bedrijfsrevisor*)** report.
3. It needs **no advance knowledge** of the contribution: no commitment, no plan, no valuation before the
   work exists, no promise that is checked later.
4. The only flow is: a contribution arrives → the algorithm sets its value → the contributor holds a
   right to a return linked to revenue or profit.
5. Hours are never recorded.

One **framework contract**, signed once when a person joins, is allowed. It fixes the terms and the
method. It does not fix the contributions.

**How the value is set.** An AI model reads every contribution and gives it a value. Members of the paying
company tune the model: each week several members compare hundreds of pairs of contributions ("how many
times is x worth more than y?"). Every member can propose improvements or flag a wrong value.

**Tax timing goal.** VAT and income tax should fall due when the right is **exchanged** (paid out or
redeemed), not when the contribution is made or the right is granted.

## Short answer

Five routes meet all hard constraints. One of them is clearly the strongest.

1. **A framework licence or assignment of IP with a running royalty** (copyright, software, database
   right, designs, know-how). The royalty is a share of a revenue (or profit) pool, split by the
   algorithm's values. This is the route Belgian copyright law itself expects: since 2022 authors have a
   statutory right to *appropriate and proportionate* remuneration. A high multiple of the effort value is
   normal for a royalty, because the comparable is a royalty rate, not an hourly rate. Paid as periodic
   settlements, VAT and income tax can attach to each **payout period**, which matches the timing goal.
   **Strongest route.**
2. **A contingent (success) fee for services**, a share of revenue or profit. Legal, but the comparable is
   a service fee, so a large multiple must be defended as a risk premium. VAT timing is less clean, because
   the service is finished when the contribution is made.
3. **A cooperative patronage refund (*ristorno*)** on top of route 1 or 2. CV only, members only. It pays
   out profit in proportion to each member's transactions with the CV — here, the algorithm's values.
4. **Director profit shares (*tantièmes*)**, only for contributors who are also directors. BV and CV.
5. **A partnership (*maatschap*)** per product or project, with contributions of industry and an agreed
   profit split. Legal and without an auditor, but the income is taxed when the partnership earns it, not
   at exchange, and admitting many partners is heavy.

Shares for contributed IP or work, profit certificates and unequal share classes fail the hard
constraints (auditor report, valuation before issue, or a plan). See "Excluded, and why".

## How to read each route

Each route gives: what it is · payer BV / CV · Track 1 / Track 2 · legal basis · link to revenue or
profit · why it is not tied to work · 10×–100× defensible? · VAT timing · income tax timing · payer
deduction · main risks · fit with the algorithm. A point marked **check** was not confirmed against a
primary source in this pass.

---

## A. Rights-based routes (the fee pays for a right)

### A1. Copyright licence or assignment with a running royalty

**What.** The framework contract licenses (or assigns) the copyright in every future contribution to the
company. In return the contributor gets a royalty: a share of a pool defined as a percentage of revenue
(or of profit), split across contributions by the algorithm's values.

**Payer.** BV and CV. No difference in company law: this is an ordinary contract.

**Legal basis.**

- Copyright is transferable and licensable by contract (Code of Economic Law, *WER*, art. XI.167 §1).
- **Future works:** an assignment of rights in future works is valid only for a **limited period** and
  only if the **types of works** are named (art. XI.167 §2 in the 1994 text; **check** current wording).
  So the framework contract needs a fixed (renewable) term and a list of work types (software, text,
  drawings, CAD, data…).
- **Proportionate remuneration:** every author who licenses or assigns has a right to *appropriate and
  proportionate* remuneration (art. XI.167/1, from the 2022 transposition of the EU copyright directive,
  in force 1 August 2022). Belgium did not exclude lump sums, but a revenue share is the textbook way to
  meet this rule.
- **Transparency:** the author has a right to regular information on exploitation and revenue (art.
  XI.167/2, **check** number). The algorithm's yearly report can be this information.
- **Contract adjustment ("bestseller" clause):** when the agreed pay is disproportionately low against
  later revenue, the author can claim more (art. XI.167/3 and XI.167/5 per FPS Economy; **check**).
  This rule pushes **toward** revenue-linked pay. It also means a cap on the royalty can be challenged by
  the author if the work becomes a big success.
- These rules are mandatory and apply to authors (natural persons). In Track 2 the author's own company
  must first hold the rights (written assignment from the person to their company), then licence them on.

**Link to revenue/profit.** Direct: royalty = pool × (value of contribution ÷ sum of values). The pool can
be scoped to the products that use the contributions, or to total revenue or profit.

**Not tied to work.** The royalty pays for the use of a right. Copyright law does not look at hours. The
algorithm's value is a measure of the work's worth, not of the effort.

**10×–100× defensible?** **Yes — best of all routes.** The comparable for the tax test is a royalty rate
for similar rights, not an hourly rate. A successful work earning 100× its effort cost is a normal royalty
outcome. The tax administration can only reject the part of a cost that *unreasonably exceeds business
needs* (art. 53, 10° WIB 92), and the burden is on the administration. A royalty rate in line with
market rates, scoped to the products that use the work, is the strongest defence. A pool on **total**
revenue (not scoped) is weaker, because unrelated revenue then flows to the contributor.

**VAT timing.** A licence with successive royalty payments is a service that gives rise to successive
settlements. Under the Belgian VAT Code the service is then treated as completed at the **end of each
period** to which a settlement relates (art. 22 WBTW, which follows art. 64 of the EU VAT Directive).
So VAT falls due per payout period, not when the work is delivered. **Conditions:** the contract must
say that the royalty is the only consideration, paid per settlement period; the right granted at
contribution must not be a separate, valued payment in kind. Copyright transfers by authors can have a
reduced VAT rate (6% per KPMG 2022; **check** current rate and conditions). A Track 1 contributor under
the small-business VAT exemption charges no VAT (**check** threshold). Self-billing by the company is
possible with an agreement.

**Income tax timing.**

- **Track 1:** copyright income is **movable income** (art. 17 §1, 5° WIB 92), taxed when it is paid or
  attributed, with withholding tax by the payer. Rate 15% up to an annual ceiling, above it professional
  income. **2026 ceiling €77,220** per PwC; relative cap 30% of total pay in some cases; **software is back
  in the regime** from the 2026 personal income tax reform per PwC. **Check** all three against the
  Official Gazette, and check the list of qualifying uses from the 2023 reform. If the rights are used in
  the person's own professional activity, income can become professional income (art. 37 WIB 92).
- **Track 2:** company income. A company books income when it is **certain and fixed** (*zeker en
  vaststaand*). A right whose amount depends on future revenue and on future algorithm splits is not
  certain and fixed at contribution; the amount becomes fixed at each settlement. **Check** with the
  accountant, because Belgian case law on this point was not found in this pass.

**Payer deduction.** A royalty is a business cost (art. 49 WIB 92: incurred to obtain taxable income, and
justified). Deductible in the period it becomes certain and fixed (each settlement). Excess test art. 53,
10°. The rule on abnormal advantages (art. 26 WIB 92) is largely neutral when the Belgian recipient is
taxed on the amount.

**Withholding.** Track 1: withholding on copyright income (15%/30%). Track 2: royalties between Belgian
companies — whether withholding applies and whether an exemption exists: **check**.

**Main risks.**
- Future-works limits (term and work types).
- Determinable price and unilateral setting of value by the payer's members (see section F).
- Contract adjustment claim if the royalty is capped.
- Track 1: the copyright tax regime has many conditions; above the ceiling it becomes professional income
  with self-employed social contributions.
- A requalification as a hidden profit distribution if the contributor is also a member and the royalty is
  out of line with market rates (see section F).

**Fit with the algorithm.** Good. The law requires *proportionate* pay; an AI split of a revenue pool is
proportionate by design, if the method is in the contract and contestable.

### A2. Software licence

Same as A1. Computer programs are protected by copyright under their own title in Book XI (art. XI.294
ff). The 2023 tax reform took most software out of the 15% copyright regime; the 2026 reform **brings it
back** per PwC (**check** text and start date). Until checked, assume Track 1 software royalties may be
professional income at progressive rates. Open-source licensing does not block this: the contributor can
license the code to the company under the framework contract and the company can then publish it under an
open licence; the royalty pays for the company's commercial use.

### A3. Database right, design right, patent

**What.** Same structure as A1, for the sui generis database right (Book XI), Benelux designs, or patents.

**Differences.** These rights are not copyright, so the author-protection rules (proportionate pay,
transparency, adjustment) do **not** apply, and the 15% copyright tax regime does not apply. Track 1
income: movable income from the concession of movable property or professional income if used in a
professional activity (art. 17 §1, 3° and art. 37 WIB 92; **check** qualification). Patents and designs
need registration, so they suit few contributions; database rights and designs fit better. Timing and
VAT: same as A1.

**10×–100×?** Yes, royalty comparable.

### A4. Know-how and trade secrets licence

**What.** Contributions that are information but not a protected work (ideas, test results, supplier
data, process knowledge) are licensed as know-how under the framework contract, with the same royalty
split.

**Legal basis.** Contract law. Trade secrets are protected by Book XI (art. XI.332/1 ff), but know-how is
not an exclusive IP right: the contract carries everything.

**Differences.** No author-protection rules, no copyright tax regime. Track 1 income: movable or
miscellaneous or professional income depending on facts (**check**). The weakest point is proof of what
was licensed: the algorithm's record of each contribution helps.

**10×–100×?** Yes in principle (royalty comparable), but harder to defend: know-how comparables are rare.

### A5. Assignment of IP with a price set later by revenue (earn-out)

**What.** The contributor **sells** the rights; the price is a share of later revenue.

**Legal basis.** A price need not be fixed at signing but must be **determinable**: the contract must hold
enough objective indications that do not depend entirely on one party (Book 5 of the new Civil Code, in
force 1 January 2023; per Belgian practitioner notes). For copyright, the A1 rules still apply.

**Difference from A1.** Mainly legal form. A sale moves ownership; a licence keeps it with the
contributor. For continuous use with many contributors, an exclusive licence is easier (no transfer
formalities per work, rights can revert). Tax timing: for a sale, VAT is due when the service (the
transfer) is completed, unless the successive-settlement rule applies — **check**; this is a reason to
prefer the licence form.

---

## B. Contract-for-services route

### B1. Contingent (success) fee

**What.** The contributor supplies services (writing code, designing parts). The fee is a share of revenue
or profit, split by the algorithm. No IP licence is the basis of the fee (the IP still passes under the
contract).

**Payer.** BV and CV.

**Legal basis.** Freedom of contract; determinable price (Book 5). A success fee is legal in general (the
ban on pure success fees for lawyers does not apply here).

**Not tied to work.** Contractually yes. For tax, the comparable is a **service fee**, which is close to
hours × rate.

**10×–100× defensible?** **Weak.** Under art. 53, 10° the administration compares the fee with what an
independent would charge for this service. Every euro above a normal fee must be explained as payment for
the risk of getting nothing. That works for small multiples with a documented low chance of payment; 100×
is hard to defend. Excess is rejected **in part** at the payer; it is not a full rejection.

**VAT timing.** **Problem.** A service is completed when it is performed. VAT becomes chargeable then,
on the consideration "obtained or to be obtained". If that consideration is not known yet, the base is
unclear; **check** how the Belgian administration handles a contingent fee (later adjustment, or VAT at
payment). Advance payments trigger VAT at payment. This route does **not** clearly give VAT at exchange.
Converting the contract into a licence (A1) fixes this.

**Income tax timing.**
- Track 1: professional income. For a liberal profession (*baten*, art. 27 WIB 92) tax follows receipt;
  for profits of a trade, accrual (**check** which applies). Self-employed social contributions on top.
- Track 2: accrual when certain and fixed (as A1).

**Main risks.** Art. 53, 10° excess; VAT timing; false self-employment (law of 27 December 2006 on the
nature of labour relations) if the contributor works like an employee — out of scope here, but a risk to
manage.

**Fit with the algorithm.** Fine contractually; weak for the 10×–100× goal.

---

## C. Director route

### C1. *Tantièmes* and variable director pay

**What.** A contributor who is also a director gets a share of the yearly profit, decided by the general
meeting.

**Payer.** BV (art. 5:142–5:143 WVV distribution tests) and CV (art. 6:115–6:116, **check** numbers).

**Track 1 / Track 2.** Track 1: the person is director. Track 2: their company is director, acting through
a permanent representative (art. 2:55 WVV).

**Legal basis and tax.** In company law a *tantième* is a profit distribution, so it needs distributable
profit and passes the distribution tests. In tax it is director pay (art. 195 WIB 92) and **deductible in
principle**, but must still meet art. 49; a court refused deduction where no work was proven (Namur 2009,
per practitioner notes). The Court of Cassation (per a 2019 note) allowed the general meeting to grant
*tantièmes* freely to directors who contributed to the result. Track 1: professional income with
withholding; taxed when paid or attributed.

**Not tied to work.** Yes: it is a share of profit.

**10×–100×?** Yes in company law; for tax, a link to results must be shown — the algorithm's values can
be that link.

**Timing.** Tax when the general meeting attributes it (after year end) — close to "at exchange". VAT:
director pay for a natural person is generally outside VAT; a Track 2 company director may charge VAT
(**check**).

**Main risk.** Only works for directors. Not a route for all contributors.

---

## D. Partnership and cooperative routes

### D1. Cooperative patronage refund (*ristorno*)

**What.** A cooperative pays part of its result back to members **in proportion to their transactions
with the cooperative**. If a member's transactions are contributions licensed under A1 (or services
under B1), the refund can be split by the algorithm's values. It works as a **price supplement** on top
of the royalty.

**Payer.** **CV only.** There is no *ristorno* in a BV; the nearest BV tool would be share classes with
different profit rights, which fail the hard constraints (see E).

**Recipients.** Members only. Track 2 works if the contributor's company is the member.

**Tax.** For consumer cooperatives art. 189 WIB 92 treats refunds as profit (not deductible). For other
cooperatives, refunds that truly correct a price (too low a purchase price) can fall outside that rule and
act as a price supplement (per the art. 189 commentary). **Check** how a refund on IP licence fees from
members is treated, and whether it is a cost or a distribution. Recognition by the National Council for
Cooperatives is no longer needed to pay a *ristorno*, but the refund may only follow members' operations.

**Timing.** Decided after year end; tax when attributed — close to "at exchange".

**10×–100×?** Yes: it is a profit share, not a fee for work.

**Main risks.** Distribution tests (net assets and liquidity) if it counts as a distribution; members-only;
art. 189 scope.

### D2. Partnership (*maatschap*) per product or project

**What.** The company and the contributors form a partnership (art. 4:1 ff WVV) to exploit a product. A
partner can contribute money, goods or **industry** (work, knowledge). The partnership agreement sets the
profit split; the split can follow the algorithm's values.

**Payer.** BV or CV as partner. A partnership has no legal personality and needs no auditor.

**Tax.** Tax-transparent: each partner is taxed on their share of the partnership's profit, as if they
earned it themselves (accepted in rulings and by the Flemish tax office). Track 1: professional income;
Track 2: company income.

**Timing — fails the goal.** Partners are taxed when the partnership **earns** the profit, not when it
is paid out. Also, admitting each new contributor changes the partnership agreement; with continuous
contributors this needs a clause that allows admission without unanimity (**check**). IP contributed to a
partnership without legal personality is co-owned, which complicates licensing.

**10×–100×?** Yes: profit share by agreement, no excess test on a partner's own profit.

**Verdict.** Legal and auditor-free, but weak on timing and on scale. Possible for one product with a
small team.

---

## E. Excluded, and why

| Route | Fails constraint | Why |
| --- | --- | --- |
| Shares for contributed IP (contribution in kind), BV art. 5:7 / CV art. 6:8 WVV | 2, 3 | Needs an auditor report on the valuation **before** each issue. The exceptions are narrow (**check**). |
| Shares for contributed work (*inbreng in nijverheid*) | 2, 3 | Needs a commitment described and valued before issue, with an auditor report. |
| BV share classes with unequal profit rights, CV member shares, profit certificates (*winstbewijzen*) | 3, 4 | A BV has no capital and can set free profit rules in its articles, but new shares or certificates for contributions still need an issue decision, a valuation and often a statutes change per issue. Shares bought with **cash** at a price not set by contribution value are possible, but then the return is not a reward for the contribution. |
| Tradable revenue tokens | — (legal risk, not a constraint) | A transferable claim on revenue can be a financial instrument or a crypto-asset: prospectus law, FSMA, MiCA. Keep rights non-transferable and off-chain. |
| Employment routes (commission, CAO 90 bonus, employee profit participation) | out of scope | Employees are excluded by the brief. |

---

## F. Cross-cutting limits

**1. Determinable price and who controls the algorithm.** Under Book 5 of the Civil Code a price can be
determined later, but the contract must hold objective indications that do not depend **entirely** on one
party. Here the value is set by an AI tuned by the **payer's** members. Risks: the price may be seen as
fixed at the payer's discretion (void or open to review for abuse), and standard terms that create a
manifest imbalance can be struck out (art. 5.52 Civil Code for non-negotiated terms; the B2B unfair-terms
rules in Book VI WER for Track 2 and for Track 1 enterprises — **check** their black and grey lists on a
unilateral right to set or interpret the price). Measures that make the value **objective** and
**contestable**:
- the method in the framework contract: what the AI reads, how pairwise comparisons tune it, how the pool
  is defined;
- contributors take part in tuning (pairwise comparisons) or have equal voice, not only the payer's
  members;
- a frozen model version per settlement period, with a log;
- a flag-and-appeal procedure with a deadline;
- a final step to an independent expert whose decision binds both sides (*bindend advies*);
- a transparency report per period (also meets the copyright transparency duty, A1).

**2. Tax evidence without hours.** For art. 49 (justified cost) and art. 53, 10° (excess), the payer must
show the fee matches the value received. Without timesheets, the evidence is: the pool rule (a royalty
rate compared with market rates), the AI's value per contribution, the pairwise comparisons by several
members, and the log of flags and appeals. This is evidence of **value**, which is what a royalty test
needs. For a service fee (B1) it is weaker, because the comparable there is effort.

**3. Requalification when the contributor is a member or shareholder.** A fee to a member that is out of
line with market terms can be treated as a hidden profit distribution (dividend) for the excess part.
**Check** the exact legal basis with the tax adviser. A market-rate royalty on scoped revenue limits this.

**4. Anti-abuse.** The general anti-abuse rule (art. 344 §1 WIB 92) targets legal acts whose main purpose
is a tax result against the aim of the law. A royalty for real IP that the company uses has an evident
non-tax purpose. Choosing A1 only to reach the 15% copyright rate for work that is not used as copyright
would be a risk.

**5. Data protection and AI rules.**
- **GDPR art. 22:** a decision based **only** on automated processing with legal or similarly significant
  effect on a natural person needs a legal basis (here: necessary for the contract), plus safeguards: the
  right to human review, to give one's view, and to contest. The member tuning and the appeal step help,
  but the per-contribution value is automatic. Applies fully in Track 1; in Track 2 it applies where the
  decision concerns the person behind the company (**check**).
- **EU AI Act:** Annex III point 4 lists as **high-risk** AI used for decisions on work-related
  relationships, task allocation, and **monitoring or evaluating performance**, and the Commission's AI Act
  Service Desk applies this to platforms that rank **self-employed** providers. An AI that values each
  contributor's output to set their pay is likely in this class. High-risk duties for deployers include
  human oversight, logs, information to affected persons. **Check** the date these duties apply, because
  the EU proposed a delay for Annex III systems.

**6. VAT on the right itself.** VAT is chargeable on consideration "in kind" too. If the right given at
contribution were a separate, valued payment, VAT could be due at grant. Keep the right **non-transferable,
unvalued at grant, and contingent** (no fixed amount, no guaranteed minimum), and write in the contract that
the only consideration is the cash royalty per settlement period. **Check** this with a VAT adviser: no
Belgian source on contingent, unvalued rights was found in this pass.

**7. Self-employed social contributions (Track 1).** Professional income (B1, C1, D2, and A1 above the
copyright ceiling) carries self-employed social contributions. Copyright income within the regime is
movable income and does not (**check**).

---

## Comparison

| Route | BV | CV | Track 1 | Track 2 | 10×–100× defensible? | VAT due when | Income tax due when | Main risk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 Copyright licence, running royalty | Yes | Yes | Yes (15% movable up to ceiling) | Yes (rights via own company) | **Strong** (royalty comparable) | Per settlement period | T1: at payment/attribution; T2: when certain and fixed (settlement) | Future-works limits; price control by payer |
| A2 Software licence | Yes | Yes | Yes (regime **check**) | Yes | Strong | Per settlement period | As A1 | Copyright tax regime scope for software |
| A3 Database / design / patent licence | Yes | Yes | Yes (movable or professional) | Yes | Strong | Per settlement period | As A1 | No author protections; registration for patents/designs |
| A4 Know-how licence | Yes | Yes | Yes (category **check**) | Yes | Medium | Per settlement period | As A1 | Proof of what was licensed |
| A5 IP sale with earn-out price | Yes | Yes | Yes | Yes | Strong | At transfer unless periodic (**check**) | As A1 | Timing; prefer A1 |
| B1 Contingent service fee | Yes | Yes | Yes (professional) | Yes | **Weak** (risk premium on effort) | At performance (**problem**) | T1: receipt or accrual (**check**); T2: certain and fixed | Art. 53, 10° excess; VAT timing |
| C1 *Tantièmes* | Yes | Yes | Directors only | Directors only (via rep.) | Yes, if linked to results | Usually outside VAT for T1 (**check** T2) | At attribution | Only for directors; distributable profit |
| D1 *Ristorno* | **No** | Yes | Members only | Members only | Yes | **check** | At attribution | Art. 189 scope; members only |
| D2 *Maatschap* | Yes | Yes | Yes | Yes | Yes | **check** | **When earned** (fails goal) | Timing; admission of partners |
| E Shares / certificates | — | — | — | — | — | — | — | Fail hard constraints |

## What a lawyer and tax adviser must confirm

1. Current text of art. XI.167, XI.167/1–167/5 WER: future-works term and work types; contract adjustment
   on a capped royalty.
2. The 2026 copyright tax regime: software scope, ceiling, relative cap, qualifying uses; Track 1 social
   contributions.
3. VAT: art. 22 WBTW successive-settlement rule for a running royalty; reduced rate for copyright; no VAT at
   grant on a contingent, non-transferable right.
4. Track 2 accrual: no income booked at contribution; withholding on royalties between Belgian companies.
5. Book 5 Civil Code and B2B unfair-terms rules on value set by an AI tuned by the payer's members; the
   design of appeal and binding expert.
6. GDPR art. 22 safeguards and AI Act Annex III classification and dates.
7. *Ristorno* on licence fees in a CV: cost or distribution, art. 189 scope.

## Sources checked

Secondary sources, read on 2026-12-08 through web search; primary texts (Justel, Official Gazette) still
to be read for every point marked **check**.

- PwC, [Belgian personal income tax reform adopted](https://www.pwc.be/en/news-publications/news/2026/belgian-personal-income-tax-reform-adopted.html) (2026: software back in copyright regime, €77,220 ceiling, 30% cap).
- Partena, [Reform tax regime copyright](https://partena-professional.be/en/knowledge-center/infoflashes/reform-tax-regime-copyright); Bird & Bird, [Reform of the tax regime for copyright royalties](https://www.twobirds.com/en/insights/2023/global/reform-of-the-tax-regime-for-copyright-royalties) (2023 reform, 15%/30% withholding).
- FPS Economy, [European directive copyright](https://economie.fgov.be/en/themes/intellectual-property/intellectual-property-rights/copyright-and-related-rights/copyright/european-directive-copyright); Altius, [new rules governing copyright contracts](https://www.altius.com/en/news/copyright-fit-for-the-internet-age-belgium-implements-the-dsm-directive-part-3-new-rules-governing-copyright-contracts/); Bird & Bird, [DSM directive in Belgium](https://cm.twobirds.com/en/trending-topics/copyright-directive/copyright-directive-countries/belgium) (XI.167/1 proportionate pay, law of 19 June 2022).
- WIPO Lex, [Belgian Copyright Act 1994 text](https://www.wipo.int/wipolex/edocs/lexdocs/laws/en/be/be006en.pdf) (future works: limited period, types of works).
- Lexgo, [Provision of services: operative event and chargeability of VAT](https://www.lexgo.be/en/news-and-articles/1818-provision-of-services-operative-event-and-chargeability-of-vat) (art. 22 WBTW, periodic statements, art. 22bis); KPMG, [Film and TV tax guide Belgium 2022](https://kpmg.com/kpmg-us/content/dam/kpmg/pdf/2023/kpmg-film-tv-tax-guide-belgium-2022.pdf) (6% VAT on copyright royalties).
- Timelex, [New Belgian law of contracts: impact on IT contracts](https://www.timelex.eu/en/blog/new-belgian-law-contracts-impact-it-contracts); PwC Legal, [price revision clauses](https://www.pwclegal.be/en/news/how-to-protect-your-business-against-rising-prices-in-b2b-contra.html); EY Law, [unfair terms in Book 5](https://www.eylaw.be/insights/prohibition-of-unfair-terms-from-the-1st-of-january-2023-book-v-of-the-new-belgian-civil-code) (determinable price, art. 5.52).
- Jubel, [Tantièmes: vennootschapsrechtelijk en fiscaal](https://www.jubel.be/tantiemes-vennootschapsrechtelijk-en-fiscaal-bekeken/); Legalnews, [tantièmes uitgelegd](https://legalnews.be/vennootschappen-verenigingen/tantiemes-uitgelegd-winstuitkering-of-bezoldiging-aternio/); KBC, [aftrekbaarheid managementdiensten](https://www.kbc.be/private-banking/nl/nieuws/ondernemen/aftrekbaarheid-kosten-managementdiensten.html).
- ICA-kompas, [woordenlijst (ristorno)](https://www.icakompas.be/homepage/woordenlijst); Fiscosearch, [commentaar art. 189 WIB 92](https://fiscosearch.be/collecties/commentaar-wib-92/artikel-189); FPS Economy, [erkenningsvoorwaarden coöperaties](https://economiepr.belgium.be/nl/themas/ondernemingen/een-onderneming-oprichten/belangrijkste-stappen-om-een/vennootschapsvormen/cooperatieve-vennootschappen/erkenning/erkenningsvoorwaarden-van).
- Vlaamse Belastingdienst, [VB 17023 inbreng in een burgerlijke maatschap](https://www.vlaanderen.be/vlaamse-belastingdienst/vb-17023-inbreng-vastgoed-in-een-burgerlijke-maatschap); Legalnews, [meerwaardebelasting en maatschappen](https://legalnews.be/successie-vermogen/de-meerwaardebelasting-en-het-gebruik-van-maatschappen-de-zeer-betwistbare-juridische-standpunten-van-de-regering-a-lex/) (tax transparency).
- PwC, [Belgium withholding taxes](https://taxsummaries.pwc.com/Belgium/Corporate/Withholding-taxes) (30% on royalties, 15% copyright).
- EU AI Act Service Desk, [Annex III](https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3) and [employment examples](https://ai-act-service-desk.ec.europa.eu/en/employment-0); CDT, [AI at work](https://cdt.org/insights/eu-ai-act-brief-pt-4-ai-at-work/).
