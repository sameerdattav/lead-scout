# Run ny-any-3

> **Partial**: 0 of 3 firms found. Stopped because: max_model_calls. 979.9 s, 30 model calls, 231,428 tokens, 24 tool calls, about 27 Tavily credits.

| Criteria | |
|---|---|
| States | NY |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 3 |
| Models | agent: `glm-4.7-flash:free`, classifier: `glm-4.7-flash:free` |
| Input id, code version | ny-any-3, 4424ad9-dirty |

## Result

Shortfall: 0 of 3 firms verified; stopped because max_model_calls; 9 checked firms did not pass, 0 checks failed with errors

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Adams & Royer Inc | - | unresolved | could not find the firm's own website |
| Achelous Partners | achelous.com | review | type_evidence_unverified |
| Acadian Capital Group | acadiancap.com | rejected | type:private_equity_or_vc |
| MergersCorp | - | unresolved | could not find the firm's own website |
| Allen & Company | - | unresolved | could not find the firm's own website |
| FE International | feinternational.com | review | hq_unverified |
| LSH Partners | lshpartners.com | review | hq_unverified |
| Republic Capital Group | republiccg.com | review | hq_unverified |
| Oberon Securities | oberonsecurities.com | review | type_evidence_unverified |

## Plan

Search for "top NY boutique investment banks" to find candidate lists.
Read ranking pages to extract firm names.
Qualify firms using `qualify_firm` to check HQ, type, and headcount.
Stop when 3 firms are qualified.

_Planning call: 430 in / 556 out tokens, 8.2 s._

## Steps

### Turn 1 · at 57.3 s · 922 in / 46 out tokens · 47.7 s

> Search for "top NY boutique investment banks" to find candidate lists.

1. `web_search` "top NY boutique investment banks" → 8 results · 2.3 s

<details><summary>Results</summary>

```text
[0] Investment Banks in NYC: 18 Firms by Tier | Articuler
    https://www.articuler.ai/resources/guides/investment-banks-in-nyc
    ## FAQ What are the top investment banks in NYC? The bulge bracket banks headquartered in New York are JPMorgan Chase, Goldman Sachs, Morgan Stanley and Citi, with Bank of America running its executive offices from One Bryant Park. The leading elite boutiques in New York are Evercore, Lazard, PJT Pa
[1] New York Boutique Investment Banks | Street Of Walls
    https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/new-york-boutique-investment-banks
    New York Boutique Investment Banks: Acadia Capital Advisors | New York, NY Achelous Partners, LLC | New York, NY Adams & Royer Inc. | New York, NY Adelphia Capital, LLC | New York, NY Advanced Funding Solutions, LLC | New York, NY Aegis Capital Corporation | New York, NY Aegis Energy Advisors Corp. 
[2] Top 20 Boutique investment banks based in New York, United States
    https://revenuebase.ai/companies/boutique-investment-banks/united-states/new-york
    “Needham & Company, LLC is a nationally recognized investment banking and asset management Firm focused solely on growth companies and their investors.” Recorded description excerpt · November 6, 2026Open company data in RevenueBase ↗Free signup required. 18Brean Capital, LLCbreancapital.com HQ: New
[3] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Galileo Global Advisors | New York, NY | | | GB Capital Markets | Milburn, NJ | | | GLC Advisors & Co. | New York, NY | | | Global Capital Finance Americas | White Plains, NY | | | Global Capital Markets Incorporated | Irvine, CA | | | Goldmark Advisers | Mamaroneck, NY | | | Goodrich Capital | Ne
[4] Top Investment Banking Firms | Most Prestigious Banks
    https://vault.com/best-companies-to-work-for/banking/most-prestigious-banking-companies
    SCORE 5.183 2025 Ranking #20 Image 20: UBS View Profile #20 ## LionTree LLC LionTree is a prestigious investment banking boutique that closes high-profile media and entertainment transactions. Recently, its growing mergers and acquisitions unit worked on the sales of Serial to the New York Times, an
[5] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    For example, Cain Brothers was a well-known ISB in the healthcare sector until KeyBanc acquired it in 2017. And KBW (Keefe, Bruyette & Woods) was a top ISB in financial services until Stifel acquired it in 2013. Both firms still operate somewhat independently within larger organizations. You could m
[6] Palazzo - Palazzo
    https://www.palazzonyc.com
    PALAZZO is a boutique investment bank with a singular focus on creating value for our clients. The firm is unique in its ability to offer a powerful combination of investment banking and advisory services, all designed to maxim
... (453 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 14; page reads left 12; qualify calls left 15; tool calls left 39._

### Turn 2 · at 74.7 s · 1,789 in / 64 out tokens · 15.2 s

> Read the Street of Walls page to extract candidate firm names.

1. `read_page` https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/new-york-boutique-investment-banks → 19,530 characters (model saw 6,000), stored as `pages/7c72f5330ffc.txt` · 0.9 s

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

   - raw Tavily responses: `tavily/0002-extract.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 14; page reads left 11; qualify calls left 15; tool calls left 38._

### Turn 3 · at 81.9 s · 3,784 in / 159 out tokens · 6.2 s

> Qualify Acadia Capital Advisors, Achelous Partners, LLC, and Adams & Royer Inc. to check HQ, type, and headcount.

1. `qualify_firm` Adams & Royer Inc → **unresolved**: could not find the firm's own website · 44.0 s
   - resolve_domain: 771 in / 486 out tokens, 42.1 s (failed)
   - raw Tavily responses: `tavily/0005-search.json`

2. `qualify_firm` Achelous Partners, LLC → **review**: type_evidence_unverified · 44.2 s
   - classifier: 4,488 in / 940 out tokens, 40.5 s
   - pages read from the firm's site: 6
   - raw Tavily responses: `tavily/0004-search.json`, `tavily/0007-search.json`

3. `qualify_firm` Acadia Capital Advisors → **rejected**: type:private_equity_or_vc · 228.3 s
   - classifier: 4,518 in / 1,534 out tokens, 224.3 s
   - pages read from the firm's site: 6
   - raw Tavily responses: `tavily/0003-search.json`, `tavily/0006-search.json`

_After this turn: qualified 0/3; checked and not returned 3; searches left 14; page reads left 11; qualify calls left 12; tool calls left 35._

### Turn 4 · at 325.3 s · 3,896 in / 82 out tokens · 15.1 s

> Search for "NY M&A advisory firms" to find additional candidate firms.

1. `web_search` "NY M&A advisory firms" → 8 results · 2.0 s

<details><summary>Results</summary>

```text
[0] The Top M&A Advisory Firms in New York, 2025 – First Page Sage
    https://firstpagesage.com/business/the-top-ma-advisory-firms-new-york
    | | | | | | | | --------- | # | Name | Client EBITDA Range | Total Annual Deals | Principal Experience Score | Notable Rankings & Awards | Specialty | | 1 | Allen & Company | $20M-1B | 25-45 | 5.0 | #9 in M&A League Tables | Real Estate, Technology, and Media & Entertainment | | 2 | Houlihan Lokey |
[1] Top M&A Advisors in New York | Lower Middle Market
    https://northeasternadvisors.com/top-ma-advisors-new-york
    | Segment | Representative firms | Usually considered for | --- | Large cap and global | Goldman Sachs, JPMorgan, Morgan Stanley, Evercore, Centerview Partners | Public companies, very large private companies, global transactions and board assignments | | Institutional middle market | Houlihan Lokey
[2] Top New York M&A Advisory Firms with Recent Private M&A Activity
    https://www.axial.net/forum/companies/new-york-m-a-advisory-firms
    A. Buchholtz & Company team members have closed hundreds of transactions. They have worked in virtually all industries and have served as trusted advisors to many companies when buying or selling their businesses. ​If you are looking for straight-forward, transparent process management and advice on
[3] MidCap Advisors | Lower Middle Market M&A Advisory
    https://midcapadvisors.com
    New York, NY [email] # Contact Douglas T. Hendrickson ### Contact Douglas T. Hendrickson Let’s start a conversation about your company’s strategic goals and vision for the future. Go to Bio Go to Bio John D. Poppe, Jr. Midcap Advisor logo #### John D. Poppe, Jr. Co-fou
[4] Middle market M&A advisory firms — Bradley Woods & Co.
    https://bradleywoods.com/middle-market-m-and-a-advisory-firms
    ### BRADLEY WOODS & CO. LTD. 711 3rd Avenue, Suite 1802 New York, NY 10017 [...] # Bradley Woods & Co. aditya-vyas-mHdATQY9fIU-unsplash.jpg ✔ One of the oldest firms on Wall Street ✔ Extensive network ✔ Small-to-middle market companies # Middle Market M&A Advisory Firms [...] Middle market M&A advis
[5] M&A Tax Services NYC | Business Tax Consulting | Tax Advisor
    https://www.leoberwick.com/new-york
    If the United States can be said to be at the center of M&A deal flows, then New York City is at the heart of domestic and international M&A transactions. In 2019, New York City saw $2 trillion worth of M&A deals struck in the first half of 2019.\ Located in the world’s financial capital, Leo Berwic
[6] M&A Advisory | Cohen & Co
    https://www.cohenco.com/services/advisory-services/m-a-advisory
    We provide services ranging from consulting on specific issues to coordinating an entire transaction process. Our streamlined process involves: Assessing client objectives, analyzing the relative values of alternative strategies and recommending tactical approaches Targeting, contacting and negotiat
[7] M&A Advisory Services - MarshBerry
    https://www.marshberry.com/solutions/inves
... (338 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0008-search.json`

_After this turn: qualified 0/3; checked and not returned 3; searches left 13; page reads left 11; qualify calls left 12; tool calls left 34._

### Turn 5 · at 340.7 s · 4,764 in / 73 out tokens · 13.4 s

> Read the First Page Sage page to extract candidate firm names.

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

   - raw Tavily responses: `tavily/0009-extract.json`

_After this turn: qualified 0/3; checked and not returned 3; searches left 13; page reads left 10; qualify calls left 12; tool calls left 33._

### Turn 6 · at 348.2 s · 6,359 in / 103 out tokens · 7.1 s

> Qualify Allen & Company, FE International, and MergersCorp to check HQ, type, and headcount.

1. `qualify_firm` MergersCorp → **unresolved**: could not find the firm's own website · 70.7 s
   - resolve_domain: 358 in / 527 out tokens, 69.8 s (failed)
   - raw Tavily responses: `tavily/0012-search.json`

2. `qualify_firm` Allen & Company → **unresolved**: could not find the firm's own website · 78.1 s
   - resolve_domain: 703 in / 711 out tokens, 72.8 s (failed)
   - raw Tavily responses: `tavily/0010-search.json`

3. `qualify_firm` FE International → **review**: hq_unverified · 81.3 s
   - classifier: 6,034 in / 931 out tokens, 76.4 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | FE International is an award-winning strategic advisor for technology businesses | https://www.feinternational.com/about-us |
| firm_type | yes | Investment banking built for the middle market including M&A, private capital placement, and valuation services provided by FE Capital Markets | https://www.feinternational.com/industries/agency-marketing-solutions |
| firm_type | yes | FE International, a leading technology M&A advisory firm | https://www.feinternational.com/blog/allan-mooney-partner-fe-international |
| firm_type | yes | FE International's highly specialized and proven advisors are dedicated to serving the middle-market tech sector | https://www.feinternational.com/services/private-sales-and-acquisitions |
| firm_type | yes | We are an independent firm and specialize in select technology sectors | https://www.feinternational.com/services/investment-banking |

   - raw Tavily responses: `tavily/0011-search.json`, `tavily/0013-search.json`

_After this turn: qualified 0/3; checked and not returned 6; searches left 13; page reads left 10; qualify calls left 9; tool calls left 30._

### Turn 7 · at 538.6 s · 6,618 in / 85 out tokens · 109.1 s

> Search for "NY restructuring advisory firms" to find additional candidate firms.

1. `web_search` "NY restructuring advisory firms" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] Association of Insolvency & Restructuring Advisors -
    https://aira.org/AC23/sponsors
    Kramer Levin provides proactive, creative and pragmatic solutions that address today’s most challenging legal issues. The firm is headquartered in New York with offices in Silicon Valley, Washington, DC, and Paris and fosters a strong culture of involvement in public and community service. For more 
[1] Duane Morris LLP - Business Reorganization and Financial Restructuring
    https://www.duanemorris.com/practices/businessreorganizationandfinancialrestructuring.html
    Duane Morris has bankruptcy, restructuring and creditors' rights lawyers in many major business and financial centers, including New York, Wilmington, San Francisco, Philadelphia, Dallas, Chicago, North Jersey and Singapore. ### Range of Services #### Creditors’ Rights and Advisory Services [...] In
[2] Turnaround & Restructuring consulting | AlixPartners
    https://www.alixpartners.com/what-we-do/turnaround-restructuring
    Chicago Contact on LinkedInContact by e-mail David Orlofsky Americas Co-Leader, Turnaround & Restructuring New York Contact by e-mail Simon Appell EMEA Co-Leader, Turnaround & Restructuring Contact by e-mail Axel Schulte EMEA Co-Leader, Turnaround & Restructuring Contact on LinkedInContact by e-mail
[3] Restructuring - Weil, Gotshal & Manges LLP
    https://www.weil.com/experience/practices/restructuring
    the most highly regarded publications globally including, most recently ranked Band 1 by Chambers for Bankruptcy/Restructuring: The Elite – USA – Nationwide and Bankruptcy/Restructuring: The Elite – New York; Tier 1 by Legal 500 for Finance: Restructuring (including Bankruptcy) – Corporate; Tier 1 b
[4] Restructuring Lawyers | Latham & Watkins LLP | Global Law Firm
    https://www.lw.com/en/practices/restructuring
    Our team — one of the world’s largest restructuring and special situations practices — advises the full array of stakeholders involved with financially distressed businesses, including debtors and issuers of both public and private securities, all types of creditors, equity holders, new investors, b
[5] Turnaround and Restructuring | Cohen & Co
    https://www.cohenco.com/services/advisory-services/turnaround-and-restructuring
    ### Our Turnaround & Restructuring Services We will help you not only identify a thoughtful strategy to stabilize the business, but also implement the strategy and position you for success moving forward. #### Restructuring & Turnaround Advisory Services [...] Our experienced turnaround and restruct
[6] Expert Financial Restructuring Services Los Angeles & Newport Beach CA | Avant Advisory Group
    https://avantadvisory.com/turnaround-financial-restructuring
    Psalms 78:72 (NLT) verse background #### Sign up to receive Avant news and updates footer-la #### Los Angeles [phone] footer-nb #### Newport Beach [phone] footer-sac #### Sacramento [phone] footer-mia #### Miami [phone] footer-ny #### New York City [phone] Soci
... (448 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0014-search.json`

_After this turn: qualified 0/3; checked and not returned 6; searches left 12; page reads left 10; qualify calls left 9; tool calls left 29._

### Turn 8 · at 667.3 s · 7,808 in / 85 out tokens · 126.9 s

> Search for "NY boutique investment bank restructuring advisory" to find firms that explicitly mention restructuring.

1. `web_search` "NY boutique investment bank restructuring advisory" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] Boutique Investment Banks: 2026 List | Articuler
    https://www.articuler.ai/resources/guides/boutique-investment-banks
    Centerview Partners calls itself "an independent investment bank" and a "tight-knit partnership." It says it was founded in 2006 and has offices in New York, London, Paris, Menlo Park and San Francisco. Services are strategic advisory, independent board advice, restructuring and recapitalization, an
[1] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    > Definition: A boutique investment bank is a non-full-service firm that focuses on M&A Advisory or Restructuring, rather than capital markets, and that advises on deals that are significantly smaller ($50 – $100 million range or less) than those of bulge bracket or middle market banks; these deals 
[2] Special Situations Investment Banking | Harney Capital
    https://www.harneycapital.com
    One relationship gives a client both the operational work of a turnaround and the execution of a transaction. Turnaround & restructuring advisory Direct lenders, credit funds, specialty finance and ABL providers, SBIC funds, family offices, and sale-leaseback investors, engaged regularly rather than
[3] Top Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/investment-banks
    FINNEA Group is a premier financial services provider offering tailored solutions in investment banking, financial planning & analysis, and restructuring & turnaround advisory. Built on strong principles, FINNEA is focused on serving middle market companies and provides each client with unique and c
[4] Home | PJT Partners
    https://www.pjtpartners.com
    Our highly experienced Strategic Advisory teams offer clients innovative and differentiated advice paired with old-world, high-touch service. #### Restructuring & Special Situations PJT Partners remains consistently atop the global restructuring league table rankings and was recognized as IFR’s Rest
[5] LSH Partners | Independent Investment Bank
    https://www.lshpartners.com
    Lower Manhattan skyline seen from the harbor in late-afternoon light 40°45'18.0"N 73°58'18.4"W ### New York LSH Partners Independent Investment Bank LSH Partners is an independent NYC-based boutique merchant bank providing corporate finance and private capital advisory services to clients in the fin
[6] Home
    https://hl.com
    ## Services Corporate Finance Mergers and Acquisitions Capital Solutions Board Advisory Services Financial Restructuring Financial and Valuation Advisory Portfolio Valuation and Fund Advisory Transaction Opinions Corporate Valuation Advisory Services Transaction Advisory Services Real Estate Valuati
[7] Perella Weinberg Partners
    https://pwpartners.com
    — PETER A. WEINBERG We pride ourselves on talent, integrity and intellect. Our team consists of exceptional individuals who, through collaboration and sharing o
... (140 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0015-search.json`

_After this turn: qualified 0/3; checked and not returned 6; searches left 11; page reads left 10; qualify calls left 9; tool calls left 28._

### Turn 9 · at 695.1 s · 8,524 in / 57 out tokens · 26.0 s

> Read the LSH Partners page to confirm its details.

1. `read_page` https://www.lshpartners.com → 14,001 characters (model saw 6,000), stored as `pages/4a62a9a76946.txt` · 0.9 s

<details><summary>Page text the model saw</summary>

```text
![Lower Manhattan skyline seen from the harbor in late-afternoon light](https://www.lshpartners.com/assets/img/nyc-harbor.jpg)

40°45'18.0"N 73°58'18.4"W

### New York

LSH Partners

Independent Investment Bank

LSH Partners is an independent NYC-based boutique merchant bank providing corporate finance and private capital advisory services to clients in the financial services and other selected industries.

The Firm

Cross-Border Focus

Loeb Spencer House Partners (“LSHP”) was formed over a decade ago as a strategic alliance between LSH Partners and Spencer House Partners. Together we advise financial institutions, aiming to provide clients with top-tier senior guidance, devoid of conflicts, while maintaining the utmost discretion and integrity.

Cross-Border Advisory

51°30'20.2"N 0°08'25.4"W

Spencer House Partners

Sector Focus

Our senior bankers have spent decades advising a broad range of clients including financial institutions and their key stakeholders on numerous types of transactions.

Our Services

We aim to be our clients’ trusted advisor, building long-term relationships that extend well beyond any single transaction. We measure success in years, not quarters.

Selected Transactions

Asset Management

On its merger with

Wealth Management

On its sale to

Fundraise for

On its acquisition of

On its combination with

On its minority sale to

\* Transactions completed by LSH professionals during their employment at a prior firm

SH Deals completed by Spencer House Partners

Principal Investing

The Loeb/Kempner family has an investing history dating back more than a century, starting with Carl M. Loeb leading a management buyout of American Metal Company from the United States Government in 1919. LSH Partners’ professionals are always on the lookout for unique opportunities to make proprietary investments in situations where our skills, experience and expertise can add value to a business. Our investments are funded from the capital of our professionals
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0016-extract.json`

_After this turn: qualified 0/3; checked and not returned 6; searches left 11; page reads left 9; qualify calls left 9; tool calls left 27._

### Turn 10 · at 699.6 s · 9,465 in / 69 out tokens · 3.5 s

> Qualify LSH Partners to check HQ, type, and headcount.

1. `qualify_firm` LSH Partners (lshpartners.com) → **review**: hq_unverified · 12.0 s
   - classifier: 3,933 in / 614 out tokens, 9.5 s
   - pages read from the firm's site: 6
   - raw Tavily responses: `tavily/0017-search.json`

_After this turn: qualified 0/3; checked and not returned 7; searches left 11; page reads left 9; qualify calls left 8; tool calls left 26._

### Turn 11 · at 716.1 s · 10,039 in / 70 out tokens · 4.5 s

> Search for "NY boutique investment bank capital advisory" to find firms that mention capital advisory.

1. `web_search` "NY boutique investment bank capital advisory" → 8 results · 1.5 s

<details><summary>Results</summary>

```text
[0] Republic Capital Group: Boutique investment bank in New York, NY | Advisor1
    https://www.advisor1.com/firms/republic-capital-group
    # Republic Capital Group New York, NY Middle market investment bank providing M&A advisory, capital solutions, enterprise advisory and private investments, primarily for wealth and asset management firms, entrepreneurs and private companies. ## At a glance Firm type Boutique investment bank Headquar
[1] EVP, Capital Markets Job | Boutique Bank | New York, NY
    https://www.jrgpartners.com/jobs/evp-capital-markets-boutique-investment-bank-new-york-ny
    Title: EVP, Capital Markets Job | Boutique Bank | New York, NY ## Role Overview for EVP, Capital Markets with a Boutique Investment Bank – New York, NY. JRG Partners is proud to represent a premier, results-driven boutique investment bank in their search for an exceptional Executive Vice President (
[2] Investment Banking Associate at Boutique Investment Bank — White Plains, NY | LinkedIn Jobs
    https://www.linkedin.com/jobs/view/investment-banking-associate-at-boutique-investment-bank-4436800633
    Title: Investment Banking Associate at Boutique Investment Bank — White Plains, NY | LinkedIn Jobs ### Investment Banking Associate. **Are you a high-performing M&A professional ready to escape the relentless large bank grind without downshifting your career trajectory?** Our Client offers a sophist
[3] $134k-$237k Boutique Investment Banking Jobs Manhattan, NY
    https://www.ziprecruiter.com/Jobs/Boutique-Investment-Banking/-in-Manhattan,NY
    Title: $134k-$237k Boutique Investment Banking Jobs Manhattan, NY Finance Associate, Loan Management The Asian Infrastructure **Investment Bank** (AIIB) is a multilateral development **bank** whose mission is financing Infrastructure for Tomorrow in Asia and beyond ... Our client, an elite **investm
[4] KPMG Acquires Boutique Investment Bank St. Charles Capital - WSJ
    https://www.wsj.com/articles/kpmg-acquires-boutique-investment-bank-st-charles-capital-1403800611?gaa_at=eafs&gaa_n=AWEtsqcu-bHGvQ2fUKMXp3-XskpNJ5PHHbD1hspE4gLTOPXJ5dOAsU5kiB3D&gaa_ts=6933e065&gaa_sig=nh0Rkd6cIHYKGcD04yMmB2qgUHsf7K2ioX_BSiPVoh_bmAnx41Ixl4-TC2v-Nfuo6PkdCHkN8D9D--ZyQluqIw%3D%3D
    Title: KPMG Acquires Boutique Investment Bank St. Charles Capital - WSJ KPMG LLP's advisory arm is buying boutique investment bank St. Charles Capital in a deal designed to bolster the firm's capabilities as an adviser on middle-market mergers and acquisitions. KPMG Corporate Finance LLC is buying D
[5] KPMG Acquires Boutique Investment Bank St. Charles Capital - WSJ
    https://www.wsj.com/articles/kpmg-acquires-boutique-investment-bank-st-charles-capital-1403800611?gaa_at=eafs&gaa_n=AWEtsqe8d5E-PK9p2L1iTiNKeiPITA5txK7Z7d-6FM0M5_6Ney29Wr0X0dMa&gaa_ts=6933e065&gaa_sig=5B0vkLyrUitdiinZYVG-ojs6hH0F0el23QrLnWIjSiJWKWFVz93RXv9qX4JG60M88Ox_VyqnFNpuQJPRxX5BjA%3D%3D
    Title: KPMG Acquires Boutique Investment Bank St. Charles Capital - WSJ KPMG LLP's advisory arm 
... (1,102 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0018-search.json`

_After this turn: qualified 0/3; checked and not returned 7; searches left 10; page reads left 9; qualify calls left 8; tool calls left 25._

### Turn 12 · at 723.4 s · 11,242 in / 63 out tokens · 5.8 s

> Read the Advisor1 page to confirm Republic Capital Group's details.

1. `read_page` https://www.advisor1.com/firms/republic-capital-group → 2,464 characters (model saw 2,464), stored as `pages/e7009400a312.txt` · 0.8 s

<details><summary>Page text the model saw</summary>

```text
# Republic Capital Group

New York, NY

Middle market investment bank providing M&A advisory, capital solutions, enterprise advisory and private investments, primarily for wealth and asset management firms, entrepreneurs and private companies.

## At a glance

Firm type

Boutique investment bank

Headquarters

New York, NY

Offices listed

[New York, NY](https://www.advisor1.com/states/new-york); [Dallas, TX](https://www.advisor1.com/states/texas); [Chicago, IL](https://www.advisor1.com/states/illinois); [Winter Park, FL](https://www.advisor1.com/states/florida); [Houston, TX](https://www.advisor1.com/states/texas)

Stated deal size

Not published

Services

Sell-side M&A, Buy-side M&A, Capital raising, Valuation, Fairness opinions

Sell-side / buy-side

Both

FINRA

Registered broker-dealer: Republic Capital Group, CRD 334963, SEC 8-71334. [View on BrokerCheck](https://brokercheck.finra.org/firm/summary/334963)

Website

[republiccapgroup.com](https://republiccg.com/)

Advisor1 Index

Not yet scored

We score a firm only when at least 3of the nine public signals are available. This firm has 2, so it is left out of rankings rather than ranked low on missing data. Firms can add what is missing by [claiming the listing](https://www.advisor1.com/claim)(free); claims are checked against the firm's own website.

Not found in our sources: named as financial advisor in an sec 8-k filing since 2025; founding year stated on the firm's website; process described on the firm's website; fees published; deal size or client size published; typical timeline stated; number of transactions stated.

## Process

The firm's website does not describe its process in the pages we read. Ask for it in your first meeting; the [engagement letter checklist](https://www.advisor1.com/guides/questions-before-signing-an-engagement-letter) helps.

Fees: not published. See [how M&A fees usually work](https://www.advisor1.com/guides/ma-fee-structures-lehman-formula).

## Sources

- [https://republicc
... (464 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0019-extract.json`

_After this turn: qualified 0/3; checked and not returned 7; searches left 10; page reads left 8; qualify calls left 8; tool calls left 24._

### Turn 13 · at 727.4 s · 11,523 in / 91 out tokens · 3.3 s

> Qualify Republic Capital Group to check HQ, type, and headcount.

1. `qualify_firm` Republic Capital Group (republiccg.com) → **review**: hq_unverified · 55.8 s
   - classifier: 3,866 in / 1,223 out tokens, 54.2 s
   - pages read from the firm's site: 6
   - raw Tavily responses: `tavily/0020-search.json`

_After this turn: qualified 0/3; checked and not returned 8; searches left 10; page reads left 8; qualify calls left 7; tool calls left 23._

### Turn 14 · at 831.0 s · 11,630 in / 112 out tokens · 47.8 s

> Search for "NY boutique investment bank 200 employees" to find firms with explicit headcount information.

1. `web_search` "NY boutique investment bank 200 employees" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    -200+ employees on LinkedIn -Focus on Asia deals -9 locations -Average transaction size is unclear, but if the sizes are all undisclosed, they’re probably small Some people would say regional boutique because of the last point, but it’s probably closer to ISB judging by the headcount. Reply 17. Joey
[1] Top Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/investment-banks
    Oberon Securities is a New York based boutique investment bank that addresses the financial needs of emerging and mid-size businesses across a broad range of industries. Our company was founded in 2001 by senior professionals who have extensive Wall Street experience in investment banking, venture c
[2] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Firm Name | HQ Location | Website | | 375 Park Associates | New York, NY | | | 41 North | Newport Beach, CA | | | 7 Mile Advisors | Charlotte, NC | | | A.E. Rosica & Co. | Ocean City, NJ | | | Aaron Capital | Columbus, GA | | | Aaron, Bell International | Denver, CO | | | Aberdeen Advisors | St. P
[3] Our Investment Banking Team | Ziegler
    https://www.ziegler.com/what-we-do/investment-banking/our-team
    Prior to joining Ziegler, Jack was an investment banking analyst at Brocair Partners, a New York-based boutique investment bank, where he advised companies within various healthcare sectors including behavioral health, medical technology, and provider business processes outsourcing. Jack graduated f
[4] Paulson Investment Company, LLC | LinkedIn
    https://www.linkedin.com/company/paulson-investment-co-
    Investment Company has earned national distinction as a premier boutique investment bank. Since 2014, we have focused on the small to mid-cap markets and have participated in over 175 public and private offerings while raising approximately $1 billion in financings in that time. We are a full-servic
[5] Top Investment Banking Firms | Most Prestigious Banks
    https://vault.com/best-companies-to-work-for/banking/most-prestigious-banking-companies
    View Profile #36 ## Mizuho Americas Tokyo-based Mizuho Financial Group is one of the largest financial institutions in the world, with approximately $2 trillion in assets and 65,000 employees. In the Americas, Mizuho is headquartered in New York City and operates through the following groups: bankin
[6] Bridgepoint Investment Banking Chicago Office: Careers, Perks + Culture | Built In Chicago
    https://www.builtinchicago.org/company/bridgepoint-investment-banking
    Bridgepoint Investment Banking is a market-leading boutique investment bank that serves clients over their corporate lifecycles by providing capital raising and M&A advisory solutions. Bridgepoint is a tenacious, creative and
... (470 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0021-search.json`

_After this turn: qualified 0/3; checked and not returned 8; searches left 9; page reads left 8; qualify calls left 7; tool calls left 22._

### Turn 15 · at 862.1 s · 12,452 in / 68 out tokens · 29.5 s

> Read the Axial page to confirm Oberon Securities' details.

1. `read_page` https://www.axial.net/forum/companies/investment-banks → 36,507 characters (model saw 6,000), stored as `pages/45518c94eec8.txt` · 1.0 s

<details><summary>Page text the model saw</summary>

```text
[Sign In](https://network.axial.net/sign-in)
[Get Started](https://www.axial.net/request-information?utm_campaign=navbar-join)

Filters

[Atlanta](/forum/companies/atlanta-investment-banks)
[Austin](/forum/companies/austin-investment-banks)
[Boston](/forum/companies/boston-investment-banks)
[Bridgeport](/forum/companies/bridgeport-investment-banks)
[Charlotte](/forum/companies/charlotte-investment-banks)
[Chicago](/forum/companies/chicago-investment-banks)
[Cleveland](/forum/companies/cleveland-investment-banks)
[Dallas](/forum/companies/dallas-investment-banks)
[Denver](/forum/companies/denver-investment-banks)
[Detroit](/forum/companies/detroit-investment-banks)
[Houston](/forum/companies/houston-investment-banks)
[Los Angeles](/forum/companies/los-angeles-investment-banks)
[Miami](/forum/companies/miami-investment-banks)
[Minneapolis](/forum/companies/minneapolis-investment-banks)
[Nashville](/forum/companies/nashville-investment-banks)
[New York](/forum/companies/new-york-investment-banks)
[Philadelphia](/forum/companies/philadelphia-investment-banks)
[Phoenix](/forum/companies/phoenix-investment-banks)
[Richmond](/forum/companies/richmond-investment-banks)
[San Diego](/forum/companies/san-diego-investment-banks)
[San Francisco](/forum/companies/san-francisco-investment-banks)
[Seattle](/forum/companies/seattle-investment-banks)
[Tampa](/forum/companies/tampa-investment-banks)
[Washington, DC](/forum/companies/washington-dc-investment-banks)

[Arizona](/forum/companies/arizona-investment-banks)
[California](/forum/companies/california-investment-banks)
[Colorado](/forum/companies/colorado-investment-banks)
[Connecticut](/forum/companies/connecticut-investment-banks)
[Florida](/forum/companies/florida-investment-banks)
[Georgia](/forum/companies/georgia-investment-banks)
[Illinois](/forum/companies/illinois-investment-banks)
[Maryland](/forum/companies/maryland-investment-banks)
[Massachusetts](/forum/companies/massachusetts-investment-banks)
[Michigan](/forum/co
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0022-extract.json`

_After this turn: qualified 0/3; checked and not returned 8; searches left 9; page reads left 7; qualify calls left 7; tool calls left 21._

### Turn 16 · at 867.9 s · 14,087 in / 71 out tokens · 4.7 s

> Search within the Axial page for "Oberon" to locate the firm's details.

1. `read_page` https://www.axial.net/forum/companies/investment-banks → 36,507 characters (model saw 6,000), stored as `pages/45518c94eec8.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
[Sign In](https://network.axial.net/sign-in)
[Get Started](https://www.axial.net/request-information?utm_campaign=navbar-join)

Filters

[Atlanta](/forum/companies/atlanta-investment-banks)
[Austin](/forum/companies/austin-investment-banks)
[Boston](/forum/companies/boston-investment-banks)
[Bridgeport](/forum/companies/bridgeport-investment-banks)
[Charlotte](/forum/companies/charlotte-investment-banks)
[Chicago](/forum/companies/chicago-investment-banks)
[Cleveland](/forum/companies/cleveland-investment-banks)
[Dallas](/forum/companies/dallas-investment-banks)
[Denver](/forum/companies/denver-investment-banks)
[Detroit](/forum/companies/detroit-investment-banks)
[Houston](/forum/companies/houston-investment-banks)
[Los Angeles](/forum/companies/los-angeles-investment-banks)
[Miami](/forum/companies/miami-investment-banks)
[Minneapolis](/forum/companies/minneapolis-investment-banks)
[Nashville](/forum/companies/nashville-investment-banks)
[New York](/forum/companies/new-york-investment-banks)
[Philadelphia](/forum/companies/philadelphia-investment-banks)
[Phoenix](/forum/companies/phoenix-investment-banks)
[Richmond](/forum/companies/richmond-investment-banks)
[San Diego](/forum/companies/san-diego-investment-banks)
[San Francisco](/forum/companies/san-francisco-investment-banks)
[Seattle](/forum/companies/seattle-investment-banks)
[Tampa](/forum/companies/tampa-investment-banks)
[Washington, DC](/forum/companies/washington-dc-investment-banks)

[Arizona](/forum/companies/arizona-investment-banks)
[California](/forum/companies/california-investment-banks)
[Colorado](/forum/companies/colorado-investment-banks)
[Connecticut](/forum/companies/connecticut-investment-banks)
[Florida](/forum/companies/florida-investment-banks)
[Georgia](/forum/companies/georgia-investment-banks)
[Illinois](/forum/companies/illinois-investment-banks)
[Maryland](/forum/companies/maryland-investment-banks)
[Massachusetts](/forum/companies/massachusetts-investment-banks)
[Michigan](/forum/co
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0023-extract.json`

_After this turn: qualified 0/3; checked and not returned 8; searches left 9; page reads left 6; qualify calls left 7; tool calls left 20._

### Turn 17 · at 870.7 s · 15,728 in / 93 out tokens · 2.6 s

> Search for "Oberon Securities New York boutique investment bank" to find a page with the firm's details.

1. `web_search` "Oberon Securities New York boutique investment bank" → 8 results · 1.4 s

<details><summary>Results</summary>

```text
[0] Oberon Securities, LLC | Investment Bank on Axial
    https://www.axial.net/company/oberon-securities-llc
    Oberon Securities is a New York based boutique investment bank that addresses the financial needs of emerging and mid-size businesses across a broad range of industries. Our company was founded in 2001 by senior professionals who have extensive Wall Street experience in investment banking, venture c
[1] Oberon Securities, LLC Company Overview, Contact Details & Competitors | LeadIQ
    https://leadiq.com/c/oberon-securities-llc/5a1d84af24000024005f68d0
    Oberon Securities, LLC is a New York City-based investment bank that provides buy-side and sell-side M&A advisory, along with private equity and debt financing services. Founded in 2001 to serve middle-market businesses with boutique-level service and broad capabilities, the firm has grown to operat
[2] Oberon Securities, LLC - LinkedIn
    https://www.linkedin.com/company/oberon-securities-llc
    Description: Oberon Securities LLC (“Oberon”) is a New York City based investment bank that provides buy-side/sell-side M&A advisory and private equity/debt financing services. Oberon was founded in 2001 with the objective of becoming the “go to” investment bank for middle market businesses - capabl
[3] Oberon Securities - Financial Testimonials
    https://www.ansarada.com/article/customers-oberon-securities
    May 19 2025 | Oberon Securities LLC is a New York-based boutique investment bank specialising in M&A advisory for emerging and mid-market companies. Industry: Financial Institutions > Ansarada has terrific people working for them. Andy Silver, managing director, Oberon Securities LLC. "Ansarada has 
[4] Oberon Securities, LLC
    https://tavily.com/knowledge/company/pscCAU4SD2Zk
    # Oberon Securities, LLC ID: pscCAU4SD2Zk Website: www.oberonsecurities.com Headquarters: New York, NY, United States LinkedIn: www.linkedin.com/company/oberon-securities-llc · 8,606 followers Industry: Investment Banking Industry codes: SIC 62, 621, NAICS 52, 523 Company type: Privately Held Founde
[5] Team | Oberon Securities
    https://oberonsecurities.com/team
    Capital Solutions, a middle-market boutique investment bank in Chicago; as well as a Senior Associate at MD Global Partners, a boutique middle-market investment bank and broker/dealer in New York. Prior to attending business school, Sean co-founded a small jewelry store in South Florida, eventually 
[6] Oberon Securities
    https://oberonsecurities.com
    Strategic Advisory Oberon provides (i) comprehensive restructuring support in highly complex turnaround, distressed, and bankruptcy transactions; and (ii) a broad suite of valuation services including fairness opinions in connection with mergers & acquisitions, portfolio valuation and expert testimo
[7] New York Boutique Investment Banks | Street Of Walls
    https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/new-york-boutique-investment-banks
    North Sea Pa
... (288 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0024-search.json`

_After this turn: qualified 0/3; checked and not returned 8; searches left 8; page reads left 6; qualify calls left 7; tool calls left 19._

### Turn 18 · at 874.6 s · 16,564 in / 97 out tokens · 2.4 s

> Read the Oberon Securities main page to confirm its type, HQ, and headcount.

1. `read_page` https://oberonsecurities.com → 1,374 characters (model saw 1,374), stored as `pages/39276181e480.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
## WALL STREET EXPERTISE

## WITH A MAIN STREET ATTITUDE

## OUR SERVICES

M & A

Services

Oberon provides (i) sell-side advisory services to middle market business owners seeking a sale transaction or other liquidity event; and (ii) buy-side advisory services to businesses seeking growth through acquisition.

Equity

Financing

Oberon assists privately-owned and sub $500 million market-cap public companies raise equity financing to provide growth capital, pay-down debt, fund a shareholder liquidity event or a combination thereof.

Debt

Financing

The firm’s debt financing team works with Oberon clients to arrange debt capital through our extensive global network of institutional capital providers in support of organic growth initiatives, acquisitions, recapitalizations and refinancings.

Strategic

Advisory

Oberon provides (i) comprehensive restructuring support in highly complex turnaround, distressed, and bankruptcy transactions; and (ii) a broad suite of valuation services including fairness opinions in connection with mergers & acquisitions, portfolio valuation and expert testimony in connection with litigation.

## OURTEAM

With 70+ senior people (and growing rapidly), Oberon is based in NYC, working together for over 22 years.

## CONTACT US

**Oberon Securities, LLC**  
445 Park Avenue  
Suite 4B  
New York, NY 10022

T: [phone]  
F: [phone]
```

</details>

   - raw Tavily responses: `tavily/0025-extract.json`

_After this turn: qualified 0/3; checked and not returned 8; searches left 8; page reads left 5; qualify calls left 7; tool calls left 18._

### Turn 19 · at 900.0 s · 16,953 in / 101 out tokens · 25.1 s

> Qualify Oberon Securities to check HQ, type, and headcount.

1. `qualify_firm` Oberon Securities (oberonsecurities.com) → **review**: type_evidence_unverified · 61.8 s
   - classifier: 5,091 in / 807 out tokens, 59.3 s
   - pages read from the firm's site: 6
   - raw Tavily responses: `tavily/0026-search.json`

_After this turn: qualified 0/3; checked and not returned 9; searches left 8; page reads left 5; qualify calls left 6; tool calls left 17._

### Turn 20 · at 977.6 s · 17,072 in / 99 out tokens · 15.8 s

> Search for "NY boutique investment bank restructuring advisory 200 employees" to find firms that explicitly mention restructuring and have a headcount under 200.

1. `web_search` "NY boutique investment bank restructuring advisory 200 employees" → 8 results · 2.3 s

<details><summary>Results</summary>

```text
[0] Richard Shinder and Mark Buschmann Launch Ensis Partners, a Boutique Investment Bank Focused on Complex Debt Restructuring Advisory
    https://www.businesswire.com/news/home/20260202825274/en/Richard-Shinder-and-Mark-Buschmann-Launch-Ensis-Partners-a-Boutique-Investment-Bank-Focused-on-Complex-Debt-Restructuring-Advisory
    Richard Shinder and Mark Buschmann Launch Ensis Partners, a Boutique Investment Bank Focused on Complex Debt Restructuring Advisory. **Richard Shinder and Mark Buschmann Launch Ensis Partners, a Boutique Investment Bank Focused on Complex Debt Restructuring Advisory**. NEW YORK--(BUSINESS WIRE)--Mar
[1] Richard Shinder and Mark Buschmann Launch Ensis Partners, a Boutique Investment Bank Focused on Complex Debt Restructuring Advisory | Morningstar
    https://www.morningstar.com/news/business-wire/20260202825274/richard-shinder-and-mark-buschmann-launch-ensis-partners-a-boutique-investment-bank-focused-on-complex-debt-restructuring-advisory
    Title: Richard Shinder and Mark Buschmann Launch Ensis Partners, a Boutique Investment Bank Focused on Complex Debt Restructuring Advisory | Morningstar # Richard Shinder and Mark Buschmann Launch Ensis Partners, a Boutique Investment Bank Focused on Complex Debt Restructuring Advisory. **Richard Sh
[2] 2027 Guggenheim Securities Investment Banking Summer Associate – New York Capital Structure Advisory (Restructuring) at Guggenheim Securities — New York, NY | LinkedIn Jobs
    https://www.linkedin.com/jobs/view/2027-guggenheim-securities-investment-banking-summer-associate-%E2%80%93-new-york-capital-structure-advisory-restructuring-at-guggenheim-securities-4455324790
    ### 2027 Guggenheim Securities Investment Banking Summer Associate – New York Capital Structure Advisory (Restructuring) #### Guggenheim Securities New York, NY Over 200 applicants See who Guggenheim Securities has hired for this role Guggenheim SecuritiesNew York, NY See who Guggenheim Securities h
[3] Boutique investment bank — Grokipedia
    https://grokipedia.com/page/Boutique_investment_bank
    | Aspect | Boutique Investment Banks | Full-Service (Bulge Bracket) Banks | --- | Primary Services | Advisory (M&A, restructuring); limited/no underwriting or trading | Comprehensive: advisory, underwriting, trading, research, asset management | | Firm Size | Smaller (often &lt;500 employees); niche
[4] Boutique Investment Banks and Specialized Advisory Services
    https://academyflex.com/boutique-investment-banks-and-specialized-advisory-services
    They’ve advised on big deals like Abbvie buying Allergan. They’ve also helped Blackstone with Bumble and Caesars Entertainment. PJT Partners has a proven track of excellent client service. They’re a go-to for advice in mergers, market advisory, and restructuring. ### Key Services Offered by PJT Part
[5] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    -200+ employees on LinkedIn -Foc
... (1,124 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0027-search.json`

_After this turn: qualified 0/3; checked and not returned 9; searches left 7; page reads left 5; qualify calls left 6; tool calls left 16._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 430 | 556 | 8.2 s |
| act | 20 | 0 | 191,219 | 1,688 | 511.8 s |
| resolve_domain | 3 | 3 | 1,832 | 1,724 | 184.7 s |
| classify_firm | 6 | 0 | 27,930 | 6,049 | 464.1 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 8 | 0 | 14.7 s |
| read_page | 7 | 0 | 4.6 s |
| qualify_firm | 9 | 0 | 676.4 s |

Totals: 979.9 s; 221,411 input and 10,017 output tokens; 0 model calls without token counts; about 27 Tavily credits.
