# Run tx-any-3

> **Complete**: 3 of 3 firms found. Stopped because: target_reached. 140.1 s, 9 model calls, 39,728 tokens, 9 tool calls, about 9 Tavily credits.

| Criteria | |
|---|---|
| States | TX |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | tx-any-3, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Kratos Capital, LLC | https://kratoscapital.com | boutique_investment_bank | Dallas, TX | - | 5 of 5 |
| 2 | Pinecrest Capital Partners | https://pinecrestcap.com | boutique_investment_bank | Dallas, TX | - | 4 of 4 |
| 3 | GulfStar Group | https://gulfstargroup.com | boutique_investment_bank | Houston, TX | - | 10 of 10 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Morgan Kingston Advisors, LLC | morgankingston.com | qualified | ok |
| The Post Oak Group | postoakgroup.co | qualified | ok |

## Plan

Plan:
1. Search rankings/directories of Texas boutique investment banks and M&A advisors (Houston, Dallas, Austin).
2. Read the best list pages to extract candidate firm names.
3. Cross-check candidates via press releases naming them as financial advisors if needed.
4. Batch qualify_firm calls for candidates (skip large banks, PE funds, law/accounting firms).
5. Repeat searches with varied queries if fewer than 3 qualify.
6. Stop when 3 firms return "qualified" or budget is spent.

_Planning call: 437 in / 196 out tokens, 9.0 s._

## Steps

### Turn 1 · at 23.1 s · 966 in / 80 out tokens · 12.7 s

> I'll start by searching for directories and rankings of Texas-based boutique investment banks and M&A advisory firms.

1. `web_search` "boutique investment banks Texas M&A advisory firms Houston Dallas ranking list" → 8 results · 1.5 s

<details><summary>Results</summary>

```text
[0] 14 Best M&A Advisors in Houston for $1M-$300M Deals (2026 Guide) — Peony
    https://www.peony.ink/blog/best-ma-advisors-houston
    GulfStar Group is Houston's largest middle-market M&A advisory by deal volume and the longest-tenured Houston boutique investment bank. Kent Kahle and Tom Hargrove co-founded the firm in 1990 after their senior roles at Rotan Mosle Inc. -- Kahle as Senior Vice President and Director, Hargrove as Sen
[1] 13 Dallas M&A Advisors Active in 2026
    https://www.ellty.com/advisors/dallas-m-and-a-advisors
    Deal Size: $10M-$150M Location: Dallas, TX (headquarters, national coverage) Website: pinecrestcap.com Kratos Capital is a Dallas-based M&A advisory firm managing transactions with capitalized values from $25 million to $300 million. As of May 2026, the firm has facilitated 22 deals. Kratos has been
[2] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | EBB Group of Texas | Frisco, TX | | | EBIT Associates | Lake Forest, IL | | | EC Mergers & Acquisitions | New York, NY | | | ECHELON Partners | Manhattan Beach, CA | | | Edge Healthcare Partners | Atlanta, GA | | | Edgemont Capital Partners | New York, NY | | | EdgePoint Capital Advisors | Beechwo
[3] Post Oak Group
    https://www.postoakgroup.co
    The Post Oak Group is a Houston-based investment bank serving the middle market with a comprehensive suite of capital markets and M&A advisory services. Our team of seasoned practitioners delivers institutional-grade guidance to founders, principals, shareholders, and investors with a focus on clari
[4] Top Texas M&A Advisory Firms with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/texas-m-a-advisory-firms
    Recent Transactions View All - Apr 2026 Advised Confidential Company in its sale to Confidential Company - Jan 2026 Advised Confidential Company in its sale to Confidential Company - Jan 2026 Advised Confidential Company in its sale to Confidential Company - Dec 2025 Advised Kepco, Inc. in its sale 
[5] Home | Piper Sandler
    https://www.pipersandler.com
    Business people standing and talking # A leading investment bank connecting capital with opportunity since 1895 ### No. 2 Advisor in U.S. M&A for announced deals &lt;$2B ### No. 1 Bank M&A advisor by number of deals for the 13th consecutive year\ ### No. 2 Senior underwriter of municipal negotiated 
[6] Investment Banking & M&A Advisors | Capstone Partners
    https://www.capstonepartners.com
    Capstone Partners provides experienced M&A Advisory Services to middle-market business owners and investors pursuing a sale transaction. We are experienced in generating shareholder wealth, either through a full or partial exit. ### Debt & Equity Capital Advisory Services Our Capital Advisory Servic
[7] Home
    https://hl.com
    Mergers and Acquisitions Capital Solutions Board Advisory Services Financial Restructuring Financial and Valuat
... (189 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "middle market investment banks headquartered in Texas merger acquisition advisory" → 8 results · 1.4 s

<details><summary>Results</summary>

```text
[0] Post Oak Group
    https://www.postoakgroup.co
    The Post Oak Group is a Houston-based investment bank serving the middle market with a comprehensive suite of capital markets and M&A advisory services. Our team of seasoned practitioners delivers institutional-grade guidance to founders, principals, shareholders, and investors with a focus on clari
[1] Top 25 Lower Middle Market Investment Banks 2026 - Alden Advisors
    https://aldenadvisors.com/feeds/blog/lower-middle-market-investment-banks
    Alden Advisors is a boutique investment bank headquartered in Dallas, Texas. It covers M&A, capital raising, strategic guidance, transaction
[2] Energy Investment Banking - Commerce Street
    https://commercestreetholdings.com/investment-banking/energy-investment-banking
    ## Why Commerce Street Capital? Largest privately-owned, Texas based investment banking firm in Dallas/Fort Worth Situated in the heart of a Texas energy and financial center Full-suite of advisory services including mergers & acquisitions, joint ventures, spin-offs, divestitures, management buyouts
[3] Mergers And Acquisitions Investment Banking Jobs in Texas
    https://www.selbyjennings.com/en-us/jobs/s-investment-banking/f-mergers-and-acquisitions/ls-texas?locale=en
    Browse Mergers And Acquisitions Investment Banking vacancies in Texas. A leading middle-market investment banking platform ・ high-profile M&A,
[4] Morgan Kingston Advisors | Middle Market Restaurant Investment Banking
    https://www.morgankingston.com
    # Independent advice and creative corporate finance solutions Morgan Kingston Advisors, LLC (“Morgan Kingston” or “MKA”) is a boutique investment bank headquartered in Austin, Texas. We are focused on supporting middle market restaurant companies, including independent brands, franchisors and franch
[5] Top Texas Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/texas-investment-banks
    Recent Transactions View All - Oct 2026 Advised IEM Electric, Inc. in its sale to Norlee Investments, LLC. - Apr 2026 Advised TID Inc. in its sale to EIS Operating Enterprises LLC - Sep 2025 Advised Pittsburgh Electrical Insulation in its sale to EIS, Inc. - Aug 2025 Advised American Anchor Bolt Mfg
[6] Special Situations Investment Banking | Harney Capital
    https://www.harneycapital.com
    Mr. Horst advises owners, management teams, and boards on mergers and acquisitions, refinancings, and restructurings across industrials, consumer, and healthcare end markets. He has executed sell-side M&A, divisional divestitures, Section 363 and receivership sales, and balance sheet refinancings. H
[7] Home | Piper Sandler
    https://www.pipersandler.com
    Business people standing and talking # A leading investment bank connecting capital with opportunity since 1895 ### No. 2 Advisor in U.S. M&A for announced deals &lt;$2B ### No. 1 Bank M&A advisor by number of deals for the 13th consecutive year\ ### No. 2 Senior underwriter 
... (23 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 29.7 s · 2,535 in / 188 out tokens · 5.0 s

> I found several promising candidates (GulfStar, Kratos, EBB Group, Post Oak, Alden, Commerce Street, Morgan Kingston). Let me read the directory pages to gather more names and confirm details.

1. `read_page` https://www.ellty.com/advisors/dallas-m-and-a-advisors → 20,194 characters (model saw 6,000), stored as `pages/a93fc86fe858.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
Dallas is one of the most active M&A markets outside New York and Los Angeles. This list covers 13 active M&A advisors in Dallas in 2026 - deal sizes, sector focus, and verified recent transactions across energy, technology, industrials, healthcare, and business services.

Texas has no state income tax on M&A gains, which makes Dallas one of the most seller-friendly deal markets in the US. DFW is the most active lower-middle-market deal city outside New York and LA, driven by corporate relocations and strong PE buyer demand.

US deal value in 2025 rose 36% year-over-year, reaching $2 trillion-plus. Dallas-Fort Worth was a primary beneficiary, with energy, technology, and home services deals driving deal count. Generational Group alone reached 1,800 closed M&A deals and earned top-tier 2025 LSEG rankings.

Set up an [Ellty data room](https://www.ellty.com/virtual-data-room) before your first advisor meeting. Dallas buyers move fast - you don't want to be organizing financials while a serious buyer is waiting for access.

Use [Ellty's secure file sharing](https://www.ellty.com/secure-file-sharing) to send your CIM with trackable links. You'll see which buyers open it and how long they spend on your revenue projections before your first management call.

| Advisor | Deal Type | Deal Size | Sector Focus | Website |  |
|---|---|---|---|---|---|
| Generational Group | Generational Group | Both | $5M-$250M | Manufacturing, distribution, business services, industrials, energy | [generational.com](https://generational.com) |
| Pinecrest Capital Partners | Pinecrest Capital Partners | Both | $10M-$150M | Home services, managed IT, industrials, consumer, healthcare | [pinecrestcap.com](https://pinecrestcap.com) |
| Kratos Capital | Kratos Capital | Both | $25M-$300M | Technology, business services, industrials, healthcare, consumer | [kratoscapital.com](https://kratoscapital.com) |
| Allegiance Capital | Allegiance Capital | Both | $20M-$500M | Energy, industrial manufacturing
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

2. `read_page` https://www.axial.net/forum/companies/texas-m-a-advisory-firms → 519 characters (model saw 519), stored as `pages/85b2f9f397eb.txt` · 0.4 s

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

   - raw Tavily responses: `tavily/0003-extract.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 39.3 s · 4,368 in / 417 out tokens · 9.3 s

> Good list of Dallas candidates. Now I'll batch-check the most promising boutique firms against the criteria.

1. `qualify_firm` Kratos Capital (kratoscapital.com) → **qualified** · 16.9 s
   - classifier: 3,240 in / 1,283 out tokens, 15.4 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Dallas, hq_state: TX.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Kratos Capital is a privately held middle-market M&A advisory firm based in Dallas, Texas. | https://www.kratoscapital.com/about-kratos |
| firm_type | yes | As a boutique M&A advisory firm, we build a managed, tailored process around each transaction | https://www.kratoscapital.com/about-kratos |
| firm_type | yes | Kratos Capital is ready to guide your sell-side M&A transaction, backed by a team of qualified investment bankers | https://www.kratoscapital.com/contact |
| hq | yes | Kratos Capital is a privately held middle-market M&A advisory firm based in Dallas, Texas. | https://www.kratoscapital.com/about-kratos |
| hq | yes | Kratos Capital is a Dallas-based, nationally active middle market M&A advisory firm working with privately held and family-run companies on mergers and acquisit | https://www.kratoscapital.com |

   - raw Tavily responses: `tavily/0007-search.json`

2. `qualify_firm` Pinecrest Capital Partners (pinecrestcap.com) → **qualified** · 20.7 s
   - classifier: 3,995 in / 1,079 out tokens, 19.4 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Dallas, hq_state: TX.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | an investment banking firm in Dallas, TX that offers exclusive advisory services to middle market companies | https://pinecrestcap.com/pinecrest-capital-partners-announces-additions-to-the-team_ |
| firm_type | yes | provide capital raising, mergers and acquisitions, and strategic operations advisory to private companies across the nation | https://pinecrestcap.com/pinecrest-celebrates-10-years |
| hq | yes | Pinecrest Capital Partners is a premier investment banking firm based in Dallas, Texas | https://pinecrestcap.com/pinecrest-capital-partners-announces-additions-to-the-team_ |
| sectors | yes | extensive experience in healthcare, business services, manufacturing, distribution, and consumer services, products, and retail companies | https://pinecrestcap.com/team/bobby-renkes |

   - raw Tavily responses: `tavily/0006-search.json`

3. `qualify_firm` GulfStar Group (gulfstargroup.com) → **qualified** · 35.8 s
   - classifier: 5,358 in / 1,017 out tokens, 33.1 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Houston, hq_state: TX.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | GulfStar is one of the leading middle market investment banking firms in the United States. | https://gulfstargroup.com/about |
| firm_type | yes | Our services include mergers and acquisitions, debt and equity private placements, and technical financial advisory services. | https://gulfstargroup.com/about |
| hq | yes | GulfStar is a leading middle market investment bank headquartered in Houston. | https://gulfstargroup.com/abl-management-inc-has-been-acquired-by-elior-north-america |
| hq | yes | GulfStar Group \| 700 Louisiana Street, Suite 3800, Houston, Texas 77002 | https://gulfstargroup.com/app/uploads/2026/10/GulfStar-Overview.pdf |
| sectors | yes | Energy, Power & Infrastructure | https://gulfstargroup.com/team/brian-lobo |
| sectors | yes | Consumer Products & Services | https://gulfstargroup.com/abl-management-inc-has-been-acquired-by-elior-north-america |
| sectors | yes | Industrial Services & Manufacturing | https://gulfstargroup.com/team/brian-lobo |
| sectors | yes | Specialty Distribution | https://gulfstargroup.com/team/brian-lobo |
| sectors | yes | Environmental & Sustainability | https://gulfstargroup.com/app/uploads/2026/10/GulfStar-Overview.pdf |
| sectors | yes | Software & Tech-Enabled Services | https://gulfstargroup.com/app/uploads/2026/10/GulfStar-Overview.pdf |

   - raw Tavily responses: `tavily/0005-search.json`

4. `qualify_firm` Morgan Kingston Advisors (morgankingston.com) → **qualified** · 45.6 s
   - classifier: 5,350 in / 1,130 out tokens, 42.1 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Austin, hq_state: TX, headcount: 2-2.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | is a boutique investment bank headquartered in Austin, Texas | https://www.morgankingston.com |
| hq | yes | Morgan Kingston Advisors, LLC (“Morgan Kingston” or “MKA”) is a boutique investment bank headquartered in Austin, Texas. | https://www.morgankingston.com |
| headcount | yes | ### susan miller, Partner | https://www.morgankingston.com/team |
| headcount | yes | ### Sean mirzabegian, Partner | https://www.morgankingston.com/team |
| sectors | yes | We are focused on supporting middle market restaurant companies, including independent brands, franchisors and franchisees | https://www.morgankingston.com |

   - raw Tavily responses: `tavily/0008-search.json`

5. `qualify_firm` Post Oak Group (postoakgroup.co) → **qualified** · 100.8 s
   - classifier: 6,299 in / 1,790 out tokens, 95.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Houston, hq_state: TX, headcount: 9-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | As a Houston-based boutique investment bank, we work on transactions that define industries and transform businesses. | https://postoakgroup.co/careers |
| hq | yes | As a Houston-based boutique investment bank | https://postoakgroup.co/careers |
| headcount | yes | ###### Karan Ramchandani | https://postoakgroup.co/team |
| headcount | yes | ###### Scott Schopen | https://postoakgroup.co/team |
| headcount | yes | ###### James Vrachas | https://postoakgroup.co/team |
| sectors | yes | Our leadership brings experience across international capital markets and cross-border M&A | https://postoakgroup.co/team |
| firm_type | yes | From initial strategy to successful closing, The Post Oak Group delivers disciplined execution and senior-level guidance across both M&A and capital markets tra | https://postoakgroup.co/careers |

   - raw Tavily responses: `tavily/0009-search.json`

_After this turn: qualified 3/3; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 10; tool calls left 31._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 437 | 196 | 9.0 s |
| act | 3 | 0 | 7,869 | 685 | 26.9 s |
| classify_firm | 5 | 0 | 24,242 | 6,299 | 205.2 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 2 | 0 | 2.9 s |
| read_page | 2 | 0 | 0.7 s |
| qualify_firm | 5 | 0 | 219.7 s |

Totals: 140.1 s; 32,548 input and 7,180 output tokens; 0 model calls without token counts; about 9 Tavily credits.
