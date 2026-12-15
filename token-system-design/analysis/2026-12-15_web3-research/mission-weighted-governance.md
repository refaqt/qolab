<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# Mission-weighted governance: giving decision power to people who advance the mission, not to capital

Research date: 2026-12-15. Each finding carries the date of the event or source where known.
Facts are marked as facts. Opinions and vendor claims are marked as such. Inferences for Refaqt are in the "Inferences" blocks only.

Refaqt proposal, for reference: one class of vote-only shares at EUR 1 (no profit right); a member may hold
N = max(1, floor(sqrt(V/1000))) shares, where V is decayed accepted contribution (decay 25%/year); a vote cap per member;
investors get a bond with no vote; a "golden" veto share held by a foundation; day-to-day decisions in sociocracy-style circles by consent.

---

## 1. Non-transferable reputation and role-based voting (Colony, DAOstack, Optimism, soulbound tokens, Hats, Protocol Guild, Ethereum rough consensus)

### Takeaway
Non-transferable, decaying, domain-scoped reputation exists in production (Colony, Protocol Guild), but the best-known
"two-house" experiment, Optimism's Citizens' House, was paused indefinitely in June 2026 because participation was low and falling.
The designs that last are small, peer-reviewed membership lists with a square-root weight (Protocol Guild), not large open reputation markets.

### Cited Findings

**Colony (reputation by domain, with decay)**
- Colony reputation is earned mainly by receiving the colony's native token as payment for work; stablecoin payments earn no reputation; reputation can also be awarded manually in special cases. — [Colony docs: Reputation](https://docs.colony.io/learn/governance/reputation)
- Reputation is scoped: a payment earns reputation in the recipient's team and all parent teams up to Root, "They do not earn any reputation in child Teams or sibling Teams." — [Colony docs](https://docs.colony.io/learn/governance/reputation)
- Decay: every 600,000 blocks a user's reputation in each team is halved, a half-life of about 3.5 months; the docs say decay "incentivizes consistent contribution." — [Colony docs](https://docs.colony.io/learn/governance/reputation); [Colony whitepaper tl;dr](https://docs.colony.io/colonynetwork/tldr/reputation)
- Reputation cannot be transferred between accounts. — [Colony docs](https://docs.colony.io/learn/governance/reputation)
- Colony requires both native tokens and reputation to create motions, raise disputes and vote. — [Colony docs](https://docs.colony.io/learn/governance/reputation)
- Global reputation state is kept by "reputation mining", which resembles proof-of-stake consensus; miners who submit false results lose their stake. — [Colony docs: Reputation mining](https://docs.colony.io/colonynetwork/tldr/reputation-mining)
- A colonyNetwork pull request shows that decay rates can be set per colony (root permission needed). — [GitHub PR 1140](https://www.github.com/JoinColony/colonyNetwork/pull/1140)

**DAOstack holographic consensus (2018–2019 design)**
- Predictors stake GEN tokens on whether a proposal will pass ("upstake") or fail ("downstake"); correct predictors are rewarded, wrong predictors lose stake. The DAO itself downstakes a fixed amount on each proposal to pay predictors to look for good proposals. — [DAOstack Genesis Protocol docs](https://daostack-1.gitbook.io/v1/introduction/holographic-consensus-overview/genesis-protocol)
- Proposals with enough predicted support are "boosted" and then need only a relative majority; regular proposals need an absolute majority (>50%). — [DAOstack Holographic Consensus explainer](https://daostack-1.gitbook.io/hackers-kit/v1/architecture-and-holographic-consensus/holographic-consensus-explainer)
- Voting power in DAOstack DAOs was non-transferable "reputation", separate from the GEN prediction token. — [An Explanation of DAOstack in Fairly Simple Terms](https://medium.com/daostack/an-explanation-of-daostack-in-fairly-simple-terms-1956e26b374)
- A peer-reviewed paper titled "The rise and fall of DAOstack: lessons for decentralized autonomous organizations" studies the mechanism in production. I could not read it (HTTP 403). — [PeerJ CS 3320](https://peerj.com/articles/cs-3320)

**Optimism bicameral governance (Token House + Citizens' House)**
- Token House: OP token holders vote directly or by delegation; most proposals have a two-week review and a one-week vote; all votes need a quorum of 30% of votable OP supply; proposals need explicit approval from four of the top 100 delegates (Foundation proposals excepted). — [Optimism Governance FAQ](https://docs.optimism.io/governance/gov-faq.md)
- Citizens' House veto: in 2025 the Citizens' House had a one-week window to veto protocol upgrades approved by the Token House. — [OP Bulletin, gov.optimism.io](https://gov.optimism.io/t/op-bulletin-weekly-news-and-insights-on-the-optimism-collective/7817/12)
- Season 8 (2025) citizen selection: three groups. Chains qualify by ≥2% of Superchain revenue share or top-15 by revenue; apps by ≥0.5% of gas or top-100 by gas, one app one vote; end-users must have a first Superchain transaction before 1 June 2024 and pass proof of personhood; user citizens capped at 1,100 (another outlet says 1,000). Citizens are manually reviewed for Sybil activity by the Foundation. — [Optimism: Eligibility framework](https://community.optimism.io/citizens-house/citizenship-eligibility-requirements); [CoinCentral](https://coincentral.com/?p=48257) (sources conflict on the cap)
- Group weights were set per proposal type; one Season 8 proposal (later cancelled) listed Delegates 50% and Chains, Apps and Users 16.67% each. — [vote.optimism.io proposal](https://vote.optimism.io/proposals/82010740107682359648530087210900888903489727712006745861944474736554946576118)
- Season 9 eligibility window ran 1 August 2025 – 31 December 2025; users needed at least 2 Superchain transactions a month in at least 3 distinct months. — [Optimism Citizens' House docs](https://community.optimism.io/citizens-house/citizenship-eligibility-requirements)
- **Result (3 June 2026):** Governance Update #12 says the Foundation decided to "pause operation of the Citizens House for the indefinite future", because participation among Chains, Apps and Users "has been low and decreasing"; it also announces proposals to deprecate the Grants Council, the Milestones and Metrics Council and the Developer Advisory Board, and to transfer management of the ETH and OP treasury to the Foundation (Voting Cycle #55). — [Governance Update #12](https://gov.optimism.io/t/governance-update-12/10697)
- Opinion (forum commenters): "a veto isn't shared power, it's a failsafe." — [search summary of gov.optimism.io discussion](https://gov.optimism.io/t/joint-house-community-calls-summaries-season-7/9650) (opinion, not verified as a direct quote)

**Soulbound tokens ("Decentralized Society", May 2022)**
- Weyl, Ohlhaver and Buterin propose non-transferable "soulbound" tokens (SBTs) held by "Souls" to encode commitments, credentials and affiliations, giving provenance and reputation. — [SSRN 4105763](https://papers.ssrn.com/abstract=4105763)
- For governance, the paper proposes using SBT constellations to tell unique Souls from probable sybils, to deny votes to likely sybils, and to give more voting power to Souls with more reputable SBTs; it also proposes correlation discounts on plural voting. — [RadicalxChange PDF of the paper](https://www.radicalxchange.org/updates/papers/desoc.pdf); [Microsoft Research listing](https://www.microsoft.com/en-us/research/?p=891015)
- I found no production governance system that uses SBT-weighted voting at scale as of December 2026 (see Gaps).

**Hats Protocol (roles as revocable tokens)**
- Hats Protocol describes itself as "DAO-native roles and credentials" supporting "revocable delegation of authority and responsibility." — [Hats Protocol GitHub](https://github.com/Hats-Protocol/hats-protocol); [ethereum.org tool page](https://ethereum.org/developers/tools/hats-protocol/)
- Each hat has an eligibility module (who may wear it, automatic grant/revoke) and a toggle module (whether the hat is active). — [Hats Modules launch post](https://hats.mirror.xyz/xAk_yb7dDL1OLBx8nq47Ni7V1SuiC6L6B-49u7vz520)
- Risk noted by the project: if a multisig wears an admin hat or is an eligibility/toggle module on a signer hat, signers may be able to change the multisig's threshold or owners. — [hats-zodiac README](https://github.com/Hats-Protocol/hats-zodiac)

**Protocol Guild (Ethereum core contributors)**
- Eligibility: contribute continuously for at least 6 months before inclusion; open-source work; roughly full-time; part-time (20–40 h/week) gets 0.5× weight; up to 3 months break allowed, then "Inactive". — [Protocol Guild docs: Membership](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Weight: time_weight = SQRT((months since start − months inactive) × full_or_part_time); "The final step of the formula uses a Square Root to compress the weight range." — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Note: the worked example on the same page does not match the formula (24 months full-time shown as 6.00, which is √36). — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Adding members: an existing member opens a pull request with name, team, weight and links to eligible work; at least one week of discussion; "After one week of rough consensus, the PR should be merged or rejected." Involuntary removal for misconduct "has never been used." — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- "Governance does not include any control over any vesting funds." — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- About 172 active members listed on the page (my own count of team headers, December 2026). — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Membership changes are ratified on-chain each quarter by a DAO. — [Arbitrum forum post on Protocol Guild](https://forum.arbitrum.foundation/t/making-the-dao-exciting-again-nominate-my-project-for-the-upcoming-pguild-daos-audit/30952)

**Ethereum-style rough consensus / proof of participation (opinion)**
- Buterin (16 August 2021): "The most important thing that can be done today is moving away from the idea that coin voting is the only legitimate form of governance decentralization." He argues coin voters are collectively but not individually accountable, and suggests proof-of-personhood, proof-of-participation (votes only for people who contributed work) and limited governance. — [Cointelegraph summary](https://cointelegraph.com/news/vitalik-thinks-token-based-decentralized-governance-is-holding-defi-back); [The Defiant](https://thedefiant.io/news/defi/vitalik-critiques-governance)

### Inferences
- Protocol Guild is the closest working analogue to Refaqt's design: peer-accepted contribution, a square root to compress weight, inactivity rules, and money flows separated from governance. Its weight is based on time, not on euro-valued work; this avoids putting a price on contributions (relevant to the Refaqt mistake "unit price on a growing pool").
- Colony's half-life is about 3.5 months. Refaqt's 25%/year decay gives a half-life of about 2.4 years (ln 0.5 / ln 0.75 ≈ 2.41). Refaqt's decay is much slower, so past contributors keep power longer. This is a design choice, not an error; it should be stated openly.
- Optimism's pause (June 2026) suggests that a second house of non-token "citizens" fails when citizens have little to do and little reason to show up. Refaqt's circles give members real day-to-day work, which is different from a once-a-season vote. Still, low turnout is the main risk to plan for.
- Role tokens (Hats) map well onto sociocracy circle roles, but the legal power still sits in the general meeting and the board (see section 7).

### Gaps
- I could not read the PeerJ paper "The rise and fall of DAOstack" (403). Its findings on boosted proposals and participation are unknown here.
- I did not find Optimism data on how often the Citizens' House actually used its veto, or turnout numbers per season.
- I found no live governance system that weights votes by soulbound tokens at scale.
- Gitcoin steward programme details (selection, current status in 2026) were not researched in depth.

---

## 2. Quadratic voting (QV) and quadratic funding (QF)

### Takeaway
QV has a clean theory (cost = votes², asymptotically efficient), but it needs strong identity and anti-collusion tools. Real uses are
small and mostly advisory (Colorado 2019) or funding rounds (Gitcoin) that need heavy sybil defence. A Colorado court called the 2024 version illegal.

### Cited Findings
- Theory: voters buy votes paying the square of the number of votes; only a quadratic cost gives marginal cost linear in votes, which gives welfare optimality when the value of votes is proportional to the value of changing the outcome. — [Lalley & Weyl, AEA Papers and Proceedings 108 (2018): 33–37](https://www.aeaweb.org/doi/10.1257/pandp.20181002); [Microsoft Research listing](https://www.microsoft.com/en-us/research/?p=891021)
- Efficiency: QV is asymptotically efficient as voter numbers grow; inefficiency decays roughly as 1/N. — [Lalley & Weyl, "Nash Equilibria for Quadratic Voting", arXiv 1409.0264](https://arxiv.org/pdf/1409.0264)
- Colorado House Democratic Caucus, spring 2019: first QV use to rank budget bills, with RadicalxChange and Democracy Earth; results were anonymous and non-binding; the poll "resulted in a clear prioritization." — [RadicalxChange wiki](https://www.radicalxchange.org/wiki/colorado-qv/)
- Top 2019 vote-getter was a paid family leave bill. — [Colorado Politics, 28 April 2021](https://www.coloradopolitics.com/2021/04/28/quadratic-voting-or-how-general-assembly-democrats-decide-what-to-fund-at-the-last-minute-904cf05e-a848-11eb-b88b-0fd0973b21f6)
- In January 2024 a Denver District Court ruled the caucus quadratic voting system illegal; it was replaced by a preference voting process in April 2024. — [Colorado Politics, 21 April 2024](https://www.coloradopolitics.com/2024/04/21/the-votes-are-in-and-heres-what-colorado-lawmakers-want-to-spend-money-on/) (the ruling's legal reasoning was not read; see Gaps)
- Gitcoin GG20 (2024) used Connection-Oriented Cluster Matching (COCM) plus Passport model-based detection as sybil defences; COCM alone moved 180,233.84 DAI of matching compared with plain QF plus Passport. — [Gitcoin forum: Sybil resistance strategy for GG20](https://gov.gitcoin.co/t/our-sybil-resistance-strategy-for-gg20/18524) (self-reported)
- Gitcoin claims that in simulations, 1,000 new sybils net only about 0.2 percentage points of extra funding for a project under COCM. — [Gitcoin forum GG20](https://gov.gitcoin.co/t/our-sybil-resistance-strategy-for-gg20/18524) (self-reported)
- Gitcoin GG22: model-based detection gave "greater sybil resistance than the stamp-based system without any of the user friction", but sometimes wrongly flags new users with little on-chain history. — [Gitcoin forum GG22 results](https://gov.gitcoin.co/t/gg22-oss-program-matching-results/19645)
- Gitcoin Passport was acquired by Holonym Foundation (announced 10 February 2025) and renamed Human Passport; about 2 million users and 35 million credentials were cited; price reported as USD 10 million by Cointelegraph, "undisclosed" by CoinDesk. — [human.tech blog](https://human.tech/blog/from-gitcoin-passport-to-human-passport-we-re-now-part-of-human-tech); [Cointelegraph](https://cointelegraph.com/news/zk-identity-holonym-acquire-gitcoin-passport-10-million)
- MACI (Minimal Anti-Collusion Infrastructure): voters can change their key, so a briber cannot be sure the bribe worked; receipt-freeness means no voter can prove how they voted except to the coordinator. Weakness: collusion resistance depends on an honest coordinator, who can also refuse to publish results. — [MACI docs](https://maci.pse.dev/docs/v0.x/introduction); [PSE MACI report](https://reports.pse.dev/reports/Applied_ZKP_Primitives/MACI/MACI.pdf)
- Proposed fixes spread the coordinator role over a committee (CRISP) or "Guardians" holding key parts (MACI v3 proposal). — [ethresear.ch CRISP](https://ethresear.ch/t/collusion-resistant-impartial-selection-protocol-crisp/18804)

### Inferences
- Refaqt's sqrt(V/1000) rule is not QV. QV makes the voter pay a squared cost per decision. Refaqt instead compresses an earned stock (contribution) with a square root. The sybil risk is different: under QV, splitting one person into many wallets wins votes; under Refaqt's rule, splitting V across fake members also wins (sqrt is concave: two members with V/2 each get more shares than one with V). Peer acceptance of contributions and known-identity membership (a cooperative register) are the defence. A cooperative already knows its members by name, which removes most of the Web3 sybil problem.
- Concrete numbers for the Refaqt rule: V = 1,000 → 1 share; 4,000 → 2; 9,000 → 3; 100,000 → 10; 1,000,000 → 31. Splitting V = 100,000 across 4 people of 25,000 each gives 4 × 5 = 20 shares instead of 10.

### Gaps
- I did not read the Denver District Court ruling. Its legal basis (likely state open-meeting or legislative rules) is unknown here.
- No independent (non-Gitcoin) evaluation of COCM was found.

---

## 3. Conviction voting, futarchy, optimistic/veto governance, delegation, rage-quit

### Takeaway
These tools solve specific problems: conviction voting (continuous funding by long-term stake), futarchy (market-decided proposals),
dual governance (a veto for the affected group), rage-quit (exit as protection). All of them weight by tokens or money, so none of them, alone,
gives power to mission contributors. Their useful parts for Refaqt are the shapes: a delay plus veto for the protected group, and an exit right.

### Cited Findings
**Conviction voting (1Hive Gardens, Token Engineering Commons)**
- Members stake tokens on proposals at any time; voting power ("conviction") grows over time with a configurable half-life; funding proposals pass when conviction crosses a threshold that depends on funds requested versus funds available. — [Gitcoin mechanism page: conviction voting](https://gitcoin.co/mechanisms/conviction-voting); [TEC handbook](https://token-engineering-commons.gitbook.io/tec-handbook/archive/archived-content/fund-allocation-layer-and-tools/conviction-voting-funding)
- 1Hive used conviction voting to allocate HNY from a common pool, with signalling proposals (no funds) and funding proposals. — [Introducing Gardens](https://gardens.substack.com/p/introducing-gardens)
- History of the mechanism. — [BlockScience: A Brief History of Conviction Voting](https://medium.com/block-science/a-brief-history-of-conviction-voting-ad4ca4eb4aee)

**Futarchy (MetaDAO, Solana)**
- Each proposal gets PASS and FAIL markets; if PASS keeps at least a 3% time-weighted price lead over FAIL, the proposal passes. — [Galaxy Research: The State of Onchain Futarchy](https://www.galaxy.com/insights/research/the-state-of-onchain-futarchy)
- Q4 2025: MetaDAO's first quarter with operating income, about USD 2.51 million in fees. — [Pine Analytics, Q4 2025 report](https://pineanalytics.substack.com/p/metadao-q4-2025-quarterly-report) (secondary analyst)
- mtnCapital's ICO on MetaDAO's futarchy launchpad raised about USD 5.7 million (April 2025). — [Blockworks](https://blockworks.co/news/understanding-futarchy-on-solana)

**Optimistic governance with a veto (Lido dual governance)**
- LIP-28 approved on Snapshot 8 May 2025; on-chain approval 30 June 2025; Lido gives 4 July 2025 as go-live (press says 30 June). — [Lido: Dual Governance overview](https://blog.lido.fi/dual-governance-overview); [The Block, 28 June 2025](https://www.theblock.co/post/360212/lido-dao-votes-to-enable-dual-governance-giving-stakers-veto-power) (dates conflict)
- stETH holders who lock more than 1% of supply start "veto signalling", which delays DAO proposals by 5 to 45 days depending on opposition; at 10% "rage quit" starts and blocks all governance until escrowed tokens are withdrawn. — [Lido Dual Governance 101](https://blog.lido.fi/dual-governance-101-explainer/); [Lido DG guide](https://docs.lido.fi/guides/dg-guide)

**Rage-quit (Moloch DAO, 2019)**
- A member can burn shares and withdraw a pro-rata share of the treasury; in Moloch v1, proposals have a 7-day grace period after the vote so members who voted No (or did not vote) can exit before execution. — [MolochDAO: a primitive solution](https://medium.com/metacartel/molochdao-a-primitive-solution-d11cc522b18e); [Moloch source fork](https://github.com/sc-forks/moloch)
- Later Moloch versions separate "shares" (vote + treasury claim) from "loot" (treasury claim, no vote). — [CoinMarketCap glossary: rage quit](https://coinmarketcap.com/academy/glossary/rage-quit) (single secondary source; check contract docs)

**Delegation (Arbitrum, Optimism)**
- Arbitrum, January 2025: LobbyFi was the top delegate with 20.71M ARB voting power; voters per proposal remained below the category average. — [Arbitrum Governance Analytics, January 2025](https://forum.arbitrum.foundation/t/arbitrum-governance-analytics-january-report/28390)
- LobbyFi is a vote-selling service; its top position shows that delegation can concentrate power in paid vote markets. — [Arbitrum Governance Analytics, January 2025](https://forum.arbitrum.foundation/t/arbitrum-governance-analytics-january-report/28390) (the description of LobbyFi as a vote market is my reading; verify)
- Curialab analysis: "whales" hold 83%–87% of Arbitrum voting power (date not confirmed). — [Arbitrum forum: Curialab](https://forum.arbitrum.foundation/t/quantifying-decentralization-analysis-of-voting-power-in-arbitrum-dao-by-curialab/30161)
- Delegate Incentive Program final report (May–October 2025) describes increasing concentration and dependence on a few delegates to reach quorum. — [DIP v1.7 final report](https://forum.arbitrum.foundation/t/dip-v1-7-final-report-from-engagement-to-rewards-a-comprehensive-analysis-of-the-delegate-incentives-program-may-october-2025/30371)

### Inferences
- Lido's model is a good template for Refaqt's golden share: the protected party does not run the company; it can delay and, past a threshold, block. Refaqt's foundation veto is the same shape, but written in the articles of association.
- Rage-quit has a cooperative equivalent already in Belgian law: a member's right to withdraw (uittreding) and get back at most the paid-in amount. Refaqt's vote-only EUR 1 shares make exit cheap and clean; there is no treasury claim to run with.
- Futarchy and conviction voting weight by money or stake, so they do not answer the founder's question. They may help for small budget allocation inside a circle, but they are not needed.

### Gaps
- I found no public data on how often Lido's veto signalling has been triggered since July 2025.
- I did not verify the exact conviction formula in the Gardens contracts.

---

## 4. Failures: plutocratic capture, governance attacks, apathy, delegate concentration

### Takeaway
Every major governance attack used transferable voting power that could be bought, borrowed or acquired in an exploit, combined with low turnout.
Non-transferable votes held by named members remove the main attack path; low turnout remains the main residual risk.

### Cited Findings
- **Beanstalk (17 April 2022):** the attacker posted BIP-18/19 (disguised as a Ukraine donation), then used a flash loan to get about 70% of Stalk (voting power), enough for a supermajority, and called emergencyCommit(); losses about USD 182 million, attacker netted about USD 76–80 million. Beanstalk had no flash-loan-resistant vote counting. — [CertiK](https://www.certik.com/skynet-report/revisiting-beanstalk-farms-exploit); [DeFi Safety](https://medium.com/defi-safety/the-beanstalk-bean-exploit-b038f4d324ea); [The Paypers](https://thepaypers.com/cryptocurrencies/beanstalk-reports-usd-182-mln-attack--1255816)
- **Build Finance DAO (February 2022):** a large holder passed a proposal (10 February) that gave control of minting keys, governance contract and treasury; the Discord bot did not flag it; the attacker minted 1,107,600 BUILD and later about 1 billion more, drained pools; losses about USD 470,000. CryptoSlate's view: the attacker "did not break any rules." — [The Block](https://www.theblock.co/post/134180/build-finance-dao-suffers-hostile-governance-takeover-loses-470000); [Vice](https://www.vice.com/en/article/democratic-dao-suffers-coup-new-leader-steals-everything); [CryptoSlate](https://cryptoslate.com/build-finance-dao-hostile-takeover-treasury-drained/)
- **Mango Markets (October 2022):** Eisenberg manipulated the MNGO price, then voted with exploit-acquired MNGO (over 33 million votes) for his own settlement proposal, which failed on quorum; a team counter-proposal passed with almost 97% and over 473 million votes, letting him keep about USD 47 million as a "bug bounty." — [The Block](https://www.theblock.co/post/177262/mango-markets-community-set-to-approve-47-million-deal-with-hacker); [CryptoSlate](https://cryptoslate.com/mango-markets-dao-set-to-approve-47-million-bounty-for-hacker/)
- Mango later sued, arguing the vote did not bind; on 23 May 2025 Judge Subramanian vacated Eisenberg's criminal fraud and manipulation convictions (insufficient evidence of false statements; venue). — [Blockworks](https://blockworks.co/news/mango-markets-wants-eisenberg-to-pay); [The Block, 24 May 2025](https://www.theblock.co/post/355666/u-s-judge-overturns-fraud-convictions-of-mango-markets-exploiter-eisenberg-determining-improper-venue)
- **Compound, Proposal 289 (July 2024):** the "Golden Boys" group led by "Humpy" passed (682,191 to 633,636 votes) a proposal moving about USD 24 million of COMP into a vault they controlled, over DAO objections; within days Humpy agreed to rescind it in exchange for a staking product; Tally lists it as Canceled. — [The Block](https://www.theblock.co/post/307943/24-million-compound-finance-proposal-passed-by-whale-over-dao-objections); [The Block truce](https://www.theblock.co/post/308215/compound-reaches-truce-with-crypto-whale-humpy-after-controversial-vote-to-move-24-million-in-tokens); [Tally](https://www.tally.xyz/gov/compound/proposal/289)
- **Turnout and concentration (216 DAOs, 2020–2024):** top 10% of stakeholders control 76% of voting power (public companies: 39%); the largest tokenholder holds on average 38%; voter participation about 6.3%; proposal managers earned an average rate-adjusted return of 9.5% on token trades made before proposals were posted. — [HBS Working Knowledge, 31 October 2025, on Rabetti, Wang, Yan, Cong, "Centralized Governance in Decentralized Organizations"](https://www.library.hbs.edu/working-knowledge/blockchains-promise-to-democratize-investor-power-faces-first-real-tests)
- In Aave, Compound, Lido and Uniswap, the minimal winning coalition is often about 3 voters. — [arXiv 2407.10945](https://arxiv.org/html/2407.10945v1)
- A 2025 paper reports that most token holders abstain and that delegation can worsen concentration. — [arXiv 2510.05830](https://arxiv.org/html/2510.05830v1)

### Inferences
- Pattern across Beanstalk, Build, Mango and Compound: votes were transferable (buyable or borrowable) and turnout was low. Refaqt's votes are non-transferable shares tied to named members in a register, and a cap per member applies. That removes flash loans, open-market buying and exploit-funded voting.
- What remains for Refaqt: (a) low turnout letting a small active group decide; (b) collusion in accepting contributions (members approving each other's work to raise V); (c) "proposal sneaking" like Build Finance. Counter-measures: quorum for important decisions, a notice period, a public agenda, and separation of the people who accept a contribution from the person who benefits.

### Gaps
- I did not find a primary Beanstalk or Omniscia post-mortem; figures come from secondary sources and differ slightly.
- The original Rabetti et al. paper was not read; figures come from the HBS summary.

---

## 5. Cooperative and steward-ownership models

### Takeaway
The legal world already separates voice from capital: one member one vote (ICA, Mondragon, SmartCoop), multi-class shares where investors
cannot outvote workers and users (FairShares), and voting control held by a purpose-bound body while capital holds no or few votes
(Bosch, Novo, Patagonia, Ecosia's golden share). These are tested in company law; Web3 tools mostly are not.

### Cited Findings
**One member one vote, multi-stakeholder**
- SmartCoop (Belgian erkende CV and recognised social enterprise) statutes, art. 37: "Alle Vennoten hebben recht op één stem, ongeacht het aantal aandelen dat ze bezitten" (every member has one vote whatever the number of shares). — [SmartCoop statutes, compared versions, June 2026](https://new.smartbe.be/wp-content/uploads/2026/06/Statuten-van-SmartCoop-Vergelijkende-versies.pdf)
- SmartCoop has member categories A (members who use the cooperative for their work), B and C; board seats are reserved: 3/5 from category A candidates and 2/5 from categories B and/or C; statute changes need 3/4; a change of the company purpose needs 4/5 under art. 6:86 WVV. — [SmartCoop statutes](https://new.smartbe.be/wp-content/uploads/2026/06/Statuten-van-SmartCoop-Vergelijkende-versies.pdf)
- Mondragon: the General Assembly of worker-members is sovereign, one member one vote regardless of position; it elects a Governing Council, which appoints the general manager; a Social Council elected by work unit acts like an internal union. — [Wharton Knowledge](https://knowledge.wharton.upenn.edu/article/the-mondragon-cooperative-gives-lessons-in-democracy/); [Mondragon governance report](https://mondragon-corporation.com/urtekotxostena/6_gobernanza.php?lang=en)

**FairShares Model (UK)**
- Four share classes: founder, labour, user and investor shares. Labour and user shares are issued at £1, cancelled when the work or user relationship ends. Investor shares carry a share of surplus and assets. — [FairShares Social Co-operative model articles v1.2](https://shura.shu.ac.uk/6637/1/V1-2_-_FairShares_Social_Co-operative_-_Model_Articles.pdf); [FairShares Model introduction v2.0](https://shura.shu.ac.uk/8470/1/V2-0-FairSharesModel-Introduction_%28Final%29.pdf)
- Voting is limited to founder, labour and user shareholders; members with only investor shares cannot vote in general meetings. — [FairShares model articles](https://shura.shu.ac.uk/6637/1/V1-2_-_FairShares_Social_Co-operative_-_Model_Articles.pdf)
- Community report: the UK regulator (FCA) accepted FairShares rules once founder plus investor voting power was capped at no more than labour plus user voting power combined. — [Loomio thread](https://www.loomio.com/d/sQ60FXNh/model-rules-for-an-fca-accepted-fairshares-cooperatives?sign_in=1) (informal discussion)

**Steward-ownership and foundation control**
- Bosch: 94% of Robert Bosch GmbH's share capital is held by the charitable Robert Bosch Stiftung, which has transferred the voting rights to Robert Bosch Industrietreuhand KG; Industrietreuhand holds 93% of votes, the Bosch family 7%. — [Robert Bosch Stiftung: The Bosch Constitution](https://www.bosch-stiftung.de/en/node/2006)
- Novo: at year-end 2025, Novo Holdings (owned by the Novo Nordisk Foundation) held 28.1% of Novo Nordisk shares and 77.3% of votes; A shares carry 10× the votes of B shares. — [Novo Holdings annual results 2025](https://novoholdings.dk/annual-results); [Novo Nordisk corporate governance](https://novonordisk.com/about/corporate-governance.html)
- Patagonia (September 2022): the Patagonia Purpose Trust holds about 2% of the company, all voting stock; the Holdfast Collective (a 501(c)(4)) holds 98% non-voting stock and receives profits not reinvested (estimated about USD 100 million a year); the 1% for the planet commitment is in the charter and cannot change without the Trust's approval. — [Patagonia ownership page](https://www.patagonia.com/ownership/)
- Ecosia (2018): moved to steward-ownership with the Purpose Foundation, which holds a golden share with veto rights over use of profits for anything other than its cause and over sale of control to outsiders; Ethical Consumer reports a 1% stake. — [Purpose Economy: Ecosia](https://purpose-economy.org/en/companies/ecosia/); [Ethical Consumer](https://www.ethicalconsumer.org/technology/how-ethical-search-engine-ecosia) (1% not confirmed in primary documents)
- Purpose Foundation materials: the veto shareholder acts only when purpose is at risk; the foundation's own statutes oblige its bodies to use the veto to protect purpose; compliance can be enforced in court or by the foundation supervisory body depending on national foundation law. — [Purpose Foundation materials, search summary](https://purpose-economy.org/en/?p=6608); [Commons OS pattern](https://commons-os.github.io/patterns/steward-ownership-governance-purpose-foundation-model/)
- Critique: the Purpose model depends on one foreign foundation; alternatives include a voting trust contractually bound to exercise the golden share's rights. — [Harvard Business Law Review article](https://journals.law.harvard.edu/hblr/wp-content/uploads/sites/87/2023/04/HLB102_crop.pdf) (search summary)

**Sociocracy, consent and Loomio in practice**
- Enspiral (New Zealand): formal decisions run on Loomio; the default "Standard Decision" passes unless someone blocks within 3 working days; about 150 people across 12 companies used it. — [Enspiral Handbook: Decisions Agreement](https://handbook.enspiral.com/agreements/decisions); [Enspiral Tales](https://medium.com/enspiral-tales/using-loomio-to-govern-a-self-organising-community-45ef4af15f26)
- Loomio itself is built by a worker-owned cooperative that owns Loomio Limited. — [Loomio about](https://www.loomio.com/about)
- One Soul Community Coöperatief U.A. (Netherlands) keeps its sociocratic community agreements "subordinate" to its registered articles of association. — [search result: sociocracy statutes](https://www.sociocracy.info/bylaws-for-a-sociocratic-business/) (I did not open the Dutch source itself)
- Sociocracy For All argues consent and circle structures should be written into bylaws "for clarity and legal protection" (advocacy view). — [Sociocracy For All: Bylaws](https://www.sociocracyforall.org/bylaws/)
- Model clauses for sociocratic businesses (US): "the top circle shall be the highest circle," with its powers set in the articles and operating agreement. — [sociocracy.info: Bylaws for a Sociocratic Business](https://www.sociocracy.info/bylaws-for-a-sociocratic-business/)

### Inferences
- Refaqt's design is close to FairShares and SmartCoop, with one twist: contribution sets the number of vote-only shares (sqrt), instead of one vote per member. FairShares and SmartCoop show that regulators accept class-based voting that keeps investors below workers and users.
- Bosch, Novo and Patagonia show the strongest form of "money does not decide": the money holders get no or few votes, and voting control sits with a purpose-bound body. Refaqt's no-vote investor bond plus foundation golden share follows the same pattern at small scale.
- The SmartCoop seat reservation (3/5 for the working members) is a simple, legally tested way to keep contributors in control of the board even when other member classes grow.

### Gaps
- I did not find Ecosia's or the Purpose Foundation's actual articles, so the exact veto wording is unverified.
- Zebras Unite's cooperative governance was not researched.
- I found no Belgian cooperative that publicly uses on-chain reputation for voting.

---

## 6. Making contribution-based voting hard to game

### Takeaway
What works in practice: peer acceptance by people who do not benefit, compression (square root), caps, decay or inactivity rules,
known identity, and separation of governance weight from money. The evidence base is thin; most claims are self-reported by the projects.

### Cited Findings
- Square root to compress weights: Protocol Guild's formula. — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Peer acceptance with a review period and rough consensus before a member is added. — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Separation of governance from money: Protocol Guild "Governance does not include any control over any vesting funds." — [Protocol Guild docs](https://protocol-guild.readthedocs.io/en/latest/01-membership.html)
- Decay: Colony half-life of about 3.5 months. — [Colony docs](https://docs.colony.io/learn/governance/reputation)
- Domain scoping: Colony reputation only in the team and parent teams, not siblings. — [Colony docs](https://docs.colony.io/learn/governance/reputation)
- Staking against false claims: Colony reputation miners lose stake for false results. — [Colony docs: Reputation mining](https://docs.colony.io/colonynetwork/tldr/reputation-mining)
- Sybil defence by behaviour models and cluster matching (Gitcoin COCM, Passport), with false positives on new users. — [Gitcoin forum GG22](https://gov.gitcoin.co/t/gg22-oss-program-matching-results/19645)
- SourceCred (algorithmic contribution scoring): the original team dissolved; the founder says about USD 700k was distributed "without serious gaming" (self-assessment); SourceCred docs say gaming happens in all social systems and their answer is transparency and community-tuned weights. — [MetaGame: SourceCred is dead, long live SourceCred](https://metagame.substack.com/p/sourcecred-is-dead-long-live-sourcecred); [SourceCred docs: How Cred Works](https://sourcecred.github.io/docs/beta/cred); [Yearn forum](https://gov.yearn.fi/t/september-grants-announcement/7044/13)
- Buterin's "proof of participation" (votes only for contributors) as an alternative to coin voting (opinion, 2021). — [Cointelegraph](https://cointelegraph.com/news/vitalik-thinks-token-based-decentralized-governance-is-holding-defi-back)
- A per-member cap: Belgian recognised social enterprise rule (no member votes for more than 1/10 of represented votes). — [KB 28 June 2019, art. 6 §1, 5°, Belgisch Staatsblad 11 July 2019](https://faolex.fao.org/docs/pdf/bel187859.pdf)

### Inferences
- For Refaqt, the measured contribution V feeds only the number of vote-only shares, not money. This follows Protocol Guild's separation and avoids the Refaqt mistake "Cheap €1 shares as a labour-quota dividend" because the shares carry no profit right.
- Concrete anti-gaming rules for Refaqt, based on the sources: (1) a contribution is accepted by a circle that does not include the contributor; (2) an objection window (like Enspiral's 3 days) before V is booked; (3) the square root plus a hard cap per member; (4) decay or an inactivity rule; (5) one natural person per membership, checked at entry (the share register does the identity work that Web3 needs Passport for); (6) a periodic, public recount of V.
- The square root rewards splitting V across people. Because members are named and admitted by the board or general meeting, this is a collusion risk, not a sybil risk. Peer acceptance and the admission procedure are the controls.

### Gaps
- I found no rigorous, independent study that measures gaming of contribution-based votes over years. Evidence is mostly self-reported by projects.
- I found no evidence on the "right" decay rate.

---

## 7. Legal enforceability in a Belgian / EU cooperative

### Takeaway
In a Belgian CV, only the general meeting and the board, acting under the articles and the Companies Code (WVV), make binding decisions.
An off-chain or on-chain reputation layer binds only if the articles or internal rules (huishoudelijk reglement) give it a role, and the general meeting
keeps final power. If Refaqt seeks recognition as a social enterprise, a hard 1/10 per-member vote cap applies.

### Cited Findings
- A Belgian CV must have a cooperative purpose: "to meet the needs and develop the economic and social activities of its shareholders"; at least three shareholders; no share capital any more; outside these specific rules, the CV follows the BV/SRL rules. — [CMS: Cooperatives under the new Code](https://cms.law/en/bel/insight/companies-and-associations-new-code/cooperatives)
- New shares can be issued without changing the articles if the new holders fit a category defined in the articles; the board reports issues in its annual report. — [CMS](https://cms.law/en/bel/insight/companies-and-associations-new-code/cooperatives)
- In non-listed BV/SRL and NV/SA, shares with multiple votes, shares without votes and shares with votes only in specific situations can be issued since the 2019 reform. — [Eubelius: 10 steps make a giant leap](https://www.eubelius.com/en/news/new-code-of-companies-and-associations-10-steps-make-a-giant-leap)
- Recognition as a social enterprise (KB 28 June 2019, art. 6 §1), conditions include: 3° a leaving member gets at most the nominal value of the real contribution; 4° directors are unpaid unless the general meeting grants a limited allowance or attendance fee; **5° "geen enkele aandeelhouder mag aan een stemming in de algemene vergadering deelnemen met meer dan een tiende van het aantal stemmen verbonden aan de vertegenwoordigde aandelen"** (no member may vote for more than one tenth of the votes attached to the represented shares); 7° the only financial benefit to members may not exceed the interest rate set under art. 8:5 §1 2° WVV; 8° on liquidation, remaining assets go to a purpose close to the company's object. — [Belgisch Staatsblad 11.07.2019, KB 28 June 2019, art. 6](https://faolex.fao.org/docs/pdf/bel187859.pdf)
- Recognition as a plain "erkende coöperatieve vennootschap" is based on art. 8:4 WVV; a law firm says conditions remain in a royal decree of 8 January 1962 with the law of 20 July 1955. — [Lexgo](https://www.lexgo.be/nl/nieuws-en-publicaties/6422-koning-bepaalt-voorwaarden-voor-erkenning-als-sociale-onderneming-of-landbouwonderneming); [Eubelius](https://eubelius.com/en/news/the-king-establishes-conditions-for-recognition-as-a-social-enterprise-or-an-agricultural)
- Example in practice: SmartCoop (erkende CV, recognised social enterprise) gives one vote per member, reserves board seats by member category, allows electronic remote voting with rules in the internal regulation. — [SmartCoop statutes, art. 32bis, 37](https://new.smartbe.be/wp-content/uploads/2026/06/Statuten-van-SmartCoop-Vergelijkende-versies.pdf)
- The Mango case shows a token vote is not automatically a binding contract: Mango later sued, arguing the vote was meaningless; Eisenberg's lawyers said the matter was settled. — [Blockworks](https://blockworks.co/news/mango-markets-wants-eisenberg-to-pay)
- Dutch example: One Soul Community Coöperatief U.A. makes its sociocratic agreements subordinate to its articles. — [search result summary](https://www.sociocracy.info/bylaws-for-a-sociocratic-business/) (not verified in the source)
- Vendor claim: Loomio supports "legally binding" governance decisions; this depends on the articles of each organisation. — [Loomio](https://www.loomio.com/about-loomio) (vendor claim)

### Inferences
- Practical pattern for Refaqt (to be checked by a Belgian lawyer): (1) the articles define the vote-only share class, the formula for the maximum number of shares per member, and say that the board issues or cancels shares each year on the basis of a contribution register kept under the internal regulation; (2) the internal regulation describes circles, consent and the contribution acceptance procedure; (3) the general meeting approves the internal regulation and can overrule circles; (4) the board records the yearly share count in the share register. The circle layer then has legal effect only through the register and the board's mandate, and the general meeting remains the final authority.
- If Refaqt seeks recognition as a social enterprise, the 1/10 cap on represented votes binds. In a small cooperative this cap may bind before the square root does: with 20 votes represented, no member may cast more than 2. The founder should know that the sqrt formula then mostly matters in large meetings. How the 1/10 rule works with very few members present (e.g., 3 members, one vote each) is unclear from the text and must be checked.
- A golden share with veto can be built as a separate share class whose consent is needed for specific decisions (purpose change, asset lock, transfer of IP). WVV already requires 4/5 for a change of purpose (art. 6:86), as SmartCoop's statutes cite.
- Per the repository rule on a second instrument: the investor bond with no vote and the vote-only contributor shares must be checked as a pair. The fact that votes carry no money and money carries no votes should be stated in both documents in the same words.

### Gaps
- I could not read FOD Economie's pages (blocked by a CAPTCHA). The conditions for plain "erkende CV" recognition under the 1962 decree were not read in the source; whether the same 1/10 rule applies there must be checked.
- I did not verify the WVV articles that set default voting rights per share in a CV and whether a CV may issue shares with no profit right; this needs the WVV text (Justel) or a Belgian lawyer.
- I found no Belgian or Dutch cooperative that publicly ties an on-chain reputation layer to general-meeting votes. Decidim use by Belgian cooperatives was not found.
