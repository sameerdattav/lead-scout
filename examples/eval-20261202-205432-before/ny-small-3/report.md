# Run ny-small-3

> **Complete**: 3 of 3 firms found. Stopped because: target_reached. 349.4 s, 11 model calls, 52,152 tokens, 13 tool calls, about 17 Tavily credits.

| Criteria | |
|---|---|
| States | NY |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 25 |
| Sector hints | none |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | ny-small-3, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | M+A Squared LLC | https://mna2.com | ma_advisory | New York, NY | - | 4 of 4 |
| 2 | Oaklins DeSilva+Phillips | https://desilvaphillips.com | boutique_investment_bank | New York, NY | - | 4 of 4 |
| 3 | Akin Bay Company | https://akinbay.com | boutique_investment_bank | New York, NY | 2-2 | 4 of 5 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Madison Park Group | madisonparkgroup.com | review | no_site_content |
| Lenox Hill Capital Advisors | lenoxhillcapital.com | review | hq_unverified |
| Marlin & Associates | marlinllc.com | review | no_site_content |
| BMI Mergers & Acquisitions | bmimergers.com | rejected | outside_criteria:state:PA |
| Allomet Partners | allometpartners.com | review | no_site_content |
| EC Mergers & Acquisitions | ecmga.com | review | no_site_content |

## Plan

Plan:
1. Search directories/rankings of small boutique investment banks and M&A advisors in New York City.
2. Read 1–2 list pages to collect candidate firm names.
3. Search press releases naming small NY financial advisors for more candidates if needed.
4. Qualify candidates in batches with qualify_firm (only tools decide qualification).
5. Stop once 3 firms return "qualified" or search budget runs low.

_Planning call: 437 in / 204 out tokens, 6.6 s._

## Steps

### Turn 1 · at 10.2 s · 948 in / 87 out tokens · 3.5 s

> I'll start by searching for rankings and directories of small boutique investment banks based in New York.

1. `web_search` "boutique investment banks New York City small firms list M&A advisory" → 8 results · 3.4 s

<details><summary>Results</summary>

```text
[0] Boutique Investment Banks: 2026 List | Articuler
    https://www.articuler.ai/resources/guides/boutique-investment-banks
    - Elite boutiques compete with Goldman Sachs and JPMorgan on large-cap M&A, restructuring and board advice. Evercore alone reported $3.27 billion in 2025 advisory fees. - Most elite boutiques are run from New York. Evercore, Moelis and PJT Partners all name New York as headquarters, and the rest hav
[1] New York Boutique Investment Banks | Street Of Walls
    https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/new-york-boutique-investment-banks
    Lightstone Securities, LLC | New York, NY Livingston Securities LLC | New York, NY Loughlin Meghji + Company | New York, NY Ludlow Capital, Inc. | New York, NY Luminary Capital | New York, NY M&A International, Inc. | New York, NY MacKenzie Partners | New York, NY Madison Park Group | New York, NY M
[2] The Top M&A Advisory Firms in New York, 2025 – First Page Sage
    https://firstpagesage.com/business/the-top-ma-advisory-firms-new-york
    ## M+A Squared M+A Squared is a boutique advisory firm specializing in cross border M&A transactions, providing clients with services designed for corporate divestiture, board advisory services, and growth advisory. Their advisors specialize in managing complex deal types, including carve outs, mark
[3] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    These firms have anywhere from ~5 to ~50 employees, with 1-2 offices, and they advise on smaller deals (usually under $50 million). Example firms include Marlin & Associates, Financo, Foros (questionable – as it does advise on some larger deals), KLR Group, Rivington Capital Advisors, India Brook Pa
[4] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | EBB Group of Texas | Frisco, TX | | | EBIT Associates | Lake Forest, IL | | | EC Mergers & Acquisitions | New York, NY | | | ECHELON Partners | Manhattan Beach, CA | | | Edge Healthcare Partners | Atlanta, GA | | | Edgemont Capital Partners | New York, NY | | | EdgePoint Capital Advisors | Beechwo
[5] Boutique and Middle-Market Investment Banks Last Updated
    https://mendoza-mbacareers.nd.edu/assets/465448/wsp_boutique_middle_market_investment_banks_vf.pdf
    Raleigh, NC EA Markets New York, NY EarlyBirdCapital New York, NY East Wind Advisors New York, NY EBB Group of Texas Frisco, TX EBIT Associates Lake Forest, IL EC Mergers & Acquisitions New York, NY ECHELON Partners Manhattan Beach, CA Edge Healthcare Partners Atlanta, GA Edgemont Capital Partners N
[6] Middle Market Investment Banks | PRIME exits
    https://www.pexits.com/post/top-middle-market-investment-banks
    William Blair is often considered a top-tier boutique investment bank with a firm grip on the middle market. They have a particularly strong reputation in M&A, equity c
... (530 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` ""boutique investment bank" New York founded small team exclusive financial advisor" → 8 results · 3.5 s

<details><summary>Results</summary>

```text
[0] Rodman & Renshaw
    https://www.rodm.com
    With a heritage spanning over 70 years, Rodman & Renshaw is a boutique investment bank focused on the lower middle market. Rodman & Renshaw, founded in 1951, is an investment banking firm based in New York City. We provide equity and debt financing, mergers and acquisitions support, and advisory ser
[1] Boutique Investment Banks: 2026 List | Articuler
    https://www.articuler.ai/resources/guides/boutique-investment-banks
    Evercore describes itself as "a leading global independent investment bank." Its Q4 2025 earnings release says it was founded in 1995 and is headquartered in New York. Advisory fees rose 34% in 2025, and the firm ended the year with 171 investment banking senior managing directors and about 2,570 em
[2] Ardea Partners
    https://www.ardeapartners.com
    # Strategic Advice. Trust & Partnership. Ardea Partners is a boutique investment bank that takes a differentiated approach to financial advisory services where we view our clients as partners. We aim to build long-term, trusting relationships such that our global team of experienced professionals ca
[3] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    These firms have anywhere from ~5 to ~50 employees, with 1-2 offices, and they advise on smaller deals (usually under $50 million). Example firms include Marlin & Associates, Financo, Foros (questionable – as it does advise on some larger deals), KLR Group, Rivington Capital Advisors, India Brook Pa
[4] Top 25 Lower Middle Market Investment Banks of 2022
    https://www.axial.net/forum/top-25-lower-middle-market-investment-banks-of-2022
    Industries: Consumer Goods, Financial Services, Industrials, Materials, Energy & Utilities, Retail, Technology, Business Services, Health Care, Consumer Services, Media, Real Estate, Life Sciences, Telecommunications “Northern Edge is a boutique investment bank with a core focus on sell-side financi
[5] Real Estate Investment Banking | Fifth Third Bank
    https://onlinebanking.53.com/content/fifth-third/en/commercial-banking/industries/investment-banking/mergers-acquisitions-advisory/real-estate.html
    Fifth Third Capital Markets Role: Exclusive Financial Advisor Transaction Type: M&A Advisory-Real Estate Monetization Industry: Healthcare Real Estate \Executed by Fifth Third Securities, Inc. \\Executed by H2C Securities Inc. We’re here to help: [...] Jadian Capital X ## Jadian Capital - Collection
[6] Stifel
    http://www.stifel.com
    More than 135 years old, and still thinking like a startup. Stifel is a diversified global wealth management and investment banking company focused on building relationships that help individuals, families, and organizations pursue their financial goals. The iconic image of the bull and bear shows t
[7] Mesirow | We invest in what matters
    https://www.mesirow.com
    Shawn brings more than 25 years of financial ser
... (252 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 18.8 s · 2,688 in / 137 out tokens · 4.9 s

> The Street of Walls NY list looks promising. I'll read it plus the First Page Sage NY M&A advisory list to collect candidates.

1. `read_page` https://firstpagesage.com/business/the-top-ma-advisory-firms-new-york → 9,769 characters (model saw 6,000), stored as `pages/9e4edf3c5f6b.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
*Last Updated:* January 2, 2025

This article ranks the top M&A advisory firms in New York. Our search pulled information from a total of 137 firms ([sources](#ny-m-a-firms-sources)), which were then narrowed down using 5 criteria:

- **Principal Experience Score (35%):** A 1.0-5.0 rating evaluating the experience of the firm’s partners, including (a) tenure at established [national M&A firms](https://firstpagesage.com/business/the-top-ma-advisory-firms-in-the-us/) and (b) personal involvement in the company’s deals.
- **Notable Rankings & Awards (30%):** Accolades and recognition from notable industry publications and organizations.
- **Total Annual Deals (25%):** A quantitative representation of how many deals the firm closes during the average calendar year, indicating overall deal success and team strength.
- **Client EBITDA Range (10%):** The average size of a firm’s clients, as taken from a range of proprietary data on the firm’s website or third-party data sites. While “bigger” deals do not necessarily mean “better” ones, firms which manage larger deals achieve success in more complex environments.

Using these filters, our team condensed the total firms to 7 finalists, on the table below, which were then ranked according to their overall performance in the initial search compared with their counterparts.

*NOTE: In this list, we feature M&A advisory firms as opposed to investment banks, though there is overlap between the two. If a firm primarily offers advisory services, they are included in our dataset.*

## The Top M&A Advisory Firms in New York

|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| **#** | **Name** | **Client EBITDA Range** | **Total Annual Deals** | **Principal Experience Score** | **Notable Rankings & Awards** | **Specialty** |
| 1 | Allen & Company | $20M-1B | 25-45 | 5.0 | #9 in M&A League Tables | Real Estate, Technology, and Media & Entertainment |
| 2 | [Houlihan Lokey](https://hl.com/contact-us/) | $30-50M | 550-650 | 4.6 | Bout
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

2. `read_page` https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/new-york-boutique-investment-banks → 19,530 characters (model saw 6,000), stored as `pages/7c72f5330ffc.txt` · 1.0 s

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

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 38.6 s · 6,147 in / 320 out tokens · 18.8 s

> Good candidate sources. Now I'll qualify a first batch of small NY firms: M+A Squared, Lenox Hill Capital Advisors, and Madison Park Group (a known small NY tech M&A boutique).

1. `qualify_firm` Madison Park Group (madisonparkgroup.com) → **review**: no_site_content · 8.2 s
   - raw Tavily responses: `tavily/0007-search.json`, `tavily/0008-extract.json`

2. `qualify_firm` M+A Squared (mna2.com) → **qualified** · 20.0 s
   - classifier: 3,196 in / 923 out tokens, 17.3 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: New York, hq_state: NY.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | M+A Squared is a boutique advisory firm specializing in cross-border mergers and acquisitions | https://www.mna2.com |
| firm_type | yes | Boutique M&A Advisory Firm | https://mna2.com/contact |
| hq | yes | M+A Squared LLC. 510 Fifth Avenue New York, NY 10036 | https://www.mna2.com/contact |
| sectors | yes | at the intersection of technology, media, communications, and life sciences | https://www.mna2.com |

   - raw Tavily responses: `tavily/0005-search.json`

3. `qualify_firm` Lenox Hill Capital Advisors (lenoxhillcapital.com) → **review**: hq_unverified · 37.2 s
   - classifier: 6,154 in / 2,079 out tokens, 31.6 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null, headcount: 4-4.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Lenox Hill Capital Advisors is a private advisory firm specializing in mergers & acquisitions. | https://www.lenoxhillcapital.com/about |
| firm_type | yes | The firm provides specialized investment banking and advisory services to private clients, including mergers & acquisitions transactions, private equity transac | https://www.lenoxhillcapital.com/about |
| headcount | yes | Sharif Tanamli MANAGING DIRECTOR | https://www.lenoxhillcapital.com/team |
| headcount | yes | Eric Feuillatte SENIOR ADVISOR | https://www.lenoxhillcapital.com/team |
| headcount | yes | Michael Guthammar SENIOR ADVISOR | https://www.lenoxhillcapital.com/team |
| headcount | yes | Kerry Rotolo SENIOR ADVISOR | https://www.lenoxhillcapital.com/team |
| sectors | yes | Lenox Hill Capital has advised clients in transactions in a wide variety of industries, including manufacturing, business services, consumer products and servic | https://www.lenoxhillcapital.com/about |
| sectors | yes | Automotive & Truck | https://www.lenoxhillcapital.com/experience |
| sectors | yes | Construction & Engineering Services | https://www.lenoxhillcapital.com/experience |
| sectors | yes | Financial & Insurance Services (FIG) | https://www.lenoxhillcapital.com/experience |
| sectors | yes | expertise in specialized industries, including: consumer products, industrial products, technology, communications, media & entertainment, construction & engine | https://www.lenoxhillcapital.com/team |

   - raw Tavily responses: `tavily/0006-search.json`

_After this turn: qualified 1/3; checked and not returned 2; searches left 13; page reads left 10; qualify calls left 12; tool calls left 33._

### Turn 4 · at 84.9 s · 6,544 in / 293 out tokens · 9.1 s

> One firm qualified so far. I'll qualify a second batch of small NY boutiques: DeSilva & Phillips, Marlin & Associates, and BMI.

1. `qualify_firm` Marlin & Associates (marlinllc.com) → **review**: no_site_content · 3.9 s
   - raw Tavily responses: `tavily/0010-search.json`, `tavily/0012-extract.json`

2. `qualify_firm` DeSilva & Phillips (desilvaphillips.com) → **qualified** · 18.4 s
   - classifier: 1,547 in / 833 out tokens, 14.9 s
   - pages read from the firm's site: 1

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | We are investment bankers for technology, media and marketing companies. | http://www.desilvaphillips.com |
| firm_type | yes | Our TMT team in New York provides M&A and corporate finance services to technology, media and marketing companies. | http://www.desilvaphillips.com |
| hq | yes | Our TMT team in New York provides M&A and corporate finance services | http://www.desilvaphillips.com |
| sectors | yes | We are investment bankers for technology, media and marketing companies. | http://www.desilvaphillips.com |

   - raw Tavily responses: `tavily/0009-search.json`

3. `qualify_firm` BMI Mergers (bmimergers.com) → **rejected**: outside_criteria:state:PA · 232.1 s
   - classifier: 4,499 in / 2,858 out tokens, 230.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Philadelphia, hq_state: PA.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | We are experienced merger and acquisition advisors, business brokers, and M&A investment bankers. We specialize in the sale of privately held businesses primari | https://www.bmimergers.com/bmi-in-the-top-20-national-list-of-lower-middle-market-investment-bankers-2021 |
| firm_type | yes | Local M&A Firm captures slot in the Top 20 national list of Lower Middle Market Investment Bankers | https://www.bmimergers.com/bmi-in-the-top-20-national-list-of-lower-middle-market-investment-bankers-2021 |
| hq | yes | Philadelphia, PA – April 22, 2021…BMI Mergers & Acquisitions, a national M&A firm based in Philadelphia | https://www.bmimergers.com/bmi-in-the-top-20-national-list-of-lower-middle-market-investment-bankers-2021 |
| sectors | yes | BMI Mergers & Acquisitions has extensive M&A experience across a range of business services sectors, including marketing, government services, architecture, sta | https://www.bmimergers.com/industry/business-services |
| sectors | **no** | business services firms including security, janitorial, facilities, field services, and more | - |

   - raw Tavily responses: `tavily/0011-search.json`

_After this turn: qualified 2/3; checked and not returned 4; searches left 13; page reads left 10; qualify calls left 9; tool calls left 30._

### Turn 5 · at 326.0 s · 6,939 in / 334 out tokens · 9.0 s

> Two qualified so far. I'll try three more small NY firms from the Street of Walls list: Allomet Partners, EC Mergers & Acquisitions, and Akin Bay Company.

1. `qualify_firm` Allomet Partners (allometpartners.com) → **review**: no_site_content · 2.3 s
   - raw Tavily responses: `tavily/0013-search.json`, `tavily/0016-extract.json`

2. `qualify_firm` EC Mergers & Acquisitions (ecmga.com) → **review**: no_site_content · 10.4 s
   - pages read from the firm's site: 1
   - raw Tavily responses: `tavily/0014-search.json`, `tavily/0017-extract.json`

3. `qualify_firm` Akin Bay Company (akinbay.com) → **qualified** · 23.4 s
   - classifier: 3,857 in / 1,128 out tokens, 19.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 2-2.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | For the last 33 years Akin Bay Company (''AB'') has been a premier independent U.S. based middle market investment banking and advisory firm. The firm provides  | https://akinbay.com |
| hq | yes | New York Office 780 Third Ave, 32nd Floor New York, NY 10017 USA | https://www.akinbay.com/contact-us |
| headcount | yes | James B. RybakoffPresident and CEO | https://www.akinbay.com/our-team |
| headcount | **no** | Brian Moore | - |
| sectors | yes | AB covers 6 industry sectors and 40 specific industries. | https://akinbay.com |

   - raw Tavily responses: `tavily/0015-search.json`

_After this turn: qualified 3/3; checked and not returned 6; searches left 13; page reads left 10; qualify calls left 6; tool calls left 27._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 437 | 204 | 6.6 s |
| act | 5 | 0 | 23,266 | 1,171 | 45.4 s |
| classify_firm | 5 | 0 | 19,253 | 7,821 | 313.7 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 2 | 0 | 6.9 s |
| read_page | 2 | 0 | 1.3 s |
| qualify_firm | 9 | 0 | 355.8 s |

Totals: 349.4 s; 42,956 input and 9,196 output tokens; 0 model calls without token counts; about 17 Tavily credits.
