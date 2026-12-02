# Run ny-restructuring-2

> **Partial**: 1 of 2 firms found. Stopped because: max_seconds. 1879.6 s, 18 model calls, 130,969 tokens, 20 tool calls, about 21 Tavily credits.

| Criteria | |
|---|---|
| States | NY |
| Firm types | restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 2 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | ny-restructuring-2, 9897a74 |

## Result

Shortfall: 1 of 2 firms verified; stopped because max_seconds; 5 checked firms did not pass, 1 checks failed with errors

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Getzler Henrich & Associates | https://getzlerhenrich.com | restructuring_advisory | New York City, NY | - | 5 of 5 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Ducera Partners LLC | ducerapartners.com | rejected | outside_criteria:type:boutique_investment_bank |
| Teneo | teneo.com | rejected | type:consulting_or_accounting_or_law |
| Loughlin Meghji + Company | lmjco.com | review | no_site_content |
| Portage Point Partners | portagepointpartners.com | rejected | outside_criteria:type:ma_advisory |
| Carl Marks & Co. Inc. | carlmarks.com | rejected | type:private_equity_or_vc |

**Tool calls that failed**

| Tool | Input | Domain | Error |
|---|---|---|---|
| qualify_firm | Carl Marks Advisors | carlmarks.com | OpenAIAPIError: Error code: 504 |

## Plan

Plan:
1. Search directories/rankings of boutique restructuring advisors in New York (e.g., league tables, turnaround firm lists).
2. Read list/ranking pages to collect candidate firm names (avoiding large banks, law/accounting firms).
3. Batch qualify_firm calls on promising NY-based candidates.
4. If needed, vary searches (e.g., "financial advisor in restructuring press release NY boutique").
5. Stop once 2 firms return status "qualified" or budget runs low.

_Planning call: 406 in / 237 out tokens, 6.6 s._

## Steps

### Turn 1 · at 10.2 s · 930 in / 68 out tokens · 3.5 s

> I'll search for rankings and directories of boutique restructuring advisory firms, starting with two different queries.

1. `web_search` "boutique restructuring advisory firms New York list" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] Boutique Investment Banks: 2026 List | Articuler
    https://www.articuler.ai/resources/guides/boutique-investment-banks
    - Elite boutiques compete with Goldman Sachs and JPMorgan on large-cap M&A, restructuring and board advice. Evercore alone reported $3.27 billion in 2025 advisory fees. - Most elite boutiques are run from New York. Evercore, Moelis and PJT Partners all name New York as headquarters, and the rest hav
[1] Top Restructuring Investment Banks: 8 Firms to Target
    https://www.wallstreetguide.net/post/top-restructuring-investment-banks-8-firms-to-target
    Ducera is the boutique the restructuring industry itself respects, founded in 2015 by senior RX bankers and still small enough that analysts sit in every meeting. - Website: ducerapartners.com/careers - Franchise: pure-play restructuring and special situations advisory, four US offices - Entry: smal
[2] List of NYC Boutique Investment Banks | PDF | Business | Law
    https://www.scribd.com/doc/84745009/Investment-Banking-Boutique-Firms
    This document provides information on various investment banking boutique firms, including their names, brief descriptions and websites. It lists over 50 firms, ranging from large international banks to smaller regional firms that focus on mergers and acquisitions, private placements, capital raisin
[3] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Galileo Global Advisors | New York, NY | | | GB Capital Markets | Milburn, NJ | | | GLC Advisors & Co. | New York, NY | | | Global Capital Finance Americas | White Plains, NY | | | Global Capital Markets Incorporated | Irvine, CA | | | Goldmark Advisers | Mamaroneck, NY | | | Goodrich Capital | Ne
[4] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    > Definition: A boutique investment bank is a non-full-service firm that focuses on M&A Advisory or Restructuring, rather than capital markets, and that advises on deals that are significantly smaller ($50 – $100 million range or less) than those of bulge bracket or middle market banks; these deals 
[5] Special Situations Investment Banking | Harney Capital
    https://harneycapital.com
    Mr. Horst advises owners, management teams, and boards on mergers and acquisitions, refinancings, and restructurings across industrials, consumer, and healthcare end markets. He has executed sell-side M&A, divisional divestitures, Section 363 and receivership sales, and balance sheet refinancings. H
[6] Home
    https://hl.com
    Mergers and Acquisitions Capital Solutions Board Advisory Services Financial Restructuring Financial and Valuation Advisory Portfolio Valuation and Fund Advisory Transaction Opinions Corporate Valuation Advisory Services Transaction Advisory Services Real Estate Valuation Dispute Resolution Consulti
[7] Perella Weinberg Partners
    https://pwpartner
... (310 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "top restructuring investment banks boutique advisors ranking" → 8 results · 2.5 s

<details><summary>Results</summary>

```text
[0] Boutique Investment Banks: 2026 List | Articuler
    https://www.articuler.ai/resources/guides/boutique-investment-banks
    | Firm | What it says about itself | Services to know | --- | Houlihan Lokey | No. 1 investment bank for all global M&A transactions for the past two years, and No. 1 global restructuring advisor for the past 11 years (by number of deals, LSEG data, per its Oct 2025 earnings release) | M&A, capital 
[1] Top Investment Banks: Rankings of Banks by Tier and Category
    https://mergersandinquisitions.com/top-investment-banks
    ## Elite Boutique Investment Banks (EBs) These firms, with a few exceptions, focus on M&A Advisory and Restructuring rather than debt and equity, and they often work on the same deals that the bulge brackets advise on. You’ll see at least one elite boutique on almost any huge M&A deal in the U.S. or
[2] Top Restructuring Investment Banks: 8 Firms to Target
    https://www.wallstreetguide.net/post/top-restructuring-investment-banks-8-firms-to-target
    That distinction explains the industry map: Goldman can and does work on restructurings when conflicts are manageable, but the largest dedicated restructuring franchises are concentrated at independent advisors because they can approach distressed situations with fewer competing interests. Houlihan 
[3] Restructuring Investment Banking (RX) | Turnaround Advisory
    https://www.wallstreetprep.com/knowledge/financial-restructuring-investment-banking-product-group-overview
    Houlihan Lokey PJT Partners (ex-Blackstone RX) Perella Weinberg Partners Lazard Evercore Moelis Other RX Outfits: Centerview Guggenheim Jefferies Greenhill Rothschild For this reason, restructuring advisory falls into the purview of the elite boutique investment banks. There are also Big 4 and turna
[4] Investment Banking Services | No 1. Ranked | Houlihan Lokey
    https://hl.com/services
    Board Advisory Services ## Financial Restructuring ## 2025 Global Distressed Debt & Bankruptcy Restructuring Rankings | ADVISOR | DEALS | --- | | Houlihan Lokey | 83 | | PJT Partners | 55 | | Lazard | 50 | | Rothschild | 44 | | Evercore | 33 | Source: LSEG. [...] With nearly 300 professionals worldw
[5] The 22 Best Investment Banking Firms, Ranked by Tier | Beekman Strategic | Beekman Strategic
    https://www.beekmanstrategic.com/blog/best-investment-banking-firms
    Elite boutique investment banks are specialized, independent firms that have become formidable players in the financial advisory world. While they don't have the massive balance sheets of the bulge bracket banks, they compete directly with them on the most complex and high-stakes M&A and restructuri
[6] Elite Boutique Investment Banks 2026: 14 Firms Compared
    https://windsordrake.com/top-boutique-investment-banks
    Best for: Restructuring, strategic alternatives, and situations where a private-capital arm matters [...] Created in October 2015 by combining Blackstone’s advisory, restructuring and Park Hill businesses with
... (546 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 23.6 s · 2,637 in / 428 out tokens · 10.7 s

> The top results mostly feature large elite boutiques that don't fit. I'll read two list pages to find smaller NY restructuring shops.

1. `read_page` https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks → 58,624 characters (model saw 6,000), stored as `pages/2a9681cecfb0.txt` · 0.6 s

<details><summary>Page text the model saw</summary>

```text
![](data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz48c3ZnIHdpZHRoPSI5OTk5OXB4IiBoZWlnaHQ9Ijk5OTk5cHgiIHZpZXdCb3g9IjAgMCA5OTk5OSA5OTk5OSIgdmVyc2lvbj0iMS4xIiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHhtbG5zOnhsaW5rPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5L3hsaW5rIj48ZyBzdHJva2U9Im5vbmUiIGZpbGw9Im5vbmUiIGZpbGwtb3BhY2l0eT0iMCI+PHJlY3QgeD0iMCIgeT0iMCIgd2lkdGg9Ijk5OTk5IiBoZWlnaHQ9Ijk5OTk5Ij48L3JlY3Q+IDwvZz4gPC9zdmc+)

**Welcome to Wall Street Prep!** Use code at checkout for 15% off.

**WSP Certificates with  Columbia & Wharton  Certificates  Now Open!  Now Open:**    
  [AI in Finance](https://wallstreetprep.business.columbia.edu/ai-certification/?utm_source=wsp&utm_campaign=wspSiteRefer&utm_content=bannerAnnouncement)  •  [Private Equity](https://wallstreetprep.wharton.upenn.edu/pe-certificate/?utm_source=wsp&utm_campaign=wspSiteRefer&utm_content=bannerAnnouncement)  •  [FP&A](https://wallstreetprep.wharton.upenn.edu/financial-planning-and-analysis-certificate/?utm_source=wsp&utm_campaign=wspSiteRefer&utm_content=bannerAnnouncement)  •   
  [Real Estate](https://wallstreetprep.wharton.upenn.edu/real-estate-investing-certificate/?utm_source=wsp&utm_campaign=wspSiteRefer&utm_content=bannerAnnouncement)  •  [Restructuring](https://wallstreetprep.wharton.upenn.edu/restructuring-distressed-investing-certificate/?utm_source=wsp&utm_campaign=wspSiteRefer&utm_content=bannerAnnouncement)  •  [Value Investing](https://wallstreetprep.wharton.upenn.edu/applied-value-investing-certificate/?utm_source=wsp&utm_campaign=wspSiteRefer&utm_content=bannerAnnouncement)

[![](https://media.wallstreetprep.com/wspimage/wsp-logo-full.svg)](/)

* [Login](/member-login/)
* + [All Self-Study Programs](/programs/)
  + - [Premium Package](/self-study-programs/premium-package/)
    - [Basic Package](/self-study-programs/basic-package/)
  + - [Private Equity Masterclass](/self-study-programs/private-equity-masterclass/)
    - [Venture Capital Masterclass](/self-study-programs/
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

2. `read_page` https://www.wallstreetguide.net/post/top-restructuring-investment-banks-8-firms-to-target → 12,698 characters (model saw 6,000), stored as `pages/05b1c7830592.txt` · 0.6 s

<details><summary>Page text the model saw</summary>

```text
# Top Restructuring Investment Banks: 8 Firms to Target

[Stephen Turban](https://www.wallstreetguide.net/profile/7e0ff861-4863-46cb-a96f-754d34c1030757839/profile)

Updated: Sep 14

**Restructuring is having its biggest year since 2010, and none of it is happening at Goldman Sachs.** The first half of 2026 logged 372 large US corporate bankruptcies, the highest first-half count in sixteen years, and the fees are flowing to a short list of independent advisors. The eight firms below are where the mandates, and the analyst seats, actually live.

As a former McKinsey consultant who runs WSG, I push sophomores toward restructuring (RX) earlier every cycle, because the seats are small, the prep is specific, and the candidates who commit early wipe the floor with prestige-shoppers who discover the group in junior fall. This list ranks the firms and tells you the real door into each.

*Beyond this overview, Lazard and PJT each run distinct restructuring practices worth knowing in detail, from how Lazard's group actually operates, with the full guide* here*, to how PJT's process compares, which we cover* here*.*

## **Why isn't Goldman Sachs on a restructuring list?**

Structural conflict, never lack of interest. **Bulge bracket banks often help companies raise debt, and their research teams may also cover those same companies.** Because of this, they can have conflicts of interest when a company gets into financial trouble. **Distressed companies usually hire independent advisors** to avoid these conflicts and get unbiased advice.

**That distinction explains the industry map:** Goldman can and does work on restructurings when conflicts are manageable, but the largest dedicated restructuring franchises are concentrated at independent advisors because they can approach distressed situations with fewer competing interests. Houlihan Lokey, PJT, Rothschild, Lazard and Perella Weinberg, for example, dominated the 2024 global financial restructuring rankings.

## **Which restru
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 52.0 s · 6,077 in / 1,202 out tokens · 27.8 s

> The lists mostly feature large firms; Ducera Partners (NY, pure-play restructuring) is a strong candidate. I'll qualify it and search for more small NY restructuring boutiques in parallel.

1. `web_search` "independent restructuring advisory firm New York City boutique "financial restructuring" small firm" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] Association of Insolvency & Restructuring Advisors -
    https://aira.org/AC23/sponsors
    Restructuring Solutions, LLC is a boutique restructuring, bankruptcy, wind up and transaction support service provider to lower-middle market companies facing liquidity challenges. The company was formed with the underlying commitment to provide a level of personal service that cannot be found with 
[1] Top Restructuring Investment Banks: 8 Firms to Target
    https://www.wallstreetguide.net/post/top-restructuring-investment-banks-8-firms-to-target
    Ducera is the boutique the restructuring industry itself respects, founded in 2015 by senior RX bankers and still small enough that analysts sit in every meeting. - Website: ducerapartners.com/careers - Franchise: pure-play restructuring and special situations advisory, four US offices - Entry: smal
[2] Jeffrey T. Varsalone - VRS Restructuring
    https://www.vrsrestructuring.com/team/bios
    - Prior to VRS, Jeff led the Crisis Management & Insolvency Services group at a boutique investment bank and restructuring firm. He also spent several years in leadership roles in the restructuring groups of three of the largest accounting and financial advisory firms in the U.S., as well as the spe
[3] Top Restructuring Consulting Firms: The Ultimate Guide
    https://www.hackingthecaseinterview.com/pages/top-restructuring-consulting-firms
    | Tier 3: specialist boutiques | M3 Partners, SierraConstellation Partners, Accordion, Paladin Management | Small teams, sponsor-backed and middle-market distress, heavy CRO work | | Tier 4: practices inside larger firms | McKinsey RTS, BCG TURN, Deloitte, EY-Parthenon, KPMG, PwC, Grant Thornton, BD
[4] Province – A nationally recognized financial advisory firm
    https://provincefirm.com
    + professionals + offices across 5 continents ## We have built our firm on being relentless, fierce advocates for our clients. Services ## We differentiate our service offerings through enhanced senior leader focus on our client’s needs. #### Restructuring Advisory Province’s Restructuring Advisory 
[5] Special Situations and Restructuring: Chapman and Cutler LLP
    https://www.chapman.com/practices-special-situations-and-restructuring
    On February 19, 2020, the Small Business Reorganization Act came into effect and Debtors with aggregate liabilities that do not exceed $2,566,050 were provided an opportunity to resolve their outstanding liabilities. But even before the SBRA could see its first successes (or failures), the Coronavir
[6] Tailored turnaround and restructuring solutions for firms
    https://www.oliverwyman.com/our-expertise/capabilities/turnaround-and-restructuring.html
    Navigating formal restructuring processes to maximize value, strengthen operations, and establish long-term financial viability. Support spans preparation, stakeholder alignment, and execution under court supervision. Independent Business Reviews (IBR) Providing lenders and investors with an object
... (334 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0006-search.json`

2. `qualify_firm` Ducera Partners (ducerapartners.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 56.3 s
   - classifier: 5,355 in / 2,972 out tokens, 53.9 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 33-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Ducera Partners is a leading investment bank with expertise in mergers & acquisitions, strategic advisory, restructuring, liability management, capital markets, | https://ducerapartners.com/news-and-insights/andre-kursancew-joins-ducera-partners-as-a-managing-director-in-the-firms-mergers-and-acquisitions-group |
| hq | yes | a leading independent investment bank headquartered in New York City | https://ducerapartners.com/news/ducera-partners-announces-west-coast-expansion |

   - raw Tavily responses: `tavily/0005-search.json`

_After this turn: qualified 0/2; checked and not returned 1; searches left 12; page reads left 10; qualify calls left 14; tool calls left 34._

### Turn 4 · at 146.6 s · 7,033 in / 1,914 out tokens · 38.2 s

> Ducera was rejected (classified as boutique investment bank, not restructuring advisory). I'll pre-check HQ locations of pure restructuring/turnaround firms before spending qualify calls.

1. `web_search` "Getzler Henrich restructuring turnaround advisory headquarters New York" → 8 results · 1.8 s

<details><summary>Results</summary>

```text
[0] Top 20 Restructuring & Special Situations Advisory 2025 | Advisory Ranking — The Economy Rankings
    https://rankings.economy.ac/advisory/news/2025/04/202504288605
    The firm is particularly active in industries such as manufacturing, retail, and business services, where operational challenges often accompany financial distress. Its ability to combine financial and operational expertise supports its role in complex restructuring engagements. #### Getzler Henrich
[1] Hilco Global Acquires Getzler Henrich, Adding the Nationally Recognized Corporate Turnaround and Restructuring Advisory Firm to its Diversified Financial Services Platform | Secured Finance Network
    https://www.sfnet.com/home/industry-data-publications/the-secured-lender/magazine/tsl-article-detail/hilco-global-acquires-getzler-henrich
    www.hilcoglobal.com), the privately held diversified financial services company delivering valuation, monetization, advisory and capital solutions to businesses around the world, announced today that it has entered into a definitive agreement to acquire the New York based firm - Getzler Henrich & As
[2] Getzler Henrich & Associates
    https://tavily.com/knowledge/company/MDiCLIHBHXil
    # Getzler Henrich & Associates ID: MDiCLIHBHXil Website: www.getzlerhenrich.com Headquarters: New York, NY, United States LinkedIn: www.linkedin.com/company/getzler-henrich-%26-associates · 1,888 followers Industry: Business Consulting and Services Industry codes: SIC 73, 738, NAICS 54, 541 Company 
[3] Association of Insolvency & Restructuring Advisors -
    https://aira.org/AC/sponsors
    Getzler Henrich & Associates has been successfully assisting distressed or under-performing companies in the middle market since 1968. We’ve been consistently recognized by Turnarounds & Workouts magazine as one of the country’s outstanding firms over the last two decades. Services include turnaroun
[4] Partners | ABI
    https://www.abi.org/about-us/partners-duplicate
    #### Getzler Henrich & Associates LLC, a Hilco Global Company Contact: William H. Henrich, Co-Chairman 295 Madison Ave., 20th Floor New York, NY • 10017 Email: (/cdn-cgi/l/email-protection#72051a171c001b111a32151706081e17001a171c001b111a5c111d1f) Phone: [phone] [phone] [...] Getzler He
[5] Glenn Sniezek - Restructuring and Turnaround Advisory Practice at ...
    https://www.linkedin.com/in/glenn-sniezek-977b9827
    Headline: Restructuring and Turnaround Advisory at Getzler Henrich, a Hilco Global Company Current role: Senior Director Seniority: Senior, General Management Location: Conroe, Texas, United States Experience: 30 years 7 months LinkedIn: · 465 followers [...] ## Experience - Senior Director at Getzl
[6] Hilco Global Turnaround & Restructuring Practice
    https://www.linkedin.com/showcase/hilcoglobaltrp
    shape outcomes when family legacy and enterprise value are at stake. Join the session for a closer look at the challenges of navigating distress in family businesses and closely-held 
... (609 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0007-search.json`

2. `web_search` ""VRS Restructuring" OR "Goldin Associates" OR "M3 Advisors" restructuring advisory office New York" → 8 results · 3.3 s

<details><summary>Results</summary>

```text
[0] Transcript - Restructure This Podcast Ep. 1 | Sheppard
    https://www.sheppard.com/insights/podcasts/transcript-restructure-this-podcast-ep-1
    Well, look, I think if you look at sort of simply the process of human interaction and connection, I will tell you notwithstanding the examples I've just walked through. The M3 office in New York reopened right after Memorial Day. So we were one of the earliest to come back. Now we took the approach
[1] goldin_associates.pdf
    https://www.ftc.gov/system/files/documents/public_statements/982603/goldin_associates.pdf
    Michael Berkin has more than 25 years of experience in restructuring advisory, interim management and litigation support. He has extensive experience reviewing and evaluating companies’ operational performance and making recommendations to enhance profitability. At Goldin Associates, Mr. Berkin has 
[2] VRS Restructuring Services, LLC
    https://tavily.com/knowledge/company/qCOG1YLaMa6o
    # VRS Restructuring Services, LLC ID: qCOG1YLaMa6o Website: www.vrsrestructuring.com LinkedIn: www.linkedin.com/company/vrs-restructuring-services-llc · 102 followers Industry: Financial Services Company type: Privately Held Founded: 2023 Business model: B2B SaaS: no Description: VRS Restructuring i
[3] Goldin, a Teneo Company
    https://tavily.com/knowledge/company/GliL73hl8CjL
    # Goldin, a Teneo Company ID: GliL73hl8CjL Website: www.teneo.com/ Headquarters: New York, New York, United States LinkedIn: www.linkedin.com/company/goldin-associates · 4,300 followers Industry: Financial Services Industry codes: SIC 73, 8721, NAICS 541611, 54121 Company type: Privately Held Parent
[4] M3 Advisors
    https://tavily.com/knowledge/company/U6avDQNl5SXM
    # M3 Advisors ID: U6avDQNl5SXM Website: www.m3advisors.co Headquarters: Oakton, VA, United States LinkedIn: www.linkedin.com/company/m3advisors · 245 followers Industry: Business Consulting and Services Industry codes: SIC 62, 628, NAICS 52, 523 Company type: Privately Held Founded: 2015 Business mo
[5] VALC N2013 - Morris, Nichols, Arsht & Tunnell LLP
    https://www.morrisnichols.com/assets/htmldocuments/Valcon2013.pdf
    3#SJBO$BMWFSU .PEFSBUPS Development Specialists, Inc.; Los Angeles 35PEE/FJMTPO Berkeley Research Group, LLC; Los Angeles 4FZNPVS1SFTUPO +S Goldin Associates, LLC; New York +PIO1 3FJUNBO Landau Gottfried & Berger LLP; Los Angeles 4UFWFO58BUFSNBO Dorsey & Whitney LLP; Salt Lake City 5
[6] Wharton & Wall Street Prep Distressed Investing Certificate
    https://wallstreetprep.wharton.upenn.edu/restructuring-distressed-investing-certificate
    Sears Holdings, Barneys New York, Real Alloy, Sanchez Energy, and Capmark Financial Group. Prior to founding M3 Partners, Meghji was executive vice president and head of strategy at Springleaf Holdings, where he helped transform a struggling consumer lender into a successful IPO. Meghji has served o
[7] Centerview Partners Investment Banking: Deals & Careers | Soreno
    htt
... (358 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0008-search.json`

_After this turn: qualified 0/2; checked and not returned 1; searches left 10; page reads left 10; qualify calls left 14; tool calls left 32._

### Turn 5 · at 162.6 s · 8,991 in / 561 out tokens · 12.7 s

> Getzler Henrich (NY HQ) and Goldin Associates (NY HQ) both look promising. I'll qualify both in parallel.

1. `qualify_firm` Getzler Henrich & Associates (getzlerhenrich.com) → **qualified** · 22.4 s
   - classifier: 5,125 in / 1,292 out tokens, 19.8 s
   - pages read from the firm's site: 6

Classified as firm_type: restructuring_advisory, hq_city: New York City, hq_state: NY.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Getzler Henrich & Associates, the turnaround, restructuring, and financial advisory practice within Hilco Global Professional Services, is serving as the exclus | https://getzlerhenrich.com/getzler-henrich-advises-hawthorne-race-course-in-chapter-11-restructuring-and-sale-process |
| firm_type | yes | the firm specializes in corporate turnarounds, financial restructuring, crisis management, and bankruptcy advisory for middle-market company | https://getzlerhenrich.com/getzler-henrich-advises-hawthorne-race-course-in-chapter-11-restructuring-and-sale-process |
| hq | yes | Founded in 1968 and headquartered in New York City | https://getzlerhenrich.com/getzler-henrich-advises-hawthorne-race-course-in-chapter-11-restructuring-and-sale-process |
| sectors | yes | engagements across various industries, including consumer products, manufacturing, distribution, and food, amongst others | https://getzlerhenrich.com/team/ramy-aly |
| sectors | yes | Our team has extensive experience in commercial real estate and hospitality | https://getzlerhenrich.com/wp-content/uploads/2024/02/Getzler-Henrich-Real-Estate-and-Hospitality-One-Page-Overview-2024.pdf |

   - raw Tavily responses: `tavily/0009-search.json`

2. `qualify_firm` Goldin Associates (teneo.com) → **rejected**: type:consulting_or_accounting_or_law · 43.3 s
   - classifier: 5,562 in / 2,577 out tokens, 40.9 s
   - pages read from the firm's site: 6

Classified as firm_type: consulting_or_accounting_or_law, hq_city: null, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Teneo is the global CEO advisory firm. | https://www.teneo.com/careers/open-positions |
| firm_type | yes | we provide advisory services across our five business segments on a stand-alone or fully integrated basis | https://www.teneo.com/careers/open-positions |
| firm_type | yes | a seasoned transactions communications advisor, as a Senior Managing Director in its U.S. Strategy and Communications business | https://www.teneo.com/news/announcements/teneo-expands-us-transactions-team-with-addition-of-tj-white |
| firm_type | yes | He is focused on advising C-Suite executives and Boards on a wide range of financial communications, investor relations and crisis issues | https://www.teneo.com/person/stephen-cohen |
| hq | **no: does not name the claimed city, state or an address** | The firm serves clients across the world's leading financial and regulatory capitals. | https://www.teneo.com/news/announcements/teneo-expands-us-transactions-team-with-addition-of-tj-white |

   - raw Tavily responses: `tavily/0010-search.json`

_After this turn: qualified 1/2; checked and not returned 2; searches left 10; page reads left 10; qualify calls left 12; tool calls left 30._

### Turn 6 · at 233.9 s · 9,281 in / 881 out tokens · 28.0 s

> One firm qualified (Getzler Henrich). I need one more NY restructuring advisory firm — I'll search TMA and Turnarounds & Workouts-style sources for more NY boutiques.

1. `web_search` "Turnarounds & Workouts outstanding investment banks restructuring boutique New York list" → 8 results · 2.0 s

<details><summary>Results</summary>

```text
[0] Philadelphia | New York | [phone] | www.ssgca.com
    https://www.ssgca.com/wp-content/uploads/2021/01/PressKit-1-2021.pdf
    • SSG was selected by the Beard Group’s Turnarounds & Workouts publication as an Outstanding Investment Banking Firm • SSG ranked #17 nationally by The Deal for Investment Banks in Chapter 11 cases. [...] • SSG was selected by the Beard Group’s Turnarounds & Workouts publication as an Outstanding In
[1] Turnarounds & Workouts | Brown Rudnick
    https://brownrudnick.com/wp-content/uploads/2020/07/June-2020-Turnarounds-Workouts-newsletter.pdf
    Murray Energy, Neiman Marcus, Pier 1, Sheridan Holding Co. I, Stage Stores, Sungard Availability Services, Things Remembered, Ultra Petroleum, Vanguard Natural Resources, and Windstream Kramer Levin Naftalis & Frankel New York www.kramerlevin.com Bankruptcy Tax Attys: 8 Barry Herzog Jay Geiger Helay
[2] Restructuring Investment Banking: The Complete Guide - Wall Street Mastermind
    https://wallstmastermind.com/restructuring-investment-banking-guide
    ### Specialized Firms Several smaller firms have built outstanding restructuring franchises: Ducera Partners, Centerview Partners (which has expanded into restructuring), Perella Weinberg Partners, and Greenhill (now part of Mizuho). These firms offer lean deal teams and significant responsibility f
[3] Top Investment Banks: Rankings of Banks by Tier and Category
    https://mergersandinquisitions.com/top-investment-banks
    ## Elite Boutique Investment Banks (EBs) These firms, with a few exceptions, focus on M&A Advisory and Restructuring rather than debt and equity, and they often work on the same deals that the bulge brackets advise on. You’ll see at least one elite boutique on almost any huge M&A deal in the U.S. or
[4] Turnaround, Restructuring, and Distressed Investing Industry Hall of Fame - TMA
    https://www.turnaround.org/turnaround-restructuring-and-distressed-investing-industry-hall-of-fame
    DiNapoli and his teams have been on the front lines of some of the most visible and hotly contested assignments with companies such as Drexel Burnham Lambert and LTV Steel. He drew on these and other experiences to co-author and edit two editions of Workouts and Turnarounds and The Practical Guide t
[5] Top 100 Restructuring Professionals 2024 Investment Bankers – Global MA Network
    https://globalmanetwork.com/top-100-restructuring-professionals-2024-investment-bankers
    # Top 100 Restructuring Professionals Professionals # “Distinction in Dealmaking” Exclusive published by Global M&A Network, the 10th annual list features a respected, successful, and innovative group of 25 consultants, 25 investment bankers and 50 lawyers from the global restructuring and turnaroun
[6] Middle Market Investment Bank | Ravinia Capital
    https://www.raviniacapitalllc.com
    In 2017, Tom Goldblatt became the first-ever investment banker to be recognized as the TMA (Turnaround Management Association) CTP (Certified Turnaround Professio
... (615 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0011-search.json`

2. `web_search` ""restructuring advisor" bankruptcy "New York" boutique firm "financial advisor" Meru OR Casella OR Loughlin" → 8 results · 5.8 s

<details><summary>Results</summary>

```text
[0] Casella
    https://linkedin.com/in/cathy-casella-551805100
    # Cathy Casella Headline: -- Current role: Retired Seniority: Specialist, Other Location: Staten Island, New York, United States Experience: 43 years 7 months LinkedIn: www.linkedin.com/in/cathy-casella-551805100 · 138 followers ## Experience - Retired at New York City Police Department (Jan 1983 to
[1] Meru
    https://linkedin.com/in/meru-bhatnagar-675a4827
    # Meru Bhatnagar Headline: Tech Lead Healthcare Analytics at Mount Sinai Current role: Technical Lead Healthcare Analytics Seniority: Head, Engineering and Technical Location: New York City Metropolitan Area United States Experience: 11 years LinkedIn: www.linkedin.com/in/meru-bhatnagar-675a4827 · 2
[2] Casella
    https://linkedin.com/in/paul-casella-9285a2362
    # Paul Casella Headline: -- Current role: Detective Seniority: Specialist, Legal Location: Middletown, New York, United States Experience: 18 years 1 month LinkedIn: www.linkedin.com/in/paul-casella-9285a2362 · 43 followers ## Experience - Detective at New York City Police Department (Jul 2008 to pr
[3] Judge Warns Critics Of Swipe Fee Antitrust Deal That a Trial May ...
    https://assets.alm.com/89/ed/2088984242b0a01ca0f9ab481c98/nylj042826a.pdf
    • John Cahill has joined Womble Bond Dickinson as a partner in its finance, bankrupt-cy, and restructuring practice group. He was formerly with White & Case. • Criminal defense attorney Marvin Ray Raskin has been re-appointed to serve on the New York State Commission on Judicial Conduct for another 
[4] Meru
    https://linkedin.com/in/meru-madaan
    # Meru Madaan [...] Languages: English (Full professional proficiency), Hindi (Native or bilingual proficiency), French (Elementary proficiency) ## Recommendations (1) - Geri Kalinsky: “I have had the pleasure of working with Meru, when she was an intern on our team last summer and fall. We asked he
[5] Casella
    https://linkedin.com/in/tim-casella-9aa55b64
    # Tim Casella Headline: Workforce Programs Specialist at New York State Department of Labor Current role: Workforce Programs Specialist Seniority: Specialist, Human Resources Location: Albany, New York, United States Experience: 17 years LinkedIn: www.linkedin.com/in/tim-casella-9aa55b64 · 23 follow
[6] Loughlin
    https://linkedin.com/in/loughlin-c-acs-8258aa85
    # Loughlin Headline: Clinical Consultation Coordinator at City of New York, Administration for Children's Services Current role: Clinical Consultation Coordinator Seniority: Specialist, Medical Location: Staten Island, New York, United States LinkedIn: www.linkedin.com/in/loughlin-c-acs-8258aa85 · 1
[7] CSV - CT Open Data Portal
    https://data.ct.gov/api/views/enwv-52we/rows.csv?accessType=DOWNLOAD
    INC.","CBIZ VALUATION GROUP, INC.",07/16/2002 12:00:00 AM 001t000000WmdugAAB,"AM PRIVATE INVESTMENTS, INC.","AM PRIVATE ENTERPRISES, INC.",10/12/2011 12:00:00 AM 001t000000XfpVIAAZ,"HAWLEY LANE THOM MCAN, INC.","WESTFARMS, CONN., MILES SHOES, I
... (56 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0012-search.json`

_After this turn: qualified 1/2; checked and not returned 2; searches left 8; page reads left 10; qualify calls left 12; tool calls left 28._

### Turn 7 · at 257.4 s · 11,178 in / 724 out tokens · 17.7 s

> Loughlin Meghji + Company is a well-known pure restructuring advisory firm in NYC — I'll qualify it, and check Meru Advisors' location in parallel.

1. `web_search` "Meru Advisors restructuring New York headquarters boutique advisory" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] Meru Advisors
    https://www.linkedin.com/company/meruadvisors
    # Meru Advisors Description: Meru provides strategic advisory, investor relations and capital markets support for innovative, private and publicly listed life sciences companies. We are a global firm with deep relationships in the US and European life sciences investment communities. LinkedIn: · 334
[1] Meru Advisors
    https://tavily.com/knowledge/company/6K8EINFjUEf1
    # Meru Advisors ID: 6K8EINFjUEf1 Website: www.meruadvisors.com Headquarters: New York | San Francisco | London, United States LinkedIn: www.linkedin.com/company/meruadvisors · 339 followers Industry: Business Consulting and Services Company type: Partnership Business model: B2B SaaS: no Social profi
[2] MERU
    https://www.linkedin.com/company/meru-llc
    Implementation performance management Turnaround and Restructuring: Liquidity & liability management Diligence strategic options Turnaround plan development Capital Advisory Stakeholder comms / negotiations Chief Restructuring Officer Contingency planning Chapter 11 administration Debt restructuring
[3] MERU - Leading Organizations Through Change
    https://wearemeru.com
    Skip to content logo Services Services Transaction Services Financial Due Diligence Operational Due Diligence Integrations, Carveouts & Divestitures Performance Improvement MERU 360° Assessment Transformation Leadership Turnaround & Restructuring Liquidity Management Turnaround Plan Development Data
[4] AIRA Board of Directors | AIRA
    https://aira.org/aira/board
    Sea Cliff, NY BDO 3Cubed Advisory Services, LLC Stevensville, MD ArentFox Schiff LLP White and Williams Hilco Global & Getzler Henrich Manhattan Beach, CA MERU Dundon Advisors White Plains, NY AIRA Medford, OR Evanto Group, LLC Beverly Hills, MI [...] Hackensack, NJ Deloitte Financial Advisory Servi
[5] Careers - MERU
    https://wearemeru.com/careers
    ### Our Culture At MERU, we are dedicated to being your partner, not a consultant (a word our founders never use). Our people are honest, trustworthy, sincere… and never satisfied with the status quo. We align our fees with successful outcomes, leverage our strengths by working together, and relentl
[6] New York – Networks – IWIRC
    https://iwirc.com/networks/new-york
    # Welcome to the IWIRC New York Network In the premier financial market of the world, smart restructuring professionals are a member of the premier organization for women in the insolvency industry. The New York IWIRC network offers unique benefits to lawyers, financial advisors, lenders, turnaround
[7] Home | Piper Sandler
    https://www.pipersandler.com
    Invalid search inquiry Log In Log In Client Account Access Fixed Income Client Portal Merchant Banking Investor Access Research Access # A leading investment bank connecting capital with opportunity since 1895 Who We Are Our People ### No. 2 Advisor in U.S. M&A for announced deals <$2B\ ### No. 1 Ba
```

</details>

   - raw Tavily responses: `tavily/0014-search.json`

2. `qualify_firm` Loughlin Meghji + Company (lmjco.com) → **review**: no_site_content · 21.8 s
   - resolve_domain: 802 in / 826 out tokens, 18.3 s
   - lmjco.com gave no site; looked up by name: nothing better found
   - raw Tavily responses: `tavily/0013-search.json`, `tavily/0015-extract.json`, `tavily/0016-search.json`

_After this turn: qualified 1/2; checked and not returned 3; searches left 7; page reads left 10; qualify calls left 11; tool calls left 26._

### Turn 8 · at 284.6 s · 12,050 in / 103 out tokens · 5.4 s

> Loughlin Meghji returned "review" (pending verification). I'll retry it via search to confirm its domain, and qualify MERU (turnaround/restructuring firm) in parallel.

1. `qualify_firm` Loughlin Meghji + Company (lmjco.com) (lmjco.com) → already_checked: review · 0.0 s

2. `web_search` ""lmjco.com" OR "Loughlin Meghji" website restructuring New York" → 8 results · 1.3 s

<details><summary>Results</summary>

```text
[0] Transcript - Restructure This Podcast Ep. 1 | Sheppard
    https://www.sheppard.com/insights/podcasts/transcript-restructure-this-podcast-ep-1
    So taking on roles as chief restructuring officer or interim management roles was becoming increasingly more difficult. And then finally, in the late 2001 time frame where I'd only been in New York for a couple years but the whole sort of Enron crisis was breaking. So one of my former partners and I
[1] Scott Woods | Island Capital | New York, NY
    https://www.islandcapital.com/team-bio/scott-woods
    Before joining Island Capital Group in 2011, Mr. Woods worked in the Leveraged Finance and Restructuring group at FBR & Co. Prior to FBR, he was a Vice President at Loughlin Meghji + Company, a boutique restructuring advisory company that provides turnaround, restructuring and bankruptcy advisory se
[2] Association of Insolvency & Restructuring Advisors -
    https://aira.org/AC21/speaker/518
    Prior to founding M3 Partners, Mo served as Executive Vice President & Head of Strategy at Springleaf Holdings, LLC as well as CEO of its captive insurance companies. At Springleaf, he was a key member of the management team that transformed the struggling consumer lender into a highly successful IP
[3] Form 8-K November 30 CRO appointment and Initial Operating Report
    https://www.sec.gov/Archives/edgar/data/38984/000003898417000013/rely-20171130x8k.htm
    2014. Prior to Springleaf, Mr. Meghji served as a Senior Managing Director at C-III Capital Partners, LLC, a real-estate focused merchant banking firm, from October to December 2011. Mr. Meghji co-founded Loughlin Meghji + Company, a privately-held financial advisory firm and leading U.S. restructur
[4] James J. Loughlin, Principal, MD, Loughlin Meghji + Co. - Walkers
    http://www.walkersresearch.com/Profilepages/Show_Executive_Title/Executiveprofile/J/James_J_Loughlin_400136359.html
    James Loughlin Biography : Jim is a nationally recognized restructuring professional with more than 25 years of financial and operational restructuring
[5] LOUGHLIN MEGHJI & CO.
    https://tavily.com/knowledge/company/U3c33TWOOjsm
    # LOUGHLIN MEGHJI & CO. ID: U3c33TWOOjsm Website: www.bdo.com/ Headquarters: New York, New York, United States LinkedIn: www.linkedin.com/company/loughlin-meghji-%26-co. · 0 followers Business model: B2B SaaS: no Social profiles: www.facebook.com/bdo.usa, www.twitter.com/bdo_usa, www.instagram.com/b
[6] Register Now
    https://www.americancollegeofbankruptcy.com/file.cfm/29/docs/timed%20agenda%20for%20cryptocurrency.pdf
    President & Head of Strategy at Springleaf Holdings, LLC as well as CEO of its captive insurance companies. At Springleaf, he was a key member of the management team that transformed the struggling consumer lender into a highly successful IPO in late 2013. Prior to Springleaf, Mo co-founded Loughlin
[7] Loughlin v Meghji :: 2020 :: New York Supreme Court, Appellate Division ...
    https://law.justia.com/cases/ne
... (209 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0017-search.json`

_After this turn: qualified 1/2; checked and not returned 3; searches left 6; page reads left 10; qualify calls left 10; tool calls left 24._

### Turn 9 · at 301.8 s · 13,104 in / 672 out tokens · 15.9 s

> Loughlin Meghji was absorbed by BDO, so I'll drop it. Next I'll try two other likely NY restructuring shops: Carl Marks Advisors and Portage Point Partners.

1. `qualify_firm` Portage Point Partners (portagepointpartners.com) → **rejected**: outside_criteria:type:ma_advisory · 39.1 s
   - classifier: 3,954 in / 2,201 out tokens, 36.8 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Atlanta, hq_state: GA, headcount: 200-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Transaction Advisory Services Valuations Transaction Execution Services Office of the CFO Performance Improvement Interim Management Investment Banking Turnarou | https://portagepointpartners.com/experts/ryan-adams |
| headcount | yes | Today, Portage Point is more than 200 professionals across 11 offices. | https://portagepointpartners.com/company-news/ten-years-of-portage-point-partners |
| hq | yes | Job Location Atlanta, GA Boston, MA Chicago, IL Dallas, TX | https://portagepointpartners.com/careers |
| sectors | yes | Industries Automotive & Industrials Aviation & Aerospace Business & Industrial Services Consumer Products Energy, Power & Processing Financial Services & Crypto | https://portagepointpartners.com/experts/ryan-adams |

   - raw Tavily responses: `tavily/0019-search.json`

2. `qualify_firm` Carl Marks Advisors (carlmarks.com) → **error**: OpenAIAPIError: Error code: 504 · 1147.4 s
   - classifier: - in / - out tokens, 1145.9 s (failed)
   - pages read from the firm's site: 6
   - raw Tavily responses: `tavily/0018-search.json`

_After this turn: qualified 1/2; checked and not returned 4; searches left 6; page reads left 10; qualify calls left 8; tool calls left 22._

### Turn 10 · at 1461.9 s · 13,360 in / 414 out tokens · 12.7 s

> Portage Point was rejected; the Carl Marks call errored, so I'll retry it and simultaneously search for more small NY restructuring/CRO advisory firms.

1. `web_search` "small independent restructuring CRO advisory firm headquartered New York distressed middle market boutique" → 8 results · 2.7 s

<details><summary>Results</summary>

```text
[0] Sergio A. Urias, Partner, Private Equity Transactions | Akin
    https://www.akingump.com/en/lawyers-advisors/sergio-a-urias
    - Advised Metalmark Capital in its sale of Airborne Systems Inc., a leading designer and manufacturer of personnel parachutes, cargo aerial delivery systems, emergency escape systems and naval decoys. - Advised Warburg Pincus in its sale of ReSearch Pharmaceuticals Services Inc., a leading global co
[1] ALLIANCEBERNSTEIN HOLDING L.P. (Form: 10-K, Received: 02/12/2026 16:44:46)
    https://content.edgar-online.com/ExternalLink/EDGAR/0000825313-26-000020.html?hash=b54621c5132bc2623ae12817da183907a0745f42e84e7252bba1742e9ba93b13&dest=abex10112025alliancebernst_htm
    Strategic •Demonstrated strong alignment with the firm’s strategic priorities by serving as a key legal advisor on multiple high‑impact transactions, including AB’s first investments in insurance sidecars and the launch of new alternative mandates. •Oversaw implementation of a significant amendment 
[2] CEO MONTHLY MARKET UPDATE & ANALYSIS - FT Partners
    https://ftpartners.com/eecwih1bhiad/129s7YTGwW9Di7BNnB8KZY/8a88c57d908b99e6a00ba50f05c290e0/FT_Partners_FinTech_November_2026.pdf
    Trump Media Group CRO Agrees to Merge with Yorkville Acquisition Corp. Valued at $1.42 bn Trump Media Group CRO Yorkville Acquisition Corp; Trump Media & Technology Group; Crypto.com 1,420 10/28/25 Cantor Equity Partners II Merges with Securitize at an Enterprise Value of $1.4 bn Securitize Cantor E
[3] Self-Directed IRA, 401K and Real Estate Investment Custodians – Equity Trust Company
    https://www.trustetc.com
    Checkbook Control Real Estate Checkbook IRA LLC Go To Small Businesses Equity Solo 401(k) Go To Real Estate Real Estate Investing Hub Go To Simplified Investing Equity Universal IRATM Go To BBB Rating: A+ As of 2/12/2026 Best Self-Directed IRA Company 2020-2025 Best Self-Directed IRA for Private Equ
[4] 2027 Banking and Capital Markets Outlook | Deloitte Insights
    https://www.deloitte.com/us/en/insights/industry/financial-services/financial-services-industry-outlooks/banking-industry-outlook.html
    Such financing will likely demand new underwriting and structuring approaches. GPU depreciation—along with the risk that committed compute contracts end early, are not renewed, or go unpaid—does not fit neatly within traditional credit frameworks. And because AI capital spending is happening across 
[5] "Les informations concernant les contrats n'excédant pas 2 ... - WOAH
    https://www.woah.org/app/uploads/2026/10/publication-of-recipients-14.10.2026.pdf
    42 chemin de la Bruyère 69570 Dardilly, France 4 rue Papillon, 75009 Paris, France 47 rue de Monceau 75008 Paris, France 19 rue Daru, 75008 Paris, France 34 Quai de Dion Bouton 92800 Puteaux, France 2 rue Gerhard Mercator B,P, 1443 L-1014 Luxembourg 371 Hoes Lane, Piscataway, NJ 08854, USA 6 avenue 
[6] Blog | Celeritas
    https://www.celeritasinc.com/blogs
    are stepping into the role of Chief Ope
... (660 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0021-search.json`

2. `qualify_firm` Carl Marks Advisors (carlmarks.com) → **rejected**: type:private_equity_or_vc · 417.7 s
   - classifier: 4,417 in / 3,635 out tokens, 417.3 s
   - pages read from the firm's site: 6

Classified as firm_type: private_equity_or_vc, hq_city: New York, hq_state: NY.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | The CMA Group is an investment bank that provides financial and operational advisory services. | https://carlmarks.com/advisory-services |
| firm_type | yes | Carl Marks Advisory Group LLC (The CMA Group), a New York-based corporate restructuring and investment banking firm serving middle-market companies | https://carlmarks.com/carl-marks-advisors-promotes-brian-williams-to-partner |
| firm_type | yes | Today, Carl Marks & Co. is one of the investment community’s most experienced merchant banking firms, operating in principal investing and advisory services. | https://carlmarks.com |
| hq | yes | a young entrepreneur named Carl Marks started a foreign securities exchange business in the heart of New York City | https://carlmarks.com |
| hq | **no: does not name the claimed city, state or an address** | The CMA Group is the corporate restructuring and investment banking arm of Carl Marks & Co., one of Wall Street’s most experienced merchant banking firms | https://carlmarks.com/carl-marks-advisors-promotes-brian-williams-to-partner |
| sectors | yes | a leading corporate restructuring and investment banking firm serving middle market companies | https://carlmarks.com/carl-marks-advisors-promotes-brian-williams-to-partner |
| sectors | yes | With a primary focus in the energy industry | https://carlmarks.com/carl-marks-advisors-promotes-brian-williams-to-partner |
| sectors | yes | focuses its investments on U.S. Federal services contractors and aerospace & defense | https://carlmarks.com/history |

   - raw Tavily responses: `tavily/0020-search.json`

_After this turn: qualified 1/2; checked and not returned 5; searches left 5; page reads left 10; qualify calls left 7; tool calls left 20._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 406 | 237 | 6.6 s |
| act | 10 | 0 | 84,641 | 6,967 | 172.7 s |
| classify_firm | 6 | 1 | 24,413 | 12,677 | 1714.6 s |
| resolve_domain | 1 | 0 | 802 | 826 | 18.3 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 10 | 0 | 25.0 s |
| read_page | 2 | 0 | 1.2 s |
| qualify_firm | 8 | 1 | 1748.0 s |

Totals: 1879.6 s; 110,262 input and 20,707 output tokens; 1 model calls without token counts; about 21 Tavily credits.
