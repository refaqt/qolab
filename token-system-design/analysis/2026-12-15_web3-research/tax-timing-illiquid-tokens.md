<!--
SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
SPDX-License-Identifier: LicenseRef-Proprietary
-->

# Tax timing for illiquid tokens, credits and contingent claims received for work

Research date: 15 December 2026. Scope: when a contributor is taxed on a token, credit or claim received for work that cannot yet be claimed, sold or valued. Belgium first; US, Germany, France, Netherlands, Spain and Portugal as comparators. Jurisdiction moves are out of scope (another researcher covers them).

Repo rules that apply to this note: cite art. 49 WIB 92 for the conditions of deductibility and art. 53, 10° WIB 92 for the excess test (`docs/mistakes/2026-09-14_wrong-article-for-excess-test.md`); do not give contribution certificates a euro spot price (`docs/mistakes/2026-09-03_unit-price-on-growing-pool.md`).

Source quality warning: I found no official FOD Financiën / SPF Finances page and no Ruling Commission (DVB/SDA) ruling on tokens or credits paid to contributors for work. The Belgian timing analysis below rests on the administrative commentary (Com.IB) as reported by Securex, on a 2026 law-firm guide (Legal 500 / Claeys & Engels), and on Big-4 alerts. A Belgian adviser should check the Com.IB text itself.

## 1. Belgium: when is income from a contingent claim taxable for a natural person?

### Takeaway
Belgian professional income of employees and directors is taxable in the year it is "betaald of toegekend" (paid or attributed). The administration reads "toegekend" as "the recipient can in fact dispose of the income": it must be immediately collectable. A non-transferable credit that gives no right to cash until a future profit pool is decided is, on that reading, not yet "toegekend", so tax falls at payment. The big exception is a deliberate one: qualifying stock options under the Law of 26 March 1999 are taxed at grant on a lump sum, even if they are subject to a suspensive condition. Belgium has no general startup deferral like Germany, Spain or Portugal.

### Cited Findings

**Timing rule: "betaald of toegekend" (paid or attributed)**
- Withholding tax is due on "het betalen of toekennen van belastbare bezoldigingen" (paying or attributing taxable remuneration), art. 273, 1° WIB 92. "Toekenning" is not defined in the Code. — [Securex, "Vanaf welk ogenblik wordt een voordeel belastbaar", updated 19 Jan 2026](https://www.securex.be/nl/lex4you/werkgever/themas/verlonen/voordelen-van-alle-aard/vanaf-welk-ogenblik-wordt-een-voordeel-belastbaar)
- Administration's view (Com.IB nr. 273/2, section III, as quoted by Securex): there is only "toekenning" "wanneer de verkrijger effectief over de inkomsten kan beschikken" (when the recipient can in fact dispose of the income), i.e. the income must be immediately collectable. Case law: toekenning is "de terbeschikkingstelling" (making available) without a real cash payment, but it must be "reëel en effectief" so the recipient can collect at once. Example: a cheque is taxed on the day it is handed over, not when it is cashed. — [Securex, 19 Jan 2026](https://www.securex.be/nl/lex4you/werkgever/themas/verlonen/voordelen-van-alle-aard/vanaf-welk-ogenblik-wordt-een-voordeel-belastbaar)
- Art. 32 WIB 92 defines directors' remuneration with "granted or awarded" (toegekend) wording; withholding applies to payments or grants to workers and directors (art. 32 first paragraph). — [Securex, bedrijfsvoorheffing toepassingsregels](https://www.securex.be/nl/lex4you/werkgever/themas/verlonen/fiscale-loonlasten-bedrijfsvoorheffing/toepassingsregels-algemeen); [Constitutional Court 80/2024](https://const-court.be/public/n/2024/2024-080n.pdf)
- A separate Securex page on director pay says that for a benefit "niet het moment van uitbetaling die de verkrijging bepaalt, maar het moment van toekenning" (the moment of grant, not of payment, decides). Note: this sits next to the "can dispose" test above; the two fit only if "toekenning" means a right the person can already collect. — [Securex (search snippet)](https://www.securex.be/nl/lex4you/werkgever/themas/verlonen/voordelen-van-alle-aard/vanaf-welk-ogenblik-wordt-een-voordeel-belastbaar)

**Conditional rights (resolving vs suspensive condition)**
- The Belgian authorities distinguish (1) unconditional grants, (2) grants under a resolving condition, where the right is definitively acquired at grant, and (3) grants under a suspensive condition, where the right is acquired only when the condition is met. Non-qualifying conditional options are taxed at exercise. — [Legal 500, Belgium: Employee Incentives, 8th ed., 5 Feb 2026, Claeys & Engels](https://www.legal500.com/guides/chapter/belgium-employee-incentives/)

**Stock options: Law of 26 March 1999 (the deliberate "tax at grant" regime)**
- Options must be offered and accepted in writing "within 60 days of the day of the offer"; tax arises at grant (the 60th day), not at exercise; options not accepted in writing within 60 days fall outside the law and are treated as share purchase plans. — [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/); [EY Belgium alert 2023](https://ey.com/en_be/tax/tax-alerts/2023/belgium-intends-to-amend-the-stock-option-law-and-create-legal-frame-for-equity-incentives)
- Lump-sum taxable benefit: 18% of the value of the underlying shares at offer date, plus 1% per year beyond five years; reduced to 9% and 0.5% per year if conditions are met (no exercise in the first three calendar years, no transfer, fixed exercise price, no loss cover). In-the-money discount is added. Taxed at progressive rates (up to 50% plus communal tax ~3.5%). Qualifying options carry no social security except on an in-the-money discount. — [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/)
- For qualifying options, tax arises at grant even with a suspensive condition. — [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/)
- Grant is "in principle the one and only taxable moment"; from 1 January 2026 the new capital gains tax may change the "no additional tax after grant" principle. A Law of 17 December 2025 on personal income tax reform targets "disproportionate lump-sum benefits". — [Osborne Clarke](https://www.osborneclarke.com/insights/what-impact-could-belgiums-new-capital-gains-tax-have-stock-option-plans); [Mondaq, reform of PIT counters disproportionate lump-sum benefits](https://webiis10.mondaq.com/income-tax/1746300/reform-of-personal-income-tax-counters-disproportionate-lumpsum-benefits) (I did not read the full text of the 17 Dec 2025 law; its effect on options must be checked.)

**RSUs, restricted and free shares**
- Taxed at acquisition (vesting) on fair market value minus price paid; social security at the same moment. For listed shares blocked at least two years, a 20/120 (16.67%) discount applies. — [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/)

**Cash bonus / phantom plans**
- Cash incentives are taxed on payment, with normal social security. — [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/)

**Profit premium (winstpremie), Law of 22 May 2001**
- Cash: employee pays a 13.07% solidarity contribution, then 7% tax; not normal social security. Shares: 15% tax if blocked 2–5 years; 23.29% extra if sold early. Caps: shares ≤10% of gross wage bill or ≤20% of after-tax profit; cash ≤30% of gross wage bill. Not deductible for the employer. — [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/); [werk.belgie.be, winstpremie](https://werk.belgie.be/nl/themas/verloning/winstpremie); [VLAIO](https://www.vlaio.be/nl/subsidies-financiering/subsidiedatabank/gunstige-verloning-loonbonus-winstpremie-en-andere)
- It is a regime for employees (the law covers "employee participation"). — [socialsecurity.be DmfA instructions](https://www.socialsecurity.be/employer/instructions/dmfa/nl/latest/instructions/special_contributions/other_specialcontributions/profitsharings.html)
- Collective bonus (CBA 90): exempt up to €3,701 (2026); cap €4,255. — [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/)

**Crypto or tokens received for services**
- Belgium has no crypto-specific income tax law; general principles apply. Professional income: progressive rates up to 50% plus municipal surcharges plus social security. Miscellaneous income (operations outside normal management of private wealth): flat 33%. Movable income (equity/debt tokens, possibly staking): 30%. Where a transaction has no EUR value "an appropriate exchange rate must be established" with a consistent method. — [CMS Expert Guide, Belgium, 21 Aug 2023](https://cms.law/en/int/expert-guides/cms-expert-guide-on-taxation-of-crypto-assets/belgium)
- Practitioner guides say crypto received for work is business/professional income at its value on receipt. These are lower-quality sources (software vendors). — [Andersen Belgium](https://be.andersen.com/en/news-belgium/tax-challenges-for-cryptocurrency-investors); [Blockpit guide](https://blockpit.io/en/tax-guides/crypto-taxes-belgium-spf/)
- The Ruling Commission uses a standard crypto questionnaire. A 19 Aug 2025 ruling reclassified gains as miscellaneous income (large investment, many trades); a March 2025 ruling treated staking rewards as movable income. — [Chambers Blockchain & Crypto-Assets 2026, Belgium](https://chambers.com/practice-guides/guides/blockchain-crypto-assets-2026/belgium/law-and-practice); [OECCBB blog](https://blog.oeccbb.be/en/article/capital-gains-taxation-what-will-happen-to-crypto/29815)
- MiCA national provisions: Law of 11 December 2025. — [Chambers 2026](https://chambers.com/practice-guides/guides/blockchain-crypto-assets-2026/belgium/law-and-practice)

**New 10% capital gains tax on financial assets (from 1 January 2026)**
- Law formally adopted 3 April 2026 (Mondaq says 2 April); applies to gains realised from 1 January 2026; withholding from 1 June 2026 (opt-out default 1 Jan–31 May 2026); first declaration in assessment year 2027. — [Deloitte Belgium, law adopted](https://www.deloitte.com/be/en/services/tax/blogs/capital-gains-tax-on-financial-assets-law-adopted.html); [KPMG Belgium](https://kpmg.com/be/en/insights/my-tax-compass/corporate-tax-insights/belgian-capital-gains-tax-approved-by-parliament.html); [Mondaq](https://www.mondaq.com/withholding-tax/1770396/capital-gains-tax-in-belgium-becomes-reality-as-of-1-january-2026)
- Crypto-assets are in scope as "financial assets". — [KPMG Belgium](https://kpmg.com/be/en/insights/my-tax-compass/corporate-tax-insights/belgium-new-capital-gains-tax-on-financial-assets.html); [Brussels Times](https://www.brusselstimes.com/belgium/1896362/belgium-introduces-capital-gain-tax-from-the-sale-of-stocks-and-cryptocurrencies/)
- Rate 10%; annual exemption €10,000 per person (Deloitte draft: may rise to €15,000 under conditions). Carry-forward figure conflicts: PwC says max €1,000 per year; KPMG says up to €5,000 over five years. Not resolved. — [BNP Paribas Fortis](https://www.bnpparibasfortis.be/en/public/article/capital-gains-tax-on-securities-ten-key-questions); [PwC Tax Summaries](https://taxsummaries.pwc.com/belgium/individual/significant-developments); [KPMG](https://kpmg.com/be/en/insights/my-tax-compass/corporate-tax-insights/belgium-new-capital-gains-tax-on-financial-assets.html)
- Step-up: value on 31 December 2025 is the starting base for older holdings. — [Banque de Luxembourg](https://www.banquedeluxembourg.com/en/bank/bl/blog/-/blogpost/belgium-s-new-capital-gains-tax-on-securities-10-key-points)
- Interaction with pay (draft text, Aug 2025): for free/discounted shares "the value at the moment of acquisition would be considered and not the price paid" (no double tax on the discount); "Gains taxable as movable or professional income would not be subject to the new capital gains tax". — [Deloitte, impact on share-based remuneration, 6 Aug 2025](https://www.deloitte.com/be/en/services/tax/blogs/impact-of-new-capital-gains-tax-on-financial-assets-on-share-based-remuneration.html)
- A circular letter was announced; "significant uncertainties remain". — [Deloitte, law adopted](https://www.deloitte.com/be/en/services/tax/blogs/capital-gains-tax-on-financial-assets-law-adopted.html)

**DAC8 (EU crypto reporting)**
- The Belgian Chamber approved Bill 56K1249001 on 13 March 2026 to transpose DAC8 (Directive 2023/2226/EU) and implement the OECD CARF. I did not find the Official Gazette publication. — [Bloomberg Tax](https://news.bloombergtax.com/daily-tax-report-international/belgium-parliament-approves-bill-to-transpose-dac8-amend-crs-implement-carf); [KPMG FATCA/CRS alert, 29 Apr 2026](https://kpmg.com/kpmg-us/content/dam/kpmg/taxnewsflash/pdf/2026/04/tnf-fatca-belgium-apr-29-2026.pdf)
- Comparator: Netherlands enacted DAC8 on 1 April 2026; data collection from 1 Jan 2026, first report 31 Jan 2027. — [KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/05/netherlands-dac8-enacted-joint-venture-pillar-two.html); [Belastingdienst DAC8](https://www.belastingdienst.nl/dac8)

### Inferences
- On the Com.IB "can dispose" test, an off-chain, non-transferable credit that gives no right to any cash until the cooperative decides a yearly profit pool is not "toegekend" when booked. The tax point is the payment (or the moment a payout amount is decided and placed at free disposal, e.g. credited to an account the person can draw on). Booking the yearly payout to a current account the contributor can draw on would likely bring the tax point forward to that booking.
- The 1999 stock option law shows that Belgium taxes an illiquid right at grant only where a law says so. That law covers options on shares. It should not be applied by analogy to a credit, and the credit should not be structured as an option on shares (it would invite the lump-sum grant tax).
- Credits are not "financial assets" for the 10% tax unless they become transferable instruments; and in any case payments for work are professional income, which the 10% tax excludes (draft wording). The 10% tax is therefore not a route to lower tax on contributor fees; it matters only if a contributor later holds a tradable token and sells it.
- DAC8 reports transactions through crypto-asset service providers. An off-chain credit register run by the cooperative is not a CASP transaction, so DAC8 has no reporting effect on it (inference; check against the final Belgian text).
- Contributors who act through their own BV: the BV, not the person, receives the fee. Timing then follows company accounting (accrual), and the person is taxed only on what the BV later pays out. I did not find a source on the exact accrual test (see gaps).

### Gaps
- No official FOD Financiën page or Ruling Commission decision on credits or tokens paid for work (not for investment). The Ruling Commission annual report 2024 ([fin.belgium.be PDF](https://fin.belgium.be/sites/default/files/media/documents/Jaarverslag_DVB_2024_NL_A4_0.pdf)) was found but not read.
- Timing for self-employed "baten" (art. 27 WIB 92, liberal professions) vs "winsten" (art. 24): I could not find a source on whether baten are taxed when collected or when acquired. Must be checked; it decides the tax point for self-employed natural-person contributors who are not directors or employees.
- Classification of an occasional contributor's fee as miscellaneous income (art. 90, 1° or 90, 2° WIB 92) vs professional income: no source found on contribution credits.
- The 17 December 2025 PIT reform's effect on the 1999 lump-sum rates: not read in full.
- Belgian capital-gains tax carry-forward amount: sources conflict.
- Final Official Gazette date for the Belgian DAC8 law: not confirmed.

## 2. Belgium, company side: when may the cooperative deduct a contingent fee?

### Takeaway
I found no Belgian source that sets out the timing test for deducting a fee that is promised but contingent. The repo's own rules already fix the articles: art. 49 WIB 92 (conditions of deductibility) and art. 53, 10° WIB 92 (excessive expenses). The profit premium (winstpremie) is the one Belgian profit-sharing tool that is expressly not deductible.

### Cited Findings
- Art. 49 WIB 92 is the general deductibility article; arts. 183 and 185 apply it to companies. — [UHasselt thesis](https://documentserver.uhasselt.be/bitstream/1942/40956/1/f178584e-3d6e-40cc-bac4-b896a09ed09d.pdf)
- Profit premiums under the Law of 22 May 2001 are not deductible for the employer. — [werk.belgie.be](https://werk.belgie.be/nl/themas/verloning/winstpremie); [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/)
- Dutch comparator only (not Belgian law): a debt that is "almost certain never to be paid" cannot stay on the tax balance at face value, and a provision cannot be formed for costs that will almost surely never be paid. — [UvA, WFR 2023 on Fokker II and keurlonen](https://pure.uva.nl/ws/files/165898830/WFR_2023_2_-_Fokker_II-arrest_en_het_keurlonenarrest_aftrek_van_niet-betaalde_kosten.pdf); [Taxlive](https://www.taxlive.nl/nl/documenten/vn-vandaag/voorziening-niet-mogelijk-wanneer-vaststaat-dat-schulden-niet-betaald-zullen-worden/)

### Inferences
- A fee that is only payable out of a future profit pool, with no amount fixed, is not a "certain and fixed" debt at the year end of the work. The likely result is that the cooperative deducts it in the year the payout amount is decided (or paid), which matches the contributor's tax point. This symmetry is useful: no year where the company deducts but the contributor is not yet taxed. This is my inference from general Belgian accrual practice, not a sourced rule.
- Paying contributors via a winstpremie would cost the deduction and is limited to employees; it is not a fit for independent contributors.

### Gaps
- No Belgian source found on: (a) the "zeker en vaststaand" (certain and fixed) test for costs; (b) art. 48 WIB 92 provisions for risks and charges applied to a contingent fee; (c) whether a fee tied to profit could be recharacterised as a profit distribution (non-deductible) rather than a cost. A Belgian adviser should confirm all three.

## 3. Valuation at grant: is a non-transferable, unpriced, forfeitable claim worth zero? Which features create value?

### Takeaway
No Belgian source values such a claim directly. The working rules come from the Belgian "can dispose" timing test (section 1), the US §83 rules (non-transferable + forfeitable = not yet "transferred" property / not "substantially vested"), and the US profits-interest liquidation-value test (a share in future profits only is worth zero at grant). Features that create value or an early tax point: transferability, a market or exchange price, a fixed euro par or redemption value, a guaranteed floor, vesting already done, an account the person can draw on, and grant under a regime that taxes at grant by law (Belgian 1999 options).

### Cited Findings
- US: income from property for services arises when it is "substantially vested" (transferable or not subject to a substantial risk of forfeiture); an 83(b) election lets the person instead include the value at transfer. — [26 U.S.C. §83](https://www.govinfo.gov/content/pkg/USCODE-2023-title26/html/USCODE-2023-title26-subtitleA-chap1-subchapB-partII-sec83.htm); [Treas. Reg. §1.83-2](https://www.law.cornell.edu/cfr/text/26/1.83-2)
- US: an 83(b) election must be filed within 30 days and cannot be revoked without IRS consent. — [Treas. Reg. §1.83-2](https://www.law.cornell.edu/cfr/text/26/1.83-2)
- US: a contractual right to future tokens that is not yet "transferred" property may make an 83(b) election ineffective. — [Toku](https://www.toku.com/article/how-83-b-elections-for-crypto-token-grants-can-fail-and-cost-you-millions)
- US: when a crypto asset has no published value, its fair market value equals the value of the services or property exchanged for it (IRS FAQ Q28). Note: this is a risk for a "no price" design: the tax authority can value the asset at the value of the work. — [IRS virtual currency FAQ](https://www.irs.gov/individuals/international-taxpayers/frequently-asked-questions-on-virtual-currency-transactions)
- US: a profits interest (a right to future profits only, no share of capital if the firm were liquidated at grant) is not taxed at grant or at vesting under Rev. Proc. 93-27 and 2001-43. — [Rev. Proc. 2001-43 (IRS)](https://www.stayexempt.irs.gov/pub/irs-drop/rp-01-43.pdf); [The Tax Adviser, Mar 2025](https://www.thetaxadviser.com/issues/2025/mar/the-complex-simplicity-of-partnership-interests-exchanged-for-services/)
- Belgium: a credit with no EUR value requires "an appropriate exchange rate … with a consistent methodology" if it is taxable (crypto context). — [CMS, 2023](https://cms.law/en/int/expert-guides/cms-expert-guide-on-taxation-of-crypto-assets/belgium)
- Belgium: the 1999 law values an illiquid option at a lump sum of 18% (or 9%) of the underlying share value: an example of a positive value set by law for a non-transferable, unvested right. — [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/)
- US: selling tokens (SAFT or token sale) sets a price that raises the value of later restricted token awards; RTAs with 83(b) are used before any sale "while the token is worth very little". — [Magna](https://www.magna.so/blog/a-comprehensive-overview-of-supplemental-token-compensation-and-its-tax-implications)

### Inferences
- The strongest Belgian argument is not "the value is zero" but "nothing is yet toegekend": no tax point exists until the person can dispose of cash. A value argument is a fallback, and the IRS FAQ Q28 shows the risk of a value argument: an authority may value an unpriced asset at the value of the services.
- Every feature that lets the contributor realise value before payout (sell, pledge, transfer, redeem at par, draw on an account) weakens the "not yet toegekend" position.
- A token sale or investor round that sets a unit price for the same or a linked unit would supply a market value. This is the same risk the repo already records for a second instrument (`docs/mistakes/2026-09-14_second-instrument-publishes-the-comparable.md`).

### Gaps
- No Belgian ruling or case law found on the value of a forfeitable, non-transferable profit-share right granted for services.

## 4. US comparators: §83, 83(b), token instruments, profits interests, DAO practice

### Takeaway
US law gives a clean map. Tokens received for services are ordinary income at fair market value when received. Restricted (vesting, forfeitable) tokens are taxed at vesting unless an 83(b) election taxes them at grant at (low) value. Options and warrants on tokens are taxed at exercise, but bring §409A risk. A profits interest in an LLC is the closest analogue to Refaqt's credit: a share of future profits is taxed at zero at grant and the person is taxed only on allocated profits. Points programs have no IRS guidance.

### Cited Findings
- IRS: virtual currency is property (Notice 2014-21). Received for services: ordinary income at USD fair market value "when received"; for on-chain transfers, receipt is when recorded on the ledger; contractors owe self-employment tax; wages are subject to withholding, FICA and FUTA (FAQ Q9–Q12). — [IRS FAQ](https://www.irs.gov/individuals/international-taxpayers/frequently-asked-questions-on-virtual-currency-transactions)
- IRS: airdropped coins are income when the person has "dominion and control" (Rev. Rul. 2019-24; FAQ Q24–Q25). — [IRS FAQ](https://www.irs.gov/individuals/international-taxpayers/frequently-asked-questions-on-virtual-currency-transactions)
- Rev. Rul. 2023-14 (staking rewards taxed when the person gains dominion and control): the IRS FAQ page does not cite it; I did not fetch the ruling itself.
- §83: covers any property transferred for services, not just equity. — [RSM](https://www.rsmus.com/insights/services/business-tax/section-83b-consideration-employees-receiving-stock-compensation)
- Restricted Token Awards (RTAs): tokens with vesting and forfeiture; holders file 83(b) to lock a low value; possible even when tokens are held in escrow, if issued in the person's name and the person bears economic risk; after launch RTA + 83(b) may no longer be viable because value is high. — [Magna](https://www.magna.so/blog/a-comprehensive-overview-of-supplemental-token-compensation-and-its-tax-implications)
- Token options: §409A fair-market-value rules apply, and the IRS has not extended 409A safe-harbour valuation methods to tokens. — [Lowenstein Sandler](https://www.lowenstein.com/news-insights/publications/articles/taxation-of-token-awards-what-you-should-know-goodman-cannataro-kriegsfeld)
- Token warrants: Orrick advises against using them for employees/contractors because deferred-compensation rules are "complex and generally unfavorable". — [Orrick blockchain blog](https://blogs.orrick.com/blockchain/tag/token-warrents/)
- Options/warrants for services: under Treas. Reg. §1.83-7(a), §83 does not apply at grant of an option without a readily ascertainable value, but at exercise (PLR 201610006, binding only on that taxpayer). — [RSM on PLR 201610006](https://www.rsmus.com/insights/tax-alerts/archives/irs-rules-warrants-issued-by-taxpayer-are-expense-when-exercised)
- SAFT: analysed as an executory forward contract; one practitioner deck treats delivery as non-taxable for an investor; IRS has not resolved open-transaction treatment. These concern investors, not service providers. — [SJSU Tax Institute deck, Jan 2026](https://www.sjsu.edu/taxinstitute/docs/2026%20BTC%20DA%20Instruments_1-30-26.pdf); [Cointelegraph](https://cointelegraph.com/news/legal-implications-of-secondary-saft-sales-part-2)
- Profits interests: Rev. Proc. 93-27 defines a profits interest as a partnership interest other than a capital interest; Rev. Proc. 2001-43 tests it at grant even if unvested, and treats neither grant nor vesting as taxable, if the recipient is treated as a partner from grant and the partnership takes no compensation deduction; no 83(b) needed. Both remain usable; the Notice 2005-43 replacement was never finalised. — [Rev. Proc. 2001-43](https://www.stayexempt.irs.gov/pub/irs-drop/rp-01-43.pdf); [The Tax Adviser, Mar 2025](https://www.thetaxadviser.com/issues/2025/mar/the-complex-simplicity-of-partnership-interests-exchanged-for-services/); [IRS working document](https://irs.gov/pub/irs-wd/1348012.pdf)
- Token compensation: "there is little IRS guidance available". — [Lowenstein Sandler](https://www.lowenstein.com/news-insights/publications/articles/taxation-of-token-awards-what-you-should-know-goodman-cannataro-kriegsfeld)

### Inferences
- US DAO practice before launch uses three patterns: (a) unvested RTAs + 83(b) at near-zero value; (b) a contractual promise of future tokens (points, token purchase agreements, token side letters) that is not yet property, so tax arises on delivery; (c) token options/warrants with a fixed strike. Refaqt's off-chain credit is closest to (b) and, economically, to a profits interest.
- The profits-interest model has a cost: the partnership takes no deduction for the grant. The Belgian analogue is the profit premium: low personal tax, no company deduction. A design that wants a full company deduction for the payout should not look like a share in profits.

### Gaps
- No IRS guidance or primary source found on "points" programmes. I found no credible source describing their tax treatment.

## 5. Other EU countries that defer tax on startup equity (and whether Belgium has one)

### Takeaway
Germany, France, Spain and Portugal have specific laws that move the tax point for startup equity from grant/exercise to sale or a liquidity event. The Netherlands taxes carried-interest-like "lucratief belang" at box 1 rates, with a box 2 option. Belgium has no equivalent startup deferral; its tool goes the other way (tax at grant on a lump sum under the 1999 law), plus the low-tax winstpremie for employees.

### Cited Findings
**Germany: §19a EStG (Zukunftsfinanzierungsgesetz, reformed from 2024; JStG 2024)**
- Deferral of income tax on equity given to employees, if the employee agrees; only real equity, not pure options. Companies: fewer than 1,000 employees, ≤€100m turnover or ≤€86m balance sheet, founded ≤20 years ago (tested in the transfer year or any of the six prior years). Deferral ends after 15 years or when employment ends, unless the employer irrevocably assumes liability for the wage tax (§19a(4a)); then tax arises only at actual exit. Social security is not deferred (dry-income problem). §3 Nr. 39 allowance €2,000 per year. — [PwC Germany, "Mitarbeiterbeteiligung 2.0", dated 28 Oct 2026 on the page](https://blogs.pwc.de/de/steuern-und-recht/article/257523/steuer-shorts-mitarbeiterbeteiligung-20-die-dry-income-falle-ist-entschaerft-aber-nicht-beseitigt/); [CMS Germany](https://cms.law/de/deu/legal-updates/steuerliche-erleichterungen-fuer-mitarbeiterbeteiligungen-durch-das-zufing-update-1)
- German general rule is the Zuflussprinzip (income taxed when it flows to the person); I did not fetch a primary source for it.

**France: BSPCE (art. 163 bis G CGI), Finance Act 2025 (law 2025-127, art. 92)**
- Applies to securities subscribed on exercise from 1 January 2025. The exercise gain is taxed as employment income under the BSPCE regime; the later sale gain is a capital gain. — [Hogan Lovells](https://www.hoganlovells.com/en/publications/the-french-finance-act-for-2025-reforms-the-tax-and-social-security-regime-of-management-packages); [BDO](https://www.bdo.global/en-gb/insights/tax/expatriate-tax/france-2025-finance-act-introduces-personal-taxation-measures); [CMS France](https://cms.law/en/fra/news-information/l-administration-a-commente-le-nouveau-regime-fiscal-des-bspce)
- Detail on when the exercise gain is actually taxed (at exercise or deferred to sale): not confirmed in sources read.

**Netherlands: lucratief belang**
- Default: box 1, top rate 49.5% (2026). Box 2 possible if held via a non-transparent entity with a 95% pass-through duty; box 2 rates 2026: 24.5% up to €68,843, 31% above. A multiplier raising the effective box 2 rate on indirectly held lucratief belang to 36% was postponed to 2028 (reported Dec 2025). Advance agreement with the Belastingdienst on value and acquisition price is advised. — [PwC NL Belastingplan 2026](https://www.pwc.nl/nl/actueel-en-publicaties/belastingnieuws/pwc-prinsjesdag-special/lucratief-belang-belastingplan-2026.html); [SRA, Dec 2025](https://www.sra.nl/nieuws/600041/2025/12/uitstel-hogere-belasting-lucratief-belang-tot-2028); [KVK tax rates 2026](https://www.kvk.nl/geldzaken/belastingtarieven-2026/)

**Spain: Startup Law (Law 28/2022)**
- Exemption for employee stock options raised from €12,000 to €50,000 per year; excess is taxed only when the startup is listed or the shares are sold. — [DLA Piper, Jan 2023](https://www.dlapiper.com/insights/publications/2023/01/spain-approves-a-favorable-tax-regime-for-startup-companies-and-their-investors-and-employees); [Agencia Tributaria](https://sede.agenciatributaria.gob.es/Sede/en_gb/todas-noticias/2022/diciembre/28/principales-novedades-tributarias-introducidas-ley-emergentes.html)
- A 10-year deferral cap is often quoted; I did not confirm it.

**Portugal: Law 21/2023 of 25 May (applies from 1 Jan 2023)**
- Stock options in qualifying startups are not taxed at exercise; gain taxed at sale at 28% flat, with 50% inclusion if held more than one year (KPMG). One KPMG alert conflicts on whether exercise is a taxable moment. — [VdA](https://www.vda.pt/en/publications/insights/new-stock-option-tax-regime-is-it-just-the-beginning/25868/); [KPMG flash alert 2023-116](https://kpmg.com/xx/en/our-insights/gms-flash-alert/flash-alert-2023-116.html)

**Belgium**
- Only the 1999 lump-sum option regime (tax at grant), RSU tax at vesting, and the winstpremie (employees, 7% + 13.07%). No startup deferral found. — [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/)

### Inferences
- All these deferral regimes are for employees and real equity (or options on equity). None helps an independent contributor holding a non-equity credit. They show that lawmakers treat "taxed before you can sell" as a real problem (the "dry income" trap), which supports a design where the tax point is the cash payment.
- Residence: each regime taxes the individual where they are resident at the tax point. If the tax point is the cash payment, the contributor's residence on the payment date decides which country taxes (subject to treaty rules for employment income, which split by place of work). A grant-time tax point fixes residence at grant instead. This is the only point where the jurisdiction question interacts with timing.

### Gaps
- Exact German statutory text of §19a (paragraph numbers differ between sources).
- Whether freelancers qualify under §19a: not addressed in sources.
- Spain 10-year cap and Portugal exercise-vs-sale conflict: not resolved.

## 6. Design list: features that keep the tax point at cash payment, and features that pull it forward

### Takeaway
Keep the credit as a bare contractual entitlement that cannot be collected, sold, pledged or valued in euros before the yearly payout decision. Then the Belgian "toegekend" test is not met until payout, and the US analogue (no transferred property; profits-interest logic) points the same way. Avoid every feature that gives the holder something they can dispose of before payout.

### Cited Findings (basis for each line)
Features that keep the tax point at payment:
1. No right to collect cash before a payout decision; payout paid straight to the contributor's bank account (taxed on payment). Basis: "toekenning" only when the recipient "effectief over de inkomsten kan beschikken". — [Securex, 19 Jan 2026](https://www.securex.be/nl/lex4you/werkgever/themas/verlonen/voordelen-van-alle-aard/vanaf-welk-ogenblik-wordt-een-voordeel-belastbaar)
2. Non-transferable and forfeitable (e.g. lapses if conditions are not met): taxed in the US only at vesting/receipt. — [26 U.S.C. §83](https://www.govinfo.gov/content/pkg/USCODE-2023-title26/html/USCODE-2023-title26-subtitleA-chap1-subchapB-partII-sec83.htm)
3. Suspensive (not resolving) condition: under Belgian practice the right is acquired only when the condition is met (outside the 1999 option law). — [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/)
4. Right to a share of future profits only, with nothing on a liquidation at grant: US profits-interest safe harbour taxes zero at grant. — [Rev. Proc. 2001-43](https://www.stayexempt.irs.gov/pub/irs-drop/rp-01-43.pdf)
5. Off-chain, no token delivered: US tax on crypto arises when recorded on the ledger / when the person has dominion and control. — [IRS FAQ Q12, Q24](https://www.irs.gov/individuals/international-taxpayers/frequently-asked-questions-on-virtual-currency-transactions)
6. Cash-settled: Belgian cash incentives are taxed on payment. — [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/)

Features that pull the tax point forward (or create a value at grant):
1. Transferability or a secondary market (US: transferable = substantially vested). — [26 U.S.C. §83](https://www.govinfo.gov/content/pkg/USCODE-2023-title26/html/USCODE-2023-title26-subtitleA-chap1-subchapB-partII-sec83.htm)
2. A market or exchange price, including from a token sale or SAFT round. — [Magna](https://www.magna.so/blog/a-comprehensive-overview-of-supplemental-token-compensation-and-its-tax-implications); [IRS FAQ Q26–Q27](https://www.irs.gov/individuals/international-taxpayers/frequently-asked-questions-on-virtual-currency-transactions)
3. No price at all is not a full shield: the IRS values an unpriced coin at the value of the services exchanged (FAQ Q28). — [IRS FAQ](https://www.irs.gov/individuals/international-taxpayers/frequently-asked-questions-on-virtual-currency-transactions)
4. Structuring as an option on shares offered in writing and accepted within 60 days: Belgian 1999 law taxes at grant at 18%/9% of share value. — [Legal 500, 5 Feb 2026](https://www.legal500.com/guides/chapter/belgium-employee-incentives/)
5. Delivery of shares or tokens that vest: taxed at vesting (Belgian RSUs; US RTAs without 83(b)). — [Legal 500](https://www.legal500.com/guides/chapter/belgium-employee-incentives/); [Magna](https://www.magna.so/blog/a-comprehensive-overview-of-supplemental-token-compensation-and-its-tax-implications)
6. Making the amount available (cheque handed over, current account the person can draw on): taxed on that date even if not cashed. — [Securex, 19 Jan 2026](https://www.securex.be/nl/lex4you/werkgever/themas/verlonen/voordelen-van-alle-aard/vanaf-welk-ogenblik-wordt-een-voordeel-belastbaar)
7. A guaranteed floor or a fixed euro par/redemption value: not directly sourced; inferred from the "can dispose" and US "fair market value" tests (see Inferences).

### Inferences
- The current Refaqt design (off-chain, non-transferable, no euro price, contingent on a yearly profit pool, taxed at payment) matches every "keep at payment" feature above. The main residual risks are: (a) a second instrument or token sale that publishes a price; (b) any redemption at a fixed euro value or guaranteed minimum; (c) booking payouts to an account the contributor can draw on before actual payment; (d) a later on-chain token that becomes transferable, which would create a tax point at transfer or tradability.
- For BV contributors, the same features keep the BV's income recognition at the payout decision; the person is then taxed only on what the BV distributes or pays as remuneration.
- An 83(b)-style "pay small tax now" choice does not exist in Belgian law for credits. A Belgian ruling (DVB/SDA) is the only way to get certainty on the tax point in advance; the CMS guide recommends a ruling given legal uncertainty for tokens. — [CMS, 2023](https://cms.law/en/int/expert-guides/cms-expert-guide-on-taxation-of-crypto-assets/belgium)

### Gaps
- No source on how a guaranteed minimum or a fixed euro par is treated for a Belgian contribution credit. This needs adviser confirmation.
- No Belgian source on the social security (RSZ / INASTI) timing for such credits; I did not research it.
