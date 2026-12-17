<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# 2026-12-17 — Steward ownership, large multiples and a stock listing: how others solved it

**Role(s):** finance, business-dev

**Path:** [capped participating bond](../../token-system-design/paths/capped-participating-bond/README.md) (open question "is a real 10× wanted for capital?"); [cash-shares path](../../token-system-design/paths/cash-shares-residual/README.md); [governance leg](../../token-system-design/paths/governance-voting/README.md).

**Status:** Research only. Nothing is decided. Design input, not advice. Company facts come from public sources read on 2026-12-17 (list at the end); legal points for Belgium are for counsel to check.

**Prevention rules applied:** [second instrument publishing the comparable](../mistakes/2026-09-14_second-instrument-publishes-the-comparable.md) (every option below that adds an investor class must pass the pair check); [multiple on the effort base](../mistakes/2026-09-14_10x-on-the-effort-base.md) (nothing here touches the contributor leg).

## What the founder asked

Steward ownership caps what an investor can earn. Deep tech needs large multiples to cover the risk, but a promise of large multiples also brings growth pressure that can kill a company. A steward-owned company (the one behind kDrive) recently went public. How can a steward-owned company still offer the chance of a large multiple, how does that fit a stock listing, and where did companies that needed a lot of risky money solve this?

## Short answer

1. **Steward ownership is two locks, and the large cases keep only one.** Lock 1: control stays with stewards and the company cannot be sold. Lock 2: profit serves the purpose, so outside capital gets a capped return. Small steward-owned companies (Sharetribe, Ecosia, Alkemio, Vyld) keep both, with caps of about 3× to 5×. **Every case that raised a lot of risky money kept lock 1 and gave up lock 2 for outside capital, or kept the cap only on paper far above any likely outcome.** Infomaniak, Novo Nordisk and Carlsberg list shares with **no cap on returns**; the foundation keeps the majority of votes with a minority of the capital.
2. **The kDrive company is Infomaniak.** It did not raise money with an IPO. It listed on the SIX Swiss Exchange on 1 October 2026 through a reverse takeover of Perrot Duval Holding SA. The foundation holds all unlisted class A shares: 63.3% of votes for 14.7% of the economic rights. The listed class B shares have 85.3% of the economic rights and **no cap**. The protection is that the foundation controls the board and the dividend decision, and its charter puts research and infrastructure before shareholders.
3. **A listing pays the multiple without draining the company.** With a capped redeemable share, the company itself must pay the multiple out of profit (Sharetribe buys its investor shares back at 5× the purchase price). With a tradable share, the early investor gets the multiple by **selling to a later buyer**. The company pays nothing. That is the real reason a listing helps: liquidity, not the cap.
4. **The growth pressure does not come from the size of the multiple.** It comes from three things around it: control rights (board seats, a right to force a sale), an exit deadline (a venture fund must return money in about ten years), and liquidation preferences. Steward ownership removes the first and third. A cap that is far above the likely outcome hardly changes what the investor expects to earn, but it removes the reason to sell the company.
5. **For very large, very risky projects, the parent stays steward-owned and the project raises money on its own.** Zeiss (100% owned by the Carl Zeiss Stiftung) sold 24.9% of its subsidiary Carl Zeiss SMT to ASML for €1 billion in cash to pay for extreme ultraviolet (EUV) lithography optics. Zeiss also lists its subsidiary Carl Zeiss Meditec and keeps the majority. The risk and the uncapped upside sit in one ring-fenced company; the steward-owned parent is not diluted.
6. **The warning case is OpenAI.** It capped first-round investors at 100× and raised billions under that cap. In October 2025 the cap was removed when it restructured into a public benefit corporation; the foundation kept control and about 26% of the shares. A cap that is only in a contract, with no veto holder and no lock in the statutes, gets renegotiated when the money needed grows.

## The examples

| Company | Risk and money needed | How investors get upside | How steward control is kept | Cap on investors? |
| --- | --- | --- | --- | --- |
| **Infomaniak** (Swiss cloud, kDrive) | Data centres, a European cloud alternative | Listed B shares, 85.3% of economic rights; no new money at the listing, but the board may issue up to 1,642,540 new B shares until 2031 | Foundation holds all A shares: 63.3% of votes, not transferable without unanimous consent of the foundation council; elects the board; charter on profit use | **No** |
| **Novo Nordisk** | Pharmaceutical research, the riskiest research there is | Listed B shares; investors earned very large multiples | Novo Holdings (foundation) holds unlisted A shares: 77.3% of votes for 28.1% of capital (2025); the foundation's articles say the A shares cannot be sold | **No** |
| **Bosch** | Large industrial research | No outside shareholders; paid from own profit | Charitable foundation holds 94% of capital; a trust company (Industrietreuhand KG) holds about 93% of votes with 0.01% of capital | No outside equity |
| **Zeiss** | EUV optics for ASML, semiconductor scale | ASML bought 24.9% of the subsidiary Carl Zeiss SMT for €1 billion (2016, closed 2017), and supported development (initially estimated at €760 million); Carl Zeiss Meditec is listed | Carl Zeiss AG is 100% owned by the foundation; majority kept in each subsidiary (Meditec about 59%, a 2026 buy-back may take it to at most 70% of votes) | **No**, but only on a minority of the subsidiary |
| **OpenAI** | Tens of billions for computing | First round capped at 100×; anything above to the nonprofit | Nonprofit controlled the capped-profit company | **Yes until 2025, then removed** |
| **Sharetribe** (software) | Small; €1.1 million crowdfunding in 2018 | Non-voting investor shares, bought back by the company at 5× the purchase price within a fixed time | Purpose Foundation holds a veto share with 0.01% of votes | **Yes, 5×** |
| **Alkemio** (software) | Small; angels, venture funds said no | "Appreciating capped economic" return: 3.5× cap; from year 4 the unpaid entitlement grows at 7% a year (3% Euribor + 4% risk premium); paid in year 10 it gives 4.8× and 19% internal rate of return | Dutch trust structure; non-voting economic certificates | **Yes, a cap that grows with time** |
| **Vyld, Stapelstein, Fresh Ventures as investor** | Small | Subordinated loans or non-voting shares with a capped return (Fresh Ventures: 4.8×) | Golden (veto) share with a foundation | **Yes** |

No small steward-owned **deep-tech** startup was found that raised a large venture round on capped terms. Alkemio reports that venture funds reject caps because their model needs uncapped returns. That gap is itself a finding.

## Five ways to offer the chance of a large multiple

1. **Scale the cap to the risk at entry.** Early money gets a high cap, later money a lower one (OpenAI did this by round). The company's total obligation stays bounded, and whatever is above the cap goes to the purpose. The cap must be far above the likely outcome for the earliest money, or venture investors will not come.
2. **Let the cap grow with time** (Alkemio). Late success pays more than early success, so the investor is paid for waiting. The QOLAB bond row already does this: `r_I` accrues on outstanding principal until the lid `k_I · I`.
3. **Give liquidity, so the multiple is paid by the next buyer.** A capped instrument can also be tradable. Its price then reflects the chance of reaching the cap: an early buyer pays little and sells later at a higher price, and the company never pays more than the cap.
4. **Separate votes from economics** (Infomaniak, Novo Nordisk). Uncapped, listed economic shares; votes locked in a foundation. This is the only shape that matches a classic IPO. It gives up lock 2 for outside capital.
5. **Ring-fence the risky project** (Zeiss SMT, Zeiss Meditec). The project company takes uncapped money from a strategic investor or the market for a minority stake. The parent keeps the majority and stays fully steward-owned.

Public grants and strategic partners (customers or suppliers who want the technology, like ASML) are the natural money for the riskiest part, because they do not need a venture fund's return.

## What this means for Refaqt

- **Way 4 (Infomaniak or Novo shape) clashes with decisions already taken.** The governance share is a €1 vote-only share, the CV has an asset lock, and investors sit on the bond without a vote ([ADR 2026-09-15](../decisions/2026-09-15_votes-off-the-reward.md)). Listed uncapped shares in the CV would need a new ADR that reopens the asset lock.
- **Ways 1 to 3 fit the capped participating bond.** Way 2 is already there. Way 1 would mean one bond series per round, each with its own `k_I` and uniform terms inside the series. Way 3 would use the member transfer allowed by [ADR 2026-12-16](../decisions/2026-12-16_member-transfer-and-price-allowed-when-needed.md); a listed bond brings prospectus rules (thresholds to check with counsel). **Limit:** a high `k_I` on a deductible bond meets the market-rate test for interest (art. 55 WIB 92, and art. 18, 4° for directors and shareholders), as [bond §6](../../token-system-design/paths/capped-participating-bond/README.md#6-k_i-and-what-actually-constrains-it) already says. A high cap for early money may mean that the part above a market rate is not deductible. Counsel must say whether that is acceptable.
- **Way 5 fits the project-entity idea** ([ADR 2026-09-09](../decisions/2026-09-09_project-as-contractor.md)). A risky hardware project could sit in its own company where a strategic investor takes a minority uncapped stake, while the CV keeps the majority and the veto share. Before this is drafted, run the pair check: does the project company publish a price or a return that the contributor leg is designed not to have?
- **The OpenAI lesson is already covered on paper.** The class G veto share held by a foundation, and the asset lock in the statutes, are the locks OpenAI lacked. They must be in place **before** the first large investor arrives, not after.

## Follow-up questions from the founder (same day)

1. **"Give liquidity" means a holder can sell the claim to someone else before the company pays.** Example: a €10,000 bond position with a lid of 5× (€50,000). After three years Refaqt does well, and another member buys the position for €30,000. The seller has 3× in three years; the buyer hopes for the remaining €50,000. The CV still pays at most €50,000 in total. Without a buyer, the investor only gets money when the CV pays from profit. Limits: the bond path prefers non-transferable positions; [ADR 2026-12-16](../decisions/2026-12-16_member-transfer-and-price-allowed-when-needed.md) allows transfer between members; a matching service or a listing would need its own ADR and brings investment-offer rules. How a sale is taxed (part of the price may count as interest) is a question for the accountant.
2. **Way 4 clashes for four reasons.** (a) The investor's listed shares vote (Infomaniak B shares hold 36.7% of votes); Refaqt decided that votes never sit on a financial instrument. (b) Those shares take uncapped profit; the asset lock gives every share at most its paid-in €1. (c) The governance path notes that a CV issues only registered voting shares and bonds (art. 6:19 WVV); registered shares cannot trade on a stock exchange. Counsel confirms. (d) The veto share must approve any financial share class.
3. **The asset lock** is the set of clauses in the planned statutes ([governance §5.2](../../token-system-design/paths/governance-voting/README.md#52-asset-lock-and-mission-lock)): no dividend on the governance share, withdrawal at the paid-in €1, no capital reduction to members, the liquidation surplus to a like-purpose entity, proceeds of asset or IP sales stay inside, and changes need the class G veto share and a special majority. It is planned, not yet in force.
4. **A BV does not remove either worry.** In a CV, votes follow shares by default, not one vote per member; the governance design already uses √-count shares with a cap. Equal or limited votes per member come only with recognition by the National Council for Cooperation, which is not decided. A statute change needs a three-quarters majority in a CV and in a BV alike (four fifths for a change of purpose); counsel confirms the articles. For steward ownership that threshold helps: a guardian with more than 25% of votes, or a class whose consent is needed, can block. What a BV adds: shares without votes, shares with different profit rights, a form investors know, and a possible route to a share listing (to check). What it costs: the cooperative purpose that [mission.md](../mission.md) names as the non-tax reason for the form, and the native entry and exit at €1. **Recommendation:** keep the CV as the steward and contributor company; if one large, risky project needs uncapped equity, put it in a BV that the CV controls (way 5). The veto share must approve it, and IP should be licensed, not transferred, so the lock still holds.
5. **Keep the bond.** It fits capped, mission-aligned money (crowd, impact investors, family offices), keeps lenders without a vote, and leaves the asset lock intact. It cannot carry a venture-size multiple, because the deductible part is held to a market rate (art. 55 WIB 92) and an uncapped claim would break the lock. Large-multiple money belongs in the project BV, and grants and strategic partners cover the riskiest part.

## Open questions

- Is a cap per round (way 1) wanted, and how high for the first round?
- Is a ring-fenced project company with a strategic minority investor (way 5) acceptable under the mission and the asset lock?
- Counsel: can the part of a bond uplift above a market rate be made non-deductible on purpose without turning the bond into a profit right (art. 18, 1°)? What prospectus threshold applies to a tradable bond of a Belgian CV?

## Next steps

- Founder decides between way 1 + 3 on the bond and way 5 with a project company. Then update [bond §10](../../token-system-design/paths/capped-participating-bond/README.md#10-open-questions).

## Sources

- Infomaniak: [steward-ownership.com, 1 October 2026](https://steward-ownership.com/en/blog/infomaniak-goes-public-a-look-through-the-steward-ownership-lens); [Impact Entrepreneur, 2 October 2026](https://impactentrepreneur.com/infomaniak-lists-on-the-swiss-exchange-without-selling-control/); [Wikipedia](https://en.wikipedia.org/wiki/Infomaniak).
- Novo Nordisk: [Novo Holdings 2025 results](https://novoholdings.dk/annual-results); [Novo Nordisk ownership and share model](https://novonordisk.com/investors/stock-information/share-and-ownership-structure.html); [Novo Nordisk Foundation ownership](https://novonordiskfonden.dk/en/who-we-are/ownership/).
- Bosch: [Robert Bosch Stiftung](https://bosch-stiftung.de/en/node/6538); [Bosch group worldwide](https://www.bosch.us/our-company/bosch-group-worldwide/).
- Zeiss: [ASML press release, 3 November 2016](https://asml.com/en/news/press-releases/2016/zeiss-and-asml-strengthen-partnership-for-next-generation-of-euv-lithography); [ASML 20-F 2020](https://www.sec.gov/Archives/edgar/data/937966/000093796621000007/asml-20201231.htm); [Zeiss press release on Meditec shares, 2026](https://www.zeiss.com/corporate/en/about-zeiss/present/newsroom/press-releases/2026/meditec-shareholding-increase.html).
- OpenAI: [TechCrunch, 11 March 2019](https://techcrunch.com/2019/03/11/openai-shifts-from-nonprofit-to-capped-profit-to-attract-capital); [NBC News on the 2025 restructuring](https://www.nbcnews.com/tech/tech-news/openai-restructuring-company-structure-chatgpt-invest-own-rcna240138); [DataCenterDynamics on the end of the cap](https://www.datacenterdynamics.com/en/news/openai-drops-plans-to-become-a-for-profit-company-but-also-kills-profit-cap/).
- Sharetribe: [Cision / Invesdor](https://news.cision.com/invesdor/r/this-tech-startup-raises-funding-without-ever-planning-to-exit,c2499651); [steward-ownership.com](https://steward-ownership.com/en/resources/sharetribe).
- Alkemio: [Capped economic returns, with a twist](https://alkemio.org/blog/2025-02-time-value-of-money).
- Others: [steward-owned.be for investors](https://www.steward-owned.be/investors); [Fresh Ventures](https://www.freshventures.eu/blog/how-we-revolutionise-ownership-and-why-it-helps-us-transform-the-food-system); [Vyld case study](https://www.postgrowthguide.com/blog/vyld); [Stapelstein](https://steward-ownership.com/en/course/steward-ownership-101/chapter/steward-ownership-in-practice/stapelstein).

<details>
<summary>Gaps in the sources</summary>

- Infomaniak: the listing prospectus was not read directly; figures come from the two articles, which cite it. A valuation of CHF 200 million is reported by one search summary and was not confirmed.
- Sharetribe: the exact redemption schedule and the percentage of profit used for buy-backs were not found in a primary source. The Purpose case-study PDF could not be read as text.
- Bosch: how Bosch funds research (own profit, loans) is general knowledge, not checked in its annual report this session.
- No source was found for venture-fund acceptance of high caps (for example 20× or more) at seed stage.

</details>
