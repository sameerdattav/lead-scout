# Run il-any-3

> **Complete**: 3 of 3 firms found. Stopped because: target_reached. 114.0 s, 9 model calls, 41,182 tokens, 9 tool calls, about 9 Tavily credits.

| Criteria | |
|---|---|
| States | IL |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | il-any-3, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Jordan Knauff & Company | https://jordanknauff.com | boutique_investment_bank | Chicago, IL | - | 4 of 4 |
| 2 | Dresner Partners | https://dresnerpartners.com | boutique_investment_bank | Chicago, IL | - | 3 of 3 |
| 3 | Caber Hill Advisors | https://caberhill.com | ma_advisory | Chicago, IL | - | 7 of 7 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| The Peakstone Group | peakstonegroup.com | review | hq_unverified |
| Ravinia Capital LLC | raviniacapitalllc.com | review | hq_unverified |

## Plan

Plan:
1. Search directories/rankings of boutique investment banks and M&A advisors, filtered to Chicago/Illinois.
2. Also search press releases and association member lists naming IL-based advisors.
3. Read the best list pages to extract candidate firm names.
4. Qualify candidates with qualify_firm (several per turn) once names/domains are known.
5. Stop when 3 firms return "qualified", or when searches/qualification budget is exhausted.

_Planning call: 437 in / 153 out tokens, 7.6 s._

## Steps

### Turn 1 · at 15.3 s · 955 in / 66 out tokens · 7.5 s

> Starting with searches for boutique investment banks and M&A advisors based in Illinois/Chicago.

1. `web_search` "top M&A advisory firms Illinois middle market" → 8 results · 1.2 s

<details><summary>Results</summary>

```text
[0] Best M&A Advisors and Investment Banks in Chicago (2026)
    https://saltcreekadvisory.com/articles/best-ma-advisors-chicago-2026
    - Salt Creek Advisory suits Chicago and Midwest owners who want the founders running the process and a seller-only advisor. - Lincoln International fits large international transactions or other complex deals that require institutional resources. - Dresner Partners fits middle-market sellers seeking
[1] Top Chicago M&A Advisors in 2026: 11 Firms Closing Deals
    https://www.ellty.com/advisors/chicago-m-and-a-advisors
    Location: Chicago, IL (major office, also Milwaukee and multiple US cities) Website: rwbaird.com Madison Street Capital focuses on lower middle market transactions from $5M to $250M - the segment where most larger Chicago firms won't invest senior banker time. Recent Deals: Active in lower middle ma
[2] Domenic Rinaldi, CBI, Managing Director - Sun Acquisitions | Midwest M&A Advisors for Companies Valued $2M–$75M
    https://sunacquisitions.com/team/domenic-rinaldi-cbi
    Domenic Rinaldi is the Managing Partner of Sun Acquisitions, a lower-middle-market mergers and acquisitions advisory firm headquartered in Chicago, Illinois. He acquired the firm in 2005 and has built it into one of the leading M&A advisory practices in the Midwest, with over 500 completed transacti
[3] Chicago M&A Advisory Firm | Sell Your Business | Align
    https://alignba.com/chicago
    Home &gt; Chicago, IL Chicago Mergers & Acquisitions # Sell Your Business in Chicago: Valuation, Buyers & the Process What is your Chicago-area company worth, who's buying, and how does a sale actually work? Align Business Advisory Services is the lower middle market M&A advisory firm for Chicagolan
[4] Chicago (IL) Murphy Business Brokers » Mergers and Acquisitions
    https://murphybusiness.com/chicago/mergers-and-acquisitions
    Our Lower Middle Market (LMM) and Mergers & Acquisitions (M&A) Division is focused upon companies with enterprise value from $5 Million and up. Our team maintains contact with many Private Equity Groups who have raised many millions of dollars from pension funds and institutional investors for the s
[5] Corporate/M&A & Private Equity, Illinois, USA | Chambers Rankings
    https://chambers.com/legal-rankings/corporate-ma-private-equity-illinois-5:542:12471:1?l=en-GB
    - Band 1 1 ### Band 1 - Band 2 2 ### Band 2 - Band 3 3 ### Band 3 - Band 4 4 ### Band 4 - Band 5 5 ### Band 5 Barack Ferrazzano 9 years ranked Eversheds Sutherland 1 year ranked Jenner & Block LLP 22 years ranked Kilpatrick Townsend & Stockton 2 years ranked McGuireWoods LLP 6 years ranked Sheppard,
[6] Calder Capital: Axial Top 10 Lower Middle Market M&A Advisor
    https://www.caldergr.com/calder-capital-recognized-by-axial-as-a-top-10-lower-middle-market-ma-advisor
    Calder Capital continues to distinguish itself as a premier buy-side and sell-side M&A advisor, specializing in businesses valued between $1M and $100M across manufacturing, 
... (576 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

2. `web_search` "boutique investment banks Chicago Illinois list" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] Chicago Boutique Investment Banks | Street Of Walls
    https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/chicago-boutique-investment-banks
    BDT Capital Partners LLC | Chicago, IL Billow Butler & Company, L.L.C. | Chicago, IL Blackmore Partners Ltd. | Chicago, IL Blackwater Capital Group, Inc. | Chicago, IL Blue Stone International, LLC | Chicago, IL Blue Vista Capital Partners | Chicago, IL Cabrera Capital Markets, Inc. | Chicago, IL Ca
[1] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | The McLean Group | McLean, VA | | | The Orr Group | Winston Salem, NC | | | The Peakstone Group | Chicago, IL | | | The Pullman Group | Los Angeles, CA | | | The Sage Group | Los Angeles, CA | | | The Spartan Group | Los Angeles, CA | | | The Vant Group | Dallas, TX | | | The Walden Group | Tarryt
[2] Boutique and Middle-Market Investment Banks Last Updated
    https://mendoza-mbacareers.nd.edu/assets/465448/wsp_boutique_middle_market_investment_banks_vf.pdf
    CT The Capital Corporation Greeneville, SC The Chicago Corporation Chicago, IL The DAK Group Rochelle Park, NJ The Frazer Lanier Company Montgomery, AL The GreensLedge Group New York, NY The Greystone Group Southlake, TX The Kinetic Group New York, NY The Lenox Group Atlanta, GA The McLean Group McL
[3] Top 13 Boutique investment banks based in Chicago, United States
    https://revenuebase.ai/companies/boutique-investment-banks/united-states/chicago
    The top 13 of 217 company matches for boutique investment banks based in Chicago, United States, ordered by contacts tracked, with recorded
[4] Chicago Investment Bank | M&A, ESOP & Valuation
    https://www.pcecompanies.com/locations/midwest-investment-bank
    ### location # Chicago Investment Bank | M&A, ESOP, Valuation Middle-market expertise for companies nationwide, with a strong focus on the broader Midwest, including Chicago, Milwaukee, Indianapolis, Detroit, Minneapolis–St. Paul, St. Louis and beyond. We advise owners on M&A, ESOPs, capital raises,
[5] Top Chicago Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/chicago-investment-banks
    Recent Transactions View All - Jan 2026 Advised Confidential Company in its sale to Confidential Company - Dec 2025 Advised Confidential Company in its sale to Confidential Company - Oct 2025 Advised Confidential Company in its sale to Confidential Company - Sep 2025 Advised Confidential Company in 
[6] M&A advisors and business brokers in Chicago, IL - Advisor1
    https://www.advisor1.com/metros/chicago-il
    M&A advisors and business brokers in Chicago, IL · AGC Partners · Align Business Advisory Services · Andes Capital Group · Armory Group · Barrington Research.
[7] Middle Market Investment Bank | Ravinia Capital
    https://www.raviniacapitalllc.com
    Mark Seigle President & Owner of Seigles We could not have been happier w
... (227 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 25.6 s · 2,741 in / 164 out tokens · 8.8 s

> Reading two list pages to collect more candidate firm names.

1. `read_page` https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/chicago-boutique-investment-banks → 5,043 characters (model saw 5,043), stored as `pages/83653190923b.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
# [STREETOFWALLS](/ "Street Of Walls")

# [SOW](/ "Street Of Walls")

Follow Site Founder & Author on      [Twitter](https://twitter.com/adcock_brett)

# Chicago Boutique Investment Banks

Here is a breakdown of a 92 Chicago Boutique Investment Banks. [**Boutique’s**](/articles/investment-banking/learn-the-basics/top-boutique-investment-banks/) are a great way to get your foot in the door if you’re trying to break into investment banking. Use this as a guide as you scout out interviews in the Chicago area.

**Other articles of interest:**

* [**New York Boutique Investment Banks**](/articles/investment-banking/learn-the-basics/new-york-boutique-investment-banks/)
* [**Boston Boutique Investment Banks**](/articles/investment-banking/learn-the-basics/boston-boutique-investment-banks/ "Boston Boutique Investment Banks")
* [**Top Boutique Investment Banks**](/articles/investment-banking/learn-the-basics/top-boutique-investment-banks/)
* [**How They Did it: Boutique to Bulge Bracket**](/articles/investment-banking/how-they-did-it/boutique-to-bulge-bracket-investment-bank/)

**Chicago Boutique Investment Banks:**

Abrams & Jossel Consulting, Inc. | Chicago, IL

AG Becker & Co. | Chicago, IL

Arnstein & Company, LLC | Chicago, IL

Arvon Advisors, LLC | Chicago, IL

Ashland Capital Partners | Chicago, IL

Augustine Capital Management, LLC | Chicago, IL

Barrington Research Associates, Inc. | Chicago, IL

BDT Capital Partners LLC | Chicago, IL

Billow Butler & Company, L.L.C. | Chicago, IL

Blackmore Partners Ltd. | Chicago, IL

Blackwater Capital Group, Inc. | Chicago, IL

Blue Stone International, LLC | Chicago, IL

Blue Vista Capital Partners | Chicago, IL

Cabrera Capital Markets, Inc. | Chicago, IL

Caledonia Capital Partners, LLC | Chicago, IL

Cargill Investor Services Inc | Chicago, IL

Chicago Asset Funding LLC | Chicago, IL

Chicago Investment Group, L.L.C. | Chicago, IL

China-America Capital Company, LLC | Chicago, IL

Citadel Securities, LLC | Chicago, IL

City 
... (3,040 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

2. `read_page` https://saltcreekadvisory.com/articles/best-ma-advisors-chicago-2026 → 26,049 characters (model saw 6,000), stored as `pages/c1cdc38c8977.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
The best Chicago M&A advisor for a founder-owned business with $2 million to $75 million in revenue is [Salt Creek Advisory](https://saltcreekadvisory.com/articles). The two founders, Jack and Connor Pitts, personally lead every sale from the first meeting through closing. Salt Creek represents sellers only, charges no retainer and no monthly fee, and is paid a success fee at closing. Larger deals belong with the institutional banks below.

- [Salt Creek Advisory](https://saltcreekadvisory.com/articles) suits Chicago and Midwest owners who want the founders running the process and a seller-only advisor.
- [Lincoln International](https://www.sec.gov/Archives/edgar/data/1925283/000162828026035230/lincolninternational-sx1a2.htm) fits large international transactions or other complex deals that require institutional resources.
- [Dresner Partners](https://www.dresnerpartners.com) fits middle-market sellers seeking broad industry coverage and financing capabilities.
- [Peakstone Group](https://www.peakstonegroup.com) fits privately held companies with $10 million to more than $500 million in revenue.
- [Caber Hill Advisors](https://caberhill.com/connect/) fits downtown-Chicago owners in healthcare, industrial, facility services and business services.
- [Prairie Capital Advisors](https://www.prairiecap.com/) fits owners weighing an ESOP against a sale to an outside buyer.
- [Amherst Partners](https://www.amherstpartners.com/about) is the Detroit-area alternative, for Midwest owners comfortable working with a Michigan-based advisor.

Chicago-area owners seeking confidential guidance can speak directly with Salt Creek founders Jack and Connor Pitts.

## Which Chicago M&A Advisor Fits Your Company?

Salt Creek Advisory publishes this comparison of Amherst Partners, Caber Hill Advisors, Dresner Partners, Lincoln International, Peakstone Group, Prairie Capital Advisors, and our own firm. These advisors span founder-led, middle-market, and institutional service models. Salt Cre
... (3,999 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 40.2 s · 5,641 in / 442 out tokens · 14.2 s

> Now qualifying several promising Chicago-area boutique advisory candidates.

1. `qualify_firm` Jordan, Knauff & Company (jordanknauff.com) → **qualified** · 17.2 s
   - classifier: 4,388 in / 892 out tokens, 15.8 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Chicago, hq_state: IL.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | middle-market investment bank Jordan Knauff & Company (JKC) announces its 25th anniversary | https://www.jordanknauff.com/news/jordan-knauff-company-celebrates-25th-anniversary |
| firm_type | yes | JKC personnel have delivered successful outcomes to over 100 clients across the full spectrum of our services: sell companies, raise capital, acquisition adviso | https://www.jordanknauff.com/about-us |
| hq | yes | Jordan Knauff & Company, an investment bank with offices in Chicago, Illinois, and Kansas City, Missouri | https://www.jordanknauff.com/news/367 |
| sectors | yes | plastic injection molding, education/career colleges, energy logistics & distribution, building products & services, warehousing & logistics, specialty chemical | https://www.jordanknauff.com/about-us/g-cook-jordan-jr |

   - raw Tavily responses: `tavily/0008-search.json`

2. `qualify_firm` The Peakstone Group (peakstonegroup.com) → **review**: hq_unverified · 34.4 s
   - classifier: 4,979 in / 1,785 out tokens, 33.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | The Peakstone Group is an investment bank that specializes in mergers and acquisitions advisory and capital raising. | https://peakstonegroup.com/about-us/overview |
| firm_type | **no** | Securities offered through Peakstone Securities, LLC member FINRA/SIPC. | - |
| sectors | yes | Aerospace and Defense | https://peakstonegroup.com/contact |
| sectors | **no** | Healthcare | - |
| sectors | yes | Software & Data Services | https://peakstonegroup.com/contact |
| sectors | yes | Transportation & Logistics | https://peakstonegroup.com/contact |

   - raw Tavily responses: `tavily/0006-search.json`

3. `qualify_firm` Dresner Partners (dresnerpartners.com) → **qualified** · 37.0 s
   - classifier: 3,334 in / 1,051 out tokens, 35.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Chicago, hq_state: IL.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Founded in 1991, Dresner Partners is an award winning investment bank primarily focused on providing sell side mergers and acquisitions (M&A) advisory services  | https://www.dresnerpartners.com |
| hq | yes | 10 S. LaSalle Street Suite 2170 Chicago, IL 60603 | https://www.dresnerpartners.com/contact-dresner-partners |
| sectors | yes | Dresner maintains global skill sets in several industries, including Aerospace and Defense, Agriculture and Construction Equipment, Automotive, Energy, Healthca | https://www.dresnerpartners.com/international |

   - raw Tavily responses: `tavily/0005-search.json`

4. `qualify_firm` Ravinia Capital (raviniacapitalllc.com) → **review**: hq_unverified · 71.9 s
   - classifier: 5,288 in / 2,078 out tokens, 69.1 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Here is one framework developed at a boutique investment bank: | https://www.raviniacapitalllc.com/post/ai-in-restructuring-the-biggest-shift-in-professional-work-since-the-spreadsheet |
| firm_type | yes | They went beyond what we've seen from typical investment banks. | https://www.raviniacapitalllc.com/reviews |
| firm_type | yes | Ravinia Capital sells companies not as-is but as-best. | https://www.raviniacapitalllc.com |
| firm_type | yes | Ravinia Capital Advisory specializes in securing debt and equity for privately owned and sponsor-backed companies | https://www.raviniacapitalllc.com/services |
| sectors | yes | We tackle transactions in all industries. | https://www.raviniacapitalllc.com/about |

   - raw Tavily responses: `tavily/0009-search.json`

5. `qualify_firm` Caber Hill Advisors (caberhill.com) → **qualified** · 73.9 s
   - classifier: 4,960 in / 1,828 out tokens, 70.7 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Chicago, hq_state: IL.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | M&A Experts Serving the Middle Market | https://caberhill.com |
| firm_type | yes | Sell a Business | https://caberhill.com |
| firm_type | yes | he launched Caber Hill in 2014 to solve a problem plaguing millions of business owners: a lack of qualified, experienced advisory firms willing to serve small-  | https://caberhill.com/team/craig-castelli |
| hq | yes | He is a licensed Illinois Business Broker and a Certified Transaction Advisor. | https://caberhill.com/team/craig-castelli |
| hq | yes | He resides in Chicago | https://caberhill.com/team/brian-steffens |
| sectors | yes | While his foremost expertise is healthcare services M&A, since founding Caber Hill he has worked with companies in several dozen sectors. | https://caberhill.com/team/craig-castelli |
| sectors | yes | His industry experience includes: Building Services / Facility Management, Business Services, Manufacturing & Distribution, Industrial, Transportation & Logisti | https://caberhill.com/team/brian-steffens |

   - raw Tavily responses: `tavily/0007-search.json`

_After this turn: qualified 3/3; checked and not returned 2; searches left 13; page reads left 10; qualify calls left 10; tool calls left 31._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 437 | 153 | 7.6 s |
| act | 3 | 0 | 9,337 | 672 | 30.5 s |
| classify_firm | 5 | 0 | 22,949 | 7,634 | 224.0 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 2 | 0 | 2.8 s |
| read_page | 2 | 0 | 0.7 s |
| qualify_firm | 5 | 0 | 234.4 s |

Totals: 114.0 s; 32,723 input and 8,459 output tokens; 0 model calls without token counts; about 9 Tavily credits.
