<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# Risk premium for deferred or at-risk work: mechanisms, multiples, defence, failures

Research date: 2026-12-15. Every finding has a source link. Numbers I could not confirm are listed under "Gaps".
Notes on method: 25 tool calls. Several primary pages could not be loaded (slicingpie.com formula page: empty; calmfund.com SEAL page: HTTP 503; OECD publication page: HTTP 403; Earnest Capital blog and the Medium SEAL review: HTTP 403). Where that happened, I used search snippets and secondary summaries, and I say so.

Repository rules that the report writer must keep (from `docs/mistakes/README.md` in qolab): cite **art. 53, 10° WIB 92** for the Belgian excess test (art. 49 is the deductibility conditions); do not put a multiple on the effort base; never write a cap as a running balance times `(1 + r)`. Some findings below (Slicing Pie, VC discount rates, Mondragon interest) are about exactly those patterns. They are reported as data, not as recommendations.

---

## 1. Slicing Pie (Mike Moyer): 2x non-cash, 4x cash

### Takeaway
Slicing Pie gives unpaid time a fixed 2x weight and cash a fixed 4x weight. The author says the numbers come from his own experience, not from a risk model. He explicitly rejects multipliers that change over time. I found no independent study of how widely it is used, and no independent critique.

### Cited Findings
- **Data (author's rule):** "I recommend a non-cash multiplier of two (2) and a cash multiplier of four (4)." Non-cash = time, ideas, relationships; cash = money spent. — [Slicing Pie support KB, "Multipliers"](https://support.slicingpie.com/portal/kb/articles/multipliers)
- **Opinion (author's rationale):** Cash gets the higher multiplier because "it's much harder to save money than it is to earn money", and "most (not all) people have more time than money." — [Slicing Pie KB](https://support.slicingpie.com/portal/kb/articles/multipliers)
- **Opinion (author):** The numbers are "set based on personal experience with the model. Resist the urge to change them!" — [Slicing Pie KB](https://support.slicingpie.com/portal/kb/articles/multipliers); same passage quoted in reader notes on [Goodreads, The Slicing Pie Handbook](https://www.goodreads.com/notes/32185337-the-slicing-pie-handbook/81079957-julian/1aac1df0-2efd-4ce2-aeae-73bdd9f76a09)
- **Objection and answer (time-varying risk):** Some users argue "Early contributions … are riskier than later contributions so the risk multiplier should go down over time." Moyer accepts the logic but rejects it in practice: startups are "much too volatile to definitively ascertain a level of risk"; risk can also rise later (a big customer leaves). "In the Slicing Pie model you have to measure what you can measure", so multipliers stay constant. — [Slicing Pie KB](https://support.slicingpie.com/portal/kb/articles/multipliers)
- **Opinion (author):** Multipliers "effectively act as a retention program for the company and a severance program for employees" (they feed the "recovery framework" for people who leave). — [Slicing Pie KB](https://support.slicingpie.com/portal/kb/articles/multipliers)
- **Secondary summary:** The 2x reflects "the inherent risk of performing uncompensated labor for a startup"; the 4x because cash is "universally scarce, heavily taxed before it reaches owned assets". — [Vectree summary](https://vectree.io/pdf/c/slicing-pie-model) (secondary, not author text)
- **Moyer defends against lawyers' objections** on his blog (opinion, promotional). — [Goodreads: Overcoming Objections to Slicing Pie](https://www.goodreads.com/author_blog_posts/14780997-overcoming-objections-to-slicing-pie); [Slicing Pie Isn't an "Option"](https://www.goodreads.com/author_blog_posts/24042796-slicing-pie-isn-t-an-option-it-s-the-only-option?tab=book)

### Inferences
- Slicing Pie's 2x is a **relative weight between contributors** (it sets shares of a pie), not a promised euro payout of 2x the salary. A 2x weight among people who all get 2x changes nothing; it matters only against cash contributors (4x) and paid contributors (1x or 0). This is different from QOLAB's question, which is about an absolute payout from a profit pool.
- The base for the 2x is "fair market salary minus cash paid" (the unpaid gap). That is exactly an hours × rate comparable. Under the qolab rule "do not put a multiple on the effort base", Slicing Pie is the textbook case of the pattern the repo avoids. It works in US LLC/corporate settings because the result is equity, not a deductible fee.
- Moyer's refusal of time-decaying multipliers is an argument from measurement difficulty, not from evidence that risk is constant.

### Gaps
- I could not load the main formula page ([slicingpie.com/the-slicing-pie-formula](https://slicingpie.com/the-slicing-pie-formula/) returned empty content). The exact "fair market salary minus paid" wording is from my prior knowledge; not confirmed in this session.
- No source found for how many companies use Slicing Pie. Any adoption number should be treated as unconfirmed.
- No independent (academic or legal) critique of the 2x/4x numbers was found. Search results were almost all Moyer's own material.

---

## 2. Startup deferred salary, sweat equity, SAFE discount/cap, contingency and success fees

### Takeaway
Market instruments price deferral risk mainly through a **conversion discount (typically 20%)** or a **valuation cap**, not through a stated multiple of the deferred amount. Lawyers' contingency fees are a percentage of the outcome, not a multiple of hours. Belgium bans a pure "no win, no fee" for lawyers but allows a base fee plus a reasonable success fee.

### Cited Findings
- **Data (Carta, 2026):** "when a SAFE includes a discount, it's typically 20%." In H1 2026, 73% of post-money SAFEs used a valuation cap only, and 21% used both cap and discount. As of Q2 2026, 91% of SAFEs on Carta were post-money (about 43% at the start of the decade). — [Carta: Pre-money vs post-money SAFEs](https://carta.com/blog/pre-money-and-post-money-safes/); [Carta Learn: SAFEs](https://carta.com/uk/en/learn/startups/fundraising/convertible-securities/safes/?ir=seed-funding) (figures as given in search snippets; dates as stated there)
- **Mechanism:** A 20% discount means the SAFE converts at 80% of the round's share price; with both cap and discount, the holder uses whichever gives the lower price. — [Stripe: SAFE conversion](https://stripe.com/resources/more/safe-conversion)
- **Belgian law (data):** Art. 446ter of the Belgian Judicial Code prohibits *pactum de quota litis* (fee depending only on the result). — [EU e-Justice portal, Belgium costs](https://e-justice.europa.eu/topics/taking-legal-action/where-and-how/costs/be_en?member=1); [Chambers Litigation 2026, Belgium](https://chambers.com/practice-guides/guides/litigation-2026/belgium/law-and-practice)
- **Belgian law (data):** A success fee "payable in addition to fees that are not dependent on the outcome" (fixed or hourly) is permitted. — [Chambers Litigation 2027, Belgium](https://chambers.com/practice-guides/guides/litigation-2027/belgium/law-and-practice); Deminor: "a minimal remuneration that is independent of the outcome … topped up with a reasonable success fee" is permitted. — [Deminor, Litigation funding Belgium](https://deminor.com/en/litigation-funding/global-landscape/belgium)
- **General:** Pactum de quota litis background and country comparison. — [Wikipedia: Pactum de quota litis](https://en.wikipedia.org/wiki/Pactum_de_quota_litis)

### Inferences
- A 20% SAFE discount is the price of waiting until the next round (often 12–24 months). It equals a 1.25x uplift on shares (1 / 0.8). This is a small premium because SAFE holders also usually get a cap, and because the money is paid at the start. For an unpaid contributor, the discount alone would be a very low risk premium.
- The Belgian lawyer rule is a useful **domestic analogue** for QOLAB: "a non-contingent base plus a reasonable contingent top-up" is the shape Belgian law already accepts in one regulated profession. It is not a tax rule, and it does not set a number for "reasonable".
- Conversion of deferred salary into equity at a discount: I found no data source. It is common practice in founder agreements in my background knowledge, but unconfirmed here.

### Gaps
- No source found on how often founders or early staff convert deferred salary into equity, or at what discount. Carta data on deferred compensation was not found.
- US contingency fee levels (often quoted as 33–40%) were not confirmed in this session. Treat as unconfirmed.
- No source on "risk-adjusted day rates" in consulting (for example, success-fee consulting at a reduced day rate plus bonus). Not found.
- The text of art. 446ter itself was not retrieved; the "reasonable" standard should be checked in the official Judicial Code.

---

## 3. Venture math: success base rates and the required multiple

### Takeaway
Venture investors price early-stage risk as an **annual target return of about 50–70% at start-up stage**, falling to 25–35% near exit. About 75% of venture-backed companies never return cash to investors (Ghosh, 2012 data on 2004–2010 companies). The break-even multiple is roughly 1 / p(success); compounding a 50–70% annual rate over 5–7 years gives multiples of roughly 8x–40x.

### Cited Findings
- **Data (teaching table):** Typical VC target rates of return: start-up 50–70%; first stage 40–60%; second stage 35–50%; bridge/IPO 25–35%. — [Damodaran, NYU Stern, slides Ch. 10](https://pages.stern.nyu.edu/~adamodar/pdfiles/CLC/slides/Ch10.pdf)
- **Data (academic):** "During the startup stage of venture-capital financing, discount rates between 50 and 70 percent are common," falling from 60% to 30% from first to fourth stage. — [Bhagat, Journal of Financial Research 2014](https://leeds-faculty.colorado.edu/bhagat/Bhagat-JRF-2014.pdf)
- **Conflict:** The VC Corner labels the 50–70% band "seed"; Damodaran labels it "start-up". — [The VC Corner, 2026](https://www.thevccorner.com/p/the-vc-method-2026-how-investors)
- **Data (Ghosh, HBS):** Study of 2,000+ companies that raised at least $1M from 2004–2010: as many as 75% never return cash to investors; 30–40% liquidate with investors losing everything. Published via WSJ/interviews (2012); I found no formal paper. — [Fast Company](https://www.fastcompany.com/3003827/why-most-venture-backed-companies-fail); [HBS Working Knowledge](https://www.library.hbs.edu/working-knowledge/why-companies-failand-how-their-founders-can-bounce-back)
- **Conflict on definition:** NVCA estimate: 25–30% of venture-backed businesses fail completely; the difference with Ghosh comes from the definition of failure. — [Fast Company](https://www.fastcompany.com/3003827/why-most-venture-backed-companies-fail)
- **Data (Carta):** 966 startup shutdowns on Carta in 2024, up from 769 in 2023 (reported Jan 2025); enterprise SaaS 32% of shutdowns. Carta says its count only includes companies that closed their Carta account for going out of business, so it likely undercounts. — [TechCrunch, 26 Jan 2025](https://techcrunch.com/2025/01/26/2025-will-likely-be-another-brutal-year-of-failed-startups-data-suggests); [Carta: Startup shutdowns Q1 2024](https://carta.com/blog/startup-shutdowns-q1-2024/)
- **Data (hardware, weak):** CB Insights analysed nearly 400 failed consumer hardware startups; lack of demand and high burn were leading causes. A "70% will die or become zombies" figure is attributed to hardware by CNBC (2017), but another summary says the underlying CB Insights cohort mixed hardware and software. — [CB Insights hardware report](https://www.cbinsights.com/research/report/hardware-startups-failure-success/?os=dio); [CNBC, 27 Sep 2017](https://www.cnbc.com/2017/09/27/juicero-and-jawbone-havent-put-early-stage-investors-off-hardware.html)
- **Data (storage, old):** Crescendo Ventures study of 450+ storage startups over three decades: seven in ten VC-backed storage startups "don't make it" (mixed hardware/software sample). — [Computerworld](https://www.computerworld.com/article/2574311/what-makes-a-storage-startup-succeed-.html)

### Inferences
- **Break-even arithmetic (my calculation, not a source):** If a payout happens with probability p and is zero otherwise, the risk-neutral break-even multiple is 1/p. p = 25% → 4x; p = 10% → 10x; p = 5% → 20x. This ignores the time value of money and any risk aversion, so a real required multiple is higher.
- **Compounding the VC target rate (my calculation):** (1.5)^5 ≈ 7.6x; (1.7)^5 ≈ 14.2x; (1.5)^7 ≈ 17.1x; (1.7)^7 ≈ 41x; (1.4)^5 ≈ 5.4x. So a "large multiple" in the 5x–40x range for 5–7 years of waiting at start-up stage is consistent with standard VC pricing. This supports the founder's intuition. But note qolab rule: such a multiple, if written as balance × (1 + r)^t, is exactly the "cap as balance times (1 + r)" pattern that the repo forbids for the fee ceiling. The finding argues for placing the upside on a different base (royalty/equity-like), not on the effort balance.
- A VC rate is the return on **cash**, bought from a diversified investor. An individual contributor cannot diversify, so a fair premium for undiversified labour would be higher, not lower (economic reasoning; no source found in this session).
- Ghosh's 25% "returns some cash" is not the same as p(large success). The share that returns 10x+ is much smaller. I did not find a sourced current figure.

### Gaps
- No sourced figure for the share of seed-stage companies that return ≥10x.
- No study directly comparing hardware vs software startup failure rates. No data specific to open-hardware companies or cooperatives.
- Carta's full-year 2025 shutdown count was not found.
- No source on stage-specific VC target **multiples** (for example "seed 10x+, Series A 5x"). Commonly said, not confirmed here.

---

## 4. Web3 analogues

### Takeaway
Web3 mostly removes risk from the funder, not from the builder. Retro funding pays after impact is proven; Protocol Guild vests donated tokens to contributors by time-weighted participation; points programs promise an unstated future token and caused repeated backlash. None of these uses an explicit risk multiple on hours.

### Cited Findings
- **Retro funding principle:** Optimism's "impact = profit" principle was formally adopted into its framework in Round 3 (October 2023); 2025 moved to data-driven impact measurement. — [Optimism: Retro Funding 2025](https://optimism.io/blog/retro-funding-2025); [Evolution of Retro Funding in 2025](https://gov.optimism.io/t/the-evolution-of-retro-funding-in-2025/9414)
- **Retro funding amounts (data, inconsistent):** Retro Funding dashboard shows 60,815,042 OP rewarded since 2022 (another snapshot showed 40,000,000 OP; likely different dates). — [retrofunding.optimism.io dashboard](https://retrofunding.optimism.io/dashboard). A 2024 post: over 400 builders, 20m OP across 3 rounds; Round 4: 10m OP. — [Retro Funding 4: learnings](https://gov.optimism.io/t/retro-funding-4-learnings-and-reflections/9271)
- **Season 7 (2025):** By July 2025, 6.6M OP awarded to Dev Tools after 5 of 6 monthly measurement periods; final allocation 1 Aug 2025. — [Season 7: early evidence on dev tooling](https://gov.optimism.io/t/season-7-retro-funding-early-evidence-on-developer-tooling-impact/10162)
- **Criticism:** A Feb 2024 retrospective said results "lacked prioritization of builders that drive the adoption of Optimism." — [RetroPGF/RF evolution & numbers](https://gov.optimism.io/t/retropgf-rf-evolution-numbers/10128) (as given in search snippet)
- **Protocol Guild:** Donated tokens vest over 4 years (1-year contract also exists) and are split by each member's "longevity-weighted participation" (tenure and activity); projects pledge 1% of token supply, or 1% of a future token. — [Protocol Guild docs: donate](https://protocol-guild.readthedocs.io/en/latest/03-donate.html); [Gitcoin case study](https://explore.gitcoin.co/case-studies/protocol-guild-ecosystem-funding); [The Defiant](https://thedefiant.io/ethereum-projects-urged-to-donate-1-of-token-supply-to-support-development)
- **Protocol Guild scale (conflict):** "$100M+ to ~190 contributors" vs "$92.9M+" on two Gitcoin pages. — [Gitcoin campaign](https://gitcoin.co/campaigns/protocol-guild-ongoing); [Gitcoin case study](https://explore.gitcoin.co/case-studies/protocol-guild-ecosystem-funding)
- **Points programs (opinion/press):** EigenLayer's 2024 EIGEN airdrop drew backlash: blocked jurisdictions (incl. US, Canada), non-transferable tokens at launch, formula seen to disadvantage small stakers; EigenLayer added ~1% of Season 1 tokens for a minimum of 10 EIGEN per restaker. — [The Block](https://www.theblock.co/amp/post/291657/eigenlayer-airdrop-faces-backlash-over-inability-to-move-tokens-and-blocked-jurisdictions); [The Defiant](https://thedefiant.io/news/research-and-opinion/eigenlayer-airdrop-outcry-shows-how-points-are-raising-trader-expectations)
- **Points as unpriced ICO (opinion):** Airdrops tied to onchain activity "are essentially initial coin offerings, except instead of ETH, users invest time and energy." — [Blockworks Empire newsletter](https://blockworks.co/news/empire-newsletter-ethereum-l2-blast-airdrop)
- **Airdrop retention (research):** Recipients mostly stopped using the platforms within months; Sybil farmers migrate to the next project. — [arXiv 2312.02752, "Airdrops: Giving Money Away Is Harder Than It Seems"](https://arxiv.org/html/2312.02752v2)
- **Blast (unverified allegations):** Community claims of undisclosed "gold points" to some dapps. Treat as allegation. — [ChainCatcher](https://www.chaincatcher.com/en/article/2123823)
- **Moloch ragequit:** Members can burn shares and withdraw their pro-rata share of the treasury at any time unless they voted Yes on a pending proposal; also during the grace period after a proposal passes. Introduced 2019. — [Gitcoin mechanisms: MolochDAO](https://gitcoin.co/mechanisms/molochdao); [Spark glossary](https://www.spark.money/glossary/rage-quit)
- **Juicebox redemption (V1-era doc):** Redemption value of project tokens depends on overflow and a bonding curve; at a 100% redemption rate a holder gets back the full amount paid in; funds held outside Juicebox are not counted. — [Juicebox docs: overflow](https://juice-docs.vercel.app/blog/overflow) (old; behaviour changed in later versions)

### Inferences
- Retro funding is the opposite of a risk premium for the builder: the funder pays only after impact is proven, so the builder carries all the ex ante risk and gets no explicit premium for it. Optimism's "impact = profit" framing is meant to let builders sell expected retro rewards to investors, but I found no evidence of a working market for that.
- Protocol Guild weights by **time in role**, not by a multiple. It is closer to a growing share of a pool than to a growing cap.
- Points programs show what goes wrong when the conversion rate of unpaid effort into value is not stated in advance: changing rules, opacity, and anger at the payout. This is a strong argument for QOLAB to keep a stated, rule-based conversion.
- Ragequit and Juicebox redemption give a floor (exit at book value), not a premium. They limit downside for contributors who disagree, which lowers the risk that must be paid for.

### Gaps
- No data found on revenue-sharing tokens with contributor upside multiples, or on bonding-curve early-contributor gains and failures (beyond qolab's own mistake note on steep curves).
- Final Season 7 Retro Funding totals not found.
- The exact Protocol Guild weighting formula (for example square-root of time) was not confirmed from primary docs.

---

## 5. Cooperative and steward-owned analogues; capped returns

### Takeaway
Cooperatives pay **interest on retained member capital** and return it on exit; they do not pay multiples. Revenue-based "shared earnings" investors use **caps of 2x–5x of the invested amount**, chosen by negotiation. Indie.vc, the best-known capped "redeemable" fund, shut down in 2021 because limited partners (LPs) did not like the returns or the debt-equity hybrid.

### Cited Findings
- **Mondragon (data, 2013 source quoting *Making Mondragon*):** Members' profit shares go into individual capital accounts each year (since 1966 all of them); profits are split by hours worked and pay level; interest on the accounts is paid semi-annually in cash; balances are paid on leaving or retiring; the account is a paper claim, the money is used in the business. No rate given. — [Bruenig, 15 May 2013](https://mattbruenig.com/2013/05/15/mondragon-cooperatives-use-capital-accounts/)
- **Mondragon:** Capital accounts earn interest at an agreed rate; principal normally cannot be touched until resignation or retirement. — [Distributist Review](https://distributistreview.com/archive/mondragon-global-economic-meltdown)
- **Mondragon (data):** Entry stake about 2 months' salary; an informal norm aims to stop members losing more than 30% of their capital holding in one year. — [Case: Social Investment at Mondragon](https://files.uniteddiversity.coop/Cooperatives/Mondragon/Case%2011.4%20-%20Social%20Investment%20at%20Mondragon.pdf)
- **Internal capital accounts (Ellerman):** Each member has an individual account (capital due back) plus a collective account; interest is added at fiscal year end. — [Ellerman, Internal capital accounts, 1983](https://ellerman.org/wp-content/uploads/2025/12/Ellerman_Internal-capital-accounts_1983.pdf). Ellerman argues that locking all balances until exit pushes out long-serving members, and proposes dating each entry ("rollover") so it is paid after a fixed period. — [Ellerman, ICA draft legislative design (Dec 2025 upload)](https://ellerman.org/wp-content/uploads/2025/12/ICA_Draft_Legislative-design-for-democratic-worker-ownership-trusts.pdf)
- **Calm Company Fund SEAL:** A Shared Earnings Cap "can be anywhere from 2-5x the initial investment"; after the cap is repaid, shared earnings stop and a residual "Equity Basis" remains. v1.3 renamed "Return Cap" to "Shared Earnings Cap" to make clear the multiple applies only to shared earnings, not sale proceeds. Term sheet template leaves the multiple blank ("__X"). Site shows "Calm Fund is taking a break". — [Calm Fund SEAL page](https://calmfund.com/shared-earnings-agreement) (snippet; page returned 503 to direct fetch); [Changelog SEAL v1.3](https://calmfund.com/writing/changelog-seal-terms-v1-3); [Term sheet](https://calmfund.com/term-sheet)
- **Earnest Capital SEAL (2018 review):** Cap generally 3x, 4x or 5x of the original investment. — [The Startup / Medium review](https://medium.com/swlh/the-cost-of-raising-earnest-a-review-of-earnest-capitals-shared-earnings-agreement-seal-2cf68c099ddc) (from search snippet; page 403)
- **Indie.vc:** Launched 2015 as an OATV pilot; ~40 companies; wind-down announced March 2021. Founder Bryce Roberts: lacked "institutional support to scale". — [Axios, 3 Mar 2021](https://www.axios.com/2021/03/03/indievc-venture-capital-investment-shut-down). Criticism: the structure "blurred the lines between equity and debt, and LPs love their buckets." — [Axios](https://www.axios.com/2021/03/03/indievc-venture-capital-investment-shut-down); LPs not satisfied with returns; hard to raise later funds. — [The Hustle](https://thehustle.co/03082021-indie-vc); [Zebras Unite, Indies are Everywhere](https://medium.com/zebras-unite/indies-are-everywhere-92da69f2e3e7)
- **Steward-ownership:** Typical structure: steward shares with votes and no or small dividends; investor/founder shares with capped or limited dividends and no votes. — [Wikipedia: Steward-ownership](https://en.wikipedia.org/wiki/Steward-ownership); Purpose Foundation holds veto shares. — [Purpose Economy](https://purpose-economy.org/en/?p=195)

### Inferences
- The 2x–5x caps are caps on **cash invested**, negotiated deal by deal, with no published risk model behind the number. They are investor-side, not contributor-side. In qolab terms they belong on the investor leg (see the repo decision on a capped participating bond), not on effort.
- Mondragon's design is the closest legal-cooperative analogue to "the claim grows while unpaid": the balance earns interest each year until exit. That is a growing claim at a modest rate, not a risk multiple. Ellerman's "rollover" (pay out after a fixed number of years) addresses the "long wait" problem directly.
- Indie.vc failure lesson: a capped, hybrid instrument is hard to sell to outside capital; it is easier to use with insiders who accept the cap for mission reasons.

### Gaps
- Mondragon's actual interest rate on capital accounts, any legal cap (for example a link to the official rate), and inflation revaluation could not be confirmed. Treat any "6%" or "revalorization" claim as unconfirmed.
- No source for Zebras Unite or Purpose specifying a numerical cap multiple.
- No data on worker-co-op deferred patronage interest rates (US or Belgian). Not found.
- The SEAL shared-earnings percent and founder-salary threshold were not confirmed (primary page unavailable).

---

## 6. Time-opened or growing caps

### Takeaway
I found **no published contributor scheme** where the cap grows with time unpaid at a stated risk rate. The closest analogues are cooperative capital accounts that earn interest while held, VC target rates that compound per year, and Slicing Pie, which explicitly rejects time-varying multipliers.

### Cited Findings
- Slicing Pie rejects multipliers that change over time (risk too hard to measure). — [Slicing Pie KB](https://support.slicingpie.com/portal/kb/articles/multipliers)
- Cooperative capital accounts earn interest yearly until exit. — [Bruenig 2013](https://mattbruenig.com/2013/05/15/mondragon-cooperatives-use-capital-accounts/); [Ellerman 1983](https://ellerman.org/wp-content/uploads/2025/12/Ellerman_Internal-capital-accounts_1983.pdf)
- VC target return is stated per year and falls with stage (50–70% start-up to 25–35% bridge). — [Damodaran Ch. 10](https://pages.stern.nyu.edu/~adamodar/pdfiles/CLC/slides/Ch10.pdf)
- Protocol Guild weights by tenure (longevity-weighted). — [Gitcoin case study](https://explore.gitcoin.co/case-studies/protocol-guild-ecosystem-funding)

### Inferences
- Two designs exist in the evidence: (a) a **fixed multiple at grant time** (Slicing Pie, SEAL caps), and (b) a **claim that accrues per year while unpaid** (Mondragon interest, VC per-year rate). (b) matches the founder's "wait a long time" concern better, because a fixed multiple pays the same whether the wait is 2 or 10 years.
- Under qolab's rules, a per-year accrual on the effort balance is the forbidden "balance × (1 + r)" ceiling. qolab's own existing answer (open a lot's cap gradually, see the 2026-09-03 mistake note "Immediate lifetime multiple on a vintage") is a time-opened cap that is not written as interest. No external example of that exact design was found.

### Gaps
- No external example of a contingent claim that accrues a stated risk rate while unpaid for labour contributors (as opposed to investors).

---

## 7. Arm's-length defence of a risk premium for contingent pay (transfer pricing and tax)

### Takeaway
The OECD Transfer Pricing Guidelines allow contingent pricing (milestones, royalties, price adjustment clauses) and judge it **ex ante**; but for hard-to-value intangibles (HTVI) a tax authority may use **ex post** results as presumptive evidence when outcomes differ from projections by more than 20%. Risk premiums are only accepted for the party that **controls** the risk and has the **financial capacity** to bear it. These rules are written for associated enterprises; I found no source applying them to cooperative member labour in Belgium.

### Cited Findings
- **HTVI approach (data):** Tax administrations may use ex post outcomes as presumptive evidence about the arm's length ex ante price; incorporated in the 2017 TPG and 2018 guidance, now in the 2022 TPG (Chapter VI, section D.4). — [PwC HTVI summary](https://www.pwc.com/gx/en/tax/newsletters/pricing-knowledge-network/assets/pwc-tp-oecd-htvi.pdf); [EY, 2018](https://globaltaxnews.ey.com/news/2018-5807-oecd-releases-guidance-for-tax-administrations-on-application-of-approach-to-hard-to-value-intangibles); [EY, 2022 TPG published](https://taxnews.ey.com/news/2022-0126-oecd-publishes-2022-transfer-pricing-guidelines)
- **Exemptions (data):** The HTVI approach does not apply if the difference between ex ante projections and ex post outcomes is less than 20%; if detailed ex ante projections are provided and differences come from unforeseeable events; if an APA covers the transaction; or after 5 years of commercialisation. — [Deloitte copy of OECD HTVI guidance](https://www.deloitte.com/content/dam/assets-shared/legacy/docs/services/tax/2022/guidance-for-tax-administrations-on-the-application-of-the-approach-to-hard-to-value-intangibles-BEPS-action-8.pdf); [International Tax Review](https://www.internationaltaxreview.com/article/b1f7n6p9rmsygd/the-oecd-hard-to-value-intangible-guidance)
- **Contingent pricing accepted (data):** Where HTVI applies, authorities may restructure pricing as milestone payments, running royalties, price adjustment clauses, or a mix. — [PwC](https://www.pwc.com/gx/en/tax/newsletters/pricing-knowledge-network/assets/pwc-tp-oecd-htvi.pdf)
- **Criticism (opinion):** Using hindsight is conceptually problematic: an ex ante value prices both upside and downside, while ex post is one realised outcome. — [International Tax Review](https://www.internationaltaxreview.com/article/b1f7n6p9rmsygd/the-oecd-hard-to-value-intangible-guidance)
- **Risk control (data):** TPG Chapter I, para 1.98 (2022): if the party contractually assuming a risk does not control it or lacks financial capacity, the risk (and its return) is reallocated to the party that controls it and has capacity; other parties doing control functions get remuneration for those functions. — [tpcases.com, Chapter I para 1.98/1.99](https://tpcases.com/chapter-i-paragraph-1-99/); [HMRC INTM485025](https://gov.uk/hmrc-internal-manuals/international-manual/intm485025)

### Inferences
- For a contributor, the TP logic cuts both ways: a contributor who **controls** the development risk (makes the key decisions) and **bears** it (works unpaid, i.e. funds it with forgone income) is the party entitled to a risk return. An unpaid contributor who only follows instructions has a weaker claim to a premium.
- The HTVI rule suggests a defence pattern: document **ex ante** the probability and the projections at the time the claim is granted. A large ex post payout that results from a documented low-probability success is then the expected shape, not evidence of excess. This is an inference; I found no case applying it to labour.
- The OECD pattern supports putting upside on a **royalty base** (named as a standard contingent form) rather than on hours × rate. This matches qolab's existing design choice.
- The OECD guidelines are about cross-border associated enterprises. The Belgian domestic excess test (art. 53, 10° WIB 92, per the qolab mistake note) is a different rule. Whether the Belgian tax administration would accept OECD-style risk reasoning for a domestic cooperative fee is **not established by any source found**.

### Gaps
- I could not load the OECD primary text (HTTP 403), so paragraph quotations come from secondary summaries.
- No Belgian ruling, court decision or circular found on contingent or risk-premium remuneration for cooperative members or freelancers, or on how the excess test treats a 5–10x success payout.
- No source found on how any tax authority judged a contingent fee that paid 5–10x of hours on success.
