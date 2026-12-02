# Run oh-industrials-3

> **Complete**: 3 of 3 firms found. Stopped because: target_reached. 874.0 s, 11 model calls, 53,664 tokens, 10 tool calls, about 10 Tavily credits.

| Criteria | |
|---|---|
| States | OH |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | industrial manufacturing |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | oh-industrials-3, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Carleton McKenna & Co | https://carletonmckenna.com | boutique_investment_bank | Cleveland, OH | 6-7 | 3 of 4 |
| 2 | MelCap Partners, LLC | https://melcap.com | boutique_investment_bank | Wadsworth, OH | - | 5 of 5 |
| 3 | Copper Run | https://copperruncap.com | boutique_investment_bank | Columbus, OH | - | 5 of 5 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| BellMark Partners, LLC | bellmarkpartners.com | rejected | outside_criteria:state:MA |
| Parkland Capital Partners | parklandcp.com | rejected | outside_criteria:state:TX |
| ArkMalibu | arkmalibu.com | qualified | ok |

**Tool calls that failed**

| Tool | Input | Domain | Error |
|---|---|---|---|
| qualify_firm | MelCap Partners | melcap.com | parse failed: 1 validation error for FirmProfile |

## Plan

Plan:
1. Search directories/rankings of Ohio boutique investment banks and M&A advisors.
2. Search for industrial manufacturing M&A advisory firms headquartered in Ohio (Cleveland, Cincinnati, Columbus).
3. Search press releases naming Ohio firms as financial advisors in manufacturing deals.
4. Qualify promising candidates with qualify_firm (batch calls).
5. Stop once 3 firms return "qualified" or further searching seems unproductive.

_Planning call: 441 in / 163 out tokens, 5.3 s._

## Steps

### Turn 1 · at 12.6 s · 951 in / 80 out tokens · 7.2 s

> I'll start by searching for Ohio-based boutique investment banks and M&A advisors with industrial manufacturing focus.

1. `web_search` "boutique investment bank Ohio industrial manufacturing M&A advisory" → 8 results · 2.4 s

<details><summary>Results</summary>

```text
[0] Industrials & Manufacturing M&A advisors and investment banks (239 firms) | Advisor1
    https://www.advisor1.com/industries/industrials-and-manufacturing
    Automotive · Energy & Power +5 - Boutique investment bank ### MelCap Partners Cleveland, OH Business Services · Consumer & Retail +4 - M&A advisor ### Mercer Capital Headquarters not stated Business Services · Construction & Building Products +16 - Boutique investment bank ### Merrimack Group Nashua
[1] Industrials M&A - Boston, MA & Cleveland, OH Middle Market Investment Bank | BellMark Partners
    https://www.bellmarkpartners.com/m-and-a-industries/industrials-mergers-and-acquisitions
    Market leaders, niche manufacturers and technology-enabled industrial businesses all rely on our experience and knowledge of sector trends for objective, strategic advice and focused execution. Our experience and relationships have enabled us to deliver successful outcomes for clients across a wide 
[2] League Park Advisors Investment Banking & M&A Advisory
    https://auxocapitaladvisors.com/directory/league-park-advisors
    # League Park Advisors League Park Advisors describes itself as a boutique investment banking firm based in Cleveland, Ohio. Its stated services include sell-side, buy-side, and divestiture advisory, equity and debt advising, growth capital raising, restructuring, and outsourced corporate developmen
[3] 10 Best M&A Advisors in Cleveland for $5M-$300M Deals (2026) — Peony
    https://www.peony.ink/blog/best-ma-advisors-cleveland
    MelCap Partners, founded in 2000 by Albert D. Melchiorre and based in Wadsworth (Medina County, in the Akron-Cleveland corridor), is a lower-middle-market generalist (FINRA-registered through broker-dealer M&A Securities Group) covering industrials and manufacturing, distribution, business services,
[4] TMT - Cleveland M&A Middle Market Investment Bank - MelCap Partners
    https://melcap.com/transactions/tmt
    M&A Atlas #### M&A Atlas Awards, 2026 USA Boutique Investment Banking Firm of the Year Read More The M&A Advisor Industrials Deal of the Year 2026 #### The M&A Advisor, 2026 Industrials Deal of the Year, 20th Annual Turnaround Awards [...] The M&A Advisor announced the winners of the 13th Annual Int
[5] Manufacturing & Industrials M&A Advisory & Investment Banking | InvestmentBank.com
    https://investmentbank.com/manufacturing-industrials
    ## How We Support Manufacturing Companies ### Sell-Side M&A Advisory We represent business owners through the sale of their companies, managing the full process from valuation through close with a focus on maximizing shareholder value. ### Buy-Side Representation For private equity firms, family off
[6] Top Manufacturing Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/manufacturing-investment-banks
    EBB Group is a national boutique investment banking firm that provides select financial advisory services exclusively to middle-market companies with
... (593 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "Cleveland investment bank M&A advisor manufacturing mid-market" → 8 results · 2.4 s

<details><summary>Results</summary>

```text
[0] Cleveland M&A Middle Market Investment Bank - MelCap Partners
    https://melcap.com
    MelCap Partners team is proud to be recognized for Industrials Deal of the Year at the 20th Annual Turnaround Awards! The M&A Advisor selected MelCap from hundreds of entries evaluated by an independent panel of industry experts for the receivership sale of Reuther Molding and Manufacturing. We’d li
[1] 10 Best M&A Advisors in Cleveland for $5M-$300M Deals (2026) — Peony
    https://www.peony.ink/blog/best-ma-advisors-cleveland
    | Citizens M&A Advisory | (Western Reserve absorbed 2017) | Cleveland | $25M-$500M EV | Mid-market sell-side + buy-side; industrials, services | | MelCap Partners | 2000 | Wadsworth (Medina County) | $5M-$100M EV | LMM generalist — industrials, distribution, business services | | Carleton McKenna & 
[2] Cleveland Investment Bank for Middle Market Sellers | CM&Co
    https://www.carletonmckenna.com/cleveland-investment-bank.html
    Sell Your Company Construction & Infrastructure M&A Engineering & Architecture Firms Manufacturing M&A Precision Machining & Tooling Engineered Industrial Products Specialty Chemicals & Materials B2B Services M&A Consumer & Food M&A Infrastructure Services Electrical Contracting M&A Specialist Pract
[3] Industrials M&A - Boston, MA & Cleveland, OH Middle Market Investment Bank | BellMark Partners
    https://www.bellmarkpartners.com/m-and-a-industries/industrials-mergers-and-acquisitions
    Market leaders, niche manufacturers and technology-enabled industrial businesses all rely on our experience and knowledge of sector trends for objective, strategic advice and focused execution. Our experience and relationships have enabled us to deliver successful outcomes for clients across a wide 
[4] M&A Advisors Database | Papermark
    https://www.papermark.com/ma-advisors
    | 30 | Brown Gibbons LangMiddle market investment bank providing M&A and capital markets advisory | Automotive | Not published | Industrials, automotive and mobility, capital markets | Cleveland, Ohio, with offices across the United States | | 31 | Dave Cantin GroupProvides buy-side and sell-side re
[5] BellMark Partners Investment Banking & M&A Advisory
    https://auxocapitaladvisors.com/directory/bellmark-partners
    # BellMark Partners BellMark Partners, LLC is an independent investment bank providing M&A advisory and investment banking services to middle-market companies. The firm states that it was founded in 2009 and has offices in Boston and Cleveland. ## What stands out about BellMark Partners [...] BellMa
[6] Investment Banking & M&A Advisors | Capstone Partners
    https://www.capstonepartners.com
    Our capabilities have been specifically built to assist middle market corporations through each stage of the company’s lifecycle. Whether you need financial or operational help, seek growth financing, or look to pursue an M&A transaction, we will harness our collective expertise and put together a c
[7] Top Cleveland Investmen
... (418 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 22.3 s · 2,625 in / 278 out tokens · 7.1 s

> Good candidates found: MelCap Partners, BellMark Partners, Carleton McKenna. Let me qualify these and search for more Ohio firms.

1. `web_search` "Cincinnati Columbus Ohio M&A advisory firm manufacturing investment banking boutique" → 8 results · 2.2 s

<details><summary>Results</summary>

```text
[0] 10 Best M&A Advisors in Cleveland for $5M-$300M Deals (2026) — Peony
    https://www.peony.ink/blog/best-ma-advisors-cleveland
    - Best M&A Advisors in Columbus — the other major Ohio metro, where the capital arrived (Intel, $15B+ of data centers) before the homegrown bankers did, and where KeyBanc and Brown Gibbons Lang cover deals from Cleveland - Best M&A Advisors in Cincinnati — southern Ohio's consumer-brand "Brand Town,
[1] Middle Market Investment Bank | Copper Run
    https://copperruncap.com
    ## Contact Us For comprehensive M&A advisory services and expert guidance, Copper Run can help you navigate your transactions with confidence and expertise. Contact Us []( [phone] • [email] COLUMBUS | CLEVELAND | CINCINNATI []( Privacy Policy [...] Copper Run has extensive experie
[2] M&A Advisory Firm for Middle Market Companies | Parkland
    https://parklandcp.com
    Additional Sector Coverage HVAC Plumbing Electrical Construction Facilities Management Engineering Services Energy Infrastructure Manufacturing View All Industries Why Parkland ## Investment Banking Execution. Boutique-Level Attention. We’re not business brokers. We run institutional-quality M&A pro
[3] Top Ohio Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/ohio-investment-banks
    Recent Transactions View All - Jun 2025 Advised Confidential Company in its sale to Confidential Buyer - Nov 2020 Assisted Dyenomite Apparel in securing debt financing from SPECTRUM Commercial Services Company, L.L.C - Sep 2020 Invested in The Lake Nona Performance Club - Oct 2019 Advised VedaMed on
[4] Investment Banking & M&A Advisors | Capstone Partners
    https://www.capstonepartners.com
    Our capabilities have been specifically built to assist middle market corporations through each stage of the company’s lifecycle. Whether you need financial or operational help, seek growth financing, or look to pursue an M&A transaction, we will harness our collective expertise and put together a c
[5] Home - ArkMalibu
    https://arkmalibu.com
    Considering a sale of your company, but not sure where to start? Schedule a free consultation with us to learn about company valuations and how to best prepare to maximize value. Meet Our Team Schedule Consultation ## Our Clients Serving clients nationwide from our headquarters in Cincinnati and add
[6] Trusted M&A and ESOP Advisory Firm for Middle-Market Businesses
    https://www.prairiecap.com
    news ## Who We Are Prairie Capital Advisors is a leading financial advisory firm specializing in creating and executing ownership transition strategies for middle-market companies nationwide. Investment Banking Prairie brings sound advice and focused strategies to help our clients monetize or grow t
[7] Home | Piper Sandler
    https://www.pipersandler.com
    Business people standing and talking # A leading investment bank connecting capital with opportunity since 1895 ### No. 2 Advisor in U.S. M&A for annou
... (148 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0006-search.json`

2. `qualify_firm` MelCap Partners (melcap.com) → **error**: parse failed: 1 validation error for FirmProfile · 30.6 s
   - classifier: 4,926 in / 1,642 out tokens, 28.4 s (failed)
   - pages read from the firm's site: 6
   - raw Tavily responses: `tavily/0003-search.json`

3. `qualify_firm` BellMark Partners (bellmarkpartners.com) → **rejected**: outside_criteria:state:MA · 43.4 s
   - classifier: 4,362 in / 816 out tokens, 39.9 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Boston, hq_state: MA.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | BellMark Partners, LLC is an independent investment bank that provides M&A advisory and investment banking services to middle market companies in the services,  | https://www.bellmarkpartners.com/transaction/t3-advisors-deal-announcement |
| hq | yes | 75 Central Street, 2nd Floor, Boston, MA 02109 | https://www.bellmarkpartners.com/about/team/david-evatz |
| sectors | yes | services, consumer, industrials and healthcare industries | https://www.bellmarkpartners.com/transaction/t3-advisors-deal-announcement |

   - raw Tavily responses: `tavily/0004-search.json`

4. `qualify_firm` Carleton McKenna & Co (carletonmckenna.com) → **qualified** · 226.1 s
   - classifier: 4,811 in / 2,271 out tokens, 222.9 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Cleveland, hq_state: OH, headcount: 6-7.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Founded in 2001, Carleton McKenna & Co is a Cleveland-based independent investment bank. | https://www.carletonmckenna.com/about.html |
| hq | yes | Cleveland-based independent investment bank | https://www.carletonmckenna.com/about.html |
| headcount | **no** | ### Paul H. Carleton ### Christopher J. McKenna ### Nora T. Mahoney ### Chuck G. Fenske ### Alexis M. Becker ### E.M. (Mike) de Windt, Jr. | - |
| sectors | yes | Four core sectors: Business-to-Business Services, Construction, Specialty Manufacturing & Industrials, and Consumer. | https://www.carletonmckenna.com/about.html |

   - raw Tavily responses: `tavily/0005-search.json`

_After this turn: qualified 1/3; checked and not returned 1; searches left 12; page reads left 12; qualify calls left 12; tool calls left 34._

### Turn 3 · at 259.4 s · 3,742 in / 206 out tokens · 11.0 s

> Carleton McKenna is qualified. Retrying MelCap and checking new Ohio candidates: Copper Run, Parkland, ArkMalibu.

1. `qualify_firm` MelCap Partners (melcap.com) → **qualified** · 33.1 s
   - classifier: 4,926 in / 1,701 out tokens, 31.9 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Wadsworth, hq_state: OH.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | MelCap Partners is a leading middle market investment bank with a proud history of exceeding our clients’ goals and objectives. Explore our exceptional M&A advi | https://melcap.com |
| firm_type | yes | M&A Atlas Awards, 2026 USA Boutique Investment Banking Firm of the Year | https://melcap.com/who-we-are/team/daniel-m-bowman |
| firm_type | yes | he began to write the business plan for MelCap Partners | https://melcap.com/news-and-insight/articles/relationships-first-reflecting-on-the-first-25-years-of-melcap-partners |
| hq | yes | President Location: 5021 Ridge Road, Wadsworth, OH 44281 | https://melcap.com/careers/investment-banking-associate-senior-associate |
| hq | yes | Cleveland M&A Middle Market Investment Bank - MelCap Partners | https://melcap.com/who-we-are/team/karen-r-pacholewski |

   - raw Tavily responses: `tavily/0007-search.json`

2. `qualify_firm` Parkland (parklandcp.com) → **rejected**: outside_criteria:state:TX · 64.2 s
   - classifier: 4,371 in / 1,834 out tokens, 62.3 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Dallas, hq_state: TX, headcount: 2-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Parkland Capital Partners is a lower middle market M&A advisory firm headquartered in Dallas, Texas. | https://parklandcp.com/about-us |
| hq | yes | Headquartered in Dallas, Parkland Capital Partners delivers institutional-quality M&A advisory to founder-owned and privately held businesses across the United  | https://parklandcp.com/locations |
| sectors | yes | with deep specialization in property management, real estate services, home services, and infrastructure | https://parklandcp.com/about-us |
| sectors | yes | We concentrate our practice in sectors we know deeply: property management, business services, energy, infrastructure, and industrials. | https://parklandcp.com/company/mission-values |

   - raw Tavily responses: `tavily/0009-search.json`

3. `qualify_firm` Copper Run (copperruncap.com) → **qualified** · 269.1 s
   - classifier: 4,828 in / 1,428 out tokens, 266.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Columbus, hq_state: OH.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Middle Market Investment Banking \| Buy-Side \| Sell-Side \| Strategic Advisory Services | https://copperruncap.com |
| firm_type | yes | Copper Run offers trusted merger and acquisition advisory services to private equity firms, sponsor-backed companies, and middle market businesses. Our speciali | https://copperruncap.com |
| hq | yes | Copper Run currently has offices in Columbus, Cincinnati, and Cleveland, Ohio, serving clients throughout the United States. | https://copperruncap.com/careers |
| sectors | yes | Business Services Consumer Healthcare Industrials Natural Resources Technology | https://copperruncap.com/industries |
| firm_type | yes | Our merger and acquisition advisors seamlessly deliver buy-side, sell-side, and strategic advisory services to multiple industries. | https://copperruncap.com/industries |

   - raw Tavily responses: `tavily/0008-search.json`

4. `qualify_firm` ArkMalibu (arkmalibu.com) → **qualified** · 614.6 s
   - classifier: 3,669 in / 3,593 out tokens, 612.8 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Cincinnati, hq_state: OH, headcount: 21-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Sell-Side M&A Advisors for Business Owners | https://arkmalibu.com |
| firm_type | yes | working exclusively for sellers to minimize conflicts of interest and ensure our advice aligns with your interests alone | https://arkmalibu.com |
| hq | yes | Serving clients nationwide from our headquarters in Cincinnati and additional locations in New England. | https://arkmalibu.com/contact |
| hq | yes | Luke Kubasek is a Business Development professional at ArkMalibu, headquartered in Cincinnati. | https://arkmalibu.com/team-member |
| headcount | yes | Michael Linger is a Partner and Managing Director at ArkMalibu, where he focuses on leading middle market company owners through the sell-side M&A transaction p | https://arkmalibu.com/team-member/page/3 |
| headcount | yes | Josh Newman is an Associate at ArkMalibu whose variety of experiences drive him to support senior bankers and clients throughout the M&A transaction process. | https://arkmalibu.com/team-member/page/3 |
| sectors | yes | advised on transactions representing more than $1.4 billion in enterprise value across electrical distribution, industrial services, defense, staffing, technolo | https://arkmalibu.com/team-member/chris-robichaud |

   - raw Tavily responses: `tavily/0010-search.json`

_After this turn: qualified 3/3; checked and not returned 2; searches left 12; page reads left 12; qualify calls left 8; tool calls left 30._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 441 | 163 | 5.3 s |
| act | 3 | 0 | 7,318 | 564 | 25.3 s |
| classify_firm | 7 | 1 | 31,893 | 13,285 | 1265.0 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 3 | 0 | 7.0 s |
| qualify_firm | 7 | 1 | 1281.2 s |

Totals: 874.0 s; 39,652 input and 14,012 output tokens; 0 model calls without token counts; about 10 Tavily credits.
