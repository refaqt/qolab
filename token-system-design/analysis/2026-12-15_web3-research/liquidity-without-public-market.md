<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# Liquidity without a public market: how members get money back without a tradable token

Research date: 2026-12-15. Every rule carries the date of its source. Searches that found nothing are in "Gaps".
Repository prevention rules that apply to this topic (from `docs/mistakes/README.md` in qolab): do not give contribution certificates a euro spot price (2026-09-03); do not pair a low grant value with a steep bonding curve (2026-09-07); before adding a second instrument, check the pair (2026-09-14).

## 1. Issuer-side redemption: cooperative withdrawal, redemption windows, reserve buybacks, rage-quit, Juicebox, augmented bonding curves

### Takeaway
A Belgian CV already has a legal exit route that is not a market: withdrawal (uittreding) at the expense of company assets. The price comes from a formula (by default, paid-in amount, capped at book net asset value per share). Payment is gated by the net-asset test and the liquidity test, and the claim is suspended when those tests fail. That built-in gate is the strongest known brake on a bank run. On-chain versions (Moloch rage-quit, Juicebox cash-out) copy the same "pro-rata share of the treasury" idea. The augmented bonding curve (ABC), which adds a price that moves with trades, failed in practice: the Token Engineering Commons (TEC) ABC lost 88% of its price and wound down in 2025.

### Cited Findings

**Belgian CV withdrawal (WVV), per CBN advice 2022/02 of 19 January 2022**
- In a CV, withdrawal at the expense of company assets is a mandatory right (art. 6:120 WVV) and is possible "even if the articles prohibit it"; in a BV it exists only if the articles provide it (art. 5:154 WVV). — [Forum for the Future summary of CBN advice 2022/02](https://blog.forumforthefuture.be/nl/article/nieuw-advies-uittreding-en-uitsluiting-lastens-het-vennootschapsvermogen-bij-de-bv-en-cv/13807)
- A founder may withdraw only from the third financial year after incorporation; the articles cannot change this. — [same](https://blog.forumforthefuture.be/nl/article/nieuw-advies-uittreding-en-uitsluiting-lastens-het-vennootschapsvermogen-bij-de-bv-en-cv/13807)
- Default rules (unless the articles say otherwise): withdrawal only in the first six months of the financial year, effective on the last day of the sixth month; the member withdraws with all shares, which are cancelled; payment within one month after that date. — [same](https://blog.forumforthefuture.be/nl/article/nieuw-advies-uittreding-en-uitsluiting-lastens-het-vennootschapsvermogen-bij-de-bv-en-cv/13807)
- Default amount of the withdrawal payment (scheidingsaandeel): the amount actually paid up and not yet repaid, capped at the share's net asset value from the latest approved annual accounts. — [same](https://blog.forumforthefuture.be/nl/article/nieuw-advies-uittreding-en-uitsluiting-lastens-het-vennootschapsvermogen-bij-de-bv-en-cv/13807)
- The payment is a distribution subject to the net asset test (CV: art. 6:115 WVV) and the liquidity test (CV: art. 6:116 WVV). If the tests block payment, the right to payment is suspended until distributions are allowed again; the articles cannot deviate. Amounts still owed are paid before any other distribution to shareholders. — [same](https://blog.forumforthefuture.be/nl/article/nieuw-advies-uittreding-en-uitsluiting-lastens-het-vennootschapsvermogen-bij-de-bv-en-cv/13807)
- In a CV no notarial deed is needed for a withdrawal; the annual report states the number of shares per class at year end (art. 6:124 WVV). — [same](https://blog.forumforthefuture.be/nl/article/nieuw-advies-uittreding-en-uitsluiting-lastens-het-vennootschapsvermogen-bij-de-bv-en-cv/13807)
- Separately, the articles fix the value of the scheidingsaandeel but the payment may never make net assets negative; because the exit happens outside court, a judge has no power to review the amount. — [search summary of CBN/KU Leuven material](https://law.kuleuven.be/apps/jura/public/art/59n1/de_uittreding_en_uitsluiting_.pdf) (summary only; text not read in full)
- Dutch comparison (not Belgian law): the Hoge Raad on 16 February 2024 (nr. 22/04861) accepted that a cooperative may attach conditions to exit if they fit the cooperative's purpose and keep the freedom to exit. — [Stibbe JOR annotation (search summary)](https://stibbe.com/sites/default/files/2024-06/jor-42433798.pdf)

**A failed historical case: Arco (Belgium)**
- Arco, the financial arm of the Christian workers' movement, placed almost all cooperative members' funds in Dexia and was put into liquidation on 8 December 2011. — [search summary, RTBF "Le dossier Arco pour les nuls"](https://www.rtbf.be/article/le-dossier-arco-pour-les-nuls-10091943)
- The Belgian state guarantee for cooperative members was found to be state aid by Commission Decision 2014/686; the Commission required Belgium to stop and make no payments. — [EUR-Lex, Decision 2014/686](https://eur-lex.europa.eu/eli/dec/2014/686/oj)
- CJEU case C-76/15 (Vervloet, 2016) found no sign the Commission decision was unlawful. — [CURIA press release 140/16](https://curia.europa.eu/jcms/upload/docs/application/pdf/2016-12/cp160140en.pdf)

**Moloch rage-quit**
- Members burn their shares and take their pro-rata part of the treasury (the "Guild Bank"). In the original design, a grace period lets members who voted No or did not vote exit before a proposal executes. The stated aim is to protect minorities from 51% attacks and dilution. — [Gitcoin mechanism page, MolochDAO](https://gitcoin.co/mechanisms/molochdao); [Moloch v1 code README (fork)](https://github.com/sc-forks/moloch)
- Moloch v2 added non-voting "loot" shares that can also be rage-quit for a pro-rata share of assets. Rage-quit has spread to Zodiac (Gnosis Guild) and 1Hive's Dandelion as an "exit" module. — [CoinMarketCap glossary, rage quit](https://coinmarketcap.com/academy/glossary/rage-quit); [Commons OS pattern: Moloch DAOs](https://commons-os.github.io/patterns/moloch-daos/)

**Juicebox cash-out (formerly "redemption rate")**
- Funds above the payout limit ("surplus") can be reclaimed by holders who burn tokens, along a curve set by the "cash out tax rate". 0% = full pro-rata share; a rate of 1 (100%) disables cash-outs. With a rate between, people who cash out first get less per token and people who cash out later get more. The rate can change per ruleset, and data hooks can override it. — [Juicebox docs, cash out tax rate (search summary)](https://juice-docs.vercel.app/v4/learn/glossary/cash-out-tax-rate); [Juicebox docs, redemption rate (v3)](https://juice-docs.vercel.app/dev/learn/glossary/redemption-rate)
- JuiceboxDAO's own JBX token used a 70% curve. — [Juicebox docs, JBX](https://juice-docs.vercel.app/dao/jbx)

**Augmented bonding curve: the TEC case (2021–2025)**
- Note on the source: the post-mortem below is hosted on a personal Git server; authorship and official status are not verified. Numbers should be checked against TEC forum posts. — [TEC mechanism post-mortem (synthesis.md)](https://gitea.jeffemmett.com/jeffemmett/TEC-analysis/raw/branch/dev/docs/synthesis.md)
- Hatch closed 11 August 2021: 1,571,224 wxDAI from 210 backers, restricted to Trusted Seed members; hatch tokens were non-transferable at first. — [same](https://gitea.jeffemmett.com/jeffemmett/TEC-analysis/raw/branch/dev/docs/synthesis.md)
- Parameters: reserve ratio ~31%, entry tribute ~22%, exit tribute ~8–12%. Lifetime tribute revenue ~329,904 xDAI; tribute revenue fell to ~$3,614 in Q1 2025 against ~$42,000 quarterly costs. — [same](https://gitea.jeffemmett.com/jeffemmett/TEC-analysis/raw/branch/dev/docs/synthesis.md)
- Price peaked at 2.94 xDAI (early 2022) and was 0.36 xDAI in December 2023 (−88%). Reserve fell from 1,119,156 to 111,623 xDAI. Sells outnumbered buys 2,217 to 398. — [same](https://gitea.jeffemmett.com/jeffemmett/TEC-analysis/raw/branch/dev/docs/synthesis.md)
- Gaming: the DEX price traded below the ABC price, so buyers bought on the DEX and skipped the entry tribute; DEX trades were ~10x ABC trades (26,107 vs 2,615). One wallet made 46.5% of buy volume on 25 January 2022 and later exited at a loss; its tributes were ~37% of all ABC tribute revenue. — [same](https://gitea.jeffemmett.com/jeffemmett/TEC-analysis/raw/branch/dev/docs/synthesis.md)
- Death spiral described: falling price → sells to the curve → smaller reserve → lower price → less trading → less tribute → Common Pool empty (zero by December 2023) → holders leave. Top 10 holders held 50.7%. Shutdown voted 4 November 2025, with pro-rata distribution to holders. — [same](https://gitea.jeffemmett.com/jeffemmett/TEC-analysis/raw/branch/dev/docs/synthesis.md)
- The author's lessons: entry tributes above ~5% create perverse incentives when a secondary market exists; a 31% reserve did not absorb sustained selling; funding that depends on trading fees is fragile. — [same](https://gitea.jeffemmett.com/jeffemmett/TEC-analysis/raw/branch/dev/docs/synthesis.md)
- The TEC handbook describes the design intent: entry and exit tributes continuously fund the Common Pool. — [TEC handbook, ABC & the Common Pool](https://token-engineering-commons.gitbook.io/tec-handbook/budgeting-and-reward-system)
- A Commons Stack self-report (before the shutdown) claimed $TEC kept price parity with ETH in a bear market and the ABC collected $300k in fees. This conflicts in tone with the post-mortem; treat it as promotional. — [Gitcoin mechanism page, augmented bonding curve](https://gitcoin.co/mechanisms/augmented-bonding-curve)

### Inferences
- The WVV withdrawal already has the three features crypto designers add by hand: a formula price not set by trades (paid-in amount capped at book NAV), a once-a-year window (first six months), and an automatic gate (net-asset and liquidity tests, with suspension and a priority queue). It is a "rage-quit at book value" that is legally safe for creditors.
- Moloch rage-quit and Juicebox cash-out are pro-rata claims on a treasury, not on a price. They do not need a market. The Juicebox curve (early leavers get less) is a known anti-run device, but it is a second, harder-to-explain rule.
- The TEC failure was not caused by the curve alone. It came from the combination of a curve price plus a cheaper secondary market plus funding that depended on trading volume. Removing transferability removes the arbitrage route.
- Arco shows the other failure: redeemable cooperative shares sold to the public as "safe savings" while the money sat in one risky asset. Withdrawal rights do not help if the assets behind them are gone.

### Gaps
- I did not read the official text of art. 6:120 WVV in the Belgian State Gazette (ejustice). The rule that CV withdrawal is possible "even if the articles prohibit it" comes from a summary of CBN advice 2022/02; the exact limits that articles may set (for example a cap on the number of withdrawals per year) must be checked in the law text.
- The full Juicebox cash-out formula could not be fetched (pages returned 404). The commonly quoted form is reclaim = (o·x/s)·((1−r) + r·x/s), with o = surplus, s = supply, x = tokens cashed out, r = tax rate. This is from memory and must be verified.
- No primary source found for how often real cooperatives hit the distribution-test suspension.

## 2. Controlled secondaries: tender offers, member-only matching, board approval, depositary receipts, employee plans

### Takeaway
Private companies give liquidity through events, not markets: a company-run tender offer at a set price, a buyer chosen or approved by the board, or a periodic matching window among members. The best-documented EU warning is Triodos Bank: depositary receipts were traded through the bank's own matching system at a price the bank set. When sellers outnumbered buyers in 2020 the system "reached its limits", trading was closed from 5 January 2021 to 2023, and holders later traded on a weekly-auction MTF at a much lower price.

### Cited Findings
- A tender offer is "a formal, company-sponsored secondary transaction allowing shareholders to sell a certain amount of their company stock at a predetermined price per share". Two types: company buyback, or third-party tender where outside investors buy from holders. — [Carta, founder's guide to the tender offer](https://carta.com/learn/equity/liquidity-events/tender-offer/)
- In 2024, tender prices matched the latest preferred financing price in 60% of Carta deals. The company sets eligibility: a record date for vesting, eligible share classes and maximum sale limits per seller. The tender is confidential and sellers sign a non-disclosure agreement. Carta says most of its liquidity software is built for US-incorporated companies. — [Carta, tender offer guide](https://carta.com/learn/equity/liquidity-events/tender-offer/); [Carta liquidity product page](https://carta.com/private-companies/liquidity/)
- Dutch STAK (trust office foundation): the STAK holds the shares; employees hold certificates with only financial and information rights; the STAK board votes. With non-exchangeable certificates, only the STAK board can decide to exchange them for shares. — [Ondernemersplein (Dutch government), STAK](https://ondernemersplein.overheid.nl/personeel/personeelskosten-en-loon/stichting-administratiekantoor-stak/)
- Triodos Bank (Dutch bank, depositary receipts held by retail savers across NL, BE, UK, ES, DE): trading was suspended on 18 March 2020 because of COVID-19, with more sellers than buyers. — [Wikipedia, Triodos Bank](https://en.wikipedia.org/wiki/Triodos_Bank)
- Triodos press release: since trading reopened on 13 October 2020, sell orders outnumbered buy orders and the bank expected this to continue; trading closed from 5 January 2021, 09:00 CET; outstanding buy orders were cancelled. Capital ratios stayed above minimums. — [Triodos press release, 2021](https://www.triodos.com/press-releases/2021/temporary-closure-for-buy-and-sell-orders-of-triodos-bank-depository-receipts)
- Trading moved to a multilateral trading facility (MTF) run by Captin; the order book opened 28 June 2023 and tradability was restored on 5 July 2023. Trading is a weekly auction; Captin can halt or limit trading on large price moves. — [Triodos, order book press release 2023](https://www.triodos.com/en/press-releases/2023/order-book-for-trade-of-depository-receipts-on-multilateral-trading-facility-expected-to-open-on-28-june-2023); [Triodos investor page](https://triodos.com/investors)
- MTF price: first-round trades at €50.00 per receipt; about €27 in late April 2025 (single Wikipedia reference). Triodos later offered €10 per receipt to holders affected by the suspension, in exchange for final discharge (settlement offer, 1 October 2025). — [Wikipedia, Triodos Bank](https://en.wikipedia.org/wiki/Triodos_Bank); [Triodos MTF page / settlement](https://www.triodos.com/en/investor-relations/mtf-platform); [Triodos UK, settlement offer](https://www.triodos.co.uk/settlement-offer)

### Inferences
- A matching system where the issuer sets the price and buys back the surplus is a redemption promise in disguise. When outflows persist, either the issuer runs out of buyback room or it has to stop trading. Triodos is the closest EU example to "internal order book among members".
- A tender offer is the event-based version: the company chooses when, how much in total, at what price and who may sell. It caps the money at risk by design. For a Belgian CV, the legal equivalent is the yearly withdrawal window (section 1) plus, if wanted, a board-approved transfer to an incoming member.
- Board approval of transferees and a right of first refusal keep the holder base closed. That keeps holders "known", which also blocks most market-based gaming (section 6).

### Gaps
- No source found on how ROFR interacts with a Carta tender offer, and no EU-specific source on Forge-style private secondary platforms.
- No source found for the exact percentage limit on Triodos's own repurchases before 2020 (often described as a bank-capital limit); not verified.
- No source found for STAK trading windows or formula prices in employee plans; these are set in each STAK's administration conditions.

## 3. Regulated but light EU / Belgian paths, and which regime applies to each mechanism

### Takeaway
Non-transferable credits are outside MiCA because a MiCA crypto-asset must be transferable. Cooperative shares offered to the public are "investment instruments" under the Belgian Prospectus Law of 11 July 2018: below the threshold an information note (not checked in advance by the FSMA) applies. Since 5 June 2026 the EU prospectus threshold for securities is EUR 12 million. MiCA's light paths (fewer than 150 persons per member state, EUR 1 million per 12 months, utility token for an existing service, limited network) all fall away once the offeror says it wants the token admitted to trading.

### Cited Findings

**MiCA (Regulation (EU) 2023/1114, OJ L 150, 9.6.2023)**
- Art. 3(1)(5): a crypto-asset is a digital representation of value or rights that "can be transferred and stored electronically". — [ESMA interactive single rulebook, MiCA art. 3](https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-3-definitions)
- The joint ESAs consumer factsheet (updated October 2025) lists non-transferable tokens, such as loyalty points, among what MiCA does not cover. — [Joint ESAs factsheet on crypto-assets, Oct 2025](https://www.esma.europa.eu/sites/default/files/2025-10/Updated_Joint_ESAs_Factsheet_on_crypto-assets_FI_EN.pdf)
- ESMA guidance (as summarised by law firms): assets non-transferable to other holders, or accepted only by the issuer, fall outside MiCA. — [Linklaters, Feb 2024](https://linklaters.com/insights/blogs/fintechlinks/2024/february/eu-seeks-to-clarify-boundaries-of-cryptoasset-regulation); [Deloitte Luxembourg](https://www.deloitte.com/lu/en/Industries/investment-management/perspectives/ESMA-clarifies-which-crypto-assets-might-qualify-as-financial-instruments-in-the-EU.html)
- In its response to the Commission's MiCA review consultation (September 2026), ESMA lists certain NFTs and non-transferable tokens among assets outside MiCA and points to its non-binding classification opinions as a route to decide this. — [ESMA response to EC MiCA review, Sept 2026](https://www.esma.europa.eu/sites/default/files/2026-09/ESMA75-113276571-1721_Response_to_the_EC_consultation_MiCA_regulation_review.pdf) (search summary; document not read in full)
- Art. 4(2): the white-paper and related duties do not apply to (a) an offer to fewer than 150 natural or legal persons per member state acting on their own account; (b) an offer whose total consideration in the Union does not exceed EUR 1,000,000 over 12 months; (c) an offer only to qualified investors where only they can hold the asset. — [MiCA art. 4 text, Springlex](https://www.springlex.eu/en/packages/mica/mica-regulation/article-4/); [ESMA single rulebook, art. 4](https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-4-offers-public-crypto-assets-other)
- Art. 4(3): Title II does not apply where the asset is offered for free (not free if buyers must give personal data or the offeror gets fees), is a mining/validation reward, is a utility token for a good or service that already exists or is in operation, or can only be used for goods and services in a limited network of merchants with contracts with the offeror (above EUR 1,000,000 in 12 months the offeror must notify the authority). — [Springlex, art. 4](https://www.springlex.eu/en/packages/mica/mica-regulation/article-4/)
- Art. 4(4): these exemptions are lost if the offeror, or someone on its behalf, communicates an intention to seek admission to trading. ESMA Q&A 2671 confirms this. — [Springlex, art. 4](https://www.springlex.eu/en/packages/mica/mica-regulation/article-4/); [Dechert, January 2025](https://www.dechert.com/knowledge/onpoint/2025/1/application-of-second-part-of-mica---regulation-of-casps-and-oth.html)
- Art. 2(5) MiCA: ESMA must issue guidelines on when a crypto-asset is a MiFID II financial instrument. Final report ESMA75-453128700-1323 of 17 December 2024 (guidelines in Annex III), applying from 19 May 2025 per one national authority. Industry respondents objected to ESMA's broad reading of "negotiability" (capable of being transferred or traded on trading venues). — [ESMA guidelines page](https://www.esma.europa.eu/node/217149); [Final report via Consob](https://www.consob.it/documents/d/asset-library-1912910/esma75453128700-1323); [PwC Legal summary](https://legal.pwc.de/en/news/articles/micar-final-guidelines-on-qualification-of-crypto-assets-as-financial-instruments)

**Prospectus Regulation (EU) 2017/1129 as amended by the Listing Act, Regulation (EU) 2024/2809**
- FSMA news of 27 May 2026: from 5 June 2026 the prospectus threshold for offers of securities to the public is EUR 12 million (harmonised). This ends the system where each member state set a threshold between EUR 1 and 8 million; states may only lower it to EUR 5 million, and Belgium had not used that option at entry into force. Below the threshold the Belgian information-note regime applies. Investment instruments other than securities stay under the Belgian Prospectus Law with unchanged thresholds. — [FSMA, new prospectus threshold (27/05/2026)](https://www.fsma.be/en/news/new-prospectus-threshold-offers-securities-public)
- The EU text: EUR 12,000,000 total consideration in the Union per issuer or offeror over 12 months. — [EUR-Lex, Regulation 2024/2809](https://eur-lex.europa.eu/eli/reg/2024/2809/oj/eng)

**Belgian Prospectus Law of 11 July 2018 (loi Prospectus / Prospectuswet)**
- Before June 2026, FSMA Opinion 2021-06 (29 June 2021, updated 2 May 2023) stated: a prospectus is needed for a public offer of investment instruments above EUR 5,000,000 in the EU over 12 months; at or below EUR 5,000,000 an information note must be published instead. — [FSMA Opinion 2021-06](https://www.fsma.be/sites/default/files/media/files/2021-07/fsma_opinion_2021_06.pdf)
- Art. 10 §2, 5° of the Prospectus Law: no information note for investment instruments issued by associations with a legal status or non-profit bodies to fund their non-profit aims. FSMA view: a cooperative recognised as a social enterprise (art. 8:5 WVV/CSA) does not qualify, because it may still distribute (capped) profits — unless its articles exclude any direct or indirect profit distribution. — [FSMA Opinion 2021-06](https://www.fsma.be/sites/default/files/media/files/2021-07/fsma_opinion_2021_06.pdf)
- An information note is only filed with the FSMA; unlike a prospectus it is not checked and approved in advance. — [FSMA practice guide FSMA_2023_10 (NL)](https://www.fsma.be/sites/default/files/media/files/2023-05/fsma_2023_10_nl.pdf)
- Belgian cooperatives file information notes for share offers in practice, e.g. a Brussels citizens' investment cooperative offering B shares for EUR 5,000,000 per year with a EUR 250 minimum; Febelcofonds CV, ECoOB, PajoPower, Flordi. — [FSMA list of information notes](https://www.fsma.be/en/prospectus-info); [FSMA filed note 2025](https://www.fsma.be/sites/default/files/prospectus/files/2025/2025-%2528123%2529-EN-SCS20250133-A01-B01-C21-NP-CD12_08.pdf)
- Secondary sources report a full exemption from both prospectus and information note for offers below EUR 500,000 in the EU over 12 months where each investor may subscribe at most EUR 5,000; another law-firm article gives EUR 300,000 for the original 2018 version. These conflict and must be checked in the law text. — [Legal500 Belgium capital markets guide](https://www.legal500.com/guides/chapter/belgium-capital-markets/); [Peeters Law via Legalnews](https://legalnews.be/successie-vermogen/crowdfunding-voortaan-eenvoudiger-peeters-law/)

**European Crowdfunding Service Providers Regulation (EU) 2020/1503 (ECSP)**
- Art. 1(2)(c): it does not apply to crowdfunding offers with total consideration above EUR 5,000,000 per project owner over 12 months. ESMA Q&A 2437: the sum includes platform offers and certain prospectus-exempt public offers; the platform must check the threshold. — [EUR-Lex 2020/1503](https://eur-lex.europa.eu/eli/reg/2020/1503/oj); [ESMA Q&A 2437](https://www.esma.europa.eu/publications-data/questions-answers/2437)

**DLT Pilot Regime, Regulation (EU) 2022/858**
- Caps: shares of issuers with market capitalisation below EUR 500 million; bonds below EUR 1 billion; total value EUR 6 billion, with a transition plan at EUR 9 billion. ESMA's report of 25 June 2025 found only three authorised DLT infrastructures and minimal live trading. On 4 December 2025 the Commission proposed removing product thresholds and raising aggregate caps; a February 2026 Council paper lists EUR 100 billion / 150 billion (regular) and EUR 10 / 15 billion (simplified) — still under negotiation. — [DLA Piper, May 2025](https://www.dlapiper.com/en-eu/insights/publications/2025/05/european-dlt-pilot-regime-under-review---recent-developments-in-the-eu); [DLA Piper, July 2025](https://www.dlapiper.com/insights/publications/2025/07/esma-suggests-amendments-to-the-dlt-pilot-regime-to-make-it-permanent-and-attractive); [Council working paper WK-2365-2026](https://data.consilium.europa.eu/doc/document/WK-2365-2026-REV-1/en/pdf)

**Regime per mechanism (synthesis of the findings above; each line must be confirmed by a Belgian lawyer)**

| Mechanism | Likely regime (late 2026) |
| --- | --- |
| Non-transferable off-chain contribution credits, paid from a profit pool | Outside MiCA (no transferability). Not offered for consideration, so prospectus rules are not triggered. Tax and company-law questions remain. |
| CV share withdrawal at formula price (WVV art. 6:120) | Company law only (WVV, distribution tests). The original public offer of the shares: Belgian Prospectus Law (information note below threshold). |
| Reserve buyback with queue and gates (off-chain) | Same as withdrawal if done as share redemption; any guaranteed return could look like deposit-taking — not checked. |
| Moloch rage-quit / Juicebox cash-out on a transferable token | Token is transferable → MiCA (or MiFID II if it is a financial instrument under ESMA's guidelines). |
| ABC / AMM token | Transferable and traded → MiCA white paper and market-abuse rules; exemptions lost when trading is sought (art. 4(4)). |
| Tender offer / board-approved transfer of CV shares among members | Company law plus the articles; a public offer to buy is not a public offer of securities. Not checked for Belgian takeover rules (likely not relevant for an unlisted CV). |
| Crowdfunding platform raise | ECSP, up to EUR 5 million per 12 months. |
| Tokenised shares traded on DLT venue | DLT Pilot Regime (needs an authorised DLT market infrastructure). |

### Inferences
- The key legal line is transferability. Keeping contribution credits non-transferable and accepted only by the issuer keeps them outside MiCA. The cash leg then runs through cooperative shares or a contract, which Belgian company law and the Prospectus Law already cover.
- The MiCA 150-person and EUR 1 million exemptions do not avoid MiCA; they only avoid the white paper. They also vanish once anyone talks about listing. They are not a route for a token meant to give exit liquidity on a market.
- The EUR 12 million threshold applies to "securities". Whether CV shares count as securities (transferable securities) or only as "investment instruments" under Belgian law decides whether the old Belgian thresholds still apply to them; the FSMA page says non-security instruments keep the Prospectus Law thresholds.

### Gaps
- I could not read the Belgian Prospectus Law text itself. The exact small-offer exemption (EUR 500,000 / EUR 5,000 per investor vs EUR 300,000) is unconfirmed, and so is whether the information-note threshold for non-security investment instruments is still EUR 5 million after 5 June 2026.
- Whether Belgian CV shares with transfer restrictions are "transferable securities" for the Prospectus Regulation was not confirmed in a primary source.
- No ESMA text found that defines "non-transferable" in detail; summaries only.
- Not checked: whether a buyback promise with a fixed price could count as taking repayable funds (banking law).

## 4. Web3 "community round" platforms with regulated access (Echo/Sonar, Legion, CoinList) and lock-up norms

### Takeaway
Since 2025 crypto token sales moved to KYC'd, capped, allocation-by-reputation platforms: Echo's Sonar (bought by Coinbase for about USD 375 million, announced 21 October 2025) and Legion (MiCA white paper required; distributed through Kraken Launch). Even with KYC and per-person caps, sales were many times oversubscribed and Sybil groups were reported. These platforms manage access to buy, but their exit is still a public market after listing.

### Cited Findings
- Coinbase agreed to buy Echo (founded by Cobie) for about USD 375 million in cash and stock, announced 21 October 2025; Echo's Sonar lets projects run their own public token sales; Echo had supported ~300 deals and over USD 200 million raised. Coinbase plans to extend it to tokenised securities and real-world assets. — [Bloomberg](https://www.bloomberg.com/news/articles/2025-10-21/coinbase-buys-investment-platform-echo-in-375-million-deal); [Decrypt](https://decrypt.co/345168/coinbase-acquires-echo-375-million); [Built In](https://builtin.com/articles/coinbase-acquires-echo-20251024)
- Plasma (XPL) on Sonar (2025): 10% of supply, USD 50 million target; Sonar did KYC and jurisdiction filtering; commitments reached USD 373 million (7x the cap). — [The Block, 27 May 2025](https://www.theblock.co/news/deals/2025-05-27-cobie-ico-platform-sonar-plasma-xpl-token-sale-valuation-355840); [Plasma announcement](https://www.plasma.to/zh/insights/announcing-the-xpl-public-sale-using-sonar-by-echo)
- MegaETH (MEGA) on Sonar (October 2025): English auction for 5% of supply, FDV cap USD 999 million; per-person min USD 2,650, max USD 186,282; optional 0–12 month lock-up, with a 10% discount for one year; reported USD 1.39 billion bids for USD 450 million raised (figures differ by source). Allocation used profile activity, engagement and lock-up choice. One group of wallets pledged ~USD 600,000, three times the per-person maximum — a Sybil concern. — [Blockworks](https://blockworks.co/news/megaeth-ico-3x-oversubscribed); [The Defiant](https://thedefiant.io/news/blockchains/megaeth-ico-crosses-usd1-billion-in-commitments); [BeInCrypto, Sybil concerns](https://beincrypto.com/megaeth-mega-token-sale-billions-sybil-concerns)
- Legion: sales require a MiCA-compliant white paper; "Legion Score" (on-chain history, GitHub commits, social activity) reserves up to 20% of each sale for score holders; Kraken Launch (announced 18 September 2025) requires Kraken intermediate-level KYC; Kraken joined a USD 5 million round in Legion (August 2025). Partnership, not acquisition. — [The Block, 18 Sept 2025](https://www.theblock.co/news/markets/2025-09-18-kraken-token-sales-legion-new-launch-platform-371244); [Blockworks](https://blockworks.co/news/kraken-legion-token); [Kraken blog](https://blog.kraken.com/product/launch/introducing-launch)

### Inferences
- These platforms solve "who may buy" (KYC, caps, reputation), not "how to exit without a market". Every sale ends in a listing, and the listing is where dumping happens.
- Large oversubscription even with caps shows that demand for a tradable token at a low entry price attracts mercenary capital; per-person caps are evaded with multiple identities unless KYC is strict.
- Reputation scores (GitHub commits, on-chain history) are a form of contribution weighting. Refaqt already does this off-chain, without the sale.

### Gaps
- CoinList: no source collected in this pass.
- No primary platform documentation (Echo/Legion terms) was read; figures are from news reports.
- No systematic study found on post-listing performance of Sonar/Legion sales or on standard vesting norms; I found no reliable data set to cite.

## 5. Non-market cash-outs: revenue payouts, revenue-share, maturity redemption, formula buyback, buyer of last resort, impact certificates

### Takeaway
The cleanest way to avoid a market is to make selling unnecessary: pay holders cash from revenue or profit each year, and let the claim end by redemption at a formula price or at a cap. Retroactive funding (Optimism Retro Funding, hypercerts) is a working "buyer of impact" model, but its own operators say measuring impact is still unreliable.

### Cited Findings
- Optimism Retro Funding rewarded over 400 builders with 20 million OP across three rounds (to 2024); the team wrote that "the program still fails to reliably support important contributions" and moved in 2025 to metrics-driven, ongoing rewards. — [Optimism blog, Retro Funding 2025](https://www.optimism.io/blog/retro-funding-2025)
- Optimism: "In both 2023 and 2024, we struggled at measuring the success of Retro Funding itself." — [Optimism forum, Evolution of Retro Funding in 2025](https://gov.optimism.io/t/the-evolution-of-retro-funding-in-2025/9414); [Lessons from two years of RetroPGF](https://gov.optimism.io/t/lessons-learned-from-two-years-of-retroactive-public-goods-funding/9239)
- The Optimism dashboard shows about 60.8 million OP rewarded since 2022 (search summary). — [Retro Funding dashboard](https://retrofunding.optimism.io/dashboard)
- Hypercerts: almost 40,000 hypercerts minted on Optimism from over 20,000 addresses (self-reported in a funding application). — [Optimism RetroPGF 3 application](https://vote.optimism.io/retropgf/3/application/0xdc7101e51a122ec96eaf07c4191f5cc0a096ef50cbbdfdf5936464369991afb2)
- Gitcoin GG23 "Hypercerts for Nature Stewards" round supported 29 environmental projects with a hybrid model (public support plus verified impact). — [Gitcoin forum, GG23 report](https://gov.gitcoin.co/t/gg23-hypercerts-for-nature-stewards-full-round-report/20975)
- Gitcoin GG24 tooling round included a retro pool in which an under-delivering funded project earned no extra retro allocation. — [Gitcoin forum, GG24 retrospective](https://gov.gitcoin.co/t/gg24-public-goods-tooling-development-round-full-retrospective/25276)
- Belgian social-enterprise cooperatives may distribute capital returns only up to the interest rate set by royal decree (art. 8:5 WVV); the FSMA cites this cap. — [FSMA Opinion 2021-06](https://www.fsma.be/sites/default/files/media/files/2021-07/fsma_opinion_2021_06.pdf)
- Juicebox cash-out of "surplus" above the payout limit is itself a payout from revenue held in the treasury. — [Juicebox docs](https://juice-docs.vercel.app/v4/learn/glossary/surplus)

### Inferences
- A yearly profit-pool payout plus a capped total claim per lot (already in Refaqt's design) is a non-market cash-out: holders get cash without selling, and the claim ends when the cap is reached. No secondary price is needed.
- "Sell to the company at a formula price" maps to WVV withdrawal (section 1). Debt-like redemption at maturity maps to a subordinated loan or bond with a fixed term; that is a separate instrument and the pair check in `docs/mistakes/2026-09-14_second-instrument-publishes-the-comparable.md` applies.
- Retro funding is useful as an outside "buyer of last resort" for open-hardware impact, but evidence on its reliability is weak by its own operators' account.

### Gaps
- No source found for a third-party insurer or buyer of last resort for cooperative shares or contribution claims in the EU.
- No legal source collected on Belgian revenue-share agreements (classification as loan, profit-sharing or investment instrument). This needs a lawyer.

## 6. Anti-gaming evidence: what made AMM/curve tokens and points gameable, and which features reduce it

### Takeaway
Gaming needs three things: a price set by trades, the ability to transfer, and cheap identities. Studies show wash trading averaged over 70% of reported volume on unregulated crypto exchanges, and most airdrop proceeds go to exchanges quickly, mostly to skilled farmers. The TEC case shows arbitrage between a curve and a DEX. Features that remove a trade-set price (formula price), transfer (non-transferable credits) and cheap identities (KYC'd members, per-person caps, contribution-based allocation) cut off each route.

### Cited Findings
- Cong, Li, Tang and Yang, "Crypto Wash Trading", Management Science 69(11):6427–6454 (2023): tested 29 exchanges; wash trading on unregulated exchanges averaged over 70% of reported volume; no such patterns on regulated exchanges. Detection used first-significant-digit patterns, size rounding and tail distributions. — [NBER w30783](https://nber.org/papers/w30783); [INFORMS DOI page](https://pubsonline.informs.org/doi/fpi/10.1287/mnsc.2021.02709)
- "Airdrops: Giving Money Away Is Harder Than It Seems" (arXiv 2312.02752): most airdrop proceeds reach exchanges (about 66% in later versions; up to 95% in the first version); Sybil farmers with automated tools capture much of the value; cites a 2022 analysis that 75% of Uniswap airdrop recipients sold all tokens within a week (secondary citation). Numbers differ between versions. — [arXiv 2312.02752](https://arxiv.org/abs/2312.02752)
- TEC: the DEX traded below the curve price, so buyers bypassed the 22% entry tribute; one wallet was 46.5% of buy volume. — [TEC post-mortem](https://gitea.jeffemmett.com/jeffemmett/TEC-analysis/raw/branch/dev/docs/synthesis.md)
- MegaETH sale: a wallet group pledged three times the per-person cap despite KYC. — [BeInCrypto](https://beincrypto.com/megaeth-mega-token-sale-billions-sybil-concerns)
- Triodos: a matched internal market at a set price still had a run (sellers > buyers) and had to close. — [Triodos press release 2021](https://www.triodos.com/press-releases/2021/temporary-closure-for-buy-and-sell-orders-of-triodos-bank-depository-receipts)
- WVV withdrawal is gated by net-asset and liquidity tests and suspended when they fail, with a priority queue for unpaid exits. — [CBN advice 2022/02 summary](https://blog.forumforthefuture.be/nl/article/nieuw-advies-uittreding-en-uitsluiting-lastens-het-vennootschapsvermogen-bij-de-bv-en-cv/13807)

### Inferences (feature → which attack it blocks)
- Non-transferable credits → blocks wash trading, airdrop resale, curve/DEX arbitrage, and outside speculators (no market exists).
- Formula price from accounts (paid-in amount capped at book NAV), not from trades → blocks price manipulation and pump-and-dump; no "spot price" exists to game (this matches the repo rule against euro spot prices on certificates).
- KYC'd, board-approved members with per-person caps → reduces Sybil farming; MegaETH shows caps are weak without strict identity checks.
- Contribution-based allocation with vesting/time-weighting → reduces mercenary capital (Legion Score and Sonar allocation rules move in this direction).
- Yearly window, total cap per window, distribution tests, pro-rata queue → slows bank runs (Triodos shows a matching market without such limits must close instead).
- Early-leaver haircut (Juicebox curve) or exit fee (ABC exit tribute) → discourages runs, but TEC shows high tributes push trading to cheaper side markets if transfer is possible.

### Gaps
- No peer-reviewed study found on points-program farming (e.g. EigenLayer, Blast) or on liquidity-mining "mercenary capital" withdrawal rates; I found no reliable numbers to cite.
- The June 2026 Delphi Digital report on airdrop selling (reported by DEXTools) could not be verified. — [DEXTools](https://www.dextools.io/news/airdrop-farmers-dump-tokens-delphi-uniswap-june-2026)
- No study found that measures gaming in cooperative withdrawal schemes; the protective effect of distribution tests is inferred from the law, not measured.
