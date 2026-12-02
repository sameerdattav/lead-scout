# Run us-capital-3

> **Complete**: 3 of 3 firms found. Stopped because: target_reached. 517.3 s, 20 model calls, 125,184 tokens, 21 tool calls, about 22 Tavily credits.

| Criteria | |
|---|---|
| States | any |
| Firm types | capital_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | us-capital-3, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | 5Capital | https://5-capital.com | capital_advisory | Chicago, IL | 3-? | 5 of 5 |
| 2 | Praxess | https://praxess.com | capital_advisory | Nashville, TN | 6-6 | 10 of 10 |
| 3 | Stonington Capital Advisors | https://stoningtoncapital.com | capital_advisory | New York, NY | - | 3 of 3 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| 555 Capital Advisors | 555capital.com | review | no_site_content |
| The Peakstone Group | peakstonegroup.com | review | hq_unverified |
| FOCUS Investment Banking | focusbankers.com | rejected | outside_criteria:type:boutique_investment_bank |
| Cross Keys Capital | crosskeyscapital.com | review | hq_unverified |
| Garwood Boats / Gar Wood Society | garwood.com | review | type:other_or_unclear |
| Piedmont M&A Advisors | piedmontmna.com | rejected | outside_criteria:type:boutique_investment_bank |
| Forbes Partners | forbes-partners.com | rejected | outside_criteria:type:boutique_investment_bank |
| PMCF (P&M Corporate Finance, LLC) | pmcf.com | review | hq_unverified |
| Auxo Capital Advisors | auxocapitaladvisors.com | review | hq_conflict:llm_non_us_but_us_address_on_site |

**Tool calls that failed**

| Tool | Input | Domain | Error |
|---|---|---|---|
| qualify_firm | Nassau Street Partners | nassaustreetpartners.com | parse failed: 1 validation error for FirmProfile |

## Plan

Plan:
1. Search directories/rankings of boutique investment banks and capital advisory firms in the US.
2. Read 1–2 list pages to collect candidate firm names.
3. Run qualify_firm on candidates in small batches.
4. If fewer than 3 qualify, try other sources: press releases naming financial advisors, association member lists.
5. Stop once 3 firms return "qualified" or the search budget is clearly exhausted.

_Planning call: 404 in / 175 out tokens, 5.8 s._

## Steps

### Turn 1 · at 12.2 s · 917 in / 88 out tokens · 6.3 s

> Starting with web searches for boutique investment bank and capital advisory directories.

1. `web_search` "boutique investment banks directory list capital advisory firms United States" → 8 results · 1.8 s

<details><summary>Results</summary>

```text
[0] Boutique investment banks directory (367 US firms) | Advisor1
    https://www.advisor1.com/types/boutique-bank
    367 US boutique investment banks with their stated deal sizes, industries, process and FINRA status. 555 Capital Advisors Irvine, CA. Advisor1 is a directory
[1] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Calder Associates / Bay Business Advisors | Reston, VA | | | Cambridge Wilkinson | New York, NY | | | Campfire Capital | Washington, D.C. | | | Candlewood Partners | Cleveland, OH | | | Cantor Fitzgerald | New York, NY | | | Capital Insight | Solana Beach, CA | | | Capital Management International
[2] Top 20 Boutique investment banks based in New York, United States
    https://revenuebase.ai/companies/boutique-investment-banks/united-states/new-york
    Exact match “Nassau Street Partners is an independent capital advisory firm focused on mergers and acquisitions, capital markets advisory, and strategic financial solutions for early-stage and…” Recorded in the RevenueBase company graph · Nov 6, 2026 · View company records in RevenueBase 5Rockefelle
[3] Boutique Investment Banks | Management Consulted
    https://managementconsulted.com/boutique-investment-banks
    #### New York Boutique investment banks NYC has to offer include Moelis & Company, Greenhill & Co, Lazard, and Perella Weinberg Partners. #### Boston Boutique investment banks Boston has to offer include Bulger Capital, Envoy Advisors, Jefferies, and The Tron Group. #### Dallas Boutique investment b
[4] Top Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/investment-banks
    Gratia Equity Partners is a boutique investment banking, private equity, and M&A advisory firm based in Frisco, TX. Our four verticals of interest are lower-middle market operating businesses, private aviation, oil and gas, and real estate development. We take great care to align ourselves strategic
[5] Elite Boutique Investment Banks: Overview & Career Opportunities
    https://mergersandinquisitions.com/elite-boutique-investment-banks
    1. Some firms are too new to judge. LionTree, Robey Warshaw, Dyal Co, and a few others fall into this category. Yes, they’ve advised on some massive deals, but they also haven’t been around for that long. I eliminated firms that have not been around for at least 10 years (since 2010). PJT is an exce
[6] Special Situations Investment Banking | Harney Capital
    https://harneycapital.com
    Mr. Lynch advises owners, management teams, and boards on mergers and acquisitions, capital raises, and complex transaction structures. His coverage is concentrated in industrials, with sub-vertical expertise across manufacturing, specialty contractors, construction materials, and heavy civil constr
[7] Home | Piper Sandler
    https://www.pipersandler.com
    Business people standing and talking # A leading investment ban
... (236 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "top middle market M&A advisory firms ranking 2024 financial advisor" → 8 results · 1.8 s

<details><summary>Results</summary>

```text
[0] How to Choose a Lower Middle Market M&A Advisor (2026 Seller's Guide)
    https://procloser.ai/blog/best-ma-advisory-firms-lower-middle-market
    Calder Capital is a Michigan-based M&A advisory firm that has built a strong national presence through consistent Axial performance. The firm was ranked in Axial's Top 10 Lower Middle Market M&A Advisors every year from 2020 through 2024, the only Michigan-based firm to achieve that distinction. Wit
[1] Global and Regional M&A Rankings 2024
    https://www.pwc.com/ee/en/insights/assets/Global-and-Regional-MA-Rankings-2024.pdf
    & Regional M&A Rankings 2024 Global Rankings Financial advisor rankings by deal count Ranking 2024 2023 Regional ranking comparison 2024 2023 Company Name Value (USDm) Deal Count Count Change Deal Count Europe US Asia Pacific Japan Middle East & Africa Latin America 1 1 PricewaterhouseCoopers 64,532
[2] Top M&A advisory firms in the US
    https://firstpagesage.com/business/the-top-ma-advisory-firms-in-the-us
    | | | | | | | --- --- --- | | Firm | EBITDA Range | Total Annual Deals (Estimated) | Principal Experience Score | Notable Rankings (2023-2024) | Specialty | | 1 | Goldman Sachs | $50M+ | 150+ | 5.0 | #1 WSJ Global M&A Advisor Ranking | M&A advisory for large private enterprises & public companies, i
[3] Top 25 Lower Middle Market Investment Banks | Q2 2026
    https://www.axial.net/forum/top-25-lower-middle-market-investment-banks-q2-2026
    | Rank | Firm | Member Since | HQ | ------| | 1 | The Advisory | 2024 | Beverly Hills, CA | | 2 | Carnegie Point M&A | 2025 | Charlotte, NC | | 3 | Cornerstone Business Services, Inc. | 2009 | Green Bay, WI | | 4 | Mariner | 2025 | Overland Park, KS | | 5 | Madison Street Capital | 2011 | Austin, TX
[4] Best M&A Advisory Firms 2026 | BD Emerson
    https://www.bdemerson.com/article/best-m-a-advisory-firms
    Houlihan Lokey has ranked as the most active M&A advisor by deal count for years, built on mid-market volume. Alongside it sit William Blair, Baird, Lincoln International, Harris Williams, Raymond James, and Jefferies at the upper end, with strong regional and founder-focused shops below. This tier 
[5] Best Mid-Market M&A Advisory Firms 2026
    https://www.srgaglobal.com/best-mid-market-m-a-advisory-firms-2026
    The Big 4, Deloitte, PwC, EY, and KPMG, dominate the upper end of the M&A market for good reason. Each firm provides due diligence, valuation, tax structuring, and integration support, backed by presence in more than 100 countries and deep relationships with Fortune 500 acquirers. Deloitte is often 
[6] ADVISOR QUARTERLY
    https://go.factset.com/hubfs/mergerstat_em/quarterly/AdvisorQuarterly.pdf
    rights reserved. FactSet Research Systems Inc. | www.factset.com 10 US MIDDLE MARKET: ANNOUNCED DEALS – RANKED BY NUMBER OF DEALS Middle Market defined as deals with Transaction Value between US$1 million and US$500 million. Transaction Value is the aggregate base equity plus the target’s net debt, 
[7] M&A Advi
... (412 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 18.3 s · 2,730 in / 102 out tokens · 4.1 s

> Good candidates found. Now reading the Advisor1 boutique bank directory and Axial Top 25 list for firm names.

1. `read_page` https://www.axial.net/forum/top-25-lower-middle-market-investment-banks-q2-2026 → 7,938 characters (model saw 6,000), stored as `pages/5f8445482aaf.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
![](https://www.axial.net/wp-content/uploads/2026/07/[email])

Axial is excited to release our Q2 2026 Lower Middle Market Investment Banking League Tables.

To compile this list, we reviewed the deal-making activities of 400+ investment banks and advisory firms that met the qualifications to be considered for league tables last quarter.

We saw 3,523 deals come to market via Axial in Q2, the highest quarterly total on record. Today’s 25 featured firms collectively marketed 164 of those deals. Those deals matched with 76,930 recommended buyers and received a total of 4,459 buyer pursuits.

See below for a deal activity snapshot from the latest issue of Axial’s [*The SMB M&A Pipeline*](https://www.axial.net/forum/the-smb-ma-pipeline-q2-2026/).

> **Deal Intent Definition:** A project created by a buyside member on Axial to signal the types of businesses they are actively looking to acquire or invest in, based on criteria like industry, size, and geography. Based on the specified range, deal intents can fall into multiple EBITDA buckets (e.g., $1M–$4M falls into both $1M–$3M and $3M–$5M).

Axial’s league table ranking methodology (detailed methodology available in the footnotes) is primarily driven by four factors:

- **Client quality** (based on pursuits per deal and total recommended buyers)
- **Investor targeting** (pursuit rate per deal)
- **M&A process effectiveness** (ability to progress buyers from initial pursuit to NDA to CIM)
- **Deal outcome** (IOI, LOI, and closure rates)

Congratulations to these investment banks and M&A advisory firms for their dealmaking achievements!

–

## Top 25 Investment Banks | Q2 2026

| Rank | Firm | Member Since | HQ |
|---|---|---|---|
| 1 | [The Advisory](https://network.axial.net/company/the-advisory-8877085389821280909) | 2024 | Beverly Hills, CA |
| 2 | [Carnegie Point M&A](https://www.axial.net/company/carnegie-point-ma/) | 2025 | Charlotte, NC |
| 3 | [Cornerstone Business Services, Inc.](https://www.axial.net/company/co
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

2. `read_page` https://www.advisor1.com/types/boutique-bank → 51,286 characters (model saw 6,000), stored as `pages/3e58377772bf.txt` · 2.3 s

<details><summary>Page text the model saw</summary>

```text
Firm type

# Boutique investment banks

Independent investment banks that focus on M&A advice, usually registered with FINRA as broker-dealers so they can also handle securities transactions such as raising equity or debt.

367 listed. Compare with the other types in [business broker vs investment bank](/guides/business-broker-vs-investment-bank).

Selling a business? Rather than contacting 367 firms, tell us about yours and we will suggest the two or three that fit.[Get matched](/find-an-advisor)

Boutique investment bank

### [555 Capital Advisors](/firms/555-capital-advisors)

Irvine, CA

Deals $20 million to $400 million

Business Services · Consumer & Retail +3

Boutique investment bank

### [Aaron Capital](/firms/aaron-capital)

Headquarters not stated

Consumer & Retail · Industrials & Manufacturing +6

Boutique investment bank

### [ABG & Co.](/firms/abg-and-co)

Headquarters not stated

Boutique investment bank

### [Accelerate Sports](/firms/accelerate-sports)

Manhattan Beach, CA

Real Estate

Boutique investment bank

### [ACF Investment Bank](/firms/acf-investment-bank)

Headquarters not stated

Media & Telecom · Software & Technology

Boutique investment bank

### [Acquest Advisors](/firms/acquest-advisors)

Houston, TX

Energy & Power · Chemicals & Materials

Boutique investment bank

### [AEC Advisors](/firms/aec-advisors)

New York, NY

Construction & Building Products

Boutique investment bank

### [Aeris Partners](/firms/aeris-partners)

Boston, MA

Software & Technology · Healthcare

Member FINRA

Boutique investment bank

### [AGC Partners](/firms/agc-partners)

Boston, MA

Deals $50 million and above

Software & Technology

Boutique investment bank

### [Alantra](/firms/alantra)

Boston, MA

Member FINRA

Boutique investment bank

### [Alexa Capital](/firms/alexa-capital)

London, United Kingdom

Energy & Power · Software & Technology

Boutique investment bank

### [Alexander Hunt](/firms/alexander-hunt)

Headquarters not stated

Software & Tec
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 32.0 s · 6,149 in / 464 out tokens · 11.3 s

> I have many candidates. Now qualifying a first batch of small US advisory firms from these lists.

1. `qualify_firm` 555 Capital Advisors (555capital.com) → **review**: no_site_content · 3.0 s
   - raw Tavily responses: `tavily/0005-search.json`, `tavily/0010-extract.json`

2. `qualify_firm` The Peakstone Group (peakstonegroup.com) → **review**: hq_unverified · 25.0 s
   - classifier: 4,979 in / 1,244 out tokens, 23.8 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | The Peakstone Group is an investment bank that specializes in mergers and acquisitions advisory and capital raising. | https://peakstonegroup.com/about-us/overview |
| firm_type | yes | Our team is comprised of senior investment banking professionals who have decades of experience and have executed hundreds of transactions totaling billions of  | https://peakstonegroup.com/about-us/overview |
| sectors | yes | Aerospace and Defense | https://peakstonegroup.com/contact |
| sectors | yes | Industrials & Manufacturing | https://peakstonegroup.com/contact |
| sectors | yes | Software & Data Services | https://peakstonegroup.com/contact |

   - raw Tavily responses: `tavily/0009-search.json`

3. `qualify_firm` FOCUS Investment Banking (focusbankers.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 33.9 s
   - classifier: 5,110 in / 1,999 out tokens, 33.5 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Atlanta, hq_state: GA, headcount: 45-100.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | A LEADING MIDDLE-MARKET INVESTMENT BANK WITH DEEP INDUSTRY EXPERTISE NATIONWIDE FOOTPRINT AND GLOBAL REACH WHO WE ARE Middle market investment bank since 1982;  | https://focusbankers.com/wp-content/uploads/2021/08/FOCUS-Healthcare-and-Life-Sciences-Overview-full.pdf |
| hq | yes | www.focusbankers.com \| Atlanta \| Los Angeles Metro \| Washington, DC Metro | https://focusbankers.com/wp-content/uploads/2021/08/FOCUS-Healthcare-and-Life-Sciences-Overview-full.pdf |
| headcount | yes | Nationwide presence with 38+ bankers and 31+ staff and advisors | https://focusbankers.com/wp-content/uploads/2021/08/FOCUS-Healthcare-and-Life-Sciences-Overview-full.pdf |
| headcount | yes | With a team of over 100 banking professionals supported by senior advisors and specialists in operations, research, compliance, and marketing | https://focusbankers.com/wp-content/uploads/2024/10/Auto-Overview.pdf |
| sectors | yes | Industry Practice Areas Advanced Manufacturing Automotive Business Services Ecommerce Food & Beverage Government, Aerospace & Defense Industrials & Energy Healt | https://focusbankers.com/wp-content/uploads/2021/08/FOCUS-Healthcare-and-Life-Sciences-Overview-full.pdf |

   - raw Tavily responses: `tavily/0007-search.json`

4. `qualify_firm` Cross Keys Capital (crosskeyscapital.com) → **review**: hq_unverified · 45.8 s
   - classifier: 3,155 in / 1,051 out tokens, 44.0 s
   - pages read from the firm's site: 3

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | We are a leading middle market investment bank focused on getting the best deal for our clients. | https://www.crosskeyscapital.com |
| firm_type | yes | For almost two decades, Cross Keys has been a trusted investment bank and strategic advisor to more than 300 companies. | http://www.crosskeyscapital.com |
| firm_type | yes | We focus exclusively on the middle market, an area traditionally under served by Wall Street | https://www.crosskeyscapital.com |
| sectors | yes | Healthcare Advisory | http://www.crosskeyscapital.com |
| sectors | yes | SEPA Pain and Spine is a leading community-based pain management practice serving Southeast Pennsylvania for over 25 years | https://www.crosskeyscapital.com |

   - raw Tavily responses: `tavily/0006-search.json`

5. `qualify_firm` Gar Wood Securities (garwood.com) → **review**: type:other_or_unclear · 48.6 s
   - classifier: 2,388 in / 685 out tokens, 45.7 s
   - pages read from the firm's site: 6

Classified as firm_type: other_or_unclear, hq_city: Clayton, hq_state: NY.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Garwood Boats. Antique Boat Museum 750 Mary Street, Clayton, NY 13624 | https://garwood.com |
| hq | yes | 750 Mary Street, Clayton, NY 13624 | https://garwood.com/index.php/contact-us |
| sectors | yes | built one of the world's finest line of production recreational sport boats | https://garwood.com/index.php/gar-wood-history |

   - raw Tavily responses: `tavily/0008-search.json`

_After this turn: qualified 0/3; checked and not returned 5; searches left 13; page reads left 10; qualify calls left 10; tool calls left 31._

### Turn 4 · at 93.6 s · 6,774 in / 474 out tokens · 13.0 s

> FOCUS was rejected for being a boutique investment bank, so I need firms that specifically self-describe as "capital advisory". Searching for those.

1. `web_search` ""independent capital advisory firm" United States capital raising debt equity" → 8 results · 2.1 s

<details><summary>Results</summary>

```text
[0] Capital Solutions | Baird
    https://www.rwbaird.com/corporations-and-institutions/investment-banking/services-offerings/capital-solutions
    Baird provides independent advice across the full spectrum of debt and equity financing and capital structure advisory services to achieve our clients' goals and optimize their capital structure. Our offerings include: | | | Debt Financing | | Asset Based Facilities Cash Flow Loans / Unitranche Fina
[1] Debt & Equity Capital Advisory | Capstone Partners
    https://www.capstonepartners.com/services/capital-advisory
    Capstone Partners’ capital advisory teams are solely focused on securing debt capital and private equity for privately owned and sponsor-backed companies. What makes us different is our ability to work seamlessly across industry and service teams. We will build a custom team of capital-raising profe
[2] Capital Raising Advisory Services | PMCF
    https://pmcf.com/services/capital-raising
    With experience raising all types of debt and equity capital for middle-market companies, our team supports you in leveraging your balance sheet to achieve pivotal strategic objectives. ## it begins with your goals At PMCF, we specialize in guiding middle-market companies through the complexities of
[3] Capital Advisory – Solomon Partners
    https://solomonpartners.com/capabilities/capital-advisory
    Arrange private-capital solutions and provide process management services related to all forms of financings Provide independent advice related to syndicated market financing options compared to potential private-financing advisory alternatives + Asset-based loans + Corporate revolvers + Structured 
[4] Strategic Capital Solutions | Lazard
    https://lazard.com/financial-advisory/strategic-capital-solutions
    Equity Advisory We provide conflict-free, strategic and tactical advice on equity-focused issues, equity capital-raising alternatives, and on all aspects of deal execution. Our team has expertise built on decades of experience advising on topics including traditional IPOs, direct listings, follow-on
[5] Equity Capital Markets | EY - US
    https://www.ey.com/en_us/services/strategy-transactions/equity-capital-markets
    Our ECM team provides a wide range of services, delivering an independent perspective to boards and management teams on all elements of deal preparation, process, execution, and after-market considerations. The team works side by side with Ernst & Young LLP IPO readiness professionals and our Debt C
[6] Home | Nassau Street Partners
    https://www.nassaustreetpartners.com
    Gary Shields Chairman and Managing Partner Nassau Street Corporate Advisory We advise founders, management teams, and investors on their most important strategic and financial decisions. Nassau Street Partners acts as a trusted, independent capital advisory firm, singularly focused on delivering str
[7] Structured Capital LLC Investment Banking & M&A Advisory
    https://auxocapitaladvisors.com/directo
... (330 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0011-search.json`

2. `web_search` ""capital advisory" firm middle market capital raises growth capital US firm" → 8 results · 2.4 s

<details><summary>Results</summary>

```text
[0] Capital Raising Advisory Services | PMCF
    https://pmcf.com/services/capital-raising
    With experience raising all types of debt and equity capital for middle-market companies, our team supports you in leveraging your balance sheet to achieve pivotal strategic objectives. ## it begins with your goals At PMCF, we specialize in guiding middle-market companies through the complexities of
[1] Capital Markets Advisory | Capstone Partners
    https://www.capstonepartners.com/services/capital-advisory/equity-capital-markets-advisory
    Capstone Partners’ Equity Capital Markets Advisory Group has been raising equity capital for growth-oriented enterprises, ranging from mid-stage ventures to more mature middle market companies, since 1999. [...] #### Capstone’s Acquisition of TM Capital Deepens Private Equity Capabilities, Solidifie
[2] Capital Raising Advisory for Middle-Market Companies | Piedmont M&A Advisors
    https://piedmontmna.com/capital-raising
    Most mid-market companies pursue capital because they have a specific strategic objective to achieve. Whether the goal is accelerating growth, refinancing debt, funding an acquisition, investing in equipment or real estate, or creating shareholder liquidity, the capital structure should support the 
[3] Capital Formation to the Middle Market - The Ultimate Guide
    https://forbes-partners.com/ultimate-guide-to-middle-market-capital-formation
    Typically, middle market companies seeking to recapitalize need to raise $10 million or more, are running profitably, and are well established as leaders in their markets. They have a growth plan in place and need capital to make it all work. In short, they may need more capital, expertise, and flex
[4] Charter Growth Capital - Mezzanine Debt and Equity Solutions
    https://www.chartercapitalpartners.com
    We invest in lower middle market businesses with strong fundamentals, proven leadership teams, and clear opportunities for growth. Our flexible capital solutions are tailored to each situation. In addition, our goal is to provide companies with resources beyond capital while preserving the entrepren
[5] Strategic Capital Solutions | Lazard
    https://lazard.com/financial-advisory/strategic-capital-solutions
    Our longstanding direct relationships with public and private market investors generate real-time market insights, shape our market views and strengthen the quality of our execution. Growth Capital Advisory We advise the world’s leading fast-growth, private companies on venture capital and growth eq
[6] Lower-Middle Market Private Equity in Cleveland and Dallas | Align Capital Partners
    https://aligncp.com
    # Your Partner for Unlocking Transformational Growth #### Why Align? ## Creating Shared Success for All We have two primary goals as private equity investors: be great partners and create great outcomes. We look for business owners motivated to accelerate their company’s growth by making strategic i
[7] Bain Capital
    https:/
... (325 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0012-search.json`

_After this turn: qualified 0/3; checked and not returned 5; searches left 11; page reads left 10; qualify calls left 10; tool calls left 29._

### Turn 5 · at 116.9 s · 8,257 in / 887 out tokens · 20.8 s

> Several self-described "capital advisory" firms found. Qualifying the most promising: Nassau Street Partners, PMCF, Piedmont M&A Advisors, and Forbes Partners.

1. `qualify_firm` Piedmont M&A Advisors (piedmontmna.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 35.5 s
   - classifier: 4,058 in / 2,032 out tokens, 33.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Atlanta, hq_state: GA.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | We provide sell-side advisory, buy-side advisory, and capital raising services tailored to privately held companies. | https://piedmontmna.com |
| firm_type | yes | Mike Bloom, Founder and Managing Director of Piedmont M&A Advisors, is an experienced investment banker, commercial lender, and widely recognized leader in the  | https://piedmontmna.com/professionals/michael-bloom |
| hq | yes | 3495 Piedmont Road N.E. Building 10, Suite 115 Atlanta, GA 30305 | https://piedmontmna.com/contact-us |
| sectors | yes | Over the past 40 years, Mike has advised or financed clients in retail, distribution, technology, manufacturing, staffing firms, food services, real estate, and | https://piedmontmna.com/professionals/michael-bloom |
| sectors | yes | Sell-side advisory for a multi-location luxury eyewear retailer with strong brand positioning and above-market profitability. | https://piedmontmna.com/case-studies |

   - raw Tavily responses: `tavily/0015-search.json`

2. `qualify_firm` Nassau Street Partners (nassaustreetpartners.com) → **error**: parse failed: 1 validation error for FirmProfile · 56.8 s
   - classifier: 5,984 in / 3,007 out tokens, 54.0 s (failed)
   - pages read from the firm's site: 6
   - raw Tavily responses: `tavily/0013-search.json`

3. `qualify_firm` Forbes Partners (forbes-partners.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 59.0 s
   - classifier: 5,057 in / 1,432 out tokens, 55.0 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Denver, hq_state: CO.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Forbes Partners is an investment banking and capital advisory firm with offices in Denver, CO, Salt Lake City, UT, and Charlotte, NC. The firm advises middle-ma | https://forbes-partners.com/about |
| firm_type | yes | a leading national boutique investment banking platform | https://forbes-partners.com/about/careers |
| firm_type | yes | In 2017 Bob launched Forbes Partners, a boutique advisory firm specializing in bringing multiple senior advisors with diverse real-world expertise to every tran | https://forbes-partners.com/about/team/bob-forbes |
| hq | yes | Forbes Partners is an investment banking and capital advisory firm with offices in Denver, CO, Salt Lake City, UT, and Charlotte, NC. | https://forbes-partners.com/about |
| hq | yes | Bob Forbes is the president and founder of Forbes Partners. He is based in the firm’s Denver, Colorado office. | https://forbes-partners.com/about/team/bob-forbes |
| sectors | yes | All Transactions * Business Services * Consumer * Healthcare * Industrials * Technology | https://forbes-partners.com/transactions |

   - raw Tavily responses: `tavily/0016-search.json`

4. `qualify_firm` PMCF (pmcf.com) → **review**: hq_unverified · 86.5 s
   - classifier: 5,397 in / 1,796 out tokens, 82.3 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | PMCF is a middle market investment bank providing merger and acquisition advisory services to private, public, and private equity owned companies. PMCF provides | https://pmcf.com/transactions/pmcf-advises-marcus-thomas-in-a-recapitalization-transaction-with-svoboda-capital-partners |
| firm_type | yes | PMCF Investment Banking delivers senior‑level advisory across sell‑side and buy‑side M&A, capital raising, transaction planning, and ESOP advisory | https://pmcf.com |
| sectors | yes | The firm has dedicated professionals focused on plastics & packaging, business & technology services, automotive, distribution, transportation & logistics, aero | https://pmcf.com/transactions/pmcf-advises-marcus-thomas-in-a-recapitalization-transaction-with-svoboda-capital-partners |
| sectors | yes | PMCF Investment Banking has been a long-time trusted advisor for plastics and packaging clients. | https://pmcf.com |

   - raw Tavily responses: `tavily/0014-search.json`

_After this turn: qualified 0/3; checked and not returned 8; searches left 11; page reads left 10; qualify calls left 6; tool calls left 25._

### Turn 6 · at 215.0 s · 8,760 in / 337 out tokens · 11.6 s

> The classifier rejects M&A-type boutiques; I need firms whose core identity is capital advisory/placement. Searching for more such firms.

1. `web_search` ""we are a capital advisory firm" debt placement equity fundraising boutique US" → 8 results · 2.2 s

<details><summary>Results</summary>

```text
[0] Auxo Capital Advisors
    https://privateequityinfo.com/directory/investment-bank/auxo-capital-advisors
    Founded in 2025, Auxo Capital Advisors is a boutique M&A advisory firm serving founder-led and middle-market businesses across the U.S. Typical Size Profile: - Revenue: $5M–$250M - EBITDA: $1M+ (no maximum) Services Offered: - M&A Advisory Buy-Side Sell-Side Valuation Services - Capital Advisory Pri
[1] Stonington Capital Advisors M&A & Capital Advisory Services
    https://auxocapitaladvisors.com/directory/stonington-capital-advisors
    # Stonington Capital Advisors Stonington Capital Advisors, LLC is a boutique placement agent with offices in New York and Short Hills, New Jersey. Its stated services include private-equity fund placement, secondary advisory, and direct private placements. ## What stands out about Stonington Capital
[2] Leading PE VC Infrastructure Private Credit Placement Agent | 5Capital
    https://www.5-capital.com
    top of page home-page-link.png # 5Capital A global placement agent and capital advisory firm specializing in raising capital for best-in-class private equity funds, other alternative investments, and capital markets transactions. ​ Chicago | Miami | New York | Los Angeles | Milwaukee | Tampa Bay | A
[3] Praxess - Boutique private capital firm serving the lower middle market
    https://praxess.com
    Praxess Praxess # Boutique private capital firm serving the lower middle market ## Strategic capital solutions for the lower middle market Praxess provides private equity funds and independent sponsors with tailored solutions to achieve their capital objectives. About Us ## We deliver tailored fundr
[4] Investment Banking Capabilities
    https://www.jefferies.com/our-services/investment-banking/capabilities
    <!--THE END--> - Follow-on common stock offerings - Initial public offerings (IPOs) - PIPEs - Private placements - Special Purpose Acquisition Companies (SPAC) - Wall-crossed follow-on offerings ## Debt Capital Markets We help clients raise capital, carry out refinancings, issue bonds, and access al
[5] Capital Solutions
    https://hl.com/services/corporate-finance/capital-solutions
    Image 31Image 32 Project Elevate Multi-Asset Continuation Vehicle for Two NSG Fund IV Companies NewSpring Financial Advisor Image 33Image 34 Funds managed by Strategic Value Partners have acquired Revelyst ABL Revolver & Senior Term Loan Acquisition Financing Exclusive Placement Agent View More Tran
[6] Mesirow | We invest in what matters
    https://www.mesirow.com
    Headquartered in Chicago with offices worldwide, we deliver expertise across Private Capital & Currency, Capital Markets & Investment Banking, and Advisory Services. Recognized as a top workplace, we bring our values to life each day—growth, entrepreneurship, collaboration and inclusion—as we serve 
[7] Bain Capital
    https://www.baincapital.com
    #### HOW WE CREATE VALUE Accelerating seed-to-scale growth in partnership with visionary leaders
... (203 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0017-search.json`

2. `web_search` ""capital advisory" firm "debt advisory" placement agent small firm New York Chicago "capital advisory services"" → 8 results · 3.5 s

<details><summary>Results</summary>

```text
[0] 10-K
    https://www.sec.gov/Archives/edgar/data/1596967/000119312526076747/mc-20251231.htm
    For our clients seeking capital market solutions, we structure and execute customized financing solutions and advise clients on all aspects of public and private equity and debt transactions. Transactions for our clients address a broad range of needs, including refinancings, growth capital, seconda
[1] Digital Infrastructure Industry Update | Q1 2026
    https://cdn.hl.com/pdf/2026/tech-digital-infra-q1-26.pdf
    Houlihan Lokey has ~40 financial professionals covering the digital infrastructure sector between the United States and Europe. This update also includes the latest from Houlihan Lokey’s Capital Solutions Group, one of the largest and most active non-balance-sheet placement agents on Wall Street. Th
[2] Deep Fission Closes $80 Million Private Placement
    https://www.orrick.com/en/News/2026/02/Deep-Fission-Closes-80-Million-Private-Placement
    Goldman Sachs & Co. LLC acted as exclusive financial advisor to Deep Fission and will continue to provide strategic financial advisory services to support Deep Fission’s long-term growth and capital planning. Seaport Global Securities and The Benchmark Company acted as placement agents. In connectio
[3] Brentwood Capital | Top Healthcare Investment Banking Advisors
    https://www.brentwoodcap.com
    Founded in 2009 and based in Chicago, Shore Capital is a private equity firm with over $14 billion in AUM focused exclusively on lower middle market investments across the Healthcare, Food and Beverage, Business Services, Industrial, and Real Estate industries. ## Newcourse Communications Has Been A
[4] 10-K - Investor Relations - CBRE
    https://ir.cbre.com/financial-reports/sec-filings/content/0001138118-26-000005/0001138118-26-000005.pdf
    (1) (2) (1) (2) 29 Table of Contents Advisory Services The following table summarizes our results of operations for our Advisory Services operating segment for the years ended December 31, 2025 and 2024 (dollars in millions): Year Ended December 31, 2025 2024 Revenue: Advisory leasing $ 4,497 50.9 %
[5] Nuveen | Global investment manager for institutions
    https://www.nuveen.com
    as of February 12, 2026). There is no guarantee that current ratings will be maintained. The financial strength ratings represent a company’s ability to meet policyholders’ obligations and do not apply to variable annuities or any other product or service not fully backed by TIAA’s claims-paying abi
[6] Client Alert: Private Credit Under Stress - Emerging Litigation Risks
    https://www.quinnemanuel.com/the-firm/publications/client-alert-private-credit-under-stress-emerging-litigation-risks
    The SEC’s examination priorities are consequential for BDC advisers because several of the identified risk areas map directly onto structural features of private credit. As discussed below, the U.S. Attorney for the Southern District of New York flagged private fund adviser valuation a
... (470 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0018-search.json`

_After this turn: qualified 0/3; checked and not returned 8; searches left 9; page reads left 10; qualify calls left 6; tool calls left 23._

### Turn 7 · at 228.1 s · 10,396 in / 372 out tokens · 9.5 s

> New capital-advisory candidates found. Qualifying 5Capital, Praxess, Auxo Capital Advisors, and Stonington Capital Advisors.

1. `qualify_firm` 5Capital (5-capital.com) → **qualified** · 73.0 s
   - classifier: 5,926 in / 3,084 out tokens, 71.1 s
   - pages read from the firm's site: 6

Classified as firm_type: capital_advisory, hq_city: Chicago, hq_state: IL, headcount: 3-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | A global placement agent and capital advisory firm specializing in raising capital for best-in-class private equity funds, other alternative investments, and ca | https://www.5-capital.com |
| firm_type | yes | 5Capital's mission is to be the world's leading independent placement agent and advisory firm. | https://www.5-capital.com |
| hq | yes | Chicago \| Miami \| New York \| Los Angeles \| Milwaukee \| Tampa Bay \| Atlanta \| Munich \| Tel Aviv \| Taipei \| Sydney | https://www.5-capital.com |
| sectors | yes | primary fundraisings, secondary transactions, co-investments and relevant capital markets transactions in infrastructure, real estate, private equity/credit and | https://www.5-capital.com |
| headcount | yes | We have a growing senior-level team consisting of current/former GPs, LPs, and fundraisers located in different parts of the word. | https://www.5-capital.com/senior-advisors |

   - raw Tavily responses: `tavily/0019-search.json`

2. `qualify_firm` Praxess (praxess.com) → **qualified** · 78.1 s
   - classifier: 2,699 in / 3,364 out tokens, 76.5 s
   - pages read from the firm's site: 6

Classified as firm_type: capital_advisory, hq_city: Nashville, hq_state: TN, headcount: 6-6.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | We deliver tailored fundraising and capital solutions to private equity funds and independent sponsors | https://praxess.com |
| firm_type | yes | We raise funds for lower middle market private investment firms | https://praxess.com |
| firm_type | yes | Praxess Independent Sponsor Investment Program invests $5-$25m of equity alongside independent sponsors in their lower middle market transactions | https://praxess.com |
| hq | yes | Values-based leaders in Nashville and Denver, focused on outcomes | https://praxess.com/company/team |
| hq | yes | #### Jamie Wildman  Managing Partner - Nashville, TN | https://praxess.com/company/team |
| headcount | yes | #### Jamie Wildman  Managing Partner - Nashville, TN | https://praxess.com/company/team |
| headcount | yes | #### Jennifer Forsyth, CFA, CPA  Managing Director - Nashville, TN | https://praxess.com/company/team |
| headcount | yes | #### Evan Goldberg  Analyst - Nashville, TN | https://praxess.com/company/team |
| sectors | yes | Capital solutions for lower middle market private equity | https://praxess.com/company/about |
| sectors | yes | Boutique private capital firm serving the lower middle market | https://praxess.com |

   - raw Tavily responses: `tavily/0020-search.json`

3. `qualify_firm` Stonington Capital Advisors (stoningtoncapital.com) → **qualified** · 98.7 s
   - classifier: 4,881 in / 1,586 out tokens, 96.4 s
   - pages read from the firm's site: 6

Classified as firm_type: capital_advisory, hq_city: New York, hq_state: NY.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Stonington Capital Advisors is a boutique placement agent, founded with the goal of delivering clients “Partner-lead” capital raising and advisory services, foc | https://stoningtoncapital.com/pawlicki-leaves-evercore-for-stonington-capital |
| hq | yes | Our independent placement advisory firm has offices in New York City and Short Hills, New Jersey. | https://stoningtoncapital.com |
| sectors | yes | Whether those funds are focused on buyout, credit, distressed, venture capital, real-estate or non-correlated assets, Stonington can introduce the right types o | https://stoningtoncapital.com |

   - raw Tavily responses: `tavily/0022-search.json`

4. `qualify_firm` Auxo Capital Advisors (auxocapitaladvisors.com) → **review**: hq_conflict:llm_non_us_but_us_address_on_site · 289.3 s
   - classifier: 5,460 in / 1,524 out tokens, 286.9 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null, headcount: 3-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Auxo Capital Advisors is a middle-market investment banking firm serving business owners, strategic acquirers, and financial sponsors. | https://auxocapitaladvisors.com/team |
| firm_type | yes | We advise clients on company sales, acquisitions, and recapitalizations, and help them raise debt and equity capital. | https://auxocapitaladvisors.com/team |
| firm_type | yes | # Founder-Led Investment Banking | https://auxocapitaladvisors.com/team |
| headcount | yes | George Barsom — Founder and Managing Director | https://auxocapitaladvisors.com/team |
| headcount | yes | Phil Smith — Managing Director | https://auxocapitaladvisors.com/team |
| headcount | yes | Dr. Philip T. Lavin — Senior Advisor | https://auxocapitaladvisors.com/team |

   - raw Tavily responses: `tavily/0021-search.json`

_After this turn: qualified 3/3; checked and not returned 9; searches left 9; page reads left 10; qualify calls left 2; tool calls left 19._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 404 | 175 | 5.8 s |
| act | 7 | 0 | 43,983 | 2,724 | 76.8 s |
| classify_firm | 12 | 1 | 55,094 | 22,804 | 902.4 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 6 | 0 | 14.0 s |
| read_page | 2 | 0 | 2.7 s |
| qualify_firm | 13 | 1 | 933.0 s |

Totals: 517.3 s; 99,481 input and 25,703 output tokens; 0 model calls without token counts; about 22 Tavily credits.
