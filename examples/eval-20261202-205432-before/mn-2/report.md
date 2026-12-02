# Run mn-2

> **Complete**: 2 of 2 firms found. Stopped because: target_reached. 917.9 s, 10 model calls, 40,990 tokens, 11 tool calls, about 13 Tavily credits.

| Criteria | |
|---|---|
| States | MN |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 2 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | mn-2, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Cherry Tree & Associates | https://cherrytree.com | boutique_investment_bank | Minneapolis, MN | - | 5 of 5 |
| 2 | Quazar, Inc. | https://quazarinc.com | boutique_investment_bank | Minneapolis, MN | - | 5 of 5 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Prestwick Partners | prestwickpartners.net | review | hq_unverified |
| Franklin Partners | franklinpartners.com | review | no_site_content |
| Allison-Williams Company | allison-williams.com | review | no_site_content |
| Hennepin Partners | hennepinpartners.com | review | hq_unverified |

**Tool calls that failed**

| Tool | Input | Domain | Error |
|---|---|---|---|
| read_page | https://www.axial.net/forum/companies/minneapolis-investment-banks | - | ValueError: could not read the page: Failed to fetch url |

## Plan

Plan:
1. Search rankings/directories of Minnesota boutique investment banks and M&A advisors (e.g., "Minneapolis boutique investment bank list", M&A advisor rankings).
2. Read the most promising list/ranking pages to collect firm names.
3. Batch-qualify candidates with known domains.
4. If short, search press releases naming MN-based financial advisors.
5. Stop once 2 firms return "qualified" or search is unlikely to yield more.

_Planning call: 437 in / 1,031 out tokens, 26.9 s._

## Steps

### Turn 1 · at 34.2 s · 954 in / 78 out tokens · 7.2 s

> Starting with two web searches to find Minnesota-based boutique investment banks and M&A advisors.

1. `web_search` "Minnesota boutique investment banks M&A advisory firms Minneapolis list" → 8 results · 1.5 s

<details><summary>Results</summary>

```text
[0] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Forbes Mergers & Acquisitions | Greenwood Village, CO | | | Founders Advisors | Birmingham, AL | | | FourBridges Capital Advisors | Chattanooga, TN | | | Franklin Partners | Minneapolis, MN | | | Fredericks Michael & Co. | New York, NY | | | Frontier Investment Banking Corp. | Leawood, KS | | | Fu
[1] Boutique and Middle-Market Investment Banks Last Updated
    https://mendoza-mbacareers.nd.edu/assets/465448/wsp_boutique_middle_market_investment_banks_vf.pdf
    Jacksonville, FL Allen-Villere Partners Mandeville, LA Alliance - BRG Maumee, OH AllianceOne Enterprises Dallas, TX Allison-Williams Company Minneapolis, MN Allston Advisory Group Louisville, KY Alluence Capital Advisors Chicago, IL Alpina Capital Denver, CO Alta Capital Partners New York, NY Alta M
[2] Cherry Tree | Investment Banking
    https://cherrytree.com
    Cherry Tree & Associates is a Minneapolis-based private investment banking firm with more than four decades of transaction experience. Our primary focus is Sell-Side M&A engagements with middle market companies where ownership wants to either realize their liquidity goals or desires to recapitalize 
[3] Top Minneapolis Investment Banks with Recent Private M&A Activity
    https://www.axial.net/forum/companies/minneapolis-investment-banks
    Explore 11 Minneapolis Investment Banks with recent M&A activity. Axial connects business owners, investors, and M&A advisors around live deals. M&A Advisory
[4] Leading Advisor in Renewables | Ocean Park | Investment Bank
    https://oceanpk.com
    M&A, Capital Raising, & Restructuring Services buildings-option-1 Boutique Investment Bank Ocean Park provides M&A, capital raising, and restructuring services. field-options-1 Leading Advisor in Renewables Executed 40+ transactions since 2006 homepage-banner-3 Recent Deals $20,000,000 Sole Lead Arr
[5] Prestwick Partners | Investment Banking
    https://prestwickpartners.net
    # Sophisticated Representation for High-Quality Companies. ## Senior level service with global reach. Prestwick is a trusted sell-side M&A advisor to entrepreneurs, private equity groups and corporations. ## Industry Focus Provides Perspective. Process Drives Value. Prestwick is a process-oriented f
[6] Home | Piper Sandler
    https://www.pipersandler.com
    Business people standing and talking # A leading investment bank connecting capital with opportunity since 1895 ### No. 2 Advisor in U.S. M&A for announced deals &lt;$2B ### No. 1 Bank M&A advisor by number of deals for the 13th consecutive year\ ### No. 2 Senior underwriter of municipal negotiated 
[7] Home
    https://hl.com
    Mergers and Acquisitions Capital Solutions Board Advisory Services Financial Restructuring Financial and Valuation Advisory Portfolio Valuation and Fund Advisory Transaction Opinions Corporate Valuation Advisory Services Transaction Adviso
... (61 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "top middle market investment banks Minnesota mergers acquisitions advisors" → 8 results · 1.4 s

<details><summary>Results</summary>

```text
[0] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Forbes Mergers & Acquisitions | Greenwood Village, CO | | | Founders Advisors | Birmingham, AL | | | FourBridges Capital Advisors | Chattanooga, TN | | | Franklin Partners | Minneapolis, MN | | | Fredericks Michael & Co. | New York, NY | | | Frontier Investment Banking Corp. | Leawood, KS | | | Fu
[1] Top Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/investment-banks
    Cornerstone Business Services is a investment bank serving the lower middle market of mergers & acquisitions. We’re based in the Midwest but work throughout North America, and are a founding member of the Cornerstone International Alliance. We create value through acquisition searches, company sales
[2] Peakstone Group – M&A Advisory | Middle Market Investment Banking
    https://peakstonegroup.com
    #### Testimonials null #### Team null #### Careers ## Contact Us ### Chicago Office – Headquarters 550 West Van Buren Street, Suite 1460 Chicago, IL 60607 Phone: [phone] Ann Arbor, MI Dallas, TX Madison, WI Minneapolis, MN Nashville, TN New York, NY Phoenix, AZ Pittsburgh, PA Sarasota, FL [..
[3] Angle Advisors | Middle Market Investment Bank | Industrial & Services M&A
    https://www.angleadvisors.com
    Anchor 1 ## Overview of Our Services Angle Advisors M&A Advisory Services ###### Merger & Acquisition Advisory ​​ Comprehensive middle market M&A advisory for mergers, strategic combinations, carve-outs, divestitures, acquisitions, recapitalizations, and joint ventures.​ ​ Learn More: Merger & Acqui
[4] CIBC US Middle Market Investment Banking - We partner in key financial centres around the world to develop customized solutions that enable our clients to access capital, expand their operations and actively invest.
    https://cibcusmmib.com
    Pause Relentless Connected Experienced # Unleashing true value with trusted advice and industry‑leading expertise. CIBC US Middle Market Investment Banking is a Middle Market investment banking firm that advises private companies, private equity funds, and corporations on mergers & acquisitions, pri
[5] AMAA - Alliance Of Merger & Acquisition Advisors
    https://amaaonline.com
    OPPORTUNITY FOR BUSINESS GROWTH The Alliance of M&A Advisors® (The Alliance) is the Premiere International Organization serving the educational and transactional support needs of middle market M&A professionals worldwide. VIEW OUR DIRECTORY INNOVATIVE SOLUTIONS FOR YOUR BUSINESS The Alliance was for
[6] Home | Piper Sandler
    https://www.pipersandler.com
    Business people standing and talking # A leading investment bank connecting capital with opportunity since 1895 ### No. 2 Advisor in U.S. M&A for announced deals &lt;$2B ### No. 1 Bank M&A advisor by number of deals for the 13th consecutive year\ ### No. 2 Senior underwriter of municipal negotiated 
[7] H
... (327 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 45.4 s · 2,487 in / 223 out tokens · 9.6 s

> I have several MN candidates (Cherry Tree, Prestwick, Franklin Partners, Allison-Williams). I'll qualify the two with known domains while reading the Axial Minneapolis list for more names.

1. `read_page` https://www.axial.net/forum/companies/minneapolis-investment-banks → error: ValueError: could not read the page: Failed to fetch url · 0.7 s
   - raw Tavily responses: `tavily/0005-extract.json`

2. `qualify_firm` Cherry Tree & Associates (cherrytree.com) → **qualified** · 24.1 s
   - classifier: 3,485 in / 1,107 out tokens, 19.0 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Minneapolis, hq_state: MN.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | the firm expanded into investment banking in 1996, which has become its primary business line. The firm specializes in serving business owners, financial sponso | https://cherrytree.com/about |
| hq | yes | Cherry Tree, headquartered in Minneapolis, Minnesota, was founded in 1980 | https://cherrytree.com/about |
| sectors | yes | Consumer Products | https://cherrytree.com/services/consumer |
| sectors | yes | Food and Beverage | https://cherrytree.com/services/consumer |
| sectors | yes | E-Commerce & Retail | https://cherrytree.com/services/consumer |

   - raw Tavily responses: `tavily/0003-search.json`

3. `qualify_firm` Prestwick Partners (prestwickpartners.net) → **review**: hq_unverified · 37.7 s
   - classifier: 3,466 in / 2,077 out tokens, 36.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null, headcount: 8-8.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Prestwick has a national practice focused on providing sell-side M&A advisory services to the middle market. | https://prestwickpartners.net/about |
| firm_type | yes | Prestwick initiated this transaction and acted as the exclusive financial advisor to Vintage Air and its private equity owner, Mangrove Equity Partners. Prestwi | https://prestwickpartners.net/transactions |
| sectors | yes | consumer products, business and industrial services, diversified manufacturing, and specialty distribution | https://prestwickpartners.net/team/ingo-schulz |
| sectors | yes | niche manufacturing, technology, capital equipment, business services, industrial, building products, consumer products, food and software | https://prestwickpartners.net/team/mike-groppetti |
| sectors | yes | building products, industrial services, aerospace and defense, automotive aftermarket | https://prestwickpartners.net/team/fritz-richards |

   - raw Tavily responses: `tavily/0004-search.json`

_After this turn: qualified 1/2; checked and not returned 1; searches left 13; page reads left 11; qualify calls left 13; tool calls left 35._

### Turn 3 · at 91.1 s · 2,863 in / 234 out tokens · 8.1 s

> Cherry Tree qualified (1/2). Prestwick is pending HQ verification; I'll qualify two more MN candidates in parallel.

1. `qualify_firm` Franklin Partners (franklinpartners.com) → **review**: no_site_content · 6.7 s
   - raw Tavily responses: `tavily/0006-search.json`, `tavily/0008-extract.json`

2. `qualify_firm` Allison-Williams Company (allison-williams.com) → **review**: no_site_content · 8.3 s
   - raw Tavily responses: `tavily/0007-search.json`, `tavily/0009-extract.json`

_After this turn: qualified 1/2; checked and not returned 3; searches left 13; page reads left 11; qualify calls left 11; tool calls left 33._

### Turn 4 · at 109.8 s · 3,091 in / 311 out tokens · 10.4 s

> I need a second qualified firm. I'll run two new searches for more Minnesota boutique banks.

1. `web_search` ""Minneapolis-based" investment bank served as exclusive financial advisor sell-side M&A" → 8 results · 1.4 s

<details><summary>Results</summary>

```text
[0] Hennepin Partners | LinkedIn
    https://ar.linkedin.com/company/hennepinpartners
    Description: Hennepin Partners is a middle market investment bank that provides M&A advisory services and strategic advice to entrepreneurs, private equity firms, and corporations. Its diverse transaction services include sell-side M&A advisory, corporates divestitures, recapitalizations, take-priva
[1] Kroll’s Industrials Investment Banking Team Advised GradeEight Holdings on Its Sale to Distribution Solutions Group
    https://www.kroll.com/en/transactions/sell-side-advisor-gradeeight-holdings
    Founded in 2002, ShoreView is a Minneapolis-based private equity firm that has raised over $1.8 billion of committed capital across five funds. ShoreView partners with family- and entrepreneur-owned companies across many sectors, including niche manufacturing, value-added distribution, business serv
[2] Investment Banking for the Middle Market
    https://hennepinpartners.com
    # Investment banking services for the middle market. Hennepin Partners is a middle market investment bank that provides M&A advisory services and strategic advice to entrepreneurs, private equity firms, and corporations. ## Why Hennepin Partners? The investment bankers of Hennepin Partners are enthu
[3] Home | Piper Sandler
    https://www.pipersandler.com
    Business people standing and talking # A leading investment bank connecting capital with opportunity since 1895 ### No. 2 Advisor in U.S. M&A for announced deals &lt;$2B ### No. 1 Bank M&A advisor by number of deals for the 13th consecutive year\ ### No. 2 Senior underwriter of municipal negotiated 
[4] Solomon Partners
    https://solomonpartners.com
    Clients hire our bankers to advise on their most important transactions. Our Team ## Our Priority Has Always Been Our Clients We provide strategic, expert advice across M&A, capital advisory and restructurings. With unmatched industry expertise, we develop tailored solutions based on decades of expe
[5] Top Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/investment-banks/6
    Recent Transactions View All - Aug 2023 Advised Advent Home Health in its sale to Intermountain Health - Apr 2023 Advised Medical House Calls with Compassion in its sale to Strategic Acquiror - Apr 2023 Advised Hoover Pharmacy in its sale to CVS - Apr 2023 Advised Serving Spirit Home Care in its sal
[6] Home
    https://hl.com
    ## Services Corporate Finance Mergers and Acquisitions Capital Solutions Board Advisory Services Financial Restructuring Financial and Valuation Advisory Portfolio Valuation and Fund Advisory Transaction Opinions Corporate Valuation Advisory Services Transaction Advisory Services Real Estate Valuati
[7] Stifel
    http://www.stifel.com
    Whether our clients are seeking capital, strategic advice, trade execution, investment ideas, or other institutional services, the Stifel team of professionals brings an intense focus and commit
... (106 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0010-search.json`

2. `web_search` "Twin Cities boutique M&A advisory firm lower middle market investment banking Minnesota" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] Investment Banking + Mergers & Acquisitions | Quazar | Minneapolis
    https://quazarinc.com
    Quazar is a boutique, lower middle market investment bank that specializes in merger and acquisition ("M&A") advisory services. Our firm is dedicated to guiding privately held businesses through the complexities of an M&A process. For over 30 years, our sole focus has been, and continues to be, prov
[1] Lingate Financial Group M&A Advisory & Services
    https://auxocapitaladvisors.com/directory/lingate-financial-group
    Lingate Financial Group is a Minneapolis-area provider of lower-middle-market merger and acquisition advisory services founded in 1945. The firm states that
[2] Investment Banking Jobs | Selby Jennings
    https://www.selbyjennings.com/en-us/jobs/s-investment-banking?page=14
    Investment Banking AssociateLocation: Minneapolis, MN (On-Site) About the OpportunityOur client is a premier middle-market investment bank specializing in mergers and acquisitions, strategic advisory, and capital raising within the healthcare industry. The firm partners with healthcare services, hea
[3] Investment Banking & M&A Advisors | Capstone Partners
    https://www.capstonepartners.com
    Capstone Partners provides experienced M&A Advisory Services to middle-market business owners and investors pursuing a sale transaction. We are experienced in generating shareholder wealth, either through a full or partial exit. ### Debt & Equity Capital Advisory Services Our Capital Advisory Servic
[4] Top Minnesota M&A Advisory Firms with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/minnesota-m-a-advisory-firms
    Recent Transactions View All - May 2025 Advised Atticus Administration, LLC in its sale to Confidential Company - Mar 2024 Advised SWA Inc in its sale to Structures Wood Care - Jul 2023 Advised Ryan Electric in its sale to NEO Electrical Solutions - Jul 2023 Advised J&L Electrical Service in its sal
[5] Choosing an M&A Advisor in Minneapolis: What Sellers Should ...
    https://iconic.co/blog/m-a-advisor-minneapolis-st-paul
    For a Twin Cities owner, choosing the right m&a advisor Minneapolis sellers can trust matters less because of local prestige and more because of fit: your deal
[6] Home | Piper Sandler
    https://www.pipersandler.com
    Business people standing and talking # A leading investment bank connecting capital with opportunity since 1895 ### No. 2 Advisor in U.S. M&A for announced deals &lt;$2B ### No. 1 Bank M&A advisor by number of deals for the 13th consecutive year\ ### No. 2 Senior underwriter of municipal negotiated 
[7] Home
    https://hl.com
    ## Services Corporate Finance Mergers and Acquisitions Capital Solutions Board Advisory Services Financial Restructuring Financial and Valuation Advisory Portfolio Valuation and Fund Advisory Transaction Opinions Corporate Valuation Advisory Services Transaction Advisory Services Real Estate Valuati
```

</details>

   - raw Tavily responses: `tavily/0011-search.json`

_After this turn: qualified 1/2; checked and not returned 3; searches left 11; page reads left 11; qualify calls left 11; tool calls left 31._

### Turn 5 · at 119.1 s · 4,543 in / 73 out tokens · 7.6 s

> Hennepin Partners and Quazar are new MN boutique candidates; I'll qualify both now.

1. `qualify_firm` Quazar Investment Banking (quazarinc.com) → **qualified** · 15.8 s
   - classifier: 4,975 in / 1,015 out tokens, 11.9 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Minneapolis, hq_state: MN.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | is a Minneapolis-based Investment Bank founded in 1990 | https://quazarinc.com/nassau-foods |
| firm_type | yes | Quazar provides both sell-side and buy-side advisory services to companies in the lower middle and middle-market. | https://quazarinc.com/nassau-foods |
| hq | yes | 505 US Hwy 169Suite 595Minneapolis, MN 55441 | http://quazarinc.com/contact |
| sectors | yes | manufacturing, distribution, business services, technology, and consumer | https://quazarinc.com/nassau-foods |
| sectors | yes | Manufacturing, Distribution, Software, Technology, Financial Services, Construction, Agriculture, and Business Services | https://quazarinc.com/felling-trailers |

   - raw Tavily responses: `tavily/0013-search.json`

2. `qualify_firm` Hennepin Partners (hennepinpartners.com) → **review**: hq_unverified · 798.9 s
   - classifier: 4,523 in / 4,017 out tokens, 795.6 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: null, hq_state: null.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | We have advised middle market companies worldwide, completing hundreds of transactions involving strategic and financial clients and counterparties. | https://hennepinpartners.com/team |
| firm_type | yes | Hennepin Partners acted as Valley Minerals' exclusive financial advisor | https://hennepinpartners.com/news/press-releases/hennepin-partners-advises-valley-minerals-on-its-acquisition-by-mississippi-lime-company |
| firm_type | yes | Hennepin Partners was the lead financial advisor to Barr GeoSpatial | https://hennepinpartners.com/news/press-releases/hennepin-advises-barr-geospatial-solutionson-its-sale-to-pnc-riverarch |
| firm_type | yes | 30+ years of investment banking | https://hennepinpartners.com/team |
| sectors | yes | Industrial products | https://hennepinpartners.com/team |
| sectors | **no** | Healthcare | - |
| sectors | yes | Software/SaaS | https://hennepinpartners.com/team |
| sectors | yes | Technology-enabled services | https://hennepinpartners.com/team |

   - raw Tavily responses: `tavily/0012-search.json`

_After this turn: qualified 2/2; checked and not returned 4; searches left 11; page reads left 11; qualify calls left 9; tool calls left 29._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 437 | 1,031 | 26.9 s |
| act | 5 | 0 | 13,938 | 919 | 42.9 s |
| classify_firm | 4 | 0 | 16,449 | 8,216 | 862.7 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 4 | 0 | 5.9 s |
| read_page | 1 | 1 | 0.7 s |
| qualify_firm | 6 | 0 | 891.4 s |

Totals: 917.9 s; 30,824 input and 10,166 output tokens; 0 model calls without token counts; about 13 Tavily credits.
