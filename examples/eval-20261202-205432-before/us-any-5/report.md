# Run us-any-5

> **Complete**: 5 of 5 firms found. Stopped because: target_reached. 593.8 s, 16 model calls, 90,143 tokens, 18 tool calls, about 20 Tavily credits.

| Criteria | |
|---|---|
| States | any |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 5 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | us-any-5, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | FOCUS Investment Banking | https://focusbankers.com | boutique_investment_bank | Atlanta, GA | 45-100 | 5 of 6 |
| 2 | AGC Partners | https://agcpartners.com | boutique_investment_bank | Boston, MA | 70-70 | 6 of 6 |
| 3 | Berkery Noyes | https://berkerynoyes.com | boutique_investment_bank | New York, NY | 31-? | 4 of 4 |
| 4 | DeSilva+Phillips (Oaklins DeSilva+Phillips) | https://desilvaphillips.com | boutique_investment_bank | New York, NY | - | 4 of 4 |
| 5 | Versailles Group, Ltd. | https://versaillesgroup.com | boutique_investment_bank | Boston, MA | - | 3 of 3 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Marlin & Associates | marlinllc.com | review | no_site_content |
| Software Equity Group (SEG) | softwareequity.com | review | hq_unverified |
| Capstone Partners | capstonepartners.com | rejected | type:bulge_bracket_or_large_bank |
| Union Square Advisors | unionsq.com | review | no_site_content |
| iMerge Advisors | imergeadvisors.com | review | hq_unverified |
| Auctus Capital Partners | auctuscapitalpartners.com | rejected | type:private_equity_or_vc |
| Young America Capital (YAC) | yacapital.com | qualified | ok |

## Plan

Plan:
1. Search rankings/directories of boutique investment banks and middle-market M&A advisors (2–3 varied queries).
2. Read one or two list pages to collect candidate firm names.
3. Search press releases naming boutique advisors on deals for extra candidates if needed.
4. Run qualify_firm on candidates in small batches, skipping obvious large banks.
5. Continue searching/qualifying until 5 firms return "qualified" or the tool budget runs out.

_Planning call: 436 in / 239 out tokens, 6.4 s._

## Steps

### Turn 1 · at 14.5 s · 954 in / 84 out tokens · 8.0 s

> I'll start by searching for rankings and directories of boutique investment banks and M&A advisors to gather candidate firm names.

1. `web_search` "best M&A advisory firms 2024 ranking US" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] Top M&A advisory firms in the US
    https://firstpagesage.com/business/the-top-ma-advisory-firms-in-the-us
    | | | | | | | --- --- --- | | Firm | EBITDA Range | Total Annual Deals (Estimated) | Principal Experience Score | Notable Rankings (2023-2024) | Specialty | | 1 | Goldman Sachs | $50M+ | 150+ | 5.0 | #1 WSJ Global M&A Advisor Ranking | M&A advisory for large private enterprises & public companies, i
[1] Bloomberg Law 2024 League Tables Reveal Top 20 M&A Law Firms
    https://pro.bloomberglaw.com/insights/company-news/bloomberg-law-2024-league-tables-reveal-top-20-ma-law-firms
    ARLINGTON, VA — Today, Bloomberg Law published league tables for 2024, finding that Kirkland & Ellis retained its crown as Big Law’s top mergers and acquisitions adviser, guiding global deals worth about $427 billion. Kirkland topped rivals Latham & Watkins ($367 billion), Skadden Arps Slate Meagher
[2] Global and Regional M&A Rankings 2024
    https://www.pwc.com/ee/en/insights/assets/Global-and-Regional-MA-Rankings-2024.pdf
    M&A Rankings 2024 Americas Advisory Rankings US rankings by value US rankings by deal count Ranking 2024 2023 Ranking [phone] 2023 Company Name Value (USDm) Deal Count % Value Change Value (USDm) 2024 2023 Company Name Value (USDm) Deal Count Count Change Deal Count 1 1 Goldman Sachs & Co 786
[3] McGuireWoods Ranks Among Leading Law Firms for U.S. M&A Deals in 2024 - McGuireWoods
    https://www.mcguirewoods.com/news/press-releases/2025/2/mcguirewoods-ranks-among-leading-law-firms-for-u-s-ma-deals-in-2024
    McGuireWoods News Banner 2600x660 1 # McGuireWoods Ranks Among Leading Law Firms for U.S. M&A Deals in 2024 McGuireWoods ranked among the leading law firms for advising clients in M&A transactions in 2024, once again earning high ratings for U.S. and global M&A deals in year-end league tables publis
[4] The Top 25 M&A Consultants and Leaders of 2024 - The Consulting Report
    https://www.theconsultingreport.com/the-top-25-ma-consultants-and-leaders-of-2024
    Phil Isom leads KPMG’s Global M&A practice and the US Capital Advisory practice. As Global Head of M&A, Isom leads over 2,500 investment banking professionals working in over 80 countries around the world. KPMG Corporate Finance’s Global M&A platform has been ranked as the top middle market global a
[5] M&A Advisory | No. 1 Ranked | Houlihan Lokey
    https://hl.com/services/corporate-finance/mergers-and-acquisitions
    | Source: LSEG. Excludes accounting firms and brokers. | | ---| | ADVISOR | DEALS | | Houlihan Lokey | 458 | | Goldman Sachs | 441 | | Rothschild | 400 | | JP Morgan | 364 | | Morgan Stanley | 357 | Excludes accounting firms and brokers. ## Industry Coverage Our global industry coverage model brings
[6] Best M&A Advisory Firms 2026 | BD Emerson
    https://www.bdemerson.com/article/best-m-a-advisory-firms
    Houlihan Lokey has ranked as the most active M&A advisor by deal count for years, built on mid-market volume. Alongside it sit William Blair, Bair
... (581 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

2. `web_search` "top boutique investment banks middle market M&A advisory firms list" → 8 results · 2.0 s

<details><summary>Results</summary>

```text
[0] List of Middle Market Investment Banks - 10X EBITDA
    https://www.10xebitda.com/list-of-middle-market-investment-banks
    BDT & Company – a firm that does middle market M&A advisory and PE investing Berkery, Noyes & Co. Cantor Fitzgerald Citizens Financial Group – includes JMP Group Cowen Inc. DA Davidson FOCUS Investment Banking FT Partners Harris William & Co. Houlihan Lokey Imperial Capital Janney Montgomery Scott J
[1] Best Boutique M&A Advisory Firms 2026 | 733Park
    https://www.733park.com/guides/best-boutique-ma-advisory-firms
    Capstone Partners is a middle-market investment bank with broad industry coverage, including fintech and technology practices, and a long middle-market track record. Best for: companies that want a generalist middle-market bank with sector teams. ### 7. AGC Partners AGC Partners is a tech-focused in
[2] List of Middle-Market Investment Banks | Firm Examples
    https://www.wallstreetprep.com/knowledge/regional-investment-banks-list
    ## China Investment Banks Vermillion Partners China M&A Advisory – Boutique Guosen Partners China Investment Bank – Boutique China International Capital Corporation China Investment Bank CITIC Securities International China Investment Bank ## Japan Investment Banks [...] Mizuho Financial Group Globa
[3] Middle Market Investment Banks | PRIME exits
    https://www.pexits.com/post/top-middle-market-investment-banks
    William Blair is often considered a top-tier boutique investment bank with a firm grip on the middle market. They have a particularly strong reputation in M&A, equity capital markets, and private equity advisory. Their specialized approach allows them to provide highly tailored and effective advice 
[4] Top Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/investment-banks
    Gratia Equity Partners is a boutique investment banking, private equity, and M&A advisory firm based in Frisco, TX. Our four verticals of interest are lower-middle market operating businesses, private aviation, oil and gas, and real estate development. We take great care to align ourselves strategic
[5] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    For example, Robey Warshaw has fewer than 20 employees, but it has advised on M&A deals worth tens of billions of dollars, including Comcast’s acquisition of Sky. This explains why you sometimes see these firms on the league tables, comparing favorably with BB and EB banks in terms of deal values: E
[6] Investment Banks in NYC: 18 Firms by Tier | Articuler
    https://www.articuler.ai/resources/guides/investment-banks-in-nyc
    - Bulge bracket (5): JPMorgan Chase, Goldman Sachs, Morgan Stanley, Citi and Bank of America. All have their headquarters or executive offices in Manhattan. - Elite boutiques (6): Evercore, Lazard, PJT Partners, Centerview Partners, Moelis & Company and Perella Weinberg Partners.
... (475 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

_After this turn: qualified 0/5; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 22.8 s · 2,850 in / 179 out tokens · 6.2 s

> I found some candidate names (FOCUS Investment Banking, AGC Partners, Capstone Partners). Let me read the directory pages to gather more candidates.

1. `read_page` https://www.10xebitda.com/list-of-middle-market-investment-banks → 4,750 characters (model saw 4,750), stored as `pages/148a60a2ff96.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
Here’s a list of middle market investment banks.

The following list only includes the leading middle market investment banks. The US has hundreds, if not thousands, of independent M&A advisory firms serving the middle market. Same thing goes for Europe. Same thing goes for ANZ. We can’t practically list out all of them, so only listing the market leaders.

## **American Middle Market Investment Banks**

Auctus Capital Partners

BDT & Company – a firm that does middle market M&A advisory and PE investing

Berkery, Noyes & Co.

Cantor Fitzgerald

Citizens Financial Group – includes JMP Group

Cowen Inc.

DA Davidson

FOCUS Investment Banking

FT Partners

Harris William & Co.

Houlihan Lokey

Imperial Capital

Janney Montgomery Scott

Jefferies

Johnson Rice & Company

Ladenburg Thalmann & Co.

Lazard Middle Market

Lincoln International

Livingstone Partners

McColl Partners

Miller Buckfire

Montgomery & Co.

Morgan Keegan

Needham & Co.

Northland Securities

Oaklins DeSilva+Phillips

Oppenheimer & Co.

Piper Jaffray

Raymond James

Robert W. Baird & Co.

ROTH Capital Partners

Rothschild – Rothschild is middle market in the US, but elite boutique in Europe.

Sagent Advisors

Sandler O’Neill

Stephens Inc.

Stifel

Thomas Weisel Partners

Truist Securities

Tudor, Pickering, Holt & Co.

Union Square Advisors

Wedbush Securities

William Blair

WR Hambrecht

## **Canadian Middle Market Investment Banks**

Agentis Capital

ATB Capital Markets

Beacon Securities

Blair Franklin

Bloom Burton

Canaccord Genuity

Capital Canada Limited

CCC Investment Banking

Cormark Securities

Echelon Capital Markets

Eight Capital

Evans & Evans

Firepower Capital

Geneva Canada

Gravitas Securities

Haywood Securities

INFOR Financial Group

Loewen, Ondaatje, McCutcheon & Company

Maxit Capital

NewPoint Capital Partners

Origin Merchant Partners

Osprey Capital

Paradigm Capital

Peters & Co.

Q1 Capital Partners

Robey Warshaw

Szymon Zephan Capital

Valitas Capital Partners

WD
... (2,750 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

2. `read_page` https://www.733park.com/guides/best-boutique-ma-advisory-firms → 8,484 characters (model saw 6,000), stored as `pages/3fdc385ded18.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
Most private company sales between $5M and $100M in enterprise value are not run by the investment banks whose names you know. They are run by boutiques: small firms, usually specialized by industry, where the person who pitched your deal is the person who closes it. That is not a consolation prize. In the lower middle market, the boutique model is the better product, because outcomes at this size are driven by buyer knowledge and senior attention, and boutiques concentrate both.

This guide profiles the boutique M&A advisory firms most relevant to founders in 2026, weighted toward technology, payments, fintech, and SaaS. We lead with 733Park because it is our firm and we can describe it with full knowledge; the rest are profiled neutrally so you can make a real comparison.

## Why boutiques win the lower middle market

Large banks are built for nine-figure fees, so deals below roughly $100M get junior teams or a polite pass. Business brokers below the boutiques usually cannot run an institutional process. The boutique layer in between exists because founders at this size need three things at once: an advisor who knows the specific buyers in their category, a competitive process run with institutional discipline, and a senior person who stays in the deal from the first call to the wire. When you evaluate firms, evaluate exactly those three things.

## The firms

### 1. 733Park: best for payments, fintech, vertical SaaS, and AI

**733Park** is a Boston-based boutique M&A advisory firm for companies where software meets money movement: payment processors and ISOs, fintech infrastructure, vertical SaaS with embedded payments, billing platforms, and applied AI. Across 25+ years and [200+ closed transactions](https://www.733park.com/past-transactions/) representing more than $10 billion in volume, the firm has built one of the deepest active buyer networks in its categories, spanning strategic acquirers, PE platforms, and international buyers.

The model is the different
... (3,999 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

_After this turn: qualified 0/5; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 30.7 s · 5,614 in / 300 out tokens · 7.6 s

> I have several good candidates now. Let me check the first batch: FOCUS Investment Banking, AGC Partners, Software Equity Group, Capstone Partners, and Marlin & Associates.

1. `qualify_firm` Marlin & Associates (marlinllc.com) → **review**: no_site_content · 3.6 s
   - raw Tavily responses: `tavily/0009-search.json`, `tavily/0010-extract.json`

2. `qualify_firm` FOCUS Investment Banking (focusbankers.com) → **qualified** · 50.4 s
   - classifier: 5,110 in / 2,072 out tokens, 49.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Atlanta, hq_state: GA, headcount: 45-100.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Middle market investment bank since 1982; serving clients from $10-$300M in transaction size | https://focusbankers.com/wp-content/uploads/2024/10/Cloud-Solutions-Overview.pdf |
| firm_type | yes | FOCUS arranges debt and/or equity financing to help fuel client growth. | https://focusbankers.com/wp-content/uploads/2021/08/FOCUS-Healthcare-and-Life-Sciences-Overview-full.pdf |
| hq | yes | www.focusbankers.com \| Atlanta \| Los Angeles Metro \| Washington, DC Metro | https://focusbankers.com/wp-content/uploads/2021/08/FOCUS-Healthcare-and-Life-Sciences-Overview-full.pdf |
| headcount | yes | With a team of over 100 banking professionals supported by senior advisors and specialists in operations, research, compliance, and marketing | https://focusbankers.com/wp-content/uploads/2024/10/Auto-Overview.pdf |
| headcount | yes | Nationwide presence with 30+ bankers and 15+ staff and advisors | https://focusbankers.com/wp-content/uploads/2024/10/Cloud-Solutions-Overview.pdf |
| sectors | **no** | Industry Practice Areas Advanced Manufacturing Automotive Aftermarket Business Services Consumer Food & Beverage Government & Defense Industrials & Energy Healt | - |

   - raw Tavily responses: `tavily/0005-search.json`

3. `qualify_firm` Software Equity Group (softwareequity.com) → **review**: hq_unverified · 277.1 s
   - classifier: 5,832 in / 2,425 out tokens, 275.2 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: null, hq_state: null, headcount: 14-14.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Our Services  An overview of our sell-side M&A services | https://softwareequity.com/team/austin-hammer |
| firm_type | yes | SEG served as exclusive advisor to Insequence | https://softwareequity.com/transactions/princeton-tmx-strategic-transaction-the-stephens-group |
| headcount | yes | Managing Partner/Owner | https://softwareequity.com/team |
| headcount | yes | Office Assistant | https://softwareequity.com/team |
| sectors | yes | The latest activity in education software | https://softwareequity.com/team/austin-hammer |
| sectors | yes | Stay ahead with insights in healthcare software | https://softwareequity.com/team/austin-hammer |
| sectors | yes | SUPPLY CHAIN MANAGEMENT | https://softwareequity.com/transactions/princeton-tmx-strategic-transaction-the-stephens-group |

   - raw Tavily responses: `tavily/0007-search.json`

4. `qualify_firm` AGC Partners (agcpartners.com) → **qualified** · 308.1 s
   - classifier: 5,372 in / 1,532 out tokens, 304.9 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Boston, hq_state: MA, headcount: 70-70.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | The Leading Investment Bank for AI & SaaS Companies | https://www.agcpartners.com |
| firm_type | yes | Over 585 transactions completed since inception in 2003; AGC consistently ranks as the leading tech boutique | https://www.agcpartners.com/about |
| firm_type | yes | AGC Partners advises AI and SaaS companies on M&A and growth equity transactions | https://www.agcpartners.com |
| headcount | yes | Experienced 70 member team with offices in Boston, NYC, London, Silicon Valley, LA, Minneapolis, Denver, and Chicago. | https://www.agcpartners.com/about |
| hq | yes | With offices across the US and Europe, AGC’s team brings global coverage across the tech landscape. | https://www.agcpartners.com/team |
| sectors | yes | Deep sector knowledge across AI and every important tech sector and sub-sector. AGC focuses exclusively on technology | https://www.agcpartners.com/about |

   - raw Tavily responses: `tavily/0006-search.json`

5. `qualify_firm` Capstone Partners (capstonepartners.com) → **rejected**: type:bulge_bracket_or_large_bank · 439.6 s
   - classifier: 5,244 in / 3,534 out tokens, 438.0 s
   - pages read from the firm's site: 6

Classified as firm_type: bulge_bracket_or_large_bank, hq_city: Boston, hq_state: MA, headcount: 175-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Capstone Partners, a leading middle market investment banking firm | https://www.capstonepartners.com/insights/capstone-partners-adds-to-firms-corporate-leadership-team |
| firm_type | yes | Capstone is a subsidiary of Huntington Bancshares Incorporated (NASDAQ: HBAN). | https://www.capstonepartners.com/about/careers |
| headcount | yes | a platform of over 175 professionals in multiple offices across the U.S. With 12 dedicated industry groups, Capstone delivers sector-specific expertise | https://www.capstonepartners.com/about/careers |
| hq | yes | Headquarters ### Boston 10 Post Office Square, Suite 800N Boston, MA 02109 | https://www.capstonepartners.com/contact |
| sectors | yes | currently serves as Managing Director in Capstone’s Energy & Power group | https://www.capstonepartners.com/insights/capstone-partners-adds-to-firms-corporate-leadership-team |
| sectors | yes | Kinsman joined Capstone in 2005 and helped establish the firm’s Energy and Natural Resources Group. | https://www.capstonepartners.com/insights/capstone-partners-adds-to-firms-corporate-leadership-team |
| sectors | yes | Eric serves as a Managing Director and Head of Capstone’s Healthcare Group. Eric has successfully completed more than 100 transactions in sectors including cont | https://www.capstonepartners.com/advisors/eric-williams |

   - raw Tavily responses: `tavily/0008-search.json`

_After this turn: qualified 2/5; checked and not returned 3; searches left 13; page reads left 10; qualify calls left 10; tool calls left 31._

### Turn 4 · at 484.6 s · 6,272 in / 572 out tokens · 14.3 s

> FOCUS and AGC are qualified (2/5). Capstone was rejected; SEG and Marlin are in review. Let me qualify more candidates from the directories and search for additional boutique firms.

1. `web_search` "boutique investment bank press release financial advisor lower middle market deal" → 8 results · 3.4 s

<details><summary>Results</summary>

```text
[0] Commerce Bank to Acquire Nolan & Associates, Adding Investment Banking Capabilities for Middle-Market Clients | Commerce Bancshares, Inc.
    https://investor.commercebank.com/news-info/financial-news-releases/press-release/2026/Commerce-Bank-to-Acquire-Nolan--Associates-Adding-Investment-Banking-Capabilities-for-Middle-Market-Clients/default.aspx
    ST. LOUIS--(BUSINESS WIRE)-- Commerce Bank today announced it has reached an agreement to acquire Nolan & Associates, a St. Louis–based boutique investment banking firm with global reach that delivers specialized advisory services to middle-market clients, expanding the bank’s ability to support cli
[1] Choosing the Right Lower Middle Market Investment Bank
    https://www.versaillesgroup.com/m-and-a-blog/choosing-the-right-lower-middle-market-investment-bank
    This guide explores how the right advisory partner maximizes your final sale price while protecting the interests of your employees. We'll examine the specific strategies that boutique firms use to value specialized assets and manage complex deal structures, such as earnouts and equity rollovers. Yo
[2] Advisors Star in Their Own M&A Show | ACG Insights (Formerly Middle Market Growth)
    https://middlemarketgrowth.org/m-a-advisor-investment-bank
    Terrell’s previous firm, Backbone Capital Advisors, which he founded in 2011, was a boutique investment bank specializing in private debt and equity capital raising. It was acquired by Palm Tree in January. Related content: Rethinking the Investment Banker’s Role in a 2023 M&A Market [...] Capstone 
[3] News & Press Releases | Young America Capital
    https://www.yacapital.com/news
    To assemble this list, we reviewed the deal-making activities of 378 investment banks and advisory firms that met the qualifications to be considered for league tables last quarter. ![The Top 50 Lower Middle Market Technology Investors & M&A Advisors ](//static.fmgsuite.com/media/WebsiteBoxImage/var
[4] M&A and Capital Raising Platform for the Middle Market | Axial
    https://www.axial.net
    Sign In Get Started The Private Deal Network For The Lower Middle Market # Find your next buyer. advisor. deal. lender. Join 20,000+ investors, M&A advisors, and business owners who trust Axial to source deals, find buyers, and hire the perfect M&A advisor. Get Started Learn More Trusted Across the 
[5] Investment Banking Fairness Opinions: Guide, Examples, and Fees
    https://mergersandinquisitions.com/investment-banking-fairness-opinions
    Other banks – from bulge bracket to elite boutique (Perella Weinberg is also well-known for FOs) to middle-market – also do Fairness Opinions but no one else dominates the space as HLHZ does. Groups such as ECM, DCM, and Leveraged Finance do not work on Fairness Opinions because they’re not required
[6] JPMorgan hires up to win smaller M&A business
    https://www.bankingdive.com/news/jpmorgan-small-cap-investment-banking-flynn-advisory/874774
    The New York City-based bank h
... (603 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0015-search.json`

2. `qualify_firm` Union Square Advisors (unionsq.com) → **review**: no_site_content · 4.3 s
   - raw Tavily responses: `tavily/0013-search.json`, `tavily/0016-extract.json`

3. `qualify_firm` Berkery, Noyes & Co. (berkerynoyes.com) → **qualified** · 25.1 s
   - classifier: 4,521 in / 1,151 out tokens, 23.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 31-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | As an independent, privately held investment bank, Berkery Noyes is free to focus on delivering superior service to clients seeking M&A, debt and equity financi | https://berkerynoyes.com/about-berkery-noyes |
| hq | yes | Berkery, Noyes & Co., LLC, the New York-based investment bank, is relocating its headquarters to 245 Park Avenue. | https://berkerynoyes.com/pr_officemove |
| headcount | yes | supported by a staff of more than 30 transaction management professionals | https://berkerynoyes.com/pr_officemove |
| sectors | yes | eight core industries: software, online & mobile, media & marketing, education, financial technology, healthcare, human capital, and consumer & retail | https://berkerynoyes.com/about-berkery-noyes |

   - raw Tavily responses: `tavily/0012-search.json`

4. `qualify_firm` iMerge Advisors (imergeadvisors.com) → **review**: hq_unverified · 35.9 s
   - classifier: 5,290 in / 2,088 out tokens, 33.7 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: null, hq_state: null, headcount: 2-2.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Boutique M&A advisors forsoftware, SaaS & AI companies. | https://imergeadvisors.com |
| firm_type | yes | For a founder-led software company in the $3M–$50M range, a specialized M&A advisor is almost always the right model. | https://imergeadvisors.com/ma-advisor-vs-business-broker |
| headcount | yes | Two partners. Every engagement. | https://imergeadvisors.com/team |
| headcount | yes | When you engage iMerge, you work directly with the people below — not a deal team of associates. | https://imergeadvisors.com/team |
| sectors | yes | iMerge represents software, SaaS, and AI companies from $3M to $50M in ARR. | https://imergeadvisors.com/team |

   - raw Tavily responses: `tavily/0014-search.json`

5. `qualify_firm` Oaklins DeSilva+Phillips (desilvaphillips.com) → **qualified** · 36.9 s
   - classifier: 1,584 in / 637 out tokens, 33.9 s
   - pages read from the firm's site: 2

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | We are investment bankers for technology, media and marketing companies. | https://www.desilvaphillips.com |
| firm_type | yes | Our TMT team in New York provides M&A and corporate finance services to technology, media and marketing companies. | http://www.desilvaphillips.com |
| hq | yes | Our TMT team in New York provides M&A and corporate finance services to technology, media and marketing companies. | http://www.desilvaphillips.com |
| sectors | yes | technology, media and marketing companies | https://www.desilvaphillips.com |

   - raw Tavily responses: `tavily/0011-search.json`

_After this turn: qualified 4/5; checked and not returned 5; searches left 12; page reads left 10; qualify calls left 6; tool calls left 26._

### Turn 5 · at 544.6 s · 7,678 in / 1,102 out tokens · 23.0 s

> Four firms are qualified (FOCUS, AGC, Berkery Noyes, DeSilva+Phillips). I need one more — let me qualify additional boutique candidates, including a retry of Software Equity Group.

1. `qualify_firm` Software Equity Group (softwareequity.com) → already_checked: review · 0.0 s

2. `qualify_firm` Auctus Capital Partners (auctuscapitalpartners.com) → **rejected**: type:private_equity_or_vc · 19.9 s
   - classifier: 1,451 in / 956 out tokens, 17.9 s
   - pages read from the firm's site: 6

Classified as firm_type: private_equity_or_vc, hq_city: null, hq_state: null.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Auctus Capital Partners is a privately held real estate investment company engaged in the acquisition and development of Multifamily, Senior Housing, and Commer | https://auctuscapitalpartners.com |
| sectors | yes | Multifamily, Senior Housing, and Commercial | https://auctuscapitalpartners.com |

   - raw Tavily responses: `tavily/0019-search.json`, `tavily/0020-extract.json`

3. `qualify_firm` Versailles Group (versaillesgroup.com) → **qualified** · 35.7 s
   - classifier: 5,064 in / 881 out tokens, 32.3 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Boston, hq_state: MA.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Versailles Group, Ltd. is a Boston-based investment bank that specializes in international mergers, acquisitions, and divestitures. | https://www.versaillesgroup.com/m-and-a-blog/versailles-group-successful-transaction |
| hq | yes | Versailles Group, a 26-year-old Boston-based investment bank that specializes in international mergers, acquisitions, and divestitures | https://www.versaillesgroup.com/m-and-a-blog/versailles-group-successful-transaction |
| sectors | yes | Global M&A for the Middle Market Results Focused | https://www.versaillesgroup.com/about/our-team |

   - raw Tavily responses: `tavily/0017-search.json`

4. `qualify_firm` Young America Capital (yacapital.com) → **qualified** · 49.3 s
   - classifier: 6,309 in / 2,810 out tokens, 46.5 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Mamaroneck, hq_state: NY, headcount: 16-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Our bankers advise lower-middle-market companies on mergers & acquisitions, capital raising and strategic transactions. | https://www.yacapital.com/team |
| firm_type | yes | Member FINRA / SIPC | https://www.yacapital.com/team/samuel-diaz |
| firm_type | yes | Related services: Mergers & Acquisitions · Private Placements · Restructuring · Fairness Opinions | https://www.yacapital.com/human-capital-management |
| hq | yes | Young America Capital · Mamaroneck, New York | https://www.yacapital.com/human-capital-management |
| hq | yes | 141 E Boston Post Rd Mamaroneck, NY 10543 | https://www.yacapital.com/team/david-bunzel |
| headcount | **no** | Founder & Managing Partner Ryan Bailey Senior Director Placement Agent & Third-Party Marketing Dawn Wilson Barnes Investment Banker | - |
| sectors | yes | ICM: Industrials, Chemicals & Manufacturing · Real Estate · Technology, Media & Telecom · Power & Renewables · FinTech · Consumer & Retail | https://www.yacapital.com/team |
| sectors | yes | M&A and capital raising for staffing, payroll, benefits and HR technology companies. | https://www.yacapital.com/human-capital-management |

   - raw Tavily responses: `tavily/0018-search.json`

_After this turn: qualified 5/5; checked and not returned 6; searches left 12; page reads left 10; qualify calls left 2; tool calls left 22._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 436 | 239 | 6.4 s |
| act | 5 | 0 | 23,368 | 2,237 | 59.1 s |
| classify_firm | 10 | 0 | 45,777 | 18,086 | 1254.8 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 3 | 0 | 7.2 s |
| read_page | 2 | 0 | 0.7 s |
| qualify_firm | 13 | 0 | 1285.9 s |

Totals: 593.8 s; 69,581 input and 20,562 output tokens; 0 model calls without token counts; about 20 Tavily credits.
