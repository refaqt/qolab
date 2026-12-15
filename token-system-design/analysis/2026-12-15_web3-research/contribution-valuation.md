<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# How communities value a contribution: time/effort input or output/impact

Research date: 2026-12-15. Scope: Web3, DAO, open-source and cooperative mechanisms. No tax advice.
Prevention rules from `docs/mistakes/` that apply to anyone using these notes: no euro spot price per
point, no "multiple", `r` or ROI language for the contributor leg. These notes only describe outside
mechanisms.

## 1. Input-based valuation (hours, fixed rates, time-weighted splits)

### Takeaway
Input-based systems set a "fair market" rate per role and count hours or months. They are cheap to run
and hard to game for value, but they reward presence, not result. The strongest long-running example in
Web3 is Protocol Guild. It weights members by the square root of months worked and a 1.0 / 0.5
full-time / part-time factor, and members decide who joins through peer review, not one person.

### Cited Findings
**Slicing Pie (Mike Moyer, a dynamic equity split for unpaid startup teams)**
- Formula: slices = fair market value of the contribution, minus any cash paid, times a multiplier. The multiplier is 2× for non-cash (time, ideas, relationships) and 4× for cash — [Slicing Pie support: multipliers](https://support.slicingpie.com/portal/kb/articles/multipliers); [Quartz, "A better formula for calculating startup equity"](https://qz.com/309042/a-better-formula-for-calculating-startup-equity)
- The fair market value of time is the salary the person could command for that type of work. The multiplier applies only to the unpaid part — [Quartz](https://qz.com/309042/a-better-formula-for-calculating-startup-equity)
- Moyer says the 2× and 4× are set "based on my personal experience" and advises against changing them. They are a rule of thumb, not an empirical result — [Slicing Pie support: multipliers](https://support.slicingpie.com/portal/kb/articles/multipliers)
- Rates across roles come from the outside labour market (the "market salary" for each role). So a senior engineer's hour counts more than a junior's hour — [Quartz](https://qz.com/309042/a-better-formula-for-calculating-startup-equity)

**Protocol Guild (Ethereum core developers, collective funding since 2022)**
- Formula: `time_weight = SQRT((start_date - months_inactive) * full_or_part_time)`; `split_share = time_weight / total_time_weights * 100` — [Protocol Guild docs, 1. Membership](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Full-time (1.0×) is "at least 40 hr/wk". Partial (0.5×) is "anything between 20 - 40 hr/wk". The docs set no weight below 20 hours — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- The square root compresses the range "to not overly privilege long-term members over newer contributors" — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Stated reason to use time: the formula "recognizes the local knowledge contributors gain over time, and uses that as a proxy for 'value to the commons'". Earlier start dates reward past work, and newcomers dilute existing weights — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Eligibility: open-source work, presence in R&D venues, at least 6 months of continuous work before inclusion. A break longer than one quarter makes a member "Inactive" — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Joining: an existing member opens a pull request with name, team, proposed weight, links to work and a short summary. Discussion stays open at least one week, then rough consensus. Conflicts of interest must be disclosed. Weights are updated onchain every quarter. Removal for poor work "has never been used" — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Members do not control the vesting funds. Governance covers parameters such as vest length — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Older contract docs say the part-time multiplier was first a number from 0 to 100 (50 = part-time). Historical weights are not adjusted when a member changes status — [HausDAO protocol-guild-contracts FLOW.md (mirror)](https://github.imc.re/HausDAO/protocol-guild-contracts/blob/main/docs/FLOW.md)
- Funding came from donors and DAOs, for example a 200,000 ENS pilot grant — [ENS EP1.9](https://docs.ens.domains/dao/proposals/1.9). Protocol Guild was also the top or a top recipient in Optimism Retro Funding rounds 2, 3 and 5 — [Optimism forum, RetroPGF/RF evolution & numbers, 2025-07-19](https://gov.optimism.io/t/retropgf-rf-evolution-numbers/10128)

**DAO task boards (Dework)**
- Dework is a task board where organisations post tasks with attached crypto bounties (a fixed price per task, set before the work). It reported more than 18,000 tasks and bounties in its 2022–2023 period — [DIA data blog](https://diadata.org/blog/post/dework-daos-and-contributors); [Decrypt, 2022](https://decrypt.co/101731/linkedin-for-daos-dework-raises-5m-seed-round-led-by-paradigm?amp=1)
- A secondary directory says the app was still running in September 2026. This is not an official source — [Solana Compass](https://solanacompass.com/projects/dework)
- DAO tooling has a weak business case. Tally, a DAO governance platform, wound down "citing lack of viable market for DAO tooling" — [Cointelegraph](https://cointelegraph.com/news/tally-winds-down-citing-lack-of-viable-market-for-dao-tooling)

### Inferences
- Protocol Guild is the closest Web3 match to QOLAB's hours-weighted pool. It differs in three ways: it counts months, not hours; it compresses with a square root; and peers, not a founder, approve each weight. These three choices cut logging cost and reduce disputes about individual hours.
- Slicing Pie's market-rate-per-role idea answers "how to set rates across roles". It imports outside salary levels, which is easy to explain but can look high in a small Belgian cooperative.
- Input-based systems say nothing about whether the work later proved useful. They need an output layer if output matters.

### Gaps
- Govrn status and its contribution-attestation results: not checked in this session.
- Protocol Guild vest length (often reported as 4 years) and total funds: not confirmed on the page read. Member count about 172 is my own count of the tables, not a stated number.
- No independent study of disputes or fairness in Slicing Pie teams was found.

## 2. Peer assessment (GIVE circles, SourceCred, Praise, Colony reputation)

### Takeaway
Peer systems let members split a fixed budget by judging each other. They capture work that metrics miss,
but every documented case reports popularity bias, visibility bias and high reviewer workload. SourceCred,
the most ambitious graph-based system, closed as an organisation in March 2022. The stated reasons were a
small team and no working onboarding, not a formula failure.

### Cited Findings
**Coordinape (GIVE circles)**
- Each member gets a fixed amount of GIVE tokens per epoch (a fixed period). Each person's share of all GIVE received sets their share of the circle's budget — [Allo / Gitcoin mechanism page: gift circles](https://allo-experts-frontend.vercel.app/mechanisms/gift-circles)
- Coordinape describes itself as a way for contributors to reward value "without cumbersome voting or black-box committees" — [Coordinape docs](https://docs.coordinape.com/)
- Practitioner write-up: Coordinape "can quickly become a contest of popularity". Visible members tend to receive more, which hurts people who work alone — [Mirror, "DAOs, Coordinape and beyond"](https://mirror.xyz/cryptouf.eth/BZzkfaoickx7YrGXuJc2i2VeyItF9d0JPr5mEC1A0Cg)
- Mitigations used: hide allocations during the epoch, ask members to write what they did at the start of the epoch, opt members out by default — [same source](https://mirror.xyz/cryptouf.eth/BZzkfaoickx7YrGXuJc2i2VeyItF9d0JPr5mEC1A0Cg)
- The gift-circle model is listed as "susceptible to favoritism or popularity contests" — [Allo mechanism page](https://allo-experts-frontend.vercel.app/mechanisms/gift-circles)

**SourceCred (cred graph, a PageRank-style score over contributions)**
- Cred came from dependencies and appreciation: whether others took up or liked a contribution, not raw activity — [Ellie Rennie, ethnography of the CredSperiment](https://ellierennie.medium.com/an-ethnography-of-sourcecreds-credsperiment-396a81efe355)
- The same ethnography says the project drifted away from its first goal of rewards that run in the background without human judgement — [Rennie](https://ellierennie.medium.com/an-ethnography-of-sourcecreds-credsperiment-396a81efe355)
- Wind-down post, 2022-03-28: "The current team is very small, and there did not seem to be enough collective will to continue." "The continuing lack of a functional onboarding structure made it seem unfeasible to onboard new contributors." Grain (the payout token) was pegged at $0.37 for redemption until May 1, and projects that tithed were asked to stop — [SourceCred Discourse](https://discourse.sourcecred.io/t/sourcecred-the-organization-is-winding-down/1383)
- The post gives no lesson on gaming or Goodhart's law (a measure that becomes a target stops being a good measure). It defers lessons to a later call — [SourceCred Discourse](https://discourse.sourcecred.io/t/sourcecred-the-organization-is-winding-down/1383)
- Commentary (secondary, not an official post-mortem): "Objective metrics are too gamable, i.e. per commit, per line of code. Subjective approaches are biased and do not scale." — [Littlefish research hub, "Why SourceCred failed"](https://tools.littlefish.foundation/littlefish-research-hub/all-docs/dao-tools/other-chains/why-sourcecred-failed)

**Token Engineering Commons (TEC) "Praise"**
- Members post short "praise" messages. Several quantifiers score each one on a Fibonacci scale (up to 134 in one version), and the average is used — [TEC handbook, Rules of Praise and Quantification](https://token-engineering-commons.gitbook.io/tec-handbook/archive/archived-content/fund-allocation-layer-and-tools/the-rewards-system/rules-of-praise-and-quantification)
- Round 6 notes: quantifiers disagreed on dismiss, score or mark duplicate. Social-media promotion got 0 from some and was dismissed by others. The author asked praise givers to describe action and effort more fully — [HackMD round 6 note](https://hackmd.io/alYgT1lFRoaV0oSG6paViQ)
- The Rewards DAO could change parameters only with community approval. Success criteria included "the community feels fairly rewarded" — [TEC handbook, Reward System](https://token-engineering-commons.gitbook.io/tec-handbook/cultural-components/working-groups/reward-system)
- The pages are archived; the current status of Praise at TEC is unclear — [TEC handbook archive](https://token-engineering-commons.gitbook.io/tec-handbook/archive/archived-content/praise-and-impact-hours)

**Colony (domain-scoped, decaying reputation)**
- Reputation is earned only when a task is paid in the colony's own token. Payment in other tokens gives no reputation. Reputation goes to the task's domain and all parent domains, and to the skill tag and its parents — [Colony whitepaper TL;DR: reputation](https://joincolony.github.io/colonynetwork/whitepaper-tldr-reputation)
- Every 600,000 blocks, reputation in every domain or skill halves: a half-life of about 3.5 months — [Colony docs: reputation](https://docs.colony.io/colonynetwork/tldr/reputation)
- Purpose of decay: reward steady contribution and keep reputation tied to recent work. Reputation cannot be transferred — [Colony docs: governance/reputation](https://docs.colony.io/learn/governance/reputation)
- Decay rate appears configurable per colony in development code — [colonyNetwork PR 1140](https://www.github.com/JoinColony/colonyNetwork/pull/1140)

### Inferences
- Peer systems answer "who decides" well: no single person decides. They answer "what was it worth" badly: they measure how visible and liked the work was.
- Colony's decay is the opposite of what a hardware project needs if value appears years later. A 3.5-month half-life wipes out the record of early design work before the product sells.
- SourceCred's lesson is about operations, not maths: a value graph needs people to maintain weights, onboard newcomers and handle disputes. A small cooperative must budget that admin time.

### Gaps
- Coordinape's product status in 2026 (still running, changed, or closed): not found. A search for a shutdown found nothing.
- No peer-reviewed study of bias in GIVE circles was found; evidence is practitioner commentary.
- Backdrop and Karma (contributor reputation tools): not researched in this session.
- No primary SourceCred post-mortem on gaming was found.

## 3. Output/impact-based and retroactive funding

### Takeaway
Retroactive funding pays after impact is visible. Optimism ran it at scale from 2021 to 2025, then paused it
on 2026-01-08 for at least 12 months. After two years its own analysts wrote that large rounds became
popularity contests and that "we don't (yet) have the data to show that retroactive funding produces
superior outcomes". Automatic output rewards tied to dependency counts (tea.xyz) produced mass spam.

### Cited Findings
**Optimism Retro Funding (RetroPGF)**
- Round sizes and voters: R1 $1M, 24 voters (quadratic vote); R2 10M OP, 74; R3 30M OP, 146; R4 10M OP, 133; R5 8M OP, 111 incl. 27 guests; R6 2.4M OP, 178 incl. 76 guests; R7 two tracks of up to 8M OP each, 6.6M OP allocated per track — [Optimism forum, RetroPGF/RF evolution & numbers, 2025-07-19](https://gov.optimism.io/t/retropgf-rf-evolution-numbers/10128)
- Design changes: R3 added a 17-vote quorum and a 5M OP cap per project. R4 used impact metrics and a 500K OP cap per badgeholder per project. R5 chose guest voters with a GitHub EigenTrust algorithm (a trust-graph score). R6 picked guests by random sortition. In R7 "Citizens and guest voters voted on the reward algorithms", not on projects — [same source](https://gov.optimism.io/t/retropgf-rf-evolution-numbers/10128)
- Lessons after two years (2024-11-05, OSO team): mega rounds "devolve into popularity contests"; annual feedback is too slow; voting on everything does not work; humans are good at relative comparisons and bad at absolute ones; data handles countable things but not nuance; "we don't (yet) have the data to show that retroactive funding produces superior outcomes" — [Optimism forum, Lessons learned from two years](https://gov.optimism.io/t/lessons-learned-from-two-years-of-retroactive-public-goods-funding/9239)
- Gaming: R5 created a "perverse incentive to divide work across multiple smaller contributions / teams"; R3 voters "felt overwhelmed" with more than 600 projects — [same source](https://gov.optimism.io/t/lessons-learned-from-two-years-of-retroactive-public-goods-funding/9239)
- Proposed fix: "metrics-driven, experts in the loop": metrics propose first allocations, experts refine them, metrics are back-tested against expert judgement — [same source](https://gov.optimism.io/t/lessons-learned-from-two-years-of-retroactive-public-goods-funding/9239)
- RetroPGF 3 review: no standard, verifiable, comparable impact metrics; heavy reliance on subjective criteria — [Optimism blog, RetroPGF 3 learnings](https://optimism.io/blog/retropgf-3-learnings-reflections)
- 2025 change: no more annual domain rounds; Season 7 "missions" with evaluation algorithms mixing quantitative and qualitative signals — [Optimism forum, The evolution of Retro Funding in 2025](https://gov.optimism.io/t/the-evolution-of-retro-funding-in-2025/9414)
- Pause, 2026-01-08: "the Retro Funding program will be paused to reevaluate how it fits into Optimism's long term strategy" and "will not run for at least the next 12 months". About 775M OP reserved for it may be reallocated, subject to governance — [Optimism blog, Season 9: from experiment to organization](https://www.optimism.io/blog/season-9-from-experiment-to-organization); [Optimism forum, Guide to Season 9](https://gov.optimism.io/t/guide-to-season-9/10529)
- The original 2021 idea was "impact = profit": fund public goods after the fact, in proportion to proven impact. (Primary source not re-read in this session; check before quoting.) — [Optimism, "Retroactive Public Goods Funding", 2021](https://medium.com/ethereum-optimism/retroactive-public-goods-funding-33c9b7d00f0c)

**Gitcoin Grants**
- Gitcoin closed its Grants Stack software and Grants Lab unit by 2025-05-27 — [Gitcoin forum, Sunsetting Grants Stack](https://gov.gitcoin.co/t/focusing-gitcoins-future-sunsetting-grants-stack-eol-may-2025/20333); [The Block, 2025-04-25](https://www.theblock.co/post/352055/ethereum-public-goods-funding-protocol-gitcoin-winding-down-its-software-division)
- GG24 (Oct–Nov 2025, first "Gitcoin 3.0" round) ran six mechanisms at once: quadratic funding, Deep Funding, MACI private voting, conviction voting, retroactive funding and peer-reviewed hypercerts. It distributed over $1.8M across six domains — [Gitcoin case study GG24](https://gitcoin.co/case-studies/gg24-first-funding-round-of-gitcoin-3-0)
- Sybil defence (fake identities): GG22 adopted COCM plus Passport model-based detection as default — [Gitcoin forum, GR1 → GG24](https://gov.gitcoin.co/t/gitcoin-grants-rounds-gr1-gg24/25253)

**Hypercerts (impact certificates)**
- GreenPill's 2023 pilot with quadratic funding found minting easy but evaluation the hard part; one round cannot create a working impact market — [Gitcoin case study, GreenPill hypercerts experiment](https://gitcoin.co/case-studies/greenpill-hypercerts-experiment-impact-certificates-in-practice)
- 2025: a Gitcoin round for "Ecocert" environmental hypercerts, applications 2025-03-17 to 04-16 — [Gitcoin forum, GG23 Hypercerts for Nature Stewards report](https://gov.gitcoin.co/t/gg23-hypercerts-for-nature-stewards-full-round-report/20975)
- I found no independent evidence of a working secondary market for hypercerts — (see Gaps)

**Dependency splits: Drips and Deep Funding**
- Drips: a Drip List sends funds to up to 200 recipients with percentage shares; lists can nest; each project can set its own splits to its dependencies, paid out monthly — [Drips docs](https://docs.drips.network/); [Drips blog, dependency funding](https://drips.network/blog/posts/dependency-funding-with-drips)
- Deep Funding (designed by Vitalik Buterin): AI models propose weights for edges of a dependency graph; a human jury scores a random sample of edges; the model closest to the jury sets the allocation. First pool $250,000 ($170,000 to projects) — [Gitcoin mechanism page, Deep Funding](https://gitcoin.co/mechanisms/deep-funding); [ethresear.ch, Deep Funding: a prediction market for open-source dependencies](https://ethresear.ch/t/deep-funding-a-prediction-market-for-open-source-dependencies/23101)
- Pilot size: about 4,300 repositories (34 seeds plus dependencies) and about 50–70 jurors — [HackMD Deep Funding note](https://hackmd.io/@carlb/deepfunding)

**tea.xyz (automatic rewards by dependency rank)**
- Mechanism abused: packages carry a `tea.yaml` with a wallet address; spammers build large trees of junk packages that depend on each other — [Socket, 2024](https://socket.dev/blog/tea-xyz-spam-plagues-npm-and-rubygems-package-registries)
- About one in four npm packages published in Q2 2024 were tied to Tea (Phylum estimate); Tea shut down incentive rewards in April 2024 after about 15,000 spam packages — [The Register, 2025-12-17](https://www.theregister.com/2025/12/17/tea_ceo_fends_off_token_farmers/)
- Late 2025: Amazon reported more than 150,000 packages linked to Tea token farming — [SecurityWeek](https://www.securityweek.com/amazon-detects-150000-npm-packages-in-worm-powered-campaign/); Socket said it is the same spam it had tracked for nearly two years — [Socket](https://socket.dev/blog/tea-protocol-spam-floods-npm-but-its-not-a-worm)
- A SCORED '25 paper found 93.8% of identified Tea packages were still live on npm — [LDK lab paper](https://ldklab.github.io/assets/papers/scored25-teaspam.pdf)

### Inferences
- Pure output metrics are gamed as soon as money follows them (tea.xyz, project splitting in Optimism R5). Pure human voting on outputs becomes a popularity contest at scale.
- The direction of travel at Optimism and Gitcoin is "algorithm proposes, small expert group spot-checks, voters choose the algorithm". Deep Funding uses the same split: a model proposes, a jury samples. This is a way to value output without one person deciding.
- The pause of the largest retro program is not proof that retro funding failed. The stated reason is strategy and focus on the OP Stack. It does show that even a large funder could not show better outcomes after four years.

### Gaps
- Status of Optimism Retro Funding after the 12-month pause (from January 2027): unknown at research date.
- No hard adoption numbers for hypercerts in 2026. A claim of "$2M in retroactive funding" came from a consultancy blog and was not confirmed.
- Radicle's link to Drips: not confirmed in sources read.

## 4. Hybrid approaches (effort baseline plus output bonus; budgets per domain then peer split)

### Takeaway
The working hybrids separate two questions. First, how big is the pot for a domain or period (set ex ante
by budget or ex post by measured output). Second, how is the pot split inside (by time weight or peer
review). No source shows a long-running, documented "hours baseline plus output bonus" scheme in Web3.

### Cited Findings
- Coordinape: the circle budget is set first; GIVE only splits it inside the epoch — [Allo mechanism page](https://allo-experts-frontend.vercel.app/mechanisms/gift-circles)
- Colony: payment and reputation are scoped to a domain, so one team's budget does not leak to another — [Colony whitepaper TL;DR](https://joincolony.github.io/colonynetwork/whitepaper-tldr-reputation)
- Protocol Guild as a two-level system: outside funders reward the Guild as a whole (output: Optimism Retro rounds named it a top recipient); inside, the split is by time weight — [Optimism forum numbers](https://gov.optimism.io/t/retropgf-rf-evolution-numbers/10128); [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Optimism R4–R7: voters chose metrics and algorithms, not individual payouts — [Optimism forum numbers](https://gov.optimism.io/t/retropgf-rf-evolution-numbers/10128)
- Gitcoin GG24: several mechanisms in parallel, each for a different domain — [Gitcoin GG24 case study](https://gitcoin.co/case-studies/gg24-first-funding-round-of-gitcoin-3-0)
- Bounties (Dework) price output before the work, a fixed price per task — [DIA data blog](https://diadata.org/blog/post/dework-daos-and-contributors)

### Inferences
- For QOLAB: hours (or months with a part-time factor) for the yearly pool, and a dependency-graph split for the scoped royalty, follow the same two-level pattern as Protocol Guild plus Drips. The royalty pot is set by sales (output); the split inside uses the graph.
- To avoid one person deciding the graph weights, the Deep Funding pattern fits: anyone proposes weights, a small rotating jury checks a random sample of edges, and the proposal closest to the jury wins.

### Gaps
- No documented case of a cooperative or DAO running "hours baseline + impact bonus" for 3+ years with published results.

## 5. Cooperative-world analogues

### Takeaway
Worker cooperatives mostly value labour by input. Mondragon credits profit to members' internal capital
accounts in proportion to hours worked and pay level, and pays the balance out on exit. Platform
cooperatives like Stocksy reward output: a royalty per sale plus a discretionary year-end patronage.

### Cited Findings
- Mondragon: profits are shared in proportion to hours worked and pay level; from 1966 all profit shares went into members' capital accounts — [Matt Bruenig, review of *Making Mondragon*, 2013](https://mattbruenig.com/2013/05/15/mondragon-cooperatives-use-capital-accounts/)
- About 30% of net profit goes to workers; members get it in their capital account, temporary workers in cash (undated source; check) — [Mondragon: Humanity at Work PDF](https://caribed.scholasticahq.com/api/v1/articles/124007-mondragon-humanity-at-work.pdf)
- Interest on capital accounts is paid in cash; the balance is repaid on leaving or retiring; the General Assembly can reduce capital accounts to cover losses — [Ellerman, Internal capital accounts, 1983](https://ellerman.org/wp-content/uploads/2025/12/Ellerman_Internal-capital-accounts_1983.pdf); [Case 11.4 Social Investment at Mondragon](https://files.uniteddiversity.coop/Cooperatives/Mondragon/Case%2011.4%20-%20Social%20Investment%20at%20Mondragon.pdf)
- Stocksy United (photographers' platform co-op): 50% royalty on standard licences, 75% on extended, plus year-end patronage — [Wikipedia, Stocksy United](https://en.wikipedia.org/wiki/Stocksy_United)
- Stocksy patronage is at the Board's discretion when there is a surplus; paid for fiscal years 2015, 2016, 2017, 2019 and 2020, about $1.6M in total — [Stocksy support, What is patronage?](https://support.stocksy.com/hc/en-us/articles/360052559271); [Stocksy news, patronage](https://news.stocksy.com/patronage/)
- Class A members get 5% of the patronage amount, split equally — [Stocksy rules](https://stocksy.com/legal/rules)

### Inferences
- Mondragon is the long-running proof (60 years) that an input measure (hours times pay grade) can be accepted as fair by members if it is simple and decided collectively.
- Stocksy shows that output-based pay (royalty per sale) works when the output is a sale that the platform records automatically. Hardware sales of a product that embodies a contribution are of this kind; the hard part is the split between contributors, not the measurement of the sale.

### Gaps
- FairShares model and Loomio: not researched in this session.
- How Stocksy splits patronage among Class B/C members (by sales or equally): not found.
- Current Mondragon percentages: sources are old or undated.

## 6. Evidence on gaming and measurement cost; what communities concluded after 2–5 years

### Takeaway
Every metric that paid money was gamed (tea.xyz; project splitting in Optimism). Every peer system drew
complaints of popularity bias. The main hidden cost is human review time. The surviving systems are either
very simple (Protocol Guild: months and a part-time factor) or split into "algorithm proposes, humans
spot-check".

### Cited Findings
- tea.xyz: spam led to rewards being shut down in April 2024 and spam continued in 2025 — [The Register](https://www.theregister.com/2025/12/17/tea_ceo_fends_off_token_farmers/)
- Optimism: popularity contests, voter overload, project splitting, and no proof of better outcomes after two years — [Optimism forum lessons](https://gov.optimism.io/t/lessons-learned-from-two-years-of-retroactive-public-goods-funding/9239)
- A forum critic argued the move to metrics may have looked better only because R4 had fewer projects (200 vs 500) — [Optimism forum, evolution of Retro Funding in 2025](https://gov.optimism.io/t/the-evolution-of-retro-funding-in-2025/9414)
- SourceCred: closed for team size and onboarding reasons after about 2 years of the CredSperiment — [SourceCred Discourse](https://discourse.sourcecred.io/t/sourcecred-the-organization-is-winding-down/1383)
- Coordinape: visibility and popularity bias — [Mirror](https://mirror.xyz/cryptouf.eth/BZzkfaoickx7YrGXuJc2i2VeyItF9d0JPr5mEC1A0Cg)
- TEC Praise: quantifiers disagreed on basic scoring rules — [HackMD round 6](https://hackmd.io/alYgT1lFRoaV0oSG6paViQ)
- Protocol Guild: removal for low performance "has never been used"; membership by peer PR and rough consensus — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)

### Inferences
- Measurement cost grows with the number of items judged. Optimism R3 (600+ projects) overloaded voters. A small cooperative with few contributors can afford peer review per year, but not per task.
- Goodhart risk is highest where payment is automatic and anyone can enter (tea.xyz). It is lowest where membership is curated by peers (Protocol Guild).

### Gaps
- No quantitative study of admin hours per mechanism was found.

## 7. Fit for hardware, where output value appears years later

### Takeaway
No studied community values hardware contributions by output at the time of work. The evidence supports:
time-based weights now (simple, peer-approved, compressed), and an output-based split later, triggered by
real sales and allocated by a dependency graph whose weights a group, not one person, sets and checks.

### Cited Findings
- Time as a proxy for value to the commons, with square-root compression and part-time factor — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Retroactive valuation waits until impact is visible — [Optimism Season 9 post](https://www.optimism.io/blog/season-9-from-experiment-to-organization); [Optimism lessons](https://gov.optimism.io/t/lessons-learned-from-two-years-of-retroactive-public-goods-funding/9239)
- Dependency splits pass revenue down to the parts a product uses — [Drips docs](https://docs.drips.network/)
- Jury spot-checks of proposed graph weights — [ethresear.ch Deep Funding](https://ethresear.ch/t/deep-funding-a-prediction-market-for-open-source-dependencies/23101)
- Decaying reputation (Colony, half-life about 3.5 months) favours recent work — [Colony docs](https://docs.colony.io/colonynetwork/tldr/reputation)
- Royalty per sale in a cooperative (Stocksy) — [Wikipedia, Stocksy United](https://en.wikipedia.org/wiki/Stocksy_United)

### Inferences
- Do not use decay on the output leg; hardware value comes late.
- Record the graph links (which design work a product uses) at release time, when people remember, even though payment comes years later. A product's bill of materials can serve as the graph skeleton, similar to a software dependency tree in Drips.
- Keep anyone from adding junk nodes to the graph: only curated contributors and released products, like Protocol Guild's peer review, to avoid tea.xyz-style spam.
- Ways to avoid one person deciding: peer PR plus one-week review (Protocol Guild); voters pick the algorithm, not the payouts (Optimism R7); random jury samples (Deep Funding).

### Gaps
- No documented open-hardware project that ran retroactive or royalty-graph splits for years was found in this session.
