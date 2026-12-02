# Run us-any-5

> **Complete**: 5 of 5 firms found. Stopped because: target_reached. 618.8 s, 17 model calls, 95,321 tokens, 16 tool calls, about 22 Tavily credits.

| Criteria | |
|---|---|
| States | any |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 5 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | us-any-5, 9897a74 |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | BMI Mergers & Acquisitions | https://bmimergers.com | ma_advisory | null, PA | 4-? | 3 of 8 |
| 2 | Woodbridge International LLC (rebranded as Mariner) | https://woodbridgegrp.com | ma_advisory | New Haven, CT | - | 5 of 5 |
| 3 | FOCUS Investment Banking | https://focusbankers.com | boutique_investment_bank | Washington, DC, DC | - | 3 of 4 |
| 4 | Hill View Partners, LLC | https://hillviewps.com | boutique_investment_bank | Providence, RI | - | 10 of 10 |
| 5 | Hyde Park Capital | https://hydeparkcapital.com | boutique_investment_bank | Tampa, FL | - | 4 of 4 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Sica \| Fletcher | sicafletcher.com | review | hq_unverified |
| Peakstone Group | peakstonegroup.com | review | hq_unverified |
| ACT Capital Advisors | actcapitaladvisors.com | review | hq_unverified |
| Four Bridges Country Club | fourbridges.com | review | type:other_or_unclear |
| Capstone Advisors | capstoneadvisors.com | review | type:other_or_unclear |

## Plan

Plan:
1. Search rankings/directories of US boutique investment banks and M&A advisory firms (e.g., "best boutique investment banks", "middle market M&A advisory firms list").
2. Search association/member lists and press releases naming boutique financial advisors for additional candidates.
3. Read the most promising list pages to extract firm names (not firm websites).
4. Run qualify_firm in small batches on promising candidates, avoiding large banks, PE funds, and law/consulting firms.
5. Add follow-up searches with different queries if qualified firms fall short.
6. Stop once 5 firms return status "qualified" or the tool budget is spent.

_Planning call: 436 in / 274 out tokens, 7.2 s._

## Steps

### Turn 1 · at 13.0 s · 992 in / 89 out tokens · 4.2 s

> I'll start with two independent searches for directories/rankings of boutique investment banks and M&A advisory firms.

1. `web_search` "middle market M&A advisory firms directory United States" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] Strategic M&A Advisors | #97 Ranked M&A Firm | Top M&A Firms
    https://topmaadvisors.com/firms/strategic-manda-advisors
    Top M&A Firms Find an Advisor Home/ Top 100/ Strategic M&A Advisors #97 of 100 # Strategic M&A Advisors United States Lower Middle Market $5M–$100M Typical Deal Size IndustrialsBusiness ServicesConsumer Connect With This Firm Visit strategicmaadvisors.com ↗ Research Rank #97 of 100 Deal Size $5M–$10
[1] MergersandAcquisitionsFirms.com | M&A Intelligence Platform
    https://www.mergersandacquisitionsfirms.com
    Institutional M&A advisory and corporate finance platform. Website → ### #7 Lazard Institutional M&A advisory and corporate finance platform. Website → ### #8 Evercore Institutional M&A advisory and corporate finance platform. Website → Global Directory ## Top 50 Mergers & Acquisitions Firms This ed
[2] AMAA - Alliance Of Merger & Acquisition Advisors
    https://amaaonline.com
    OPPORTUNITY FOR BUSINESS GROWTH The Alliance of M&A Advisors® (The Alliance) is the Premiere International Organization serving the educational and transactional support needs of middle market M&A professionals worldwide. VIEW OUR DIRECTORY INNOVATIVE SOLUTIONS FOR YOUR BUSINESS The Alliance was for
[3] Lower Middle Market M&A Firm Directory | Axial
    https://www.axial.net/forum/companies/page/27
    Recent Transactions View All - May 2023 Advised Confidential Company in its sale to Confidential Buyer
[4] M&A Funders and Advisors Directory
    https://www.staffingindustry.com/Research/Research-Reports/APAC/Funders-and-Advisors-Directory
    # M&A Funders and Advisors Directory # M&A Funders and Advisors Directory Merger and Acquisition Funders and Advisors Directory ## Main content This report identifies M&A funders and advisors from around the world with 50 in-depth profiles and a list of 100+ further providers. Use this report to ide
[5] Top United States M&A Advisory Firms with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/united-states-m-a-advisory-firms
    Recent Transactions View All - Apr 2026 Advised Confidential Company in its sale to Confidential Company - Jan 2026 Advised Confidential Company in its sale to Confidential Company - Jan 2026 Advised Confidential Company in its sale to Confidential Company - Dec 2025 Advised Kepco, Inc. in its sale 
[6] Browse the M&A Source Directory
    https://masource.org/membership/directory
    Use the M&A Source directory to sort by specialty area, location, or master designations. Find M&A Source members and search by location, specialty, and
[7] Home
    https://hl.com
    Mergers and Acquisitions Capital Solutions Board Advisory Services Financial Restructuring Financial and Valuation Advisory Portfolio Valuation and Fund Advisory Transaction Opinions Corporate Valuation Advisory Services Transaction Advisory Services Real Estate Valuation Dispute Resolution Consulti
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

2. `web_search` "top boutique investment banks US list 2025" → 8 results · 2.4 s

<details><summary>Results</summary>

```text
[0] The Top Investment Banks in the U.S. in 2025 – First Page Sage
    https://firstpagesage.com/business/the-top-investment-banks-us
    | | | | | | | --- --- --- | | # | Bank | Average Client EBITDA Range | Total Annual Deals | Leadership Experience Score | Success Rate | | 1 | Sica | Fletcher | $1-30M | 40-70 | 5.0 | 95% | | 2 | Woodbridge International | $1-10M | 25-40 | 4.5 | 90% | | 3 | Clairfield | $5-30M | 100+ | 4.0 | 89% | |
[1] Boutique Investment Banks: 2026 List | Articuler
    https://www.articuler.ai/resources/guides/boutique-investment-banks
    | Firm | 2025 figure | What it counts | Source | ------| | Evercore | $3.27B | Advisory fees (firmwide net revenues: $3.86B) | Q4 2025 earnings release | | Lazard | $1.83B | Financial Advisory net revenue (firmwide: $3.10B, incl. asset management) | Q4 2025 earnings release | | PJT Partners | $1.50B
[2] Top Investment Banking Firms | Most Prestigious Banks
    https://vault.com/best-companies-to-work-for/banking/most-prestigious-banking-companies
    SCORE 5.183 2025 Ranking #20 Image 20: UBS View Profile #20 ## LionTree LLC LionTree is a prestigious investment banking boutique that closes high-profile media and entertainment transactions. Recently, its growing mergers and acquisitions unit worked on the sales of Serial to the New York Times, an
[3] Boutique Investment Banks | Management Consulted
    https://managementconsulted.com/boutique-investment-banks
    When it comes to investment banking, the big names are not the only career option you have. Many professionals turn to boutique investment banks to gain a foothold in the industry, or simply because the work is more interesting, or the culture is a better fit. These smaller firms may not have the sa
[4] List of Top Investment Banks - 10X EBITDA
    https://www.10xebitda.com/list-of-top-investment-banks
    # List of Top Investment Banks ## I. The 9 Major Bulge Bracket Investment Banks (“BB”) Bank of America Merrill Lynch (“BAML”) Credit Suisse (“CS”) Deutsche Bank (“DB”) Goldman Sachs (“GS”) J.P. Morgan (“JPM”) Morgan Stanley (“MS”) UBS Investment Bank (“UBS”) ## II. The Elite Boutique Investment Bank
[5] Elite Boutique Investment Banks 2026: 14 Firms Compared
    https://windsordrake.com/top-boutique-investment-banks
    release. Lazard FY2025 Form 10-K. Houlihan Lokey Form 10-K for the fiscal year ended 31 March 2026. PJT Partners FY2025 Form 10-K and locations. Moelis & Company FY2025 Form 10-K and locations. Perella Weinberg FY2025 Form 10-K. Jefferies Form 10-K for the fiscal year ended 30 November 2025. Centerv
[6] Top Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/investment-banks
    Oberon Securities is a New York based boutique investment bank that addresses the financial needs of emerging and mid-size businesses across a broad range of industries. Our company was founded in 2001 by senior professionals who have extensive Wall Street experience in investment banking, ve
... (437 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

_After this turn: qualified 0/5; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 23.4 s · 2,706 in / 146 out tokens · 8.0 s

> Good sources found. I'll read the First Page Sage ranking and the Axial US M&A advisory directory to extract candidate firm names.

1. `read_page` https://www.axial.net/forum/companies/united-states-m-a-advisory-firms → 519 characters (model saw 519), stored as `pages/9baaa150ee1b.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
![](https://s3.amazonaws.com/axialmarket/thumb/logo/e910f3cec8d24806b40977d55a36b0b4.thumb.png)

Recent Transactions

[View All](https://www.axial.net/company/generational-equity)

- Apr 2026 Advised **Confidential Company** in its sale to **Confidential Company**
- Jan 2026 Advised **Confidential Company** in its sale to **Confidential Company**
- Jan 2026 Advised **Confidential Company** in its sale to **Confidential Company**
- Dec 2025 Advised **Kepco, Inc.** in its sale to **High Performance Metal Finishing**
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

2. `read_page` https://firstpagesage.com/business/the-top-investment-banks-us → 20,349 characters (model saw 6,000), stored as `pages/7e99383efbda.txt` · 0.6 s

<details><summary>Page text the model saw</summary>

```text
[Skip to footer](#brx-footer)

[![First Page Sage logo](https://firstpagesage.com/wp-content/uploads/2023/02/fps-logo.svg)](https://firstpagesage.com/)

[Get in Touch](https://firstpagesage.com/contact/)



# The Top Investment Banks in the U.S. in 2025

[Business](https://firstpagesage.com/category/business/)

*Last Updated:* January 2, 2025

This report presents the top investment banks of 2025. To compile the dataset, our research team sourced active investment banks operating in North America that conducted a minimum of 5 deals from Q3 2023 – Q1 2025. From an initial list of >80 investment banks, they applied the criteria listed below and sorted the investment banks based on total score.

### Table 1. Evaluation Criteria

|  |  |  |
| --- | --- | --- |
| **Criteria** | **Description** | **% of Total Score** |
| Success Rate | The percentage of total deals the investment bank closed in the given time frame. When companies did not publicly disclose their success rate, we approximated it by comparing average deal activity for similarly-sized firms to the number of deals that firm closed. | 35% |
| Leadership Experience Score | A qualitative evaluation of the investment bank’s leadership, expressed on a 5 point scale, based on prior experience at larger firms and # of years in the industry. | 30% |
| Total Annual Deals | The number of transactions handled by the investment bank from Q2 2023 – Q2 2024. | 20% |
| Notable Rankings & Awards | Recognition of the investment bank in notable M&A publications or at major industry events over the last calendar year. | 15% |

The table below contains the 10 highest-scoring institutions from our study. We’ve included a column for: (a) each of the 4 ranking criteria; (b) the average EBITDA range of the investment bank’s clients; and (c) area of specialization as noted on the firm’s website or third-party databases.

## The Top Investment Banks of 2025, US

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | ---
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

_After this turn: qualified 0/5; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 35.4 s · 4,739 in / 473 out tokens · 11.4 s

> The First Page Sage list is mostly bulge-bracket banks, but BMI is a small candidate; Sica Fletcher and Woodbridge also surfaced. I'll qualify those three and read the topmaadvisors Top 100 directory for more US firms.

1. `read_page` https://topmaadvisors.com/firms/ → 15,257 characters (model saw 6,000), stored as `pages/97f4d64615a9.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
[![Top M&A Firms](/img/logo-dark-nav.png)](/)
[Find an Advisor](/find-an-advisor/)

[Home](/)/Top 100 M&A Firms

The Full Ranking

# The Top 100 M&A Firms in America

Every firm on the list, ranked 1 to 100. Filter by industry, deal size, state or market segment to find advisors that actually fit your deal.

Firms Ranked

100

States

29

Industries

9

Market Segments

7

**100** of 100 firms

RankFirmIndustry FocusSegmentDeal Size

[01TOP 3 Peakstone GroupChicago, IL Consumer, Business Services, Industrials, Healthcare Lower Middle / Middle Market $10M–$250M](/firms/peakstone-group/)  [02TOP 3 Capstone PartnersBoston, MA Business Services, Industrials, Technology, Healthcare Middle Market $25M–$500M](/firms/capstone-partners/)  [03TOP 3 FOCUS Investment BankingVienna, VA Technology, Industrials, Healthcare, Business Services Lower Middle / Middle Market $10M–$300M](/firms/focus-investment-banking/)  [04TOP 10 Founder M&ABurleson, TX Industrials, Business Services, Technology Lower Middle Market $5M–$150M](/firms/founder-manda/)  [05TOP 10 The AdvisoryBeverly Hills, CA Industrials, Home Services, Business Services Lower Middle Market $5M–$100M](/firms/the-advisory/)  [06TOP 10 Madison Street CapitalAustin, TX Industrials, Business Services, Healthcare, Consumer Lower Middle / Middle Market $10M–$500M](/firms/madison-street-capital/)  [07TOP 10 Tower PartnersColumbia, MD Industrials, Business Services Lower Middle Market $5M–$100M](/firms/tower-partners/)  [08TOP 10 ACT Capital AdvisorsMercer Island, WA Industrials, Technology, Healthcare, Business Services Lower Middle / Middle Market $10M–$250M](/firms/act-capital-advisors/)  [09TOP 10 Hill View PartnersProvidence, RI Industrials, Business Services Lower Middle Market $10M–$250M](/firms/hill-view-partners/)  [10TOP 10 Vertess Healthcare AdvisorsFort Worth, TX Healthcare Services, Behavioral Health, Home Health, Medical Devices Lower Middle Market $5M–$150M](/firms/vertess-healthcare-advisors/)  [11TOP 25 Embarc Ad
... (3,999 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0008-extract.json`

2. `qualify_firm` Sica Fletcher (sicafletcher.com) → **review**: hq_unverified · 35.4 s
   - classifier: 5,719 in / 2,018 out tokens, 33.1 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: null, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Sica \| Fletcher is a strategic and financial advisory firm dedicated exclusively to the insurance industry. The firm advises insurance agencies, brokerages, MGA | https://sicafletcher.com |
| firm_type | yes | completed 383 sell-side transactions over the past decade | https://sicafletcher.com |
| firm_type | yes | Sica \| Fletcher LLC does not underwrite securities, nor advise on, nor effect transactions in securities for the account of others. | https://www.sicafletcher.com/gallagher-assured-deal-podcast |
| sectors | yes | dedicated exclusively to the insurance industry | https://sicafletcher.com |
| sectors | yes | For more information about RIA M&A opportunities available in today's market, please contact Al Sica | https://www.sicafletcher.com/post/ria-valuation-multiples-scf |

   - raw Tavily responses: `tavily/0005-search.json`

3. `qualify_firm` BMI (bmimergers.com) → **qualified** · 45.7 s
   - classifier: 4,744 in / 2,720 out tokens, 42.2 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: null, hq_state: PA, headcount: 4-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | BMI Mergers & Acquisitions, a leading M&A firm, announces the addition of Jane Marlowe to its team and the opening of an office in New York to serve small to me | https://www.bmimergers.com/bmi-accelerates-growth-with-new-york-office |
| firm_type | **no: not on the pages** | lead deal teams servicing companies in the lower middle market | - |
| hq | yes | With offices in Pennsylvania, New Jersey, New York, and North Carolina, we proudly serve clients nationwide. | https://www.bmimergers.com/team |
| headcount | **no: gives no number** | Tom Kerchner | https://www.bmimergers.com/bmi-mergers-acquisitions-announces-the-addition-of-matt-tortora-to-its-team-and-the-opening-of-an-office-in-chicago |
| headcount | **no: not on the pages** | Charles Fay | - |
| headcount | **no: not on the pages** | Paul Cocco | - |
| headcount | **no: gives no number** | Jane Marlowe | https://www.bmimergers.com/team |
| sectors | yes | M&A MARKET REPORT \| SOFTWARE \| Q1 2023 | https://www.bmimergers.com/wp-content/uploads/2023/03/2023-Q1-Technology-Services-MA-Market-Report.pdf |

   - raw Tavily responses: `tavily/0007-search.json`

4. `qualify_firm` Woodbridge International (woodbridgeinternational.com) → **qualified** · 264.6 s
   - resolve_domain: 721 in / 293 out tokens, 41.0 s
   - classifier: 6,424 in / 2,447 out tokens, 217.2 s
   - pages read from the firm's site: 6
   - woodbridgeinternational.com gave no site; looked up by name: woodbridgegrp.com

Classified as firm_type: ma_advisory, hq_city: New Haven, hq_state: CT.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Mariner is a marketing name utilized by Woodbridge International LLC (“Woodbridge”), a subsidiary of Mariner Wealth Advisors, LLC (“MWA”). Woodbridge provides i | https://woodbridgegrp.com |
| firm_type | yes | Founded in 1993 as Woodbridge International, we built a reputation for innovation and results in sell-side M&A. | https://woodbridgegrp.com/about-us |
| hq | yes | With offices in New Haven, Connecticut, and Cape Town, South Africa, we continue to provide global reach and local service. | https://woodbridgegrp.com/about-us |
| sectors | yes | Woodbridge International is an M&A firm focused on selling privately-held, middle-market companies with transactional values ranging from₹25 Crore to over ₹500  | https://woodbridgegrp.com/2013/04/15/woodbridge-international-opens-office-in-india |
| sectors | yes | Since 1993, Woodbridge has closed hundreds of transactions in over 30 industries for both private and publicly traded companies | https://woodbridgegrp.com/deals-done |

   - raw Tavily responses: `tavily/0006-search.json`, `tavily/0009-extract.json`, `tavily/0010-search.json`, `tavily/0011-search.json`

_After this turn: qualified 2/5; checked and not returned 1; searches left 13; page reads left 9; qualify calls left 12; tool calls left 32._

### Turn 4 · at 317.3 s · 6,940 in / 749 out tokens · 17.4 s

> Two firms qualified (Woodbridge International/Mariner; BMI). Now I'll qualify a batch of promising boutiques from the Top 100 list and retry Sica | Fletcher with its exact name.

1. `qualify_firm` Sica | Fletcher (sicafletcher.com) → already_checked: review · 0.0 s

2. `qualify_firm` Peakstone Group (peakstonegroup.com) → **review**: hq_unverified · 24.3 s
   - classifier: 6,226 in / 1,273 out tokens, 22.8 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Middle Market Investment Banking | https://peakstonegroup.com/about-us/the-team/jeff-temple-managing-partner |
| firm_type | yes | Peakstone Group – M&A Advisory | https://peakstonegroup.com/about-us/the-team/jeff-temple-managing-partner |
| sectors | yes | Aerospace and Defense | https://peakstonegroup.com/about-us/the-team/jeff-temple-managing-partner |
| sectors | yes | Business Services | https://peakstonegroup.com/about-us/the-team/jeff-temple-managing-partner |
| sectors | **no: not on the pages** | Healthcare | - |
| sectors | yes | Software & Data Services | https://peakstonegroup.com/about-us/the-team/jeff-temple-managing-partner |
| sectors | yes | Transportation & Logistics | https://peakstonegroup.com/about-us/the-team/jeff-temple-managing-partner |

   - raw Tavily responses: `tavily/0012-search.json`

3. `qualify_firm` FOCUS Investment Banking (focusbankers.com) → **qualified** · 31.3 s
   - classifier: 5,384 in / 1,159 out tokens, 28.4 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Washington, DC, hq_state: DC.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | As a premier global middle market investment bank, FOCUS partners with owners to deliver results through expert M&A, capital raising, and strategic advisory. | https://focusbankers.com |
| firm_type | yes | FOCUS is a global international corporate finance advisory firm specialising in M&A, debt advisory, equity raising and tax advisory services for SMEs. | https://focusbankers.com?p=15011 |
| hq | yes | Washington, DC, (November 21, 2024) – FOCUS Investment Banking is pleased to announce the addition of Conor Miller as a Managing Director. | https://focusbankers.com/conor-miller-joins-focus-investment-banking-as-managing-director |
| sectors | **no: not on the pages** | Agribusiness & Food ... Automotive ... Building & Infrastructure Services ... Business Services ... Consumer ... Energy ... Fintech ... Government & Defense ... | - |

   - raw Tavily responses: `tavily/0013-search.json`

4. `qualify_firm` Hill View Partners (hillviewpartners.com) → **qualified** · 60.8 s
   - classifier: 3,938 in / 2,558 out tokens, 53.4 s
   - pages read from the firm's site: 6
   - hillviewpartners.com gave no site; looked up by name: hillviewps.com

Classified as firm_type: boutique_investment_bank, hq_city: Providence, hq_state: RI.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Hill View Partners specializes in business sales/exits, mergers & acquisitions, and capital advisory services for middle⁠-⁠market and lower middle⁠-⁠market comp | https://www.hillviewps.com |
| firm_type | yes | We work only with companies seeking to exit or secure capital (we are exclusively “sell-side” focused) | https://www.hillviewps.com/services |
| hq | yes | Hill View Partners, LLC [phone] 220 South Main Street, Providence, RI 02903 | https://www.hillviewps.com/contact |
| sectors | yes | Agriculture, Natural Resources & Energy | https://www.hillviewps.com/contact |
| sectors | yes | Construction & Manufacturing | https://www.hillviewps.com/contact |
| sectors | yes | Retail & Distribution | https://www.hillviewps.com/contact |
| sectors | yes | Technology & Media | https://www.hillviewps.com/contact |
| sectors | yes | Business, Financial & Professional Services | https://www.hillviewps.com/contact |
| sectors | yes | Education & Health Services | https://www.hillviewps.com/contact |
| sectors | yes | Hospitality, Entertainment & Personal Services | https://www.hillviewps.com/contact |

   - raw Tavily responses: `tavily/0015-search.json`, `tavily/0017-extract.json`, `tavily/0018-search.json`, `tavily/0019-search.json`

5. `qualify_firm` ACT Capital Advisors (actcapitaladvisors.com) → **review**: hq_unverified · 239.0 s
   - classifier: 2,050 in / 1,456 out tokens, 231.1 s
   - pages read from the firm's site: 7

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | ACT Capital Advisors is a premier investment bank representing founder-led and privately held companies across all industries. | https://actcapitaladvisors.com |
| firm_type | yes | ACT Capital, through its affiliate, ACT Capital Markets, is a FINRA-registered broker-dealer. | https://actcapitaladvisors.com |
| hq | **no: does not name the claimed city, state or an address** | ACT Capital Advisors, a nationwide mergers & acquisitions firm, is pleased to announce its new office opening in Chicago, Illinois. | https://www.actcapitaladvisors.com/top-10-us-middle-market-ma-firm-act-capital-advisors-opens-chicago-office |
| hq | **no: does not name the claimed city, state or an address** | is pleased to announce its expansion to Miami, Florida. | https://www.actcapitaladvisors.com/act-capital-advisors-expands-to-miami-juan-ortega-to-lead-new-office-as-gateway-for-cross-border-ma-between-north-and-latin-america |
| sectors | yes | Below are some of the key industries in which we have deep experience and contacts. | https://actcapitaladvisors.com |
| sectors | **no: not on the pages** | Consumer Products & Services ... Business Services ... Cryptocurrency ... Construction | - |

   - raw Tavily responses: `tavily/0014-search.json`, `tavily/0016-extract.json`

_After this turn: qualified 4/5; checked and not returned 3; searches left 13; page reads left 9; qualify calls left 7; tool calls left 27._

### Turn 5 · at 567.2 s · 7,564 in / 438 out tokens · 10.9 s

> Four firms qualified so far. I'll qualify a few more boutique candidates from the Top 100 list to secure the fifth.

1. `qualify_firm` FourBridges Capital Advisors (fourbridges.com) → **review**: type:other_or_unclear · 19.5 s
   - classifier: 5,219 in / 834 out tokens, 18.0 s
   - pages read from the firm's site: 6

Classified as firm_type: other_or_unclear, hq_city: Liberty Township, hq_state: OH.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | **no: has no banking or advisory term** | Four Bridges Country Club blends championship golf, a robust sports complex, and an elegantly updated clubhouse into a single, vibrant private-club experience i | https://www.fourbridges.com/golf/course |
| hq | yes | 8300 Four Bridges Drive Liberty Township, OH 45044 | https://www.fourbridges.com/golf/course |

   - raw Tavily responses: `tavily/0022-search.json`

2. `qualify_firm` Hyde Park Capital (hydeparkcapital.com) → **qualified** · 35.6 s
   - classifier: 5,781 in / 1,010 out tokens, 33.1 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Tampa, hq_state: FL.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Hyde Park Capital is one of the most active boutique investment banking firms in the United States. We advise middle-market public and private companies across  | https://www.hydeparkcapital.com/about |
| hq | yes | having transitioned from the firm’s headquarters in Tampa, Florida to a leadership role in Nashville, Tennessee | https://www.hydeparkcapital.com/about/our-team/luke-horanski |
| sectors | yes | With industry expertise across healthcare, technology, industrials, business services, financial services, and consumer markets, we deliver tailored solutions t | https://www.hydeparkcapital.com/about |
| sectors | yes | Our senior bankers bring decades of experience advising public, private, and founder- and family-owned businesses. | https://www.hydeparkcapital.com/about |

   - raw Tavily responses: `tavily/0021-search.json`

3. `qualify_firm` Capstone Partners (capstoneadvisors.com) → **review**: type:other_or_unclear · 51.6 s
   - classifier: 4,701 in / 3,100 out tokens, 49.4 s
   - pages read from the firm's site: 6

Classified as firm_type: other_or_unclear, hq_city: Carlsbad, hq_state: CA, headcount: 7-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Capstone Advisors is a diversified real estate investment, development and asset management company. Capstone invests for its own account and is also an active  | https://capstoneadvisors.com/who-we-are |
| hq | yes | Capstone Advisors is headquartered in Carlsbad, Calif. at 1545 Faraday Avenue. | http://capstoneadvisors.com/wp-content/uploads/2014/05/Capstone-Advisors-Names-Marc-Stanworth-Vice-President_Aug-20-2012.pdf |
| headcount | **no: not on the pages** | Senior Leadership Alex Zikakis President & CEO Jay Matthes Chief Operating Officer Jamas Gwilliam Executive Vice President Mark Hayden SVP of Development Paul K | - |
| sectors | yes | led both operational and financial aspects of retail, office, industrial, multifamily and hotel investments and developments throughout the U.S. | https://capstoneadvisors.com/new-coo-brings-extensive-senior-management-experience-to-capstone-advisors |

   - raw Tavily responses: `tavily/0020-search.json`

_After this turn: qualified 5/5; checked and not returned 5; searches left 13; page reads left 9; qualify calls left 4; tool calls left 24._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 436 | 274 | 7.2 s |
| act | 5 | 0 | 22,941 | 1,895 | 51.9 s |
| classify_firm | 10 | 0 | 50,186 | 18,575 | 728.7 s |
| resolve_domain | 1 | 0 | 721 | 293 | 41.0 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 2 | 0 | 4.3 s |
| read_page | 3 | 0 | 1.3 s |
| qualify_firm | 11 | 0 | 807.8 s |

Totals: 618.8 s; 74,284 input and 21,037 output tokens; 0 model calls without token counts; about 22 Tavily credits.
