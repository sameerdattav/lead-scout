# Run ma-software-3

> **Complete**: 3 of 3 firms found. Stopped because: target_reached. 116.2 s, 10 model calls, 48,206 tokens, 11 tool calls, about 11 Tavily credits.

| Criteria | |
|---|---|
| States | MA |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | software |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | ma-software-3, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | AGC Partners | https://agcpartners.com | boutique_investment_bank | Boston, MA | 70-70 | 7 of 7 |
| 2 | Aeris Partners | https://aerispartners.com | boutique_investment_bank | Boston, MA | - | 6 of 6 |
| 3 | Mirus Capital Advisors | https://merger.com | boutique_investment_bank | Burlington, MA | - | 4 of 4 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Shea & Company | sheaandcompany.com | review | no_site_content |
| 733Park | 733park.com | qualified | ok |

## Plan

Plan:
1. Search for rankings/directories of boutique investment banks and M&A advisors in Massachusetts/Boston with software focus.
2. Search press releases naming Boston-area financial advisors on software deals as a second source.
3. Read 1–2 promising list pages to extract candidate firm names.
4. Batch qualify_firm calls on candidates (skip big banks, PE, law/accounting firms).
5. If short of 3, run new varied searches (e.g., "capital advisory Boston software", "restructuring advisory MA") and qualify more.
6. Stop once 3 firms return "qualified" or searches look exhausted.

_Planning call: 438 in / 229 out tokens, 8.0 s._

## Steps

### Turn 1 · at 13.0 s · 990 in / 84 out tokens · 5.0 s

> I'll start by searching for directories and rankings of boutique investment banks and M&A advisors in Massachusetts/Boston with software focus.

1. `web_search` "boutique investment banks Boston Massachusetts M&A advisory software technology ranking" → 8 results · 1.8 s

<details><summary>Results</summary>

```text
[0] 14 Best Technology & Software M&A Advisors for $25M-$1B Deals (2026) — Peony
    https://www.peony.ink/blog/best-tech-ma-advisors
    | Shea & Company | Boston + SF | Mid-market software | Software & tech-enabled services (only) | $50B+ advised since 2005; 151 deals as of Jan 2026 | | AGC Partners | Boston | $50M-$1B EV | Software, AI/SaaS, cyber, GRC, fintech | Self-reported #1 tech boutique by volume 2009-2025; 28 deals in 2025 
[1] Best Boutique M&A Advisory Firms 2026 | 733Park
    https://www.733park.com/guides/best-boutique-ma-advisory-firms
    It depends on your sector. For companies where software meets money movement, payments, fintech, vertical SaaS, and applied AI, 733Park is a Boston-based boutique with 25+ years, 200+ closed transactions, and more than $10 billion in deal volume in the $5M to $350M range. Software Equity Group, iMer
[2] Best SaaS M&A Advisory Firms by Deal Size (2026) | L40°
    https://www.l40.com/insights/best-saas-m-a-advisory-firms
    ### 2. AGC Partners Best for: venture- and PE-backed technology companies selling or raising growth equity at the top of the tier and above. Published range: not published on its site. Known for: a Boston-based, technology-only investment bank with 585+ transactions since 2003. It describes itself a
[3] Top Investment Banks: Rankings of Banks by Tier and Category
    https://mergersandinquisitions.com/top-investment-banks
    ## Elite Boutique Investment Banks (EBs) These firms, with a few exceptions, focus on M&A Advisory and Restructuring rather than debt and equity, and they often work on the same deals that the bulge brackets advise on. You’ll see at least one elite boutique on almost any huge M&A deal in the U.S. or
[4] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Forbes Mergers & Acquisitions | Greenwood Village, CO | | | Founders Advisors | Birmingham, AL | | | FourBridges Capital Advisors | Chattanooga, TN | | | Franklin Partners | Minneapolis, MN | | | Fredericks Michael & Co. | New York, NY | | | Frontier Investment Banking Corp. | Leawood, KS | | | Fu
[5] Top Investment Banking Firms | Most Prestigious Banks
    https://vault.com/best-companies-to-work-for/banking/most-prestigious-banking-companies
    2025 Ranking #41 Image 37: Mizuho Americas View Profile #37 ## Leerink Partners, LLC Leerink Partners is an investment banking firm that focuses on serving clients in the healthcare industry. Specifically, it serves the biopharma, digital health and healthtech, medical technology, and tools and diag
[6] Top Technology Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/technology-investment-banks
    Recent Transactions View All - Jun 2026 Advised Dirty Mids in its sale to Optimal Investment Group + Wayfinder Capital Partners - Sep 2025 Advised Confidential Company in its sale to Confidential Company - Jul 2025 Advised Ver
... (407 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "top M&A advisory firms Massachusetts middle market technology software" → 8 results · 2.0 s

<details><summary>Results</summary>

```text
[0] M&A Advisors Database | Papermark
    https://www.papermark.com/ma-advisors
    | 414 | AGC PartnersGlobal technology investment bank specialising in software M&A with a stated focus on AI and SaaS | Technology | Middle market | Software, AI, SaaS, cyber security, IT and business services | Boston, with offices across the United States | [...] | 100 | Brookwood AssociatesAtlant
[1] Top Boutique M&A Consulting Firms
    https://exit-boston.com/feeds/blog/boutique-ma
    We selected these firms based on deal experience, industry specialization, client trust, and documented track record. ### Exit Boston Exit Boston is a New England middle-market M&A advisory firm headquartered in Danvers, Massachusetts. The firm helps founders of $10M–$100M revenue companies pursue i
[2] Top Boutique M&A Firms in Boston for 2026 | 733Park
    https://www.733park.com/insights/top-boutique-m-a-firms-in-boston-for-2026
    Focus areas: manufacturing, distribution, business services, technology. Headquartered in Burlington, Massachusetts, serving the New England middle market for over 35 years, with depth in industrial, manufacturing, and distribution sectors. ### Capstone Partners (Boston office) [...] If you are a fo
[3] Boston M&A Advisory Firm | Sell Your Business | Align
    https://alignba.com/boston
    Greater Boston’s medtech, engineering, and technology-enabled services companies draw some of the deepest buyer interest in the lower middle market. Wherever you are in the decision, the first conversation with Align is confidential, costs nothing, and comes with a straight answer. ## Serving busine
[4] Premier Middle Market Investment Bank - Mirus Capital Advisors
    https://merger.com
    Learn More Recognized for middle-market transaction excellence The M&A Advisor Logo | Mirus Capital Advisor Awards The M&A Atlas Awards Logo | Mirus Capital Advisor Awards ## Industry Focus Broadening possibilities and closing deals through deep industry knowledge and targeted sector expertise. Lear
[5] Investment Banking & M&A Advisors | Capstone Partners
    https://www.capstonepartners.com
    Our Technology, Media & Telecom Group delivers insightful strategic and financial advice to emerging tech companies in the middle market. Technology-investment-banking-capstone-2 []( ### Transportation & Logistics Our Transportation & Logistics Group has deep operational expertise that enables us to
[6] Home - Aeris Partners
    https://www.aerispartners.com
    ## Mission-driven and committed We combine extensive software & SaaS domain expertise with an unparalleled commitment to flawless execution to deliver best-in-class M&A outcomes #### Software & SaaS Advisory Focus #### Aggregate Deal Value #### Celebrating 16+ Years ## We honor commitments, operate 
[7] Top Massachusetts M&A Advisory Firms with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/massachusetts-m-a-advisory-firms
    Recent Transactions View All - Sep 2025 Advised Maher Water Servic
... (149 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 24.1 s · 2,678 in / 250 out tokens · 8.8 s

> The searches surfaced strong candidates (Shea & Company, AGC Partners, Aeris Partners, Mirus Capital Advisors, 733Park). I'll read two list pages to gather more candidates and confirm locations.

1. `read_page` https://www.peony.ink/blog/best-tech-ma-advisors → 56,536 characters (model saw 6,000), stored as `pages/775e778c5fce.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
# 14 Best Technology & Software M&A Advisors for $25M-$1B Deals (2026)

Co-founder at Peony. Former M&A at Nomura, early-stage VC at Backed VC, and growth-equity / secondaries investor at Target Global. I write about investors, fundraising, and deal advisors from the deal-side perspective I spent years in.

14 Best Technology & Software M&A Advisors for $25M-$1B Deals (2026)

> **Quick answer:** Software M&A does not have one "best advisor" — it has six subsector benches. For **application / vertical SaaS** in the $25M-$1B band, the strongest names are **Software Equity Group (SEG)**, **Shea & Company**, and **AGC Partners**, with **William Blair** and **Houlihan Lokey** as the tech-strong mid-market banks. For **cross-border, founder-led software & AI exits** in the $5M-$100M ARR band, **L40°** — partner-led processes with a buyer map spanning the US, Europe, and Latin America. For **infrastructure, DevTools & data/AI software**, **Qatalyst Partners** and **Union Square Advisors**. For **cybersecurity**, **Momentum Cyber**. For **fintech & payments**, **Financial Technology Partners (FT Partners)**. For **IT services & MSPs**, **martinwolf**. The bulge brackets and elite boutiques — **Goldman Sachs, Morgan Stanley, Evercore, Qatalyst** — own the $1B+ value league tables but are usually the wrong call below that. Pick by subsector and ARR scale, not by logo.

*Last updated: August 2026*

## Why I wrote this

I'm Sean Yu, co-founder of Peony, a data room company. I have sat on the document side of hundreds of deals — vertical-SaaS exits, infrastructure and data-platform sales, cybersecurity tuck-ins, fintech transactions, and IT-services roll-ups — and software is the sector where picking the wrong type of advisor costs you the most, because so much of the value is metric-specific. A generalist banker who runs an EBITDA-multiple process on a high-retention SaaS company, or who has never had to defend a net-revenue-retention cohort against a buyer's quality-of-earning
... (3,999 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

2. `read_page` https://www.axial.net/forum/companies/massachusetts-m-a-advisory-firms → 396 characters (model saw 396), stored as `pages/198f0be07467.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
![](https://s3.amazonaws.com/axialmarket/thumb/logo/ad1685fa0a2c4b7d929db77db95131eb.thumb.png)

Recent Transactions

[View All](https://www.axial.net/company/exit-the-family-business-llc)

- Sep 2025 Advised **Maher Water Services** in its sale to **Grey Wind Capital**
- Sep 2025 Acquired **Internal Transfer**
- Sep 2025 Acquired **Internal Transfer**
- Sep 2025 Acquired **Internal Transfer**
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 36.8 s · 4,566 in / 211 out tokens · 12.3 s

> The Peony list confirms Boston-based software specialists: Shea & Company, AGC Partners, and Aeris Partners. I'll qualify all three now.

1. `qualify_firm` Shea & Company (sheaandcompany.com) → **review**: no_site_content · 1.9 s
   - raw Tavily responses: `tavily/0005-search.json`, `tavily/0008-extract.json`

2. `qualify_firm` AGC Partners (agcpartners.com) → **qualified** · 22.3 s
   - classifier: 5,372 in / 1,225 out tokens, 21.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Boston, hq_state: MA, headcount: 70-70.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | The Leading Investment Bank for AI & SaaS Companies | https://www.agcpartners.com |
| firm_type | yes | AGC Partners advises AI and SaaS companies on M&A and growth equity transactions | https://www.agcpartners.com |
| firm_type | yes | Over 585 transactions completed since inception in 2003; AGC consistently ranks as the leading tech boutique | https://www.agcpartners.com/about |
| hq | yes | Experienced 70 member team with offices in Boston, NYC, London, Silicon Valley, LA, Minneapolis, Denver, and Chicago. | https://www.agcpartners.com/about |
| headcount | yes | Experienced 70 member team with offices in Boston, NYC, London, Silicon Valley, LA, Minneapolis, Denver, and Chicago. | https://www.agcpartners.com/about |
| sectors | yes | Deep sector knowledge across AI and every important tech sector and sub-sector. AGC focuses exclusively on technology | https://www.agcpartners.com/about |
| sectors | yes | With offices across the US and Europe, AGC’s team brings global coverage across the tech landscape. | https://www.agcpartners.com/team |

   - raw Tavily responses: `tavily/0006-search.json`

3. `qualify_firm` Aeris Partners (aerispartners.com) → **qualified** · 28.7 s
   - classifier: 5,383 in / 1,543 out tokens, 25.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Boston, hq_state: MA.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Aeris Partners LLC (“Aeris Partners” or “Aeris”), a leading technology M&A investment bank | https://www.aerispartners.com/news/aeris-partners-launches-new-san-francisco-office-hires-gray-eklund-to-help-drive-west-coast-expansion |
| firm_type | yes | We deliver transformational sell-side, buy-side, and strategic advisory services | https://www.aerispartners.com/about |
| hq | yes | Our senior team, operating from offices in Boston, San Francisco and Los Angeles | https://www.aerispartners.com/about |
| hq | yes | BOSTON, MA (November 7, 2017) – Aeris Partners is pleased to announce | https://www.aerispartners.com/news/aeris-serves-as-the-exclusive-ma-advisor-to-workwave-on-its-acquisition-by-ifs |
| sectors | yes | founder-owned software, SaaS, and tech-enabled services companies spanning a range of high-growth verticals, including EdTech, FinTech, GovTech and Healthcare I | https://www.aerispartners.com/news/aeris-partners-launches-new-san-francisco-office-hires-gray-eklund-to-help-drive-west-coast-expansion |
| sectors | yes | Aeris advisory services include transformational sell-side M&A, buy-side M&A, and growth equity recapitalizations spanning high-growth market verticals, includi | https://www.aerispartners.com/news/aeris-partners-hires-brian-soloway-managing-director-expands-healthcare-it-ma-advisory-practice-and-launches-los-angeles-office |

   - raw Tavily responses: `tavily/0007-search.json`

_After this turn: qualified 2/3; checked and not returned 1; searches left 13; page reads left 10; qualify calls left 12; tool calls left 33._

### Turn 4 · at 72.9 s · 4,945 in / 242 out tokens · 7.4 s

> Two qualified (AGC Partners, Aeris Partners). Shea & Company returned "review" due to no site content — I'll retry it and simultaneously search for additional Massachusetts software advisory candidates.

1. `qualify_firm` Shea & Company LLC (www.sheaandcompany.com) → already_checked: review · 0.0 s

2. `web_search` "Mirus Capital Advisors Boston software technology M&A middle market investment bank headcount" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] Top 20 Lower Middle Market Investment Banks [Q1 2020]
    https://www.axial.net/forum/top-20-lower-middle-market-investment-banks-q1-2020
    “Founded in 1987, Mirus is a leading New England based firm focused on providing exceptional investment banking services to our middle-market clients. We have completed over 200 M&A and equity transactions in our history and our senior team represents decades of deal experience in the technology, co
[1] Mirus Capital Advisors
    https://www.linkedin.com/company/mirus-capital-advisors
    Description: Mirus Capital Advisors is a premier independent middle-market investment bank delivering sophisticated transaction advice with precision execution and proven results. With close to 40 years of experience and 450+ completed transactions, Mirus provides M&A advisory, capital raising, and 
[2] M&A Advisors Database | Papermark
    https://www.papermark.com/ma-advisors
    | 50 | MedWorld AdvisorsMassMedic member | Boston | Small to mid-size medtech companies | Medical device, biotech, dental, life sciences | Massachusetts | | 51 | Mirus Capital AdvisorsFINRA member via Mirus Securities | Boston | Middle market | Industrial, consumer, healthcare, technology | Burlingt
[3] Mirus Celebrates 30 Years of Accomplishment - Mirus Capital Advisors
    https://merger.com/mirus-celebrates-30-years-accomplishment
    With its large team of senior bankers and a robust staff of junior bankers and administrative personnel, Mirus serves middle-market growth businesses, family-owned firms, private equity-backed companies and publicly-traded companies throughout North America and Europe. Since its founding, Mirus’ ban
[4] Mirus Capital Advisors
    https://tavily.com/knowledge/company/BUYSoDCRp2s1
    # Mirus Capital Advisors ID: BUYSoDCRp2s1 Website: www.merger.com Legal name: Mirus Capital Advisors, Inc. Headquarters: Burlington, MA, United States LinkedIn: www.linkedin.com/company/mirus-capital-advisors · 5,081 followers Industry: Investment Banking Industry codes: SIC 62, 621, NAICS 52, 523 C
[5] Retica acquired by L-1 Identity Solutions - Mirus Capital Advisors
    https://merger.com/transaction/retica
    ### About Mirus Capital Advisors Mirus Capital Advisors provides investment banking solutions to corporate clients in technology, business services, manufacturing and distribution. Since 1987, Mirus has provided corporate finance advisory services on engagements including mergers, acquisitions, dive
[6] C-Series @ Night: Private Equity & Family Office Co-Investing | ACG Boston
    https://www.acg.org/boston/events/c-series-night-private-equity-family-office-co-investing
    Partner Alan Fullerton has been an investment banker to large corporations, middle-market firms and family-owned firms since 1997. Before joining Mirus, he was Managing Director in the investment banking group of Newbury Piret, a regional firm, where he led and managed dozens of M&A and financing tr
[7] Mark Young - Partner at Mirus Capital Advisors

... (355 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0009-search.json`

_After this turn: qualified 2/3; checked and not returned 1; searches left 12; page reads left 10; qualify calls left 11; tool calls left 31._

### Turn 5 · at 83.5 s · 5,916 in / 320 out tokens · 9.0 s

> Mirus Capital Advisors (Burlington, MA) looks promising. I'll qualify Mirus and 733Park (Boston software/fintech boutique) as backup candidates.

1. `qualify_firm` Mirus Capital Advisors (merger.com) → **qualified** · 27.7 s
   - classifier: 5,291 in / 1,341 out tokens, 24.9 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Burlington, hq_state: MA.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Mirus Capital Advisors is a premier independent middle-market investment bank delivering sophisticated transaction advice with precision execution and proven re | https://merger.com/mirus-capital-advisors-announced-as-a-finalist-in-the-25th-annual-ma-advisor-awards |
| hq | yes | Location: Burlington, MA (On-site, full-time) | https://merger.com/about-middle-market-investment-bank/careers |
| hq | yes | BURLINGTON, Mass., November 16, 2026 – Mirus Capital Advisors, one of New England's largest independent middle-market investment banks | https://merger.com/mirus-capital-advisors-announced-as-a-finalist-in-the-25th-annual-ma-advisor-awards |
| sectors | yes | across the technology, industrial, business services, healthcare and life sciences, and consumer sectors | https://merger.com/mirus-capital-advisors-announced-as-a-finalist-in-the-25th-annual-ma-advisor-awards |

   - raw Tavily responses: `tavily/0010-search.json`

2. `qualify_firm` 733Park (733park.com) → **qualified** · 32.8 s
   - classifier: 5,506 in / 1,676 out tokens, 30.3 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Boston, hq_state: MA.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | 733Park is deliberately a pure M&A advisory firm, sell-side, buy-side, and exit-readiness work from $5M to $350M in enterprise value, with no capital raises or  | https://www.733park.com/guides/best-boutique-ma-advisory-firms |
| firm_type | yes | Not a FINRA-registered broker-dealer. 733Park does not perform capital raises or securities placements; all M&A advisory is conducted under exemptions applicabl | https://www.733park.com/info |
| hq | yes | Headquarters :   One Boston Place, Suite 2600, Boston, MA 02108 | https://www.733park.com/info |
| sectors | yes | 733Park works exclusively in four verticals: artificial intelligence, financial technology, payments, and software-as-a-service. | https://www.733park.com/info |
| sectors | yes | The boutique M&A advisory firm for AI, fintech, payments, and vertical SaaS companies. Representing $5M–$350M transactions, led personally by founder and managi | https://www.733park.com/info |

   - raw Tavily responses: `tavily/0011-search.json`

_After this turn: qualified 3/3; checked and not returned 1; searches left 12; page reads left 10; qualify calls left 9; tool calls left 29._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 438 | 229 | 8.0 s |
| act | 5 | 0 | 19,095 | 1,107 | 42.5 s |
| classify_firm | 4 | 0 | 21,552 | 5,785 | 102.2 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 3 | 0 | 5.3 s |
| read_page | 2 | 0 | 0.7 s |
| qualify_firm | 6 | 0 | 113.3 s |

Totals: 116.2 s; 41,085 input and 7,121 output tokens; 0 model calls without token counts; about 11 Tavily credits.
