# Run il-any-3

> **Complete**: 3 of 3 firms found. Stopped because: target_reached. 208.2 s, 14 model calls, 66,498 tokens, 14 tool calls, about 16 Tavily credits.

| Criteria | |
|---|---|
| States | IL |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | il-any-3, 9897a74 |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Dresner Partners | https://dresnerpartners.com | boutique_investment_bank | Chicago, IL | - | 4 of 4 |
| 2 | Caber Hill Advisors | https://caberhill.com | ma_advisory | Chicago, IL | 8-9 | 8 of 12 |
| 3 | Jordan Knauff & Company | https://jordanknauff.com | boutique_investment_bank | Chicago, IL | - | 5 of 6 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Prairie Capital Advisors | prairiecap.com | review | hq_unverified |
| Peakstone Group | peakstonegroup.com | review | hq_unverified |
| Balmoral Advisors | balmoraladvisors.com | review | hq_unverified |
| Third Coast Capital Advisors LLC | thirdcoastcapitaladvisors.com | qualified | ok |
| Colonnade Advisors LLC | coladv.com | rejected | outside_criteria:state:CT |

## Plan

Plan:
1. Search Chicago/Illinois boutique investment bank and M&A advisory rankings/directories.
2. Read 1–2 list pages to collect candidate firm names.
3. Cross-check with press releases naming Illinois advisors if needed.
4. Call qualify_firm on candidates in batches (skip large banks, PE, law/accounting firms).
5. Stop once 3 firms return "qualified", or when searches/reads are exhausted and unlikely to help.

_Planning call: 437 in / 170 out tokens, 6.2 s._

## Steps

### Turn 1 · at 15.0 s · 954 in / 80 out tokens · 7.0 s

> I'll start by searching for Illinois/Chicago boutique investment banks and M&A advisors in directories and rankings.

1. `web_search` "boutique investment banks Chicago Illinois list M&A advisory" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] M&A Advisors 2026: Fees and 56 Boutique Investment Banks
    https://privateequitylist.com/intelligence/m-and-a-advisors
    | BDT & MSD Partners | Chicago | Merchant bank formed in 2023 by merging BDT & Company and MSD Partners; advises and invests alongside family- and founder-led companies. | $100M+ | | Mesirow Financial | Chicago | Employee-owned firm founded in 1937 with investment banking, advisory and private equit
[1] Chicago Boutique Investment Banks | Street Of Walls
    https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/chicago-boutique-investment-banks
    China-America Capital Company, LLC | Chicago, IL Citadel Securities, LLC | Chicago, IL City Capital Advisors | Chicago, IL Cognient Group, LLC | Chicago, IL Colonnade Advisors LLC | Chicago, IL Cook Associates, Inc. | Chicago, IL David A. Noyes & Co | Chicago, IL Davis Capital Corporation | Chicago,
[2] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Backbone Capital Advisors | Studio City, CA | | | Bailey Southwell & Co. | Nashville, TN | | | Baker Pacific | San Francisco, CA | | | Baker Tilly Capital | Philadelphia, PA | | | Baldwin M&A Partners | Seattle, WA | | | Balmoral Advisors | Chicago, IL | | | Bank Street Holdings | Stamford, CT | |
[3] Boutique and Middle-Market Investment Banks Last Updated
    https://mendoza-mbacareers.nd.edu/assets/465448/wsp_boutique_middle_market_investment_banks_vf.pdf
    Columbus, OH League Park Advisors Cleveland, OH Legacy Capital New Orleans, LA Livingstone Partners Chicago, IL LockeBridge Burlington, MA LRG Capital Los Angeles, CA LSH Partners New York, NY M&A Capital Westlake Village, CA Madeira Partners Wayzata, MN Madison Street Capital Austin, TX Marathon Ca
[4] Best M&A Advisors and Investment Banks in Chicago (2026)
    https://saltcreekadvisory.com/articles/best-ma-advisors-chicago-2026
    Salt Creek Advisory sits first for three reasons an owner can check: the founders lead every engagement, the fee is a success fee with no retainer or monthly fee, and the firm represents sellers only. We publish this comparison, and we say so. The remaining firms appear alphabetically. Their order d
[5] Peakstone Group – M&A Advisory | Middle Market Investment Banking
    https://peakstonegroup.com
    #### Testimonials null #### Team null #### Careers ## Contact Us ### Chicago Office – Headquarters 550 West Van Buren Street, Suite 1460 Chicago, IL 60607 Phone: [phone] Ann Arbor, MI Dallas, TX Madison, WI Minneapolis, MN Nashville, TN New York, NY Phoenix, AZ Pittsburgh, PA Sarasota, FL [..
[6] Top Chicago Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/chicago-investment-banks
    Recent Transactions View All - Jan 2026 Advised Confidential Company in its sale to Confidential Company - Dec 2025 Advised Confidential Company in its sale to Confidential Company - Oct 2025 Advi
... (467 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "top middle market investment banks Illinois merger acquisition advisory firms" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] Best M&A Advisors and Investment Banks in Chicago (2026)
    https://saltcreekadvisory.com/articles/best-ma-advisors-chicago-2026
    - Salt Creek Advisory suits Chicago and Midwest owners who want the founders running the process and a seller-only advisor. - Lincoln International fits large international transactions or other complex deals that require institutional resources. - Dresner Partners fits middle-market sellers seeking
[1] M&A, Investment Banking & Advisory in Illinois | SC&H
    https://www.schgroup.com/services/capital/investment-banking-advisory-illinois
    Skip to content # Investment Banking & Advisory | Illinois ## M&A Solutions for Middle Market Businesses in Greater Chicago When you’re preparing for a transaction, you need more than just technical expertise—you need a partner who understands what’s at stake and is committed to delivering the outco
[2] Chicago Investment Bank | M&A, ESOP & Valuation
    https://www.pcecompanies.com/locations/midwest-investment-bank
    ### location # Chicago Investment Bank | M&A, ESOP, Valuation Middle-market expertise for companies nationwide, with a strong focus on the broader Midwest, including Chicago, Milwaukee, Indianapolis, Detroit, Minneapolis–St. Paul, St. Louis and beyond. We advise owners on M&A, ESOPs, capital raises,
[3] Dresner Partners | Investment Banking
    https://www.dresnerpartners.com
    Dresner Partners # Extraordinary client service with a focus on the long term About Us Contact Us ## A World-Class Middle-Market Investment Banking Firm Founded in 1991, Dresner Partners is an award winning investment bank primarily focused on providing sell side mergers and acquisitions (M&A) advis
[4] Top Illinois Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/illinois-investment-banks
    Recent Transactions View All - Jan 2026 Advised Confidential Company in its sale to Confidential Company - Dec 2025 Advised Confidential Company in its sale to Confidential Company - Oct 2025 Advised Confidential Company in its sale to Confidential Company - Sep 2025 Advised Confidential Company in 
[5] Investment Banking & M&A Advisors | Capstone Partners
    https://www.capstonepartners.com
    Capstone Partners provides experienced M&A Advisory Services to middle-market business owners and investors pursuing a sale transaction. We are experienced in generating shareholder wealth, either through a full or partial exit. ### Debt & Equity Capital Advisory Services Our Capital Advisory Servic
[6] Mergers & Acquisitions - CIBC Capital Markets
    https://cibccm.com/en/expertise/global-corporate-investment-banking/mergers-acquisitions
    CIBC World Markets Inc. is a member of the Canadian Investor Protection Fund and the Canadian Investment Regulatory Organization. In the United States, CIBC World Markets Corp. is a member of the Financial Industry Regulatory Authority and the Securities Investor Protection Corporation. CIBC Bank US
[7] Home
   
... (320 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 22.3 s · 2,615 in / 184 out tokens · 5.2 s

> I found several candidates. Now I'll read the Chicago M&A advisor list pages to gather more firm names before qualifying.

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

   - raw Tavily responses: `tavily/0004-extract.json`

2. `read_page` https://saltcreekadvisory.com/articles/best-ma-advisors-chicago-2026 → 26,049 characters (model saw 6,000), stored as `pages/c1cdc38c8977.txt` · 0.3 s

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

   - raw Tavily responses: `tavily/0003-extract.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 37.5 s · 5,528 in / 315 out tokens · 14.8 s

> Now I'll qualify a first batch of promising Illinois-based boutique firms from these lists.

1. `qualify_firm` Dresner Partners (dresnerpartners.com) → **qualified** · 17.7 s
   - classifier: 3,717 in / 1,069 out tokens, 15.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Chicago, hq_state: IL.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Founded in 1991, Dresner Partners is an award winning investment bank primarily focused on providing sell side mergers and acquisitions (M&A) advisory services  | https://www.dresnerpartners.com |
| firm_type | yes | Dresner Partners is an independent private advisory firm without investment research, debt or equity underwriting or equity positions | https://www.dresnerpartners.com |
| hq | yes | Dresner is an award-winning, FINRA-registered middle-market investment bank headquartered in Chicago, with professionals located in New York, Cleveland, San Die | https://www.dresnerpartners.com/news/article.asp?id=26336 |
| sectors | yes | Dresner maintains global skill sets in several industries, including Aerospace and Defense, Agriculture and Construction Equipment, Automotive, Energy, Healthca | https://www.dresnerpartners.com/international |

   - raw Tavily responses: `tavily/0005-search.json`

2. `qualify_firm` Prairie Capital Advisors (prairiecap.com) → **review**: hq_unverified · 31.2 s
   - classifier: 3,213 in / 1,692 out tokens, 29.4 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Oakbrook Terrace, hq_state: IL.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Prairie Capital Advisors, Inc., a leading corporate advisory and investment banking firm | https://www.prairiecap.com/news/prairie-welcomes-david-gaynor-as-managing-director |
| firm_type | yes | Prairie is a leading financial advisory firm specializing in creating and executing ownership transition strategies for middle-market companies nationwide. | https://www.prairiecap.com/news/prairie-welcomes-david-gaynor-as-managing-director |
| hq | **no: not on the pages** | OAKBROOK TERRACE, IL – November 17, 2026 – Prairie Capital Advisors, Inc., ... is pleased to announce the addition of David Gaynor as Managing Director. | - |
| sectors | yes | successfully advised companies and shareholders on over 600 middle-market transactions across a wide variety of industry sectors | https://www.prairiecap.com/team |

   - raw Tavily responses: `tavily/0008-search.json`

3. `qualify_firm` Peakstone Group (peakstonegroup.com) → **review**: hq_unverified · 51.2 s
   - classifier: 6,226 in / 1,200 out tokens, 48.5 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Middle Market Investment Banking | https://peakstonegroup.com/about-us/the-team/jeff-temple-managing-partner |
| firm_type | yes | Peakstone Group – M&A Advisory | https://peakstonegroup.com/about-us/the-team/jeff-temple-managing-partner |
| sectors | yes | + [Aerospace and Defense](https://peakstonegroup.com/industry-focus/aerospace-and-defense/)   + [Business Services](https://peakstonegroup.com/industry-focus/bu | https://peakstonegroup.com/about-us/the-team/jeff-temple-managing-partner |
| sectors | **no: not on the pages** | + [Industrials & Manufacturing](https://peakstonegroup.com/industry-focus/industrials/)   + [Software & Data Services](https://peakstonegroup.com/industry-focus | - |

   - raw Tavily responses: `tavily/0006-search.json`

4. `qualify_firm` Caber Hill Advisors (caberhill.com) → **qualified** · 65.3 s
   - classifier: 4,602 in / 2,835 out tokens, 63.2 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Chicago, hq_state: IL, headcount: 8-9.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | M&A Experts Serving the Middle Market | https://caberhill.com |
| firm_type | yes | Caber Hill Advisors, a leader in advising privately held, middle-market businesses | https://caberhill.com/caber-hill-advisors-appoints-new-director-of-business-development-richard-curry |
| firm_type | yes | a lack of qualified, experienced advisory firms willing to serve small- and middle-market companies | https://caberhill.com/team/craig-castelli |
| hq | **no: not on the pages** | He lives in Chicago’s West Town neighborhood with his wife and two children. | - |
| hq | yes | founding its Chicago office and participating in dozens of M&A and valuation engagements | https://caberhill.com/team/craig-castelli |
| headcount | **no: not on the pages** | has appointed Richard Curry as its newest Director of Business Development | - |
| sectors | **no: not on the pages** | Healthcare | - |
| sectors | **no: not on the pages** | Industrial | - |
| sectors | yes | Facility Services | https://caberhill.com/caber-hill-advisors-appoints-new-director-of-business-development-richard-curry |
| sectors | yes | Business Services | https://caberhill.com |
| sectors | yes | deep knowledge of the dental industry | https://caberhill.com/team |
| sectors | yes | While his foremost expertise is healthcare services M&A, since founding Caber Hill he has worked with companies in several dozen sectors. | https://caberhill.com/team/craig-castelli |

   - raw Tavily responses: `tavily/0007-search.json`

5. `qualify_firm` Balmoral Advisors (balmoraladvisors.com) → **review**: hq_unverified · 96.1 s
   - classifier: 4,909 in / 2,773 out tokens, 92.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null, headcount: 5-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Chris Cerimele is the Founder and Managing Partner of Balmoral Advisors, a boutique investment bank he started in 2014. | https://balmoraladvisors.com/our-people/chris-cerimele |
| firm_type | yes | Balmoral Advisors is an independent investment banking firm providing mergers and acquisitions advisory, capital raising, restructuring, valuation, and strategi | https://balmoraladvisors.com/balmoral-advisors-expands-into-technology-media-telecommunications-with-appointment-of-ulf-angelin-as-managing-director |
| headcount | **no: gives no number** | Chris Cerimele  Managing Partner | https://balmoraladvisors.com/our-people/chris-cerimele |
| headcount | **no: gives no number** | Ulf Angelin  Managing Director | https://balmoraladvisors.com/the-firm/leadership |
| headcount | **no: gives no number** | Arya Abedin  Managing Director | https://balmoraladvisors.com/the-firm/leadership |
| headcount | **no: gives no number** | Dave Kakareka  Managing Director | https://balmoraladvisors.com/the-firm/leadership |
| headcount | **no: gives no number** | Sheel Desai  Vice Presi | https://balmoraladvisors.com/the-firm/leadership |
| sectors | yes | especially in the Building Products, Chemicals and Materials, and Industrials sectors | https://balmoraladvisors.com/our-people/chris-cerimele |
| sectors | yes | focus on expanding the firm’s technology, communications, and digital infrastructure franchise | https://balmoraladvisors.com/balmoral-advisors-expands-into-technology-media-telecommunications-with-appointment-of-ulf-angelin-as-managing-director |

   - raw Tavily responses: `tavily/0009-search.json`

_After this turn: qualified 2/3; checked and not returned 3; searches left 13; page reads left 10; qualify calls left 10; tool calls left 31._

### Turn 4 · at 146.4 s · 6,161 in / 591 out tokens · 12.8 s

> Two firms qualified so far. The "review" results need correct domains or retries, so I'll re-qualify those with alternate domains and add new candidates.

1. `qualify_firm` Peakstone Group (thepeakstonegroup.com) → already_checked: review · 0.0 s

2. `qualify_firm` Balmoral Advisors (balmoraladvisors.com) → already_checked: review · 0.0 s

3. `qualify_firm` Jordan, Knauff & Company (jordanknauff.com) → **qualified** · 20.4 s
   - classifier: 4,302 in / 1,082 out tokens, 18.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Chicago, hq_state: IL.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Jordan Knauff & Company (JKC), a Chicago, Illinois-based middle-market investment bank | https://www.jordanknauff.com/news/mr-c-hutch-greaves-joins-jordan-knauff-company-as-analyst |
| firm_type | yes | to provide the best available investment banking services to Middle-Market companies | https://www.jordanknauff.com/about-us |
| hq | yes | a Chicago, Illinois-based middle-market investment bank | https://www.jordanknauff.com/news/mr-c-hutch-greaves-joins-jordan-knauff-company-as-analyst |
| headcount | **no: gives no number** | JKC's entire professional team have spent their careers in the middle-market | https://www.jordanknauff.com/news/mr-c-hutch-greaves-joins-jordan-knauff-company-as-analyst |
| sectors | yes | energy logistics and distribution, industrial equipment manufacturing, healthcare technology, real estate, and building products industries | https://www.jordanknauff.com/news/mr-c-hutch-greaves-joins-jordan-knauff-company-as-analyst |
| sectors | yes | plastic injection molding, education/career colleges, energy logistics & distribution, building products & services, warehousing & logistics, specialty chemical | https://www.jordanknauff.com/about-us/g-cook-jordan-jr |

   - raw Tavily responses: `tavily/0010-search.json`

4. `qualify_firm` Third Coast Capital Advisors (thirdcoastcapitaladvisors.com) → **qualified** · 37.6 s
   - classifier: 1,403 in / 1,831 out tokens, 33.8 s
   - pages read from the firm's site: 2

Classified as firm_type: ma_advisory, hq_city: Chicago, hq_state: IL.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | We’ve built our business around the unique needs of private equity firms and corporations seeking strategic acquisitions and pursuing buy-and-build strategies. | https://thirdcoastcapitaladvisors.com/industries |
| firm_type | yes | HomeSenior TeamM&A ServicesIndustriesTransactionsRepresentative ClientsNews. | https://thirdcoastcapitaladvisors.com/industries |
| hq | yes | 131 S. Dearborn Street, Suite 2170 \| Chicago, IL 60603 | https://thirdcoastcapitaladvisors.com |
| sectors | yes | Our primary sectors of focus are Business Services and Distribution, serving industrial, commercial, professional and residential markets. | https://thirdcoastcapitaladvisors.com/industries |
| sectors | yes | Food and Consumer - Areas of expertise include home services, distribution, manufacturing and processing | https://thirdcoastcapitaladvisors.com/industries |
| sectors | yes | Manufacturing - Sectors of Expertise include: | https://thirdcoastcapitaladvisors.com/industries |

   - raw Tavily responses: `tavily/0012-search.json`, `tavily/0013-extract.json`

5. `qualify_firm` Colonnade Advisors (colonnadeadvisors.com) → **rejected**: outside_criteria:state:CT · 61.8 s
   - resolve_domain: 688 in / 265 out tokens, 15.6 s
   - classifier: 5,693 in / 1,963 out tokens, 33.5 s
   - pages read from the firm's site: 6
   - colonnadeadvisors.com gave no site; looked up by name: coladv.com

Classified as firm_type: boutique_investment_bank, hq_city: Greenwich, hq_state: CT.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Colonnade Advisors LLC is a leading investment bank focused on the automotive dealership services, business services and financial services industries. | https://coladv.com |
| hq | yes | GREENWICH, CT; CHESTERFIELD, MO – Southfield Capital announced an investment in APC Integrated Services Group | https://coladv.com/colonnade-advises-apc-integrated-services-group-partnership-southfield-capital-partners |
| sectors | yes | We provide proven M&A expertise and extensive industry knowledge in focused sectors to optimize outcomes for our clients. | https://coladv.com |

   - raw Tavily responses: `tavily/0011-search.json`, `tavily/0014-extract.json`, `tavily/0015-search.json`, `tavily/0016-search.json`

_After this turn: qualified 3/3; checked and not returned 4; searches left 13; page reads left 10; qualify calls left 5; tool calls left 26._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 437 | 170 | 6.2 s |
| act | 4 | 0 | 15,258 | 1,170 | 39.9 s |
| classify_firm | 8 | 0 | 34,065 | 14,445 | 335.0 s |
| resolve_domain | 1 | 0 | 688 | 265 | 15.6 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 2 | 0 | 3.5 s |
| read_page | 2 | 0 | 0.7 s |
| qualify_firm | 10 | 0 | 381.3 s |

Totals: 208.2 s; 50,448 input and 16,050 output tokens; 0 model calls without token counts; about 16 Tavily credits.
