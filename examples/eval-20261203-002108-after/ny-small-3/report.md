# Run ny-small-3

> **Partial**: 1 of 3 firms found. Stopped because: model_finished. 765.6 s, 25 model calls, 179,377 tokens, 26 tool calls, about 33 Tavily credits.

| Criteria | |
|---|---|
| States | NY |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 25 |
| Sector hints | none |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | ny-small-3, 9897a74 |

## Result

Shortfall: 1 of 3 firms verified; stopped because model_finished; 13 checked firms did not pass, 0 checks failed with errors

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Bentley Associates L.P. | https://bentleylp.com | boutique_investment_bank | New York, NY | 21-24 | 5 of 5 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Oaklins DeSilva+Phillips | desilvaphillips.com | review | headcount_unknown_for_size_limit |
| Oberon Securities | oberonsecurities.com | review | headcount_70_over_25 |
| Akin Bay | akinbay.com | review | headcount_unknown_for_size_limit |
| MidCap Advisors | midcapadvisors.com | review | hq_unverified |
| Pickwick Capital Partners | pickwickcapitalpartners.com | review | hq_unverified |
| Blackcomb Advisors LLC | blackcombadvisors.com | review | type:other_or_unclear |
| Brocair Partners LLC | brocair.com | review | headcount_unknown_for_size_limit |
| Allomet Partners | allomet.com | review | no_site_content |
| Brock Capital Group | brockcapital.com | review | hq_unverified |
| Daroth Capital LLC | daroth.com | review | headcount_unknown_for_size_limit |
| Ashir Capital | ashircapital.com | review | no_site_content |
| Coady Diemar Partners | coadydiemar.com | review | hq_unverified |
| Chiron Financial LLC | chironfinance.com | review | hq_unverified |

## Plan

Plan:
1. Search rankings/directories of boutique investment banks and small M&A advisors in New York.
2. Search press releases naming small NY firms as financial advisors, and association member lists (e.g., middle-market M&A).
3. Read 2–3 list pages to collect candidate firm names.
4. Qualify candidates in small batches with qualify_firm, prioritizing clearly tiny NY shops.
5. Stop once 3 firms return "qualified"; otherwise continue varying searches until budget runs out.

_Planning call: 437 in / 227 out tokens, 6.8 s._

## Steps

### Turn 1 · at 11.0 s · 963 in / 77 out tokens · 4.1 s

> Starting with searches for directories and rankings of small New York boutique investment banks.

1. `web_search` ""financial advisor" press release middle market M&A boutique investment bank New York" → 8 results · 1.5 s

<details><summary>Results</summary>

```text
[0] MidCap Advisors | Lower Middle Market M&A Advisory
    https://midcapadvisors.com
    NEW YORK, NY – July 29th, 2026 – MidCap Advisors, a leading lower-to middle-market investment bank, announced its role as the exclusive financial Learn More Download PDF GRP Financial (Global Retirement Partners) has been acquired by HUB International From MidCap Advisors LLC 675 Third Avenue, 28th 
[1] Middle-Market M&A Investment Bank | Hyde Park Capital
    https://www.hydeparkcapital.com
    Hyde Park Capital is a boutique middle-market investment bank specializing in mergers and acquisitions (M&A) advisory, capital raising, and strategic financial advisory services for public and private companies across the United States and international markets. This year Hyde Park Capital is celebr
[2] Boutique Investment Banks: 2026 List | Articuler
    https://www.articuler.ai/resources/guides/boutique-investment-banks
    - Elite boutiques compete with Goldman Sachs and JPMorgan on large-cap M&A, restructuring and board advice. Evercore alone reported $3.27 billion in 2025 advisory fees. - Most elite boutiques are run from New York. Evercore, Moelis and PJT Partners all name New York as headquarters, and the rest hav
[3] Advisors Star in Their Own M&A Show | ACG Insights (Formerly Middle Market Growth)
    https://middlemarketgrowth.org/m-a-advisor-investment-bank
    Terrell’s previous firm, Backbone Capital Advisors, which he founded in 2011, was a boutique investment bank specializing in private debt and equity capital raising. It was acquired by Palm Tree in January. Related content: Rethinking the Investment Banker’s Role in a 2023 M&A Market [...] Capstone 
[4] Top 25 Lower Middle Market Investment Banks of 2022
    https://www.axial.net/forum/top-25-lower-middle-market-investment-banks-of-2022
    Industries: Business Services, Consumer Goods, Consumer Services, Manufacturing “Bridgepoint Investment Banking is a market-leading boutique investment bank that serves clients over their corporate lifecycles by providing capital raising and M&A advisory solutions. We serve clients globally across a
[5] Middle Market Investment Bank | Pickwick Capital Partners
    https://www.pickwickcapitalpartners.com
    tailored approach of a boutique firm. The result is a unique advisory relationship with our clients that aligns focus and integrity in delivering superior results. [...] Pickwick has emerged as a recognized advisor to middle market companies and alternative asset funds providing specialized strategi
[6] Huntington Adds Advisory Capabilities With Acquisition of Capstone Partners :: Huntington Bancshares Incorporated (HBAN)
    https://ir.huntington.com/news-presentations/press-releases/detail/53/huntington-adds-advisory-capabilities-with-acquisition-of-capstone-partners
    About Capstone PartnersCapstone Partners is one of the largest independently owned investment banking firms in the United States. For over 20 years, the firm has been a trusted advisor to le
... (473 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

2. `web_search` "boutique investment banks New York small firm ranking list" → 8 results · 2.4 s

<details><summary>Results</summary>

```text
[0] Top 20 Boutique investment banks based in New York, United States
    https://revenuebase.ai/companies/boutique-investment-banks/united-states/new-york
    This list covers company matches for boutique investment banks associated with New York, United States, found by RevenueBase SmartSearch using the meaning of business descriptions in its company graph at Exact. Ranked by professionals tracked, largest first. Rows show recorded descriptions where ava
[1] List of NYC Boutique Investment Banks | PDF | Business | Law
    https://www.scribd.com/doc/84745009/Investment-Banking-Boutique-Firms
    This document provides information on various investment banking boutique firms, including their names, brief descriptions and websites. It lists over 50 firms, ranging from large international banks to smaller regional firms that focus on mergers and acquisitions, private placements, capital raisin
[2] New York Boutique Investment Banks | Street Of Walls
    https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/new-york-boutique-investment-banks
    New York Boutique Investment Banks: Acadia Capital Advisors | New York, NY Achelous Partners, LLC | New York, NY Adams & Royer Inc. | New York, NY Adelphia Capital, LLC | New York, NY Advanced Funding Solutions, LLC | New York, NY Aegis Capital Corporation | New York, NY Aegis Energy Advisors Corp. 
[3] Top Investment Banking Firms | Most Prestigious Banks
    https://vault.com/best-companies-to-work-for/banking/most-prestigious-banking-companies
    SCORE 5.183 2025 Ranking #20 Image 20: UBS View Profile #20 ## LionTree LLC LionTree is a prestigious investment banking boutique that closes high-profile media and entertainment transactions. Recently, its growing mergers and acquisitions unit worked on the sales of Serial to the New York Times, an
[4] Elite Boutique Investment Banks 2026: 14 Firms Compared
    https://windsordrake.com/top-boutique-investment-banks
    Ranked first on the only criterion this page applies: it is the sole firm here that publishes a full enterprise-value range for the companies it serves. A sell-side boutique advising founder-led companies from New York and Toronto that does not represent acquirers against its own clients, so it cann
[5] Investment Banks in NYC: 18 Firms by Tier | Articuler
    https://www.articuler.ai/resources/guides/investment-banks-in-nyc
    For a firm-by-firm look at how these boutiques compare on fees and specialties, our boutique investment banks guide goes deeper. The New York angle is simpler: deal teams at these firms are small, so the senior banker you meet is often the one running your process. ## Middle Market and Growth Banks 
[6] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Firm Name | HQ Location | Website | | 375 Park Associates | New York, NY | | | 41 North | Newport Beach, CA | | | 7 Mile Advisors | Charlotte, NC | | | A.E. R
... (570 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 18.9 s · 2,659 in / 165 out tokens · 5.5 s

> Good candidate leads. Reading two list pages to gather more NY boutique names.

1. `read_page` https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/new-york-boutique-investment-banks → 19,530 characters (model saw 6,000), stored as `pages/7c72f5330ffc.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
# [STREETOFWALLS](/ "Street Of Walls")

# [SOW](/ "Street Of Walls")

Follow Site Founder & Author on      [Twitter](https://twitter.com/adcock_brett)

# New York Boutique Investment Banks

If you find yourself having a tough time breaking into investment banking, try shifting your focus to [**regional boutiques**](/articles/investment-banking/learn-the-basics/top-boutique-investment-banks/). Below we laid out a list of New York Boutique Investment Banks.

**Other articles of interest:**

* [**Chicago Boutique Investment Banking**](/articles/investment-banking/learn-the-basics/chicago-boutique-investment-banks/)
* [**Boston Boutique Investment Banks**](/articles/investment-banking/learn-the-basics/boston-boutique-investment-banks/ "Boston Boutique Investment Banks")
* [**Top Boutique Investment Banks**](/articles/investment-banking/learn-the-basics/top-boutique-investment-banks/)
* [**How They Did it: Boutique to Bulge Bracket**](/articles/investment-banking/how-they-did-it/boutique-to-bulge-bracket-investment-bank/)

**New York Boutique Investment Banks:**

Acadia Capital Advisors | New York, NY

Achelous Partners, LLC | New York, NY

Adams & Royer Inc. | New York, NY

Adelphia Capital, LLC | New York, NY

Advanced Funding Solutions, LLC | New York, NY

Aegis Capital Corporation | New York, NY

Aegis Energy Advisors Corp. | New York, NY

Agile Equity, LLC | New York, NY

AGM Partners LLC | New York, NY

Akin Bay Company LLC | New York, NY

Allen Holding Inc. | New York, NY

Alliance Capital Partners, Inc. | New York, NY

Allomet Partners LLC | New York, NY

Alpha Capital Corporation | New York, NY

Alpine Capital Group | New York, NY

Alternative Capital Partners | New York, NY

AMA Capital Partners LLC | New York, NY

AmerAsia Capital Partners, LLC | New York, NY

American Corporate Services. Inc. | New York, NY

American Medtech Advisors LLC | New York, NY

Andrew, Alexander, Wise, & Company | New York, NY

Anniston Capital, Inc. | New York, NY

Array Capital, LL
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

2. `read_page` https://www.axial.net/forum/companies/investment-banks → 36,507 characters (model saw 6,000), stored as `pages/45518c94eec8.txt` · 0.9 s

<details><summary>Page text the model saw</summary>

```text
[Sign In](https://network.axial.net/sign-in)
[Get Started](https://www.axial.net/request-information?utm_campaign=navbar-join)

Filters

[Atlanta](/forum/companies/atlanta-investment-banks)
[Austin](/forum/companies/austin-investment-banks)
[Boston](/forum/companies/boston-investment-banks)
[Bridgeport](/forum/companies/bridgeport-investment-banks)
[Charlotte](/forum/companies/charlotte-investment-banks)
[Chicago](/forum/companies/chicago-investment-banks)
[Cleveland](/forum/companies/cleveland-investment-banks)
[Dallas](/forum/companies/dallas-investment-banks)
[Denver](/forum/companies/denver-investment-banks)
[Detroit](/forum/companies/detroit-investment-banks)
[Houston](/forum/companies/houston-investment-banks)
[Los Angeles](/forum/companies/los-angeles-investment-banks)
[Miami](/forum/companies/miami-investment-banks)
[Minneapolis](/forum/companies/minneapolis-investment-banks)
[Nashville](/forum/companies/nashville-investment-banks)
[New York](/forum/companies/new-york-investment-banks)
[Philadelphia](/forum/companies/philadelphia-investment-banks)
[Phoenix](/forum/companies/phoenix-investment-banks)
[Richmond](/forum/companies/richmond-investment-banks)
[San Diego](/forum/companies/san-diego-investment-banks)
[San Francisco](/forum/companies/san-francisco-investment-banks)
[Seattle](/forum/companies/seattle-investment-banks)
[Tampa](/forum/companies/tampa-investment-banks)
[Washington, DC](/forum/companies/washington-dc-investment-banks)

[Arizona](/forum/companies/arizona-investment-banks)
[California](/forum/companies/california-investment-banks)
[Colorado](/forum/companies/colorado-investment-banks)
[Connecticut](/forum/companies/connecticut-investment-banks)
[Florida](/forum/companies/florida-investment-banks)
[Georgia](/forum/companies/georgia-investment-banks)
[Illinois](/forum/companies/illinois-investment-banks)
[Maryland](/forum/companies/maryland-investment-banks)
[Massachusetts](/forum/companies/massachusetts-investment-banks)
[Michigan](/forum/co
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 32.3 s · 6,139 in / 447 out tokens · 12.5 s

> I have a solid candidate pool. Now qualifying a first batch of small NY boutiques in one batch.

1. `qualify_firm` DeSilva & Phillips (desilvaphillips.com) → **review**: headcount_unknown_for_size_limit · 16.0 s
   - classifier: 1,764 in / 835 out tokens, 14.1 s
   - pages read from the firm's site: 2

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | We are investment bankers for technology, media and marketing companies. For nearly three decades we have helped our clients unlock billions of dollars in value | https://www.desilvaphillips.com |
| firm_type | yes | Our TMT team in New York provides M&A and corporate finance services to technology, media and marketing companies. | https://www.desilvaphillips.com |
| hq | yes | Our TMT team in New York provides M&A and corporate finance services to technology, media and marketing companies. | https://www.desilvaphillips.com |
| sectors | yes | technology, media and marketing companies | https://www.desilvaphillips.com |

   - raw Tavily responses: `tavily/0008-search.json`

2. `qualify_firm` Oberon Securities (oberonsecurities.com) → **review**: headcount_70_over_25 · 35.2 s
   - classifier: 5,436 in / 2,342 out tokens, 33.8 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 70-70.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | to become the “go to” investment bank for middle market businesses – capable of closing exceptional M&A and financing transactions | https://oberonsecurities.com/about-us |
| firm_type | yes | Oberon is one of the largest New York City based mid-market investment banking firms | https://oberonsecurities.com/about-us |
| hq | yes | approximately 70 seasoned professionals in our offices in the heart of New York City | https://oberonsecurities.com/about-us |
| hq | yes | New York City based mid-market investment banking firms | https://oberonsecurities.com/about-us |
| headcount | yes | bringing together approximately 70 seasoned professionals in our offices | https://oberonsecurities.com/about-us |
| headcount | yes | stimulates our 70+ person staff to work collaboratively | https://oberonsecurities.com/careers |
| sectors | yes | Aerospace, Defense, Government & Security | https://oberonsecurities.com/industries |
| sectors | yes | Business Services | https://oberonsecurities.com/team |
| sectors | yes | Consumer & Retail | https://oberonsecurities.com/industries |
| sectors | yes | With extensive experience across technology, business services, healthcare, and industrials | https://oberonsecurities.com/team |
| sectors | yes | advising financial institutions, fintech companies, asset managers, and specialty finance platforms | https://oberonsecurities.com/team |

   - raw Tavily responses: `tavily/0005-search.json`

3. `qualify_firm` Akin Bay Company (akinbay.com) → **review**: headcount_unknown_for_size_limit · 41.6 s
   - classifier: 3,989 in / 1,673 out tokens, 38.5 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 2-2.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | with the goal of providing superior, customized, client specific investment banking services to publicly held, private and family owned middle market companies | https://akinbay.com/history |
| firm_type | yes | INVESTMENT BANKING - CORPORATE FINANCE - M&A | https://akinbay.com/transactions |
| firm_type | **no: has no banking or advisory term** | Member: FINRA & SIPC | https://akinbay.com/transactions |
| hq | yes | New York Office 780 Third Ave, 32nd Floor New York, NY 10017 USA | https://www.akinbay.com/contact-us |
| headcount | **no: gives no number** | James B. RybakoffPresident and CEO | https://www.akinbay.com/our-team |
| headcount | **no: gives no number** | Mr. Moore is an Associate at Akin Bay and is primarily focused on financial analysis, modeling, and new deal origination | https://www.akinbay.com/our-team |

   - raw Tavily responses: `tavily/0009-search.json`

4. `qualify_firm` MidCap Advisors (midcapadvisors.com) → **review**: hq_unverified · 69.8 s
   - classifier: 7,023 in / 2,211 out tokens, 66.3 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 25-25.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | MidCap Advisors is a boutique investment banking firm built on the principle that true guidance comes from experience. | https://midcapadvisors.com/about-us |
| firm_type | yes | We are one of the few firms that unite three disciplines under one roof-M&A advisory, diligence and consulting, and direct investing. | https://midcapadvisors.com/about-us |
| hq | **no: not on the pages** | * New York, NY | - |
| headcount | **no: not on the pages** | ### 25 | - |
| headcount | **no: gives no number** | Team members | https://midcapadvisors.com/about-us |
| sectors | yes | industries including insurance, retirement and wealth advisory, healthcare, industrials and services, and education | https://midcapadvisors.com/about-us |

   - raw Tavily responses: `tavily/0006-search.json`

5. `qualify_firm` Pickwick Capital Partners (pickwickcapitalpartners.com) → **review**: hq_unverified · 89.1 s
   - classifier: 4,878 in / 2,953 out tokens, 85.6 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | join a regional investment banking and fund placement boutique or build your own practice with our platform's support | https://www.pickwickcapitalpartners.com/join-us |
| firm_type | yes | Pickwick advises corporate clients through the multiple stages of an M&A transaction | https://www.pickwickcapitalpartners.com/capabilities |
| firm_type | yes | Our professionals are capable of connecting our clients with the appropriate capital sources within the firm's network of family offices, hedge funds, venture c | https://www.pickwickcapitalpartners.com/capabilities |
| hq | **no: describes a person, not the firm's office** | He has been a FINRA-registered representative with Pickwick Capital Partners since 2013 | https://www.pickwickcapitalpartners.com/richard-vinci.html |
| sectors | yes | including the Life Sciences and Consumer & Industrial sectors | https://www.pickwickcapitalpartners.com/richard-vinci.html |

   - raw Tavily responses: `tavily/0007-search.json`

_After this turn: qualified 0/3; checked and not returned 5; searches left 13; page reads left 10; qualify calls left 10; tool calls left 31._

### Turn 4 · at 158.3 s · 6,825 in / 1,734 out tokens · 37.0 s

> None reached "qualified" yet — mostly size or HQ verification issues. Reading the Axial New York list to find small NY firms with clear profiles, and confirming one candidate's domain.

1. `read_page` https://www.axial.net/forum/companies/new-york-investment-banks → 569 characters (model saw 569), stored as `pages/7772eb28c52c.txt` · 0.8 s

<details><summary>Page text the model saw</summary>

```text
![](https://s3.amazonaws.com/axialmarket/thumb/logo/5f8be77b808eddee92bf4cd0dd6542dd.thumb.png)

Recent Transactions

[View All](https://www.axial.net/company/midcap-advisors)

- Feb 2021 Advised **The Eye Health Group** in its sale to **Beverly Capital**
- Sep 2020 Advised **Benson Young & Downs Insurance Agency Inc** in its sale to **The Barnstable County Mutual Insurance Company Inc**
- Feb 2020 Advised **Aerial Electric** in its sale to **IES Holdings**
- Nov 2019 Advised **Byrne Dairy Fluid Milk Operations** in its sale to **Upstate Niagra Cooperative Inc.**
```

</details>

   - raw Tavily responses: `tavily/0010-extract.json`

2. `web_search` "Marlin & Associates boutique investment bank New York technology M&A team" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] D.A. Davidson & Co. To Acquire Marlin & Associates | DWN
    https://www.dwealth.news/d-a-davidson-co-to-acquire-marlin-associates
    Marlin & Associates is one of the most active investment banking and strategic advisory firms providing counsel to worldwide buyers and sellers of middle-market technology firms. Headquartered in New York City, Marlin & Associates has won numerous awards including the “Middle-Market Investment Bank 
[1] LEADERS Interview with Ken Marlin, Managing Partner and Founder, Marlin & Associates
    https://www.leadersmag.com/issues/2016.4_Oct/New%20York%20City/LEADERS-Ken-Marlin-Marlin-Associates.html
    Marlin & Associates (marlinllc.com) is an independent boutique investment bank and corporate advisory firm based in New York City, with offices in San Francisco, Washington, D.C., and Toronto. For more than 14 years, they have focused on being the domain experts for mergers and acquisitions in busin
[2] Marlin & Associates Winner of Cross Border Boutique Investment Banking Firm of the Year
    https://finance.yahoo.com/news/marlin-associates-winner-cross-border-103000280.html
    Marlin & Associates is one of the most active firms advising buyers and sellers of U.S. and international middle-market companies that provide software, data, and related services. With offices in New York, San Francisco, Washington D.C. and Toronto, the firm has been the recipient of numerous award
[3] PowerPoint Presentation
    https://www.dadavidson.com/Portals/0/xBlog/uploads/2025/1/14/DADavidson-FinTechNewsletterJanuary2025.pdf
    Almost exactly 23 years after the founding of Marlin & Associates — 3.5 years after we merged into the Technology Investment Banking group of D.A. Davidson, I’ve concluded that it's time for me to move on. The firm that I founded and led is in good hands, the market is strong, the future looks brigh
[4] Technology Investment Banking: Deals, Sectors, Valuations, and Exits
    https://mergersandinquisitions.com/technology-investment-banking-group
    Other names include Union Square Advisors, GCA, CODE Advisors, Raine Group (more of a merchant bank), FT Partners (fintech), Marlin & Associates, Arma Partners, and GP Bullhound. Yes, there are many others; feel free to suggest other names in the comments. ## Technology Investment Banking Exit Oppor
[5] D.A. Davidson Equity Capital Markets
    https://tavily.com/knowledge/company/EhmAofSA0owQ
    # D.A. Davidson Equity Capital Markets ID: EhmAofSA0owQ Website: www.dadavidson.com/corporations-institutions/equity-capital-markets Headquarters: Irvine, California, United States LinkedIn: www.linkedin.com/company/da-davidson-equity-capital-markets · 13,566 followers Industry: Investment Banking C
[6] D.A. Davidson Buys Marlin, Creates Top 5 Middle Market Investment Bank
    https://peprofessional.com/2021/06/d-a-davidson-buys-marlin-creates-top-5-middle-market-investment-bank
    Enzo Ferrari Jamie Dimon2 Sparrow Harry Houdini Walt Whitman 2 Gwyneth Paltrow Andrew Carn
... (471 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0011-search.json`

_After this turn: qualified 0/3; checked and not returned 5; searches left 12; page reads left 9; qualify calls left 10; tool calls left 29._

### Turn 5 · at 173.6 s · 8,041 in / 556 out tokens · 13.8 s

> Marlin was acquired by D.A. Davidson, so skipping it. Qualifying another batch of small NY boutiques and searching for tiny NY restructuring shops.

1. `web_search` "small restructuring advisory firm New York City founded turnaround team "boutique"" → 8 results · 3.9 s

<details><summary>Results</summary>

```text
[0] Top 20 Restructuring advisory firms based in New York, United States
    https://revenuebase.ai/companies/restructuring-advisory-firms/united-states/new-york
    “ThinkEquity is a boutique investment bank created by experienced professionals that have worked together for over a decade, collectively financing over $100 billion of public and…” Recorded description excerpt · November 6, 2026Open company data in RevenueBase ↗Free signup required. 11M3 Partnersm3
[1] Association of Insolvency & Restructuring Advisors -
    https://aira.org/AC23/sponsors
    Restructuring Solutions, LLC is a boutique restructuring, bankruptcy, wind up and transaction support service provider to lower-middle market companies facing liquidity challenges. The company was formed with the underlying commitment to provide a level of personal service that cannot be found with 
[2] Top Restructuring Consulting Firms: The Ultimate Guide
    https://www.hackingthecaseinterview.com/pages/top-restructuring-consulting-firms
    | Tier 3: specialist boutiques | M3 Partners, SierraConstellation Partners, Accordion, Paladin Management | Small teams, sponsor-backed and middle-market distress, heavy CRO work | | Tier 4: practices inside larger firms | McKinsey RTS, BCG TURN, Deloitte, EY-Parthenon, KPMG, PwC, Grant Thornton, BD
[3] Restructuring & Turnaround | Forvis Mazars US
    https://www.forvismazars.us/services/consulting/restructuring-special-situations
    The restructuring and turnaround team at Forvis Mazars helps business leaders see their challenges through different perspectives—and move with momentum through complex situations. Our cross-functional team, rooted in deep industry and subject matter knowledge, allows us to understand your organizat
[4] Restructuring and Turnaround Consulting: Career Guide
    https://mergersandinquisitions.com/restructuring-turnaround-consulting
    Currently in restructuring consulting, but want to move into restructuring banking. Is it possible if I spend a few years at my boutique advisory firm, I could switch into a restructuring banking role as a VP? Reply 1. M&I - Brian May 16, 2017 I would say that’s unlikely because most banks “demote” 
[5] Turnaround & Restructuring - Hilco Global
    https://hilcoglobal.com/professional-services/turnaround-restructuring
    ### Overview The Turnaround & Restructuring practice of Hilco Global Professional Services advises companies and their stakeholders through operational and financial challenges. We work with management teams, boards, lenders, creditors, investors, and other constituents to assess the situation, esta
[6] Turnaround & Restructuring Consulting Services
    https://www.jsheld.com/areas-of-expertise/strategic-advisory/solutions-for-distressed-situations/turnaround-restructuring-services
    Drawing upon decades of experience in the turnaround space, we help companies in transition identify practical strategies to improve profitability and liquidity for immediate relief, while conc
... (567 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0017-search.json`

2. `qualify_firm` Blackcomb Advisors (blackcombadvisors.com) → **review**: type:other_or_unclear · 226.2 s
   - classifier: 1,649 in / 2,428 out tokens, 223.3 s
   - pages read from the firm's site: 1

Classified as firm_type: other_or_unclear.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Stonebanks, Founder and Managing Partner**  Twenty-five years of executive operational and investment experience in biotech, pharma, med tech, drug delivery & H | http://www.blackcombadvisors.com/people.html |
| sectors | yes | biotech, pharma, med tech, drug delivery & HCIT | http://www.blackcombadvisors.com/people.html |

   - raw Tavily responses: `tavily/0016-search.json`

3. `qualify_firm` Brocair Partners (brocair.com) → **review**: headcount_unknown_for_size_limit · 241.7 s
   - classifier: 1,678 in / 729 out tokens, 237.7 s
   - pages read from the firm's site: 7

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Brocair Partners LLC. Healthcare Investment | https://www.brocair.com/pdfs/Brocair_Partners_CaseStudies_UDG_KnowledgePoint360.pdf |
| firm_type | yes | We provide mergers & acquisitions, corporate finance, and strategic advisory services to companies worldwide. | https://www.brocair.com |
| hq | yes | Building & Lower Manhattan, New York. | https://www.brocair.com |
| sectors | yes | Brocair Partners provides financial advice to businesses serving the healthcare, wellness, and pharmaceutical industries. | https://brocair.com |

   - raw Tavily responses: `tavily/0013-search.json`, `tavily/0019-extract.json`

4. `qualify_firm` Allomet Partners (allomet.com) → **review**: no_site_content · 257.1 s
   - resolve_domain: 772 in / 649 out tokens, 252.8 s
   - pages read from the firm's site: 1
   - allomet.com gave no site; looked up by name: nothing better found
   - raw Tavily responses: `tavily/0015-search.json`, `tavily/0018-extract.json`, `tavily/0020-search.json`

5. `qualify_firm` Brock Capital Group (brockcapital.com) → **review**: hq_unverified · 269.8 s
   - classifier: 5,418 in / 1,105 out tokens, 265.1 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Brock Capital Group* offers investment banking, advisory and fiduciary services on a broad variety of matters at the most senior level. | https://brockcapital.com/about-brock |
| firm_type | yes | Investment banker, head of Mergers and Acquisitions and private equity. | https://brockcapital.com/category/our-team/practices/investment-banking |
| sectors | **no: not on the pages** | ###### Real Estate | - |
| sectors | **no: not on the pages** | ###### Health Care | - |
| firm_type | **no: has no banking or advisory term** | We believe middle market businesses rarely have direct access to the level of knowledge and experience we provide. | https://brockcapital.com/about-brock |

   - raw Tavily responses: `tavily/0012-search.json`

6. `qualify_firm` Daroth Capital (daroth.com) → **review**: headcount_unknown_for_size_limit · 410.7 s
   - classifier: 3,394 in / 2,713 out tokens, 408.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 1-1.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Daroth Capital LLC, a New York-based firm, provides consulting and investment performance monitoring services for our clients | https://www.daroth.com |
| firm_type | yes | East Wind advisory services include mergers and acquisitions, restructurings, leveraged buyouts (LBOs) and fairness opinions in addition to strategic financial  | https://www.daroth.com/blank-1 |
| hq | yes | 810 Seventh Avenue, 35th Floor New York, New York 10019 | https://www.daroth.com/blank-3 |
| headcount | **no: gives no number** | Peter Rothschild  ###### CEO and Managing Member | https://www.daroth.com/team |
| sectors | yes | East Wind target clients are middle market companies in a range of industries including: | https://www.daroth.com/blank-1 |

   - raw Tavily responses: `tavily/0014-search.json`

_After this turn: qualified 0/3; checked and not returned 10; searches left 11; page reads left 9; qualify calls left 5; tool calls left 23._

### Turn 6 · at 623.9 s · 9,473 in / 1,835 out tokens · 39.5 s

> Both list pages were thin. Reading two richer directories to harvest more small NY firms with verifiable details.

1. `read_page` https://revenuebase.ai/companies/restructuring-advisory-firms/united-states/new-york → 81,971 characters (model saw 6,000), stored as `pages/ed32a989df8c.txt` · 1.2 s

<details><summary>Page text the model saw</summary>

```text
Company lists · Data refreshed November 2026

# Top 20 Restructuring advisory firms based in New York, United States

RevenueBase identified **308 company matches for restructuring advisory firms** associated with New York, United States as of November 2026 and tracks **13,291 professional contacts** across them, including **5,706 with verified work emails**. Across the United States, New York is the largest hub for this category.

This list covers company matches for restructuring advisory firms associated with New York, United States, found by RevenueBase SmartSearch using the meaning of business descriptions in its company graph at Exact. Ranked by professionals tracked, largest first. Rows show recorded descriptions where available, Exact search membership and the snapshot date. Data refreshed November 6, 2026.

Published by **RevenueBase**, a B2B data infrastructure company. This list was built with **RevenueBase SmartSearch**, the natural-language company search RevenueBase customers use to build their own targeted lists and unlock verified emails and direct dials at the companies on them. [How these lists are built and judged](https://revenuebase.ai/blog/how-revenuebase-company-lists-are-built).

**308**Companies

**13,291**Contacts tracked

**5,706**Verified emails

[Explore this list →](https://app.revenuebase.ai/signup/audience-builder?v=1&company=restructuring%20advisory%20firms%3Aexact&f=CITY_ORG%3Aeq%3ANew%20York&f=COUNTRY_NAME_ORG%3Aeq%3AUnited%20States&name=Restructuring%20advisory%20firms%20based%20in%20New%20York%2C%20United%20States&tab=companies&rb_page=restructuring-advisory-firms-united-states-new-york&rb_placement=hero)Free signup · no credit card · 500 free credits

## The 20 largest restructuring advisory firms based in New York, United States

Ranked by team size

Top 20 of 308 company matches for restructuring advisory firms based in New York, United States, ordered by professional contacts tracked in RevenueBase, largest first. Recorded No
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0021-extract.json`

2. `read_page` https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks → 58,624 characters (model saw 6,000), stored as `pages/2a9681cecfb0.txt` · 1.3 s

<details><summary>Page text the model saw</summary>

```text
![](data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz48c3ZnIHdpZHRoPSI5OTk5OXB4IiBoZWlnaHQ9Ijk5OTk5cHgiIHZpZXdCb3g9IjAgMCA5OTk5OSA5OTk5OSIgdmVyc2lvbj0iMS4xIiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHhtbG5zOnhsaW5rPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5L3hsaW5rIj48ZyBzdHJva2U9Im5vbmUiIGZpbGw9Im5vbmUiIGZpbGwtb3BhY2l0eT0iMCI+PHJlY3QgeD0iMCIgeT0iMCIgd2lkdGg9Ijk5OTk5IiBoZWlnaHQ9Ijk5OTk5Ij48L3JlY3Q+IDwvZz4gPC9zdmc+)

**Welcome to Wall Street Prep!** Use code at checkout for 15% off.

**WSP Certificates with  Columbia & Wharton  Certificates  Now Open!  Now Open:**    
  [AI in Finance](https://wallstreetprep.business.columbia.edu/ai-certification/?utm_source=wsp&utm_campaign=wspSiteRefer&utm_content=bannerAnnouncement)  •  [Private Equity](https://wallstreetprep.wharton.upenn.edu/pe-certificate/?utm_source=wsp&utm_campaign=wspSiteRefer&utm_content=bannerAnnouncement)  •  [FP&A](https://wallstreetprep.wharton.upenn.edu/financial-planning-and-analysis-certificate/?utm_source=wsp&utm_campaign=wspSiteRefer&utm_content=bannerAnnouncement)  •   
  [Real Estate](https://wallstreetprep.wharton.upenn.edu/real-estate-investing-certificate/?utm_source=wsp&utm_campaign=wspSiteRefer&utm_content=bannerAnnouncement)  •  [Restructuring](https://wallstreetprep.wharton.upenn.edu/restructuring-distressed-investing-certificate/?utm_source=wsp&utm_campaign=wspSiteRefer&utm_content=bannerAnnouncement)  •  [Value Investing](https://wallstreetprep.wharton.upenn.edu/applied-value-investing-certificate/?utm_source=wsp&utm_campaign=wspSiteRefer&utm_content=bannerAnnouncement)

[![](https://media.wallstreetprep.com/wspimage/wsp-logo-full.svg)](/)

* [Login](/member-login/)
* + [All Self-Study Programs](/programs/)
  + - [Premium Package](/self-study-programs/premium-package/)
    - [Basic Package](/self-study-programs/basic-package/)
  + - [Private Equity Masterclass](/self-study-programs/private-equity-masterclass/)
    - [Venture Capital Masterclass](/self-study-programs/
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0022-extract.json`

_After this turn: qualified 0/3; checked and not returned 10; searches left 11; page reads left 7; qualify calls left 5; tool calls left 21._

### Turn 7 · at 644.3 s · 13,117 in / 698 out tokens · 19.1 s

> Both pages were mostly marketing tables. Running targeted searches for two known small NY boutiques and fresh press-release names.

1. `web_search` "GH Partners LLC New York boutique M&A advisory insurance team size" → 8 results · 2.5 s

<details><summary>Results</summary>

```text
[0] Investorlist - GH Partners, LLC
    https://investorlist.com/investor/gh-partners-llc
    Title: Investorlist - GH Partners, LLC # GH Partners, LLC. #### Overview. GH Partners, LLC is a boutique investment banking advisory firm that has been delivering independent, high-quality strategic and financial advice to domestic and international clients since 1983. The firm specializes in merger
[1] GH Partners, LLC — Email, Phone & Partners | Private Equity
    https://connectsafely.ai/investors/gh-partners-llc
    Title: GH Partners, LLC — Email, Phone & Partners | Private Equity Investor Database — 54,000+ VC, PE & angel contacts, the full list for $19.Get the list. # GH Partners, LLC. Private Equity 🇺🇸 New York, United States. GH Partners, LLC is a boutique investment banking advisory firm that has been del
[2] GH Partners | New York RIA | Altss
    https://altss.com/profile/gh-partners
    Title: GH Partners | New York RIA | Altss Private-markets intelligence, put to work. IntelligenceUnderstand investors, companies and their context.CapitalIntelligence and the workflow around your raise.RevenueConfigure intelligence for institutional sales.CoverageSee the markets and records Altss co
[3] GH Partners, LLC
    https://www.linkedin.com/company/gh-partners-llc
    Description: GH Partners is a leading boutique investment banking advisory firm delivering independent, high-quality strategic and financial advice to domestic and international clients. Founded in 1983 as an international merchant banking firm, our services are highly tailored to meet the needs of 
[4] GH Partners, LLC
    https://tavily.com/knowledge/company/RYdqwFtTUV9L
    # GH Partners, LLC ID: RYdqwFtTUV9L Website: www.ghpartnersllc.com Legal name: GHPartners LLC Headquarters: New York, New York, United States LinkedIn: www.linkedin.com/company/gh-partners-llc · 596 followers Industry: Investment Banking Industry codes: SIC 62, 621, NAICS 52, 523 Company type: Partn
[5] Insurance Advisory Partners LLC — Broker-Dealer in New York, NY | — AUM
    https://www.fintrx.com/firms/firm/insurance-advisory-partners-llc-314295
    # Insurance Advisory Partners LLC Broker-DealerFINRA Member Total AUM — Advisory reps 9 Avg account $0 ## Firm details Headquarters New York, New York CRD number 314295 Registered since August 19, 2021 Website www.insuranceap.com ## Firm profile FINTRX ### Overview Insurance Advisory Partners LLC is
[6] Insurance Advisory Partners Expansion Continues with London and New York Appointments – Insurance Advisory Partners
    https://www.insuranceap.com/insurance-advisory-partners-acted-as-exclusive-financial-advisor-to-777-partners-on-a-215m-recapitalization-2
    New York, 12 September 2022: Insurance Advisory Partners, the specialist insurance M&A, strategic advisory and capital-raising employee-owned partnership, today announces the appointment of Robin Mackie as Senior Advisor in London and Samantha Hagar as Associate in New York. [...] Skip to content IA
[7] Insuran
... (678 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0023-search.json`

2. `web_search` ""New York-based boutique investment bank" advised sale of press release 2025 exclusive financial advisor" → 8 results · 4.0 s

<details><summary>Results</summary>

```text
[0] Brentwood Capital | Top Healthcare Investment Banking Advisors
    https://www.brentwoodcap.com
    ## Americollect Has Been Acquired by GetixHealth Transaction year: 2025 Services: Sell-Side Advisory Brentwood Capital Advisors Served as Exclusive Financial Advisor to Americollect Read Press Release Americollect Americollect delivers revenue cycle management (“RCM”) solutions to healthcare provide
[1] Restructuring | Piper Sandler
    https://www.pipersandler.com/investment-banking/restructuring
    Our senior bankers have been integral to some of the most complex restructuring transactions in public, private, and government settings. Connect with us # Recent Transactions All transactions Read more about Arzan Investment Management - 2026/02/12 Image a Arzan Investment Management Debt Financing
[2] Certain Blue Owl BDCs to Sell $1.4 Billion of Assets to Institutional Investors | Blue Owl Capital
    https://www.blueowl.com/news/certain-blue-owl-bdcs-sell-14-billion-assets-institutional-investors
    ## Search ## Search Press release # Certain Blue Owl BDCs to Sell $1.4 Billion of Assets to Institutional Investors NEW YORK, Feb. 18, 2026 -- Certain Blue Owl BDCs today announced that they have entered into separate definitive agreements with four leading North American public pension and insuranc
[3] https://lazard.com/api/TransactionSearch/DownloadT...
    https://lazard.com/api/TransactionSearch/DownloadTransactions?transactionTypeIds=1
    Finance,United States,12/26/2025,8/29/2025,¤0.00,Lazard acted as exclusive financial advisor to Numera on its sale to Astira Capital Partners Circet US Holding LLC,United States,7/31/2025,8/28/2025,¤0.00,Lazard Advises Circet USA on its Acquisition of Blue Streak and CCU Sixth Street Partners,United
[4] Specialty Finance Market Update | Spring 2026 - Houlihan Lokey
    https://cdn.hl.com/pdf/2026/spring-2026-specialty-finance-market-update.pdf
    Houlihan Lokey served as the exclusive financial advisor to Goldman Sachs Alternatives. ECN Capital Announces Closing of Acquisition by Investor Group Led by Warburg Pincus and Goodview Capital Closed April 30, 2026 Financial Advisor Champion Homes has sold its minority, non-controlling stake of ECN
[5] Nuveen | Global investment manager for institutions
    https://www.nuveen.com
    as of February 12, 2026). There is no guarantee that current ratings will be maintained. The financial strength ratings represent a company’s ability to meet policyholders’ obligations and do not apply to variable annuities or any other product or service not fully backed by TIAA’s claims-paying abi
[6] News | Claro Advisors
    https://claroadvisors.com/company/news
    APR 2, 2026 Replay available for Ryan Belanger's appearance on 'Mornings with Maria' to discuss the stock market on 04/02/2026. MAR 5, 2026 Replay available for Ryan Belanger's appearance on 'Mornings with Maria' to discuss the stock market on 03/05/2026. FEB 12, 2026 With approximately $1.5 billion
[7] Winston Tayl
... (566 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0024-search.json`

_After this turn: qualified 0/3; checked and not returned 10; searches left 9; page reads left 7; qualify calls left 5; tool calls left 19._

### Turn 8 · at 658.9 s · 15,005 in / 397 out tokens · 10.6 s

> Searches were unproductive; using remaining qualify calls on the most reliably tiny NY boutiques from the Street of Walls list.

1. `qualify_firm` Bentley Associates (bentleylp.com) → **qualified** · 26.7 s
   - classifier: 5,252 in / 1,361 out tokens, 24.0 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 21-24.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Bentley Associates L.P. is comprised of Managing Director investment bankers providing a full array of services to middle market and growth companies. Founded i | https://www.bentleylp.com |
| firm_type | yes | The M&A Advisor has selected Bentley as the winner for “Boutique Investment Banking Firm of the Year” | http://www.bentleylp.com/whyhirebentley |
| hq | yes | 437 Madison Avenue, 24th Floor  New York, NY 10022 | https://www.bentleylp.com/careers/managing-directors |
| headcount | yes | With 24 senior level investment bankers, Bentley has assembled the “critical mass” of experienced professionals to meet the needs of our clients. | https://www.bentleylp.com |
| sectors | yes | With specialists in building materials & services, business services, consumer/retail, financial services, gaming/casinos, health care, industrial/distribution, | http://www.bentleylp.com/whyhirebentley |

   - raw Tavily responses: `tavily/0028-search.json`

2. `qualify_firm` Ashir Capital (ashircapital.com) → **review**: no_site_content · 35.9 s
   - resolve_domain: 732 in / 481 out tokens, 31.6 s
   - ashircapital.com gave no site; looked up by name: nothing better found
   - raw Tavily responses: `tavily/0025-search.json`, `tavily/0030-extract.json`, `tavily/0031-search.json`

3. `qualify_firm` Coady Diemar Partners (coadydiemar.com) → **review**: hq_unverified · 37.2 s
   - classifier: 5,249 in / 2,080 out tokens, 33.3 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Coady Diemar Partners is a boutique investment bank that provides M&A, strategic and financial advisory, and private capital market services | https://www.coadydiemar.com |
| firm_type | **no: has no banking or advisory term** | We are wholly owned by our partners and employees | https://www.coadydiemar.com/about |
| sectors | yes | Coady Diemar serves clients in select industries and sectors including power, renewables, health care, industrials, and business services and software | https://www.coadydiemar.com |

   - raw Tavily responses: `tavily/0027-search.json`

4. `qualify_firm` Chiron Partners (chironpartners.com) → **review**: hq_unverified · 63.0 s
   - classifier: 6,707 in / 1,904 out tokens, 55.4 s
   - pages read from the firm's site: 6
   - chironpartners.com gave no site; looked up by name: chironfinance.com

Classified as firm_type: boutique_investment_bank, hq_city: Houston, hq_state: TX.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Chi­ron Finan­cial is a FIN­RA-reg­is­tered, mid­dle-mar­ket, glob­al invest­ment bank­ing firm | https://www.chironfinance.com/articles/chiron-financial-announced-as-winner-of-m-a-advisor-turnaround-awards |
| hq | **no: does not name the claimed city, state or an address** | head­quar­tered in Hous­ton with offices in Dal­las, New York and Europe | https://www.chironfinance.com/articles/chiron-financial-announced-as-winner-of-m-a-advisor-turnaround-awards |
| sectors | yes | indus­try agnos­tic and serves a wide breadth of indus­tries includ­ing oil and gas, chem­i­cals, health­care, man­u­fac­tur­ing, agri­cul­ture, retail, build­i | https://www.chironfinance.com/articles/chiron-financial-announced-as-winner-of-m-a-advisor-turnaround-awards |

   - raw Tavily responses: `tavily/0026-search.json`, `tavily/0029-extract.json`, `tavily/0032-search.json`, `tavily/0033-search.json`

_After this turn: qualified 1/3; checked and not returned 13; searches left 9; page reads left 7; qualify calls left 1; tool calls left 15._

### Turn 9 · at 757.6 s · 15,514 in / 1,738 out tokens · 35.7 s

> One firm (Bentley Associates) qualified. Re-testing two near-miss candidates whose flags look data-driven (NY HQ, tiny teams) to see if they convert.

1. `qualify_firm` Akin Bay Company LLC (akinbay.com) → already_checked: review · 0.0 s

2. `qualify_firm` → Not run: the max_qualify budget is used up. Use another tool or finish.

_After this turn: qualified 1/3; checked and not returned 13; searches left 9; page reads left 7; qualify calls left 0; tool calls left 14._

### Turn 10 · at 765.6 s · 15,732 in / 193 out tokens · 8.0 s

> Qualify budget is exhausted, so no further firms can be added. Reporting final results.

1. `finish` → "Only one firm reached "qualified" status (Bentley Associates, NY boutique investment bank, 21-24 headcount) and the qualify_firm budget (15 calls) is fully used, so further searching cannot add firms."

_After this turn: qualified 1/3; checked and not returned 13; searches left 9; page reads left 7; qualify calls left 0; tool calls left 14._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 437 | 227 | 6.8 s |
| act | 10 | 0 | 93,468 | 7,840 | 185.8 s |
| classify_firm | 12 | 0 | 52,437 | 22,334 | 1485.8 s |
| resolve_domain | 2 | 0 | 1,504 | 1,130 | 284.4 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 6 | 0 | 15.9 s |
| read_page | 5 | 0 | 4.6 s |
| qualify_firm | 16 | 0 | 1820.0 s |
| finish | 1 | 0 | 0.0 s |

Totals: 765.6 s; 147,846 input and 31,531 output tokens; 0 model calls without token counts; about 33 Tavily credits.
