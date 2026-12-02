# Run ny-restructuring-2

> **Partial**: 1 of 2 firms found. Stopped because: max_seconds. 1552.0 s, 24 model calls, 220,543 tokens, 31 tool calls, about 35 Tavily credits.

| Criteria | |
|---|---|
| States | NY |
| Firm types | restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 2 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | ny-restructuring-2, 4424ad9-dirty |

## Result

Shortfall: 1 of 2 firms verified; stopped because max_seconds; 12 checked firms did not pass, 0 checks failed with errors

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Getzler Henrich | https://getzlerhenrich.com | restructuring_advisory | New York, NY | - | 5 of 5 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| M3 Partners | m3partners.com | review | no_site_content |
| Theatine Partners | theatinepartners.com | rejected | outside_criteria:state:CT |
| Ducera Partners LLC | ducerapartners.com | rejected | outside_criteria:type:boutique_investment_bank |
| Gordian Group | gordiangroup.com | rejected | outside_criteria:type:boutique_investment_bank |
| Oak Point Advisors | oakpointadvisors.com | review | no_site_content |
| M3 Partners | m3-partners.com | review | hq_unverified |
| Aurora Management Partners | auroramp.com | rejected | outside_criteria:state:NC |
| Quest Turnaround Advisors LLC | questturnaround.com | review | no_site_content |
| Carl Marks Advisors (CMA) | thecmagroup.com | rejected | outside_criteria:type:boutique_investment_bank |
| Gibbins Advisors, LLC | gibbinsadvisors.com | rejected | outside_criteria:state:TN |
| Force 10 Partners | force10partners.com | review | hq_unverified |
| RK Consultants LLC | rkconsultantsllc.com | review | no_site_content |

## Plan

Plan:
1. Search directories/rankings of boutique restructuring & turnaround advisory firms headquartered in New York.
2. Search association/member lists (e.g., TMA, boutique M&A advisor rankings) and press releases naming financial advisors.
3. Read the most promising list pages to gather candidate firm names (avoiding large banks, law/accounting firms).
4. Run qualify_firm on candidates in batches, starting with likely small NY restructuring boutiques.
5. Stop as soon as 2 firms return status "qualified", or when the search budget is exhausted and further searching seems unlikely to help.

_Planning call: 406 in / 361 out tokens, 10.6 s._

## Steps

### Turn 1 · at 14.7 s · 949 in / 82 out tokens · 4.1 s

> Starting with searches for boutique restructuring advisory firms based in New York.

1. `web_search` "boutique restructuring advisory firms New York City list" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] Top 20 Restructuring advisory firms based in New York, United States
    https://revenuebase.ai/companies/restructuring-advisory-firms/united-states/new-york
    “ThinkEquity is a boutique investment bank created by experienced professionals that have worked together for over a decade, collectively financing over $100 billion of public and…” Recorded description excerpt · November 6, 2026Open company data in RevenueBase ↗Free signup required. 11M3 Partnersm3
[1] 336 Boutique Investment Banks in New York, Mapped · FirmScope
    https://firmscope.co/new-york/boutique-investment-banks
    | Firm | Focus | Team size | --- | Augment Securities | Capital Raising | 51-200 | | Bullpen | M&A Advisory | 51-200 | | CDI Global M&A | M&A Advisory | 51-200 | | Chardan | Capital Raising | 51-200 | | D. Boral Capital | M&A Advisory | 51-200 | | Danescor | M&A Advisory | 51-200 | | Ducera Partners
[2] Boutique Investment Banks: 2026 List | Articuler
    https://www.articuler.ai/resources/guides/boutique-investment-banks
    - Elite boutiques compete with Goldman Sachs and JPMorgan on large-cap M&A, restructuring and board advice. Evercore alone reported $3.27 billion in 2025 advisory fees. - Most elite boutiques are run from New York. Evercore, Moelis and PJT Partners all name New York as headquarters, and the rest hav
[3] Top Restructuring Investment Banks: 8 Firms to Target
    https://www.wallstreetguide.net/post/top-restructuring-investment-banks-8-firms-to-target
    Ducera is the boutique the restructuring industry itself respects, founded in 2015 by senior RX bankers and still small enough that analysts sit in every meeting. - Website: ducerapartners.com/careers - Franchise: pure-play restructuring and special situations advisory, four US offices - Entry: smal
[4] Turnaround & Restructuring consulting | AlixPartners
    https://www.alixpartners.com/what-we-do/turnaround-restructuring
    Chicago Contact on LinkedInContact by e-mail David Orlofsky Americas Co-Leader, Turnaround & Restructuring New York Contact by e-mail Simon Appell EMEA Co-Leader, Turnaround & Restructuring Contact by e-mail Axel Schulte EMEA Co-Leader, Turnaround & Restructuring Contact on LinkedInContact by e-mail
[5] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    > Definition: A boutique investment bank is a non-full-service firm that focuses on M&A Advisory or Restructuring, rather than capital markets, and that advises on deals that are significantly smaller ($50 – $100 million range or less) than those of bulge bracket or middle market banks; these deals 
[6] Top Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/investment-banks
    FINNEA Group is a premier financial services provider offering tailored solutions in investment banking, financial planning & analysis, and restructuring & turnaround advisory. Built on strong principles, FINNEA 
... (482 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "top restructuring boutiques 2024 ranking Millstein Perella Moelis Evercore" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] Top Investment Banks: Rankings of Banks by Tier and Category
    https://mergersandinquisitions.com/top-investment-banks
    How would you rank the restructuring banks that are not top 3 (HL, LAZ, PJT), like Miller Buckfire, Millstein, Rothschild, Ducera, Perella Weinberg, Moelis, Evercore, Jefferies, Guggenheim, and Greenhill? Seems Miller Buckfire’s been dying slowly since it was acquired by Stifel with the senior banke
[1] FINANCE, RESTRUCTURING & TAX - Leaders League
    https://medias.leadersleague.com/upload/origami-guide/pdf/guide-fr-and-t-2025-26-web_69cbbfd3aa1c6.pdf
    BANK KEY FIGURE(S) LEADING Evercore Gregory Berube, Roopesh Shah, Andrew Yeh Houlihan Lokey Eric Siegert, Joseph Swanson Jefferies Jeffrey Finger, Michael O’Hara PJT Partners Charles Tauber, Paul J. Taubman EXCELLENT Centerview Partners Karn Chopra, Sam Greene, Marc Puntus Ducera Partners Michael Kr
[2] Evercore
    https://tavily.com/knowledge/company/z4v8Jga6IpqW
    # Evercore ID: z4v8Jga6IpqW Website: www.evercore.com Headquarters: New York, NY, United States LinkedIn: www.linkedin.com/company/evercore-inc · 342,127 followers Industry: Investment Banking Industry codes: SIC 63, 637, NAICS 52, 523 Company type: Public Company Founded: 1995 Business model: B2B S
[3] Moelis & Company
    https://tavily.com/knowledge/company/d9nA8Xxmr0nv
    # Moelis & Company ID: d9nA8Xxmr0nv Website: www.moelis.com Headquarters: New York, NY, United States LinkedIn: www.linkedin.com/company/moelis-%26-company · 211,602 followers Industry: Investment Banking Industry codes: SIC 62, 621, NAICS 52, 523 Company type: Public Company Founded: 2007 Business 
[4] 2024 Annual Report - Greater New York Councils
    https://nycscouting.org/wp-content/uploads/2024/01/AnnualReport2024.pdf
    Senior Counsel Cahill Gordon & Reindel LLP VICE PRESIDENT – CAMPING & PROGRAM Geoffrey A. Mills President & CEO GAM Hospitality VICE PRESIDENT – DEVELOPMENT William Q. Derrough Managing Director & Co-Head Recapitalization & Restructuring Moelis & Company VICE PRESIDENT – ALUMNI DEVELOPMENT Damian Sc
[5] Our People - Blackstone
    https://www.blackstone.com/the-firm/our-people
    Prior to joining Blackstone in 2025, Ms. Chambers was a Managing Director at Guggenheim Securities, where she advised companies, sponsors, and creditors on restructuring, liability management, M&A, and financing transactions. Prior to that, she was a Vice President at Millstein & Company, a boutique
[6] Agenda | Debtwire Restructuring Forum Miami 2023
    https://community.ionanalytics.com/debtwire-restructuring-forum-miami-2023/agenda
    Prior to establishing Theatine Partners in May 2020, Richard was Group Head of the Restructuring and Special Situations Group at Piper Jaffray & Co. Prior to Piper, he was a Managing Director in TPG Capital’s credit investing strategy. Richard was previously a partner in the Restructuring Group at b
[7] Wharton & Wall Street Prep Distressed Investing Certificate
    https://wallstreetprep.whart
... (363 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 37.8 s · 2,817 in / 735 out tokens · 21.2 s

> The searches surfaced promising candidates (e.g., Ducera, M3 Partners, Theatine). I'll read two list pages to gather more NY restructuring boutique names.

1. `read_page` https://firmscope.co/new-york/boutique-investment-banks → 4,198 characters (model saw 4,198), stored as `pages/a23b98fc1808.txt` · 0.7 s

<details><summary>Page text the model saw</summary>

```text
[FirmScope](/about)

[ New York directory· 336firms ]

# Boutique investment banks in New York

Everyone can name the bulge bracket on Park Avenue. The interesting list is the other one: 336 boutique and independent investment banks working M&A, restructuring, debt and capital raises out of Midtown, the Flatiron and the Financial District. Each firm on this page was checked by hand - it exists, it is active, and the focus shown is the work it actually does.

A sample appears below. The full directory carries a working website and LinkedIn link for every firm, named contacts where the firm publishes one, filters by deal type, and a tracker for running outreach properly.

233

M&A Advisory

66

Capital Raising

24

Restructuring

10

Debt Advisory

[ Look up a firm ]

## [ 25of the 336firms on the list ]

| Firm | Focus | Team size |
| --- | --- | --- |
| Augment Securities | Capital Raising | 51-200 |
| Bullpen | M&A Advisory | 51-200 |
| CDI Global M&A | M&A Advisory | 51-200 |
| Chardan | Capital Raising | 51-200 |
| D. Boral Capital | M&A Advisory | 51-200 |
| Danescor | M&A Advisory | 51-200 |
| Ducera Partners LLC | Restructuring | 51-200 |
| EF Hutton | M&A Advisory | 51-200 |
| First Manhattan Capital | - | 51-200 |
| GrowthPaay | M&A Advisory | 51-200 |
| Himalaya Capital Group Inc | Capital Raising | 51-200 |
| Ironbound Consulting Group | M&A Advisory | 51-200 |
| JEGI LEONIS | Debt Advisory | 51-200 |
| MTS Health Partners | M&A Advisory | 51-200 |
| Nassau Street Partners | Capital Raising | 51-200 |
| North Point Mergers and Acquisitions | M&A Advisory | 51-200 |
| Oberon Securities, LLC | M&A Advisory | 51-200 |
| Scott-Macon Group, Inc. | M&A Advisory | 51-200 |
| Seidel & Shaw LLC | M&A Advisory | 51-200 |
| Siebert Williams Shank | M&A Advisory | 51-200 |
| SMG Securities, Inc. | M&A Advisory | 51-200 |
| Spencer Trask Ventures | Capital Raising | 51-200 |
| Tomer Capital | M&A Advisory | 51-200 |
| WestPark Capital, Inc. | Restructuring | 51-200 |
|
... (2,198 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

2. `read_page` https://revenuebase.ai/companies/restructuring-advisory-firms/united-states/new-york → 81,971 characters (model saw 6,000), stored as `pages/ed32a989df8c.txt` · 1.2 s

<details><summary>Page text the model saw</summary>

```text
Company lists · Data refreshed November 2026

# Top 20 Restructuring advisory firms based in New York, United States

RevenueBase identified **308 company matches for restructuring advisory firms** associated with New York, United States as of November 2026 and tracks **13,291 professional contacts** across them, including **5,706 with verified work emails**. Across the United States, New York is the largest hub for this category.

This list covers company matches for restructuring advisory firms associated with New York, United States, found by RevenueBase SmartSearch using the meaning of business descriptions in its company graph at Exact. Ranked by professionals tracked, largest first. Rows show recorded descriptions where available, Exact search membership and the snapshot date. Data refreshed November 6, 2026.

Published by **RevenueBase**, a B2B data infrastructure company. This list was built with **RevenueBase SmartSearch**, the natural-language company search RevenueBase customers use to build their own targeted lists and unlock verified emails and direct dials at the companies on them. [How these lists are built and judged](https://revenuebase.ai/blog/how-revenuebase-company-lists-are-built).

**308**Companies

**13,291**Contacts tracked

**5,706**Verified emails

[Explore this list →](https://app.revenuebase.ai/signup/audience-builder?v=1&company=restructuring%20advisory%20firms%3Aexact&f=CITY_ORG%3Aeq%3ANew%20York&f=COUNTRY_NAME_ORG%3Aeq%3AUnited%20States&name=Restructuring%20advisory%20firms%20based%20in%20New%20York%2C%20United%20States&tab=companies&rb_page=restructuring-advisory-firms-united-states-new-york&rb_placement=hero)Free signup · no credit card · 500 free credits

## The 20 largest restructuring advisory firms based in New York, United States

Ranked by team size

Top 20 of 308 company matches for restructuring advisory firms based in New York, United States, ordered by professional contacts tracked in RevenueBase, largest first. Recorded No
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 58.4 s · 5,746 in / 716 out tokens · 19.4 s

> Strong candidates: Ducera Partners (NY, restructuring, 51-200), plus smaller NY shops like M3 Partners, Theatine Partners, and Gordian Group. Let me qualify them.

1. `qualify_firm` M3 Partners (m3partners.com) → **review**: no_site_content · 2.2 s
   - raw Tavily responses: `tavily/0006-search.json`, `tavily/0009-extract.json`

2. `qualify_firm` Theatine Partners (theatinepartners.com) → **rejected**: outside_criteria:state:CT · 235.2 s
   - classifier: 2,895 in / 2,810 out tokens, 231.7 s
   - pages read from the firm's site: 5

Classified as firm_type: restructuring_advisory, hq_city: Greenwich, hq_state: CT.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | We have deep and relevant experience working with companies in transition facing complex financial and operational challenges, with a focus on distressed, bankr | https://www.theatinepartners.com/case-studies |
| firm_type | yes | Theatine Partners is an investment banking advisory and fiduciary services boutique offering independent, comprehensive guidance and strategic advice to compani | https://www.theatinepartners.com |
| firm_type | yes | Our founder, Richard Shinder, is (as of February 2026) now the co-CEO of Ensis Partners, a boutique investment banking firm, through which he conducts and conti | https://www.theatinepartners.com/about-the-firm |
| hq | yes | Shinder is the founder and Managing Partner of Theatine Partners, an advisory and fiduciary services boutique based in Greenwich, Connecticut. | https://www.theatinepartners.com/about-richard-j-shinder |

   - raw Tavily responses: `tavily/0007-search.json`

3. `qualify_firm` Ducera Partners LLC (ducerapartners.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 240.6 s
   - classifier: 5,419 in / 3,227 out tokens, 238.9 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 35-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Ducera Partners LLC (“Ducera”) a leading investment bank | https://ducerapartners.com/news-and-insights/andre-kursancew-joins-ducera-partners-as-a-managing-director-in-the-firms-mergers-and-acquisitions-group |
| firm_type | yes | Ducera Partners, a leading independent investment bank headquartered in New York City, announced a strategic expansion with the opening of an office in Los Ange | https://ducerapartners.com/news/ducera-partners-announces-west-coast-expansion |
| hq | yes | a leading independent investment bank headquartered in New York City | https://ducerapartners.com/news/ducera-partners-announces-west-coast-expansion |
| sectors | yes | Ducera Partners has advised on over $850 billion in transactions across various industries | https://ducerapartners.com/news-and-insights/andre-kursancew-joins-ducera-partners-as-a-managing-director-in-the-firms-mergers-and-acquisitions-group |
| headcount | yes | Michael Kramer    Partner and Chief Executive Officer | https://ducerapartners.com/leadership |

   - raw Tavily responses: `tavily/0005-search.json`

4. `qualify_firm` Gordian Group (gordiangroup.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 258.1 s
   - classifier: 1,405 in / 1,046 out tokens, 254.3 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Gordian Group is one of the nation's leading independent investment bank providing financial advisory services in distressed and complex situations. | https://gordiangroup.com |
| hq | yes | We look forward to seeing you at our new office at Tower 56, 126 East 56th Street, 14th Floor, New York, NY 10022. | https://gordiangroup.com/our-firm/contact-us |
| sectors | yes | financial advisory services in distressed and complex situations | https://gordiangroup.com |
| sectors | yes | Gordian Group and Expedition Infrastructure Partners announce a strategic partnership to deliver restructuring and capital solutions | https://gordiangroup.com/gordian-group-xip-renewable-power-advisory-partnership |

   - raw Tavily responses: `tavily/0008-search.json`, `tavily/0010-extract.json`

_After this turn: qualified 0/2; checked and not returned 4; searches left 13; page reads left 10; qualify calls left 11; tool calls left 32._

### Turn 4 · at 547.7 s · 6,282 in / 1,362 out tokens · 231.2 s

> The qualifier distinguishes "restructuring_advisory" from investment banks. I need to target pure restructuring advisory shops in NY. Searching for such firms now.

1. `web_search` ""Loughlin Meghji" + Company New York restructuring advisory firm" → 8 results · 1.5 s

<details><summary>Results</summary>

```text
[0] Transcript - Restructure This Podcast Ep. 1 | Sheppard
    https://www.sheppard.com/insights/podcasts/transcript-restructure-this-podcast-ep-1
    So taking on roles as chief restructuring officer or interim management roles was becoming increasingly more difficult. And then finally, in the late 2001 time frame where I'd only been in New York for a couple years but the whole sort of Enron crisis was breaking. So one of my former partners and I
[1] Loughlin v Meghji (2020 NY Slip Op 05196)
    https://www.nycourts.gov/reporter//3dseries/2020/2020_05196.htm
    Until October 2011, the parties were equal partners in a management consulting firm, Loughlin Meghji & Co. Associates, Inc. (hereinafter the Corporation), which focused on corporate restructuring. In October 2011, the plaintiff purchased the defendant's interest, inter alia, in the Corporation pursu
[2] Mohsin Y. Meghji – M3 Partners
    https://m3-partners.com/team/mohsin-y-meghji
    Mo began his career with 12 years at Arthur Andersen in the firm’s London, Toronto, and New York offices, rising to Partner in the Global Corporate Finance group. He went on to co-found Loughlin Meghji + Company, one of the leading restructuring boutiques in the U.S. [...] # Mohsin Y. Meghji He is t
[3] Association of Insolvency & Restructuring Advisors -
    https://aira.org/AC21/speaker/518
    Prior to founding M3 Partners, Mo served as Executive Vice President & Head of Strategy at Springleaf Holdings, LLC as well as CEO of its captive insurance companies. At Springleaf, he was a key member of the management team that transformed the struggling consumer lender into a highly successful IP
[4] BDO USA, LLP Expands Turnaround and Restructuring Services Through Addition Of Loughlin Management Partners + Co | BDO
    https://www.bdo.com/insights/press-releases/bdo-usa-llp-expands-turnaround-and-restructuring-services-through-addition-of-loughlin-management-p
    The addition of LM+Co to BDO will be effective as of August 1, 2019. LM+Co principal and managing director, James J. Loughlin, Jr., joins BDO as Managing Director responsible for leading the firm’s business restructuring and operational value creation practices. Most of the LM+Co team will relocate 
[5] LOUGHLIN v. MEGHJI (2020) | FindLaw
    https://caselaw.findlaw.com/court/ny-supreme-court/1908797.html
    Until October 2011, the parties were equal partners in a management consulting firm, Loughlin Meghji & Co. Associates, Inc. (hereinafter the Corporation), which focused on corporate restructuring. In October 2011, the plaintiff purchased the defendant's interest, inter alia, in the Corporation pursu
[6] LOUGHLIN MEGHJI & CO.
    https://tavily.com/knowledge/company/U3c33TWOOjsm
    # LOUGHLIN MEGHJI & CO. ID: U3c33TWOOjsm Website: www.bdo.com/ Headquarters: New York, New York, United States LinkedIn: www.linkedin.com/company/loughlin-meghji-%26-co. · 0 followers Business model: B2B SaaS: no Social profiles: www.facebook.com/bdo.usa, www.twitter
... (556 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0011-search.json`

2. `web_search` ""Meru Associates" New York restructuring advisory firm founded" → 8 results · 2.4 s

<details><summary>Results</summary>

```text
[0] Meru - MLC Presentation Design Consulting
    https://www.mlcpresentations.com/en/projects/meru
    cLIENT BACKGROUND MERU, established in 2017 in Atlanta, Georgia, operates from multiple locations including New York and San Francisco. The firm is renowned for its expertise in restructuring and transforming companies, with a team comprising veterans from top global professional services firms. cHA
[1] MERU - Director, Turnaround and Restructuring
    https://jobs.lever.co/wearemeru/d808c8b6-b24d-41b7-8969-9ec5e8a90da2
    We are MERU. A values-driven, impact-oriented team dedicated to fixing companies. We provide advisory services and data analytics support to middle-market companies ($50M - $2B in annual sales), and our clients include private equity firms, credit funds, investment banks, and law firms. We bring dee
[2] Associate – Turnaround & Value Creation @ MERU
    https://simplify.jobs/p/878b976d-aa86-4244-9a86-81b95987950b/Associate--Turnaround--Value-Creation
    MERU provides turnaround and restructuring services for middle-market firms facing complex challenges. Its method pairs senior leaders with 150+ specialized
[3] IN THE UNITED STATES BANKRUPTCY COURT
    https://veritaglobal.net/sangamotherapeutics/document/2610989260713000000000004
    11. MERU’s Services continue to be needed postpetition to continue to provide expert advice and to enable the Debtor to exercise its duties in this Chapter 11 Case as a debtor in possession. As described above, MERU has extensive experience and an excellent reputation in providing high quality restr
[4] Director, Turnaround and Restructuring - MERU | Built In
    https://builtin.com/job/director-turnaround-and-restructuring/8444694
    We are MERU. An operationally focused professional services firm with a different point of view. We are a values-driven, impact-oriented team dedicated to helping companies. We work collaboratively with management and sponsors, use subject matter experts throughout the process, and structure our fee
[5] Meru Associates
    https://tavily.com/knowledge/company/4uUQSzIYyzQT
    # Meru Associates ID: 4uUQSzIYyzQT LinkedIn: www.linkedin.com/company/meru-associates · 3 followers Industry: Business Consulting and Services Company type: Self-Owned ## Headcount - Now: 1 · 0 yearly (0%) · 0 quarterly · 0 monthly ## Reputation - Open roles: 0
[6] MERU
    https://www.linkedin.com/company/meru-llc
    Implementation performance management Turnaround and Restructuring: Liquidity & liability management Diligence strategic options Turnaround plan development Capital Advisory Stakeholder comms / negotiations Chief Restructuring Officer Contingency planning Chapter 11 administration Debt restructuring
[7] Careers - MERU
    https://wearemeru.com/careers
    The MERU Way From day one, MERU has operated from a set of core values its founders established even before they launched the Firm. These principles set our aspirations as a firm: the caliber of our people, the way we work w
... (76 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0012-search.json`

3. `web_search` ""M3 Partners" restructuring advisory New York official website" → 8 results · 3.0 s

<details><summary>Results</summary>

```text
[0] CORPORATE ADVISORY FIRM M3 PARTNERS ADDS DEBT AND RESTRUCTURING EXPERT JAVIER SCHIFFRIN AS MANAGING DIRECTOR
    https://www.prnewswire.com/news-releases/corporate-advisory-firm-m3-partners-adds-debt-and-restructuring-expert-javier-schiffrin-as-managing-director-301445176.html
    successful outcomes for clients, including in some of the most significant recent restructurings in the market. M3's engagement teams are led by senior turnaround veterans with decades of combined experience across key verticals. M3-partners.com [...] The M3 team has led more than 250 engagements, i
[1] Association of Insolvency & Restructuring Advisors -
    https://aira.org/AC23/sponsors
    www.m3-partners.com Sponsorship: ### Pocket Agenda RK Consultants is a boutique consulting firm with 20 years of experience representing Debtors, Creditors, Chapter 7 and 11 Trustees, Creditors’ Committees, Secured Lenders, and Post-Confirmation agents in all aspects of bankruptcy proceedings. Our c
[2] M3 Partners
    https://tavily.com/knowledge/company/FUBV7Cof13jM
    # M3 Partners ID: FUBV7Cof13jM Website: www.m3-partners.com Headquarters: New York, NY, United States LinkedIn: www.linkedin.com/company/m-iii-partners-lp · 2,925 followers Industry: Financial Services Industry codes: SIC 62, 621, NAICS 52, 523 Company type: Privately Held Founded: 2014 Business mod
[3] M3 Partners: Maximizing Value Through Expertise
    https://m3-partners.com
    Home About Us Our Services + Interim Management + Performance Improvement + Testimony and Litigation Support + Transaction Advisory + Turnaround and Restructuring Senior Team + Mohsin Meghji + Zachary Barbieri + Lyle Bauck + Kristin Celauro + Eric De Santis + Kenneth Ehrler + William Gallagher + Cha
[4] M3 Partners
    https://www.linkedin.com/company/m-iii-partners-lp
    Description: M3 Partners is a corporate advisory firm that specializes in maximizing performance and creating long term value for its clients. We provide operational, financial and strategic solutions that help our clients identify inefficiencies, enhance performance and unlock value. Advisory servi
[5] Turnaround & Restructuring – M3 Partners
    https://m3-partners.com/turnaround-restructuring
    We rapidly assess liquidity, identify risks, and implement proactive reporting that strengthens credibility with stakeholders and buys the time needed to execute change. As an objective partner, we help align creditors, boards, and investors— bridging competing interests to drive constructive soluti
[6] Transcript - Restructure This Podcast Ep. 1 | Sheppard
    https://www.sheppard.com/insights/podcasts/transcript-restructure-this-podcast-ep-1
    Guest: We speak with Mohsin Meghji, managing partner of M3 Partners, LP, a corporate advisory firm experienced in providing financial and operational restructuring. M3 has represented debtors, creditors and equity holders in some of the most complex and contentious restructurings and bankruptcies, i
[7] Contact – M3 Partners
... (316 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0013-search.json`

_After this turn: qualified 0/2; checked and not returned 4; searches left 10; page reads left 10; qualify calls left 11; tool calls left 29._

### Turn 5 · at 578.0 s · 8,973 in / 1,146 out tokens · 27.4 s

> M3 Partners' correct domain is m3-partners.com (NY HQ). Aurora Management Partners (NY turnaround/restructuring advisory) and Oak Point Advisors look promising too. Qualifying them now.

1. `qualify_firm` Oak Point Advisors (oakpointadvisors.com) → **review**: no_site_content · 4.4 s
   - raw Tavily responses: `tavily/0016-search.json`, `tavily/0017-extract.json`

2. `qualify_firm` M3 Partners (m3-partners.com) → **review**: hq_unverified · 42.6 s
   - classifier: 4,771 in / 2,531 out tokens, 40.6 s
   - pages read from the firm's site: 6

Classified as firm_type: restructuring_advisory, hq_city: null, hq_state: null, headcount: 25-35.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Turnaround and Restructuring | https://m3-partners.com/senior-team/brian-griffith |
| firm_type | yes | advising the Special Committee of MultiColor on its Chapter 11 restructuring, advising Anchor Glass on its comprehensive out-of-court recapitalization transacti | https://m3-partners.com/senior-team/seth-herman |
| headcount | **no** | Mohsin Y. Meghji Managing Partner Robert D. Drain Senior Advisor and Co-Head of Fiduciary Services ... Benjamin Wertz | - |
| sectors | yes | Business Services - Construction - Consumer and Retail - Cryptocurrency - Energy - Industrials - Manufacturing - Media - Mining - Restaurants - Technology | https://m3-partners.com/senior-team/seth-herman |
| sectors | yes | which include financial services, retail, real estate development, healthcare, energy, consumer products, manufacturing, automotive and food services | https://m3-partners.com/senior-team/brian-griffith |

   - raw Tavily responses: `tavily/0014-search.json`

3. `qualify_firm` Aurora Management Partners (auroramp.com) → **rejected**: outside_criteria:state:NC · 108.2 s
   - classifier: 3,808 in / 2,968 out tokens, 104.1 s
   - pages read from the firm's site: 6

Classified as firm_type: restructuring_advisory, hq_city: Charlotte, hq_state: NC, headcount: 8-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Aurora has grown to become one of the country's most respected turnaround and restructuring consulting firms. | https://www.auroramp.com |
| firm_type | yes | FM Coal LLC filed for Chapter 11 bankruptcy protection on September 1st, 2020 with Aurora Management Partners named Financial Advisor to the debtors. | https://www.auroramp.com/fm-coal-successfully-emerges-from-chapter-11-bankruptcy-under-auroras-leadership |
| firm_type | yes | The organization specializes in business consulting services, creditor services, investor services and corporate governance advisory services. | https://www.auroramp.com/aurora-adds-phil-slaght-director-to-cleveland-office |
| hq | yes | With offices in Atlanta, Charlotte, Chicago, and Cleveland, Aurora Management Partners provides business consulting and interim management, financial advisory s | https://www.auroramp.com/aurora-welcomes-new-consultants |
| hq | yes | CHARLOTTE, NC (March 14, 2019): Aurora Management Partners is excited to welcome two new members to the firm | https://www.auroramp.com/aurora-welcomes-new-consultants |
| sectors | yes | Slaght brings to Aurora over 20 years of experience in management consulting in a wide-range of industries. | https://www.auroramp.com/aurora-adds-phil-slaght-director-to-cleveland-office |
| headcount | yes | ### Executive Team | https://www.auroramp.com/contact-us |
| headcount | **no** | ### Directors | - |

   - raw Tavily responses: `tavily/0015-search.json`

_After this turn: qualified 0/2; checked and not returned 7; searches left 10; page reads left 10; qualify calls left 8; tool calls left 26._

### Turn 6 · at 716.8 s · 9,381 in / 1,264 out tokens · 30.6 s

> M3 Partners came back as "review" (HQ unverified). I'll re-check it and search association member lists (TMA NY chapter) for more NY restructuring advisory shops.

1. `qualify_firm` M3 Partners, LP (m3-partners.com) → already_checked: review · 0.0 s

2. `web_search` "Turnaround Management Association New York chapter member firms restructuring advisors" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] TMA New York City Chapter (Turnaround Management Association)
    https://www.linkedin.com/company/tmanyc
    Description: The Turnaround Management Association (TMA) is the most professionally diverse organization in the corporate restructuring, renewal, and corporate health space. Established in 1988, TMA has nearly 10,000 members in 52 chapters worldwide, including 32 North American chapters. Members inc
[1] Chapter Home Page
    https://my.turnaround.org/Chapters/Chapter-Home-Page?pa_chapterid=38200680-95CC-EC11-A7B5-0022482F86EF
    TMA-New York City - About Us The Turnaround Management Association (TMA) is the leading organization dedicated to turnaround management, corporate restructuring, and distressed investing. Established in 1988, TMA has almost 10,000 members in 57 chapters worldwide, including 33 in North America. Memb
[2] TMA-New York City
    https://my.turnaround.org/Chapters/Chapter-Sponsors?pa_chapterid=38200680-95CC-EC11-A7B5-0022482F86EF
    Members include turnaround practitioners, attorneys, accountants, advisors, liquidators, consultants, [phone]
[3] TMA NYC Fall Social - Meeting Home Page
    https://my.turnaround.org/Events/Calendar-Of-Events/Meeting-Home-Page?meetingid=%7B6F941D30-FCCD-F011-BBD3-7C1E527D4B1D%7D
    Members include turnaround practitioners, attorneys, accountants, advisors, liquidators, consultants, [phone]
[4] Turnaround Management Association (TMA) » Sterling Martin, A ZRG Company
    https://smartinsearch.com/searches/turnaround-management-association
    With nearly 10,000 members in 54 chapters worldwide, including 34 North American chapters, TMA’s membership includes turnaround practitioners, attorneys, accountants, advisors, liquidators, consultants, as well as academics, government employees, and members of the judiciary. TMA is committed to ser
[5] John W. Weiss Selected to Serve on Turnaround Management ...
    https://www.pashmanstein.com/news-john-w-weiss-selected-to-serve-on-turnaround-management-association-nyc-chapters-2026-executive-committee-board-of-directors
    John W. Weiss, chair of the firm's Bankruptcy, Restructuring & Creditors' Rights practice, was recently selected to serve as VP General Counsel
[6] Turnaround Management Association
    https://tavily.com/knowledge/company/k7Q20ekLvTMF
    # Turnaround Management Association ID: k7Q20ekLvTMF Website: www.turnaround.org Headquarters: Chicago, Illinois, United States LinkedIn: www.linkedin.com/company/turnaround-management-association · 22,370 followers Industry: Non-profit Organizations Industry codes: SIC 86, 864, NAICS 81, 813 Compan
[7] Sign In
    https://my.turnaround.org/Security/Sign-In
    Member Login Not a Member Yet? Join Today My Cart Register Subscribe to Our Newsletter | Contact Us About Membership Chapters Directories Events Shop Education Have an account? Please sign in. Username / Email Password Remember Me Verification Code For your security, verification is required to acce
```

</details>

   - raw Tavily responses: `tavily/0018-search.json`

_After this turn: qualified 0/2; checked and not returned 7; searches left 9; page reads left 10; qualify calls left 7; tool calls left 24._

### Turn 7 · at 724.9 s · 10,317 in / 73 out tokens · 6.5 s

> Let me read the TMA NYC chapter sponsors page — sponsor firms are often small NY restructuring advisors.

1. `read_page` https://my.turnaround.org/Chapters/Chapter-Sponsors?pa_chapterid=38200680-95CC-EC11-A7B5-0022482F86EF → 6,568 characters (model saw 6,000), stored as `pages/e3a07c7d9582.txt` · 1.9 s

<details><summary>Page text the model saw</summary>

```text
![TMA Member Portal](/Portals/0/assets/images/logos/tma-logo-main.svg?ver=9iho8PcFF1LVZhnoncFAMw%3d%3d)
![](/Portals/0/assets/images/logos/white-slash.png)
![](/Portals/0/assets/images/logos/icon-userplus-white.png)
![](/Portals/0/assets/images/logos/icon-cart-white.png)
![](/Portals/0/assets/images/logos/icon-facebook.png)
![](/Portals/0/assets/images/logos/icon-instagram.png)
![](/Portals/0/assets/images/logos/icon-twitter.png)
![](/Portals/0/assets/images/logos/icon-linkedin.png)
![](/Portals/0/assets/images/logos/tma-logo-white-sm.png)
![](/Portals/0/assets/images/logos/icon-search-white.png)
![](/Portals/0/assets/images/logos/icon-search-with-label.png)

# TMA-New York City

# Chapter Sponsors

![Getzler Henrich & Associates LLC](/Portals/0/assets/images/account/GetzlerHenrich2026.jpg)

##### Titanium

![Oliver Wyman](/Portals/0/assets/images/account/Oliver-Wyman.png)

##### Emerald

![Huron](/Portals/0/assets/images/account/Huron Consulting Group.png)

##### Emerald

![Klestadt Winters Jureller Southard & Stevens, LLP](/Portals/0/assets/images/account/Klestadt-Winters-Jureller-Southard-Stevens.jpg)

##### Emerald

![Octus](/Portals/0/assets/images/account/OctusV2.png)

##### Emerald

![Rise Alliance](/Portals/0/assets/images/account/RiseAlliance.jpg)

##### Emerald

![Second Wind Consultants Inc](/Portals/0/assets/images/account/SecondWind2026.jpg)

##### Emerald

![Teneo](/Portals/0/assets/images/account/2026Teneo.jpg)

##### Emerald

![J.S. Held LLC](/Portals/0/assets/images/account/jsheldhorizontal.png)

##### Platinum

![KPMG](/Portals/0/assets/images/account/KPMG.jpg)

##### Platinum

![Riemer & Braunstein LLP](/Portals/0/assets/images/account/RiemerBraunstein1.jpg)

##### Platinum

![Thompson Coburn LLP](/Portals/0/assets/images/account/ThompsonCoburn.png)

##### Platinum

![Troutman Pepper Locke LLP](/Portals/0/assets/images/account/TroutmanPepperLocke.jpg)

##### Platinum

![GlassRatner](/Portals/0/assets/images/account/GlassRatner2.jpg)

##### Gold

!
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0019-extract.json`

_After this turn: qualified 0/2; checked and not returned 7; searches left 9; page reads left 9; qualify calls left 7; tool calls left 23._

### Turn 8 · at 738.2 s · 12,229 in / 424 out tokens · 11.4 s

> From the sponsor list, promising NY restructuring advisory candidates: Getzler Henrich, Quest Turnaround Advisors, and The CMA Group (Carl Marks). Qualifying all three.

1. `qualify_firm` Quest Turnaround Advisors LLC (questturnaround.com) → **review**: no_site_content · 3.7 s
   - raw Tavily responses: `tavily/0021-search.json`, `tavily/0023-extract.json`

2. `qualify_firm` The CMA Group (thecmagroup.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 22.4 s
   - classifier: 4,414 in / 1,178 out tokens, 20.9 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Carl Marks Advisors, a leading investment bank offering financial and operational advisory services to middle-market companies | https://www.thecmagroup.com/2024/09/05/carl-marks-advisors-continues-to-expand-team-strengthen-ma-efforts |
| firm_type | yes | works closely with company owners, management teams, boards of directors, private equity groups, lenders and investors on corporate mergers, acquisitions, restr | https://www.thecmagroup.com/team-members/michael-gordon |
| hq | yes | NEW YORK, New York – September 5, 2024 – | https://www.thecmagroup.com/2024/09/05/carl-marks-advisors-continues-to-expand-team-strengthen-ma-efforts |
| hq | yes | **Home Base**   New York City | https://www.thecmagroup.com/team-members/michael-gordon |
| sectors | yes | consumer products, physical and digital retail, healthcare, grocery, distribution and supply chain, and manufacturing | https://www.thecmagroup.com/team-members/keith-daniels |
| sectors | yes | industrial services, distribution, logistics, transportation, infrastructure-related businesses, and energy | https://www.thecmagroup.com/team-members/brian-williams |

   - raw Tavily responses: `tavily/0022-search.json`

3. `qualify_firm` Getzler Henrich & Associates LLC (getzlerhenrich.com) → **qualified** · 33.3 s
   - classifier: 3,635 in / 1,996 out tokens, 32.2 s
   - pages read from the firm's site: 6

Classified as firm_type: restructuring_advisory, hq_city: New York, hq_state: NY.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Getzler Henrich leverages the Hilco Global platform to provide a comprehensive range of advisory services to stressed and distressed businesses and their stakeh | https://getzlerhenrich.com/wp-content/uploads/2024/02/Getzler-Henrich-Real-Estate-and-Hospitality-One-Page-Overview-2024.pdf |
| firm_type | yes | Joel I. Getzler is Chairman and Senior Advisor – Turnaround & Restructuring in the Professional Services division at Hilco Global. | https://getzlerhenrich.com/team/joel-i-getzler |
| firm_type | yes | Our Range of Services Bankruptcy advisory Fiduciary Services Financial Advisory: Workouts, Restructuring, Business Plan Analysis, Liquidity Management | https://getzlerhenrich.com/wp-content/uploads/2024/02/Getzler-Henrich-Real-Estate-and-Hospitality-One-Page-Overview-2024.pdf |
| hq | yes | NEW YORK BOSTON CHICAGO DETROIT MIAMI PHILADELPHIA | https://getzlerhenrich.com/wp-content/uploads/2024/02/Getzler-Henrich-Real-Estate-and-Hospitality-One-Page-Overview-2024.pdf |
| sectors | yes | Our team has extensive experience in commercial real estate and hospitality, both as advisors and operators | https://getzlerhenrich.com/wp-content/uploads/2024/02/Getzler-Henrich-Real-Estate-and-Hospitality-One-Page-Overview-2024.pdf |

   - raw Tavily responses: `tavily/0020-search.json`

_After this turn: qualified 1/2; checked and not returned 9; searches left 9; page reads left 9; qualify calls left 4; tool calls left 20._

### Turn 9 · at 816.7 s · 12,628 in / 1,882 out tokens · 45.2 s

> Getzler Henrich is qualified (1/2). I need one more NY restructuring advisory shop; searching Debtwire-style middle-market advisor league tables for more names.

1. `web_search` "Debtwire middle market financial advisors league table restructuring Getzler "Oak Point" "M3" Aurora Meru" → 8 results · 3.0 s

<details><summary>Results</summary>

```text
[0] Debtwire Expands with Restructuring Data Platform and Debtwire Par
    https://www.prnewswire.com/news-releases/debtwire-expands-with-restructuring-data-platform-and-debtwire-par-300636168.html
    The Restructuring Database, an integral component of the Restructuring Data portal, features a robust dataset of transactional data for DIP financings and rights offerings. This allows buy-side analysts to parse the data to determine how aggressively to price potential DIP financings based on time p
[1] League Table Performance
    https://www.force10partners.com/wp-content/uploads/2025/07/Force-10-Partners-Bankruptcy-Data-Sportlight-Report-July-2025.pdf?x81582=
    |3|AlixPartners (23)|Getzler Henrich & Associates (4)|GlassRatner (4)|GlassRatner (7)|Alvarez & Marsal, Riveron RTS and GGG Partners (6 each)| |4|Berkeley Research(9)|Ankura Consulting and Ryniker Consultants (3 each)|Force 10 Partners, Province and others (3 each)|AlixPartners (6)|Getzler Henrich (
[2] Getzler Henrich & Associates
    https://tavily.com/knowledge/company/MDiCLIHBHXil
    # Getzler Henrich & Associates ID: MDiCLIHBHXil Website: www.getzlerhenrich.com Headquarters: New York, NY, United States LinkedIn: www.linkedin.com/company/getzler-henrich-%26-associates · 1,888 followers Industry: Business Consulting and Services Industry codes: SIC 73, 738, NAICS 54, 541 Company 
[3] #deloitte #restructuring #debtwire #deloittestrategy #deloitterestructuring #deloittedebtcapitalmarketsadvisory | Jason HE
    https://www.linkedin.com/posts/jason-he-9ab42567_deloitte-restructuring-debtwire-activity-7289174318566019072-cIBG
    #Deloitte Ranked First 🥇🥇🥇in the 2024 Asia Pacific Restructuring Advisor League Table 🎇🎆🎇 Despite sluggish market growth and appetite in Q4 2024, we are delighted to announce that Deloitte topped the Asia Pacific (ex-Japan) Financial Advisor (#Restructuring Advisory) League Table in 2024 by #Debtwir
[4] Sidley Finishes Q1 2025 With Top Five Restructuring League Table Rankings | News | Sidley Austin LLP
    https://www.sidley.com/en/newslanding/newsannouncements/2025/05/sidley-finishes-q1-2025-with-top-five-restructuring-league-table-rankings
    ##### Announcements # Sidley Finishes Q1 2025 With Top Five Restructuring League Table Rankings The Deal, Debtwire, Octus, LevFin Insights, and BankruptcyData have released their Q1 2025 restructuring league table rankings. Sidley showed strong results, ranking among the top five in several categori
[5] Debtwire Forum Italy 2026: What the Restructuring Market Is Saying - AssetMax.ai
    https://assetmax.ai/news/debtwire-forum-italy-2026-what-the-restructuring-market-is-saying
    Italian private debt went from €2bn in 2021 to €7bn in 2025. Vanni Mario Zanchi of Arcmont set the scale: private lenders now fund roughly 70% of European mid-market transactions (95% in the Netherlands), while Italy sits at 35–45%. Barbara Ellero of Anthilia put it plainly — banks have not left cre
[6] Debtwire
    https://tavily.com/knowledge/
... (693 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0024-search.json`

2. `web_search` ""restructuring advisory" firm "New York" small boutique chief restructuring officer interim management company" → 8 results · 7.3 s

<details><summary>Results</summary>

```text
[0] 10-K
    https://www.sec.gov/Archives/edgar/data/1596967/000119312526076747/mc-20251231.htm
    We provide various financial recapitalization and restructuring and related advice to companies in financial distress or to their creditors or other stakeholders. A number of factors affect demand for these advisory services, including general economic conditions, the availability and cost of debt a
[1] Gibbins Advisors | Discover Healthcare Solutions Today
    https://gibbinsadvisors.com
    Skip to Content Gibbins Advisors Contact Us Gibbins Advisors Contact Us # Experts you can count on when you need it most ## Gibbins Advisors is a leading restructuring and transformation firm specializing in middle-market healthcare. Wehelp healthcare organizations and their stakeholders—whether len
[2] Financial Services Industries Consulting & Strategy | BRG | Industries | BRG
    https://www.thinkbrg.com/industries/financial-services
    Reduce firms’ risk exposures to regulatory, compliance, and criminal issues. Our experts focus on corporate governance, conduct, and cybercrime, optimizing firms’ strategic human capital through services spanning culture and organization design to executive search, interim management, diversity, and
[3] Financial Restructuring & Reorganization Lawyers | Alston & Bird
    https://www.alston.com/en/services/practices/litigation/financial-restructuring-reorganization
    When you need debtor’s counsel, we dig in to identify and understand every asset and every aspect of the legal and business challenges you face. Whether through an out-of-court restructuring, a prearranged Chapter 11 plan, a fast Section 363 sale process or an emergency bankruptcy filing, we guide y
[4] CIENA CORP (Form: DEF 14A, Received: 02/12/2026 10:57:52)
    https://d18rn0p25nwr6d.cloudfront.net/CIK-0000936395/99f2efc1-9e59-4062-902e-497df49adf1f.html
    | | | | Proposal | | | | | Say-on-Pay: advisory vote on named executive officer compensation | | | | | | | see page 68 | The Board recommends a vote FOR this proposal | | | | --- | [...] | ❖ In his role as Chief Strategy Officer, Mr. Rothenstein demonstrated strong performance across a range of area
[5] CURRENT CONTRACTS DECEMBER 2025
    https://www.tampa.gov/sites/default/files/document/2025/current-contracts-december-2025-accessible.pdf
    Inc., DBA GameTime $75,000.00 02/12/2026 N Limited Term 25-X-00525 Ivette Rosario LAM - Facilities Intent to Single Source- KMC Controls, Energy Management Systems (EMS) Automated Building Control systems inc. $170,000.00 02/16/2026 N Limited Term 25-x-00616 Ivette Rosario LAM - Facilities Intent to
[6] Open Book New York - Office of the State Comptroller
    https://wwe2.osc.state.ny.us/transparency/contracts/contractresults.cfm?oc=3500000&a=Z0000&ac=&v=&vo=B&cn=&selOrigDateChoiceOperator=0&txtOrigFromDate=&txtOrigToDate=&selCTDateChoice=0&selCTDateChoiceOperator=0&txtCTFromDate=&txtCTToDate=&selContractAmountChoice=0&txtContractAmount1=&txtContractAmount2=&b=Sea
... (745 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0025-search.json`

_After this turn: qualified 1/2; checked and not returned 9; searches left 7; page reads left 9; qualify calls left 4; tool calls left 18._

### Turn 10 · at 831.8 s · 14,808 in / 82 out tokens · 7.9 s

> Getzler Henrich qualified (1/2). Candidates for #2: Force 10 Partners and Gibbins Advisors. Qualifying both.

1. `qualify_firm` Gibbins Advisors (gibbinsadvisors.com) → **rejected**: outside_criteria:state:TN · 42.6 s
   - classifier: 4,729 in / 1,891 out tokens, 40.0 s
   - pages read from the firm's site: 6

Classified as firm_type: restructuring_advisory, hq_city: Nashville, hq_state: TN, headcount: 20-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Gibbins Advisors is a leading restructuring and transformation firm specializing in middle-market healthcare. | https://gibbinsadvisors.com |
| firm_type | yes | Our restructuring professionals design and execute practical frameworks that resolve complex financial challenges—leveraging tools such as bankruptcy, out-of-co | https://gibbinsadvisors.com/services |
| hq | yes | Corporate Headquarters Gibbins Advisors, LLC 1900 Church Street, Suite 300. Nashville, Tennessee 37203 | https://gibbinsadvisors.com/contact |
| headcount | yes | managed stakeholders and a 20-member Gibbins Advisors team to quantify, plan, and communicate opportunities | https://gibbinsadvisors.com/our-team/clare-moylan |
| sectors | yes | a leading restructuring and transformation firm specializing in middle-market healthcare | https://gibbinsadvisors.com |

   - raw Tavily responses: `tavily/0027-search.json`

2. `qualify_firm` Force 10 Partners (force10partners.com) → **review**: hq_unverified · 56.1 s
   - classifier: 4,505 in / 2,546 out tokens, 53.8 s
   - pages read from the firm's site: 6

Classified as firm_type: restructuring_advisory, hq_city: null, hq_state: null, headcount: 9-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | An advisory firm specializing in corporate restructuring, challenged businesses, litigation, and other special situations. | https://www.force10partners.com/team |
| firm_type | yes | We are a leader in lower-middle-market distressed M&A and Section 363 sales and have also completed numerous out-of-court transactions. | https://www.force10partners.com/services/investment-banking |
| headcount | yes | ## Team Members | https://www.force10partners.com/team |
| sectors | yes | Mike leads the firm’s real estate and real estate capital markets practice | https://www.force10partners.com/team_member/mike-vanderley |
| sectors | yes | Force 10 led the successful restructuring of BurgerFi and Anthony’s Coal Fired Pizza, two popular dining chains | https://www.force10partners.com/engagements |
| sectors | yes | this national retailer specializing in workplace refreshment solutions via vending machines | https://www.force10partners.com/engagements |

   - raw Tavily responses: `tavily/0026-search.json`

_After this turn: qualified 1/2; checked and not returned 11; searches left 7; page reads left 9; qualify calls left 2; tool calls left 16._

### Turn 11 · at 928.3 s · 15,114 in / 1,732 out tokens · 40.4 s

> Force 10 is "review" (HQ unverified). I'll verify Force 10's HQ and look up Ryniker Consultants (a small NY restructuring shop) in parallel.

1. `web_search` ""Ryniker Consultants" New York restructuring advisory" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] Brian Ryniker, CPA, CIRA | Insolvency on Demand | American ...
    https://insolvencyondemand.com/speakers/brian-ryniker-cpa-cira
    Ryniker, CPA, CFF, CIRA is a founding member at Ryniker Consultants LLC in New York and specializes in corporate restructuring and bankruptcy consulting. He
[1] RK | Consultants LLC - LinkedIn
    https://www.linkedin.com/company/rk-consultants-llc
    - 2025-11-07: The Plan of Reorganization (POR) Conference, hosted by the AIRA-Association of Insolvency & Restructuring Advisors, returns to New York City on November 17, and RK Consultants is proud to be part of it. Brian Ryniker is serving as Co-Chair of this year’s conference, which brings togeth
[2] Brian Ryniker - Member at RK Consultants LLC (RKC LLC) | LinkedIn
    https://www.linkedin.com/in/brianryniker
    Description: I have extensive experience in matters involving business restructurings, bankruptcy and insolvency, transaction due diligence and accounting and forensic investigations. I have been involved in many complex bankruptcies and work-out situations representing unsecured creditors, debtors,
[3] Case 25-10195-TMH Doc 62 Filed 02/19/25 Page 1 of 15 - Stretto
    https://cases.stretto.com/public/x401/13408/PLEADINGS/1340802192580000000059.pdf
    Day Declaration”)2, which is fully incorporated herein by reference. RELIEF REQUESTED 10. By this Motion, the Debtors request entry of the Proposed Order (i) authorizing the Debtors to retain and employ RK Consultants as their restructuring advisor and designate Mr. Ryniker as their CRO, effective a
[4] KTRV LLC, et al.,1 Debtors. Chapter 11 Case No. 25-10 - Stretto
    https://cases.stretto.com/public/x424/13635/PLEADINGS/1363505142580000000270.pdf
    to sections 105(a) and 363(b) of the Bankruptcy Code: (i) authorizing the Debtors to retain and employ RK Consultants LLC (“RK Consultants” or the “Firm”) as their restructuring advisor and designate Brian Ryniker (“Mr. Ryniker”) as Chief Restructuring Officer (the “CRO”) in connection with the abov
[5] AIRA Journal - Alvarez & Marsal
    https://www.alvarezandmarsal.com/sites/default/files/aira_journal_volume_32_no_3.pdf
    We have just completed the 8th Annual Dallas Energy Summit and are approaching the 18th Annual Advanced Restructuring & POR Conference in New York. AIRA’s President, Brian Ryniker, in his letter on the adjacent page, talks about his passion for the New York POR as well as the kick-off to planning fo
[6] Brian Ryniker, CIRA
    https://aira.org/AC18/speaker/29
    Ryniker has extensive experience in matters involving business restructurings, bankruptcy and insolvency, transaction due diligence and accounting and forensic
[7] ABA Website Unavailable
    https://www.americanbar.org/groups/litigation/resources/newsletters/bankruptcy-insolvency/small-business-reorgs-subchapter-v-chapter-11
    It's time to renew your membership and keep access to free CLE, valuable publications and more. Your membership has expired - last chance for unin
... (154 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0029-search.json`

2. `web_search` ""Force 10 Partners" headquarters office location restructuring advisory firm" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] Director - Corporate Restructuring at Force 10 Partners — Irvine, CA
    https://www.linkedin.com/jobs/view/director-corporate-restructuring-at-force-10-partners-4440826846
    Force 10 Partners is a nationally recognized financial advisory firm based in Irvine, California, focused on a number of service offerings
[1] Force 10 Partners
    https://tavily.com/knowledge/company/26F66DoaMjpO
    # Force 10 Partners ID: 26F66DoaMjpO Website: www.force10partners.com Headquarters: Irvine, California, United States LinkedIn: www.linkedin.com/company/force-ten-partners-llc · 1,463 followers Industry: Financial Services Industry codes: SIC 62, 621, NAICS 52, 523 Company type: Partnership Founded:
[2] Force 10 Partners
    https://www.force10partners.com
    Monica is a Dallas-based Partner who joined Force 10 with a long track record as a restructuring expert, Chambers-recognized bankruptcy attorney and advocate for bringing diversity and women to top corporate positions. Monica Blacker is an investor, advisor and international speaker. Read Bio » ####
[3] Force 10 Partners Successfully Executes Restructuring Effort for CarbonLite Holdings LLC - Force 10 Partners
    https://www.force10partners.com/2021/09/force-10-partners-successfully-executes-restructuring-effort-for-carbonlite-holdings-llc
    IRVINE, Calif., September 10, 2021 – Force Ten Partners LLC (“Force 10”) today announced the completion of the restructuring effort for CarbonLite Holdings, LLC and its subsidiaries (“CarbonLite”), one of the world’s largest suppliers of post-consumer recycled polyethylene terephthalate (“rPET”), wh
[4] Force 10 Partners
    https://www.force10partners.com/contact
    ## Contact Us ## California ### Orange County Orange County 5271 California Ave., Suite [phone] ## Nevada ### Las Vegas Las Vegas 6671 S. Las Vegas Blvd., Bldg. D Suite 210 Las Vegas, NV 89119 [phone] ## Texas ### Dallas Dallas 100 Crescent Court, 7th Floor Dallas, TX 75201 [phone]
[5] Brian Weiss - Force 10 Partners
    https://www.force10partners.com/team_member/brian-weiss
    Brian represents clients in various industries, including manufacturing, restaurant/retail, technology, construction, and real estate. Brian provides logical and defensible solutions to complex situations and has delivered numerous effective results. His experience includes: - Leading complex restru
[6] Association of Insolvency & Restructuring Advisors -
    https://aira.org/AC21/sponsors
    Province is an internationally recognized advisory firm that helps clients navigate complex strategic, operational, financial, and legal challenges and opportunities. Province provides a broad suite of multi-disciplinary services to clients across four key areas of practice: restructuring advisory, 
[7] G2 Capital Advisors: Leading Investment Banking & Advisory Services
    https://g2capitaladvisors.com
    Operational Revitalization Financial Restructuring Insolvency & Fiduciary Services View All About ## G2 Capital Advisors is 
... (176 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0028-search.json`

_After this turn: qualified 1/2; checked and not returned 11; searches left 5; page reads left 9; qualify calls left 2; tool calls left 14._

### Turn 12 · at 1118.0 s · 16,801 in / 60 out tokens · 187.8 s

> Force 10 is HQ'd in CA — rejected. Ryniker Consultants (RK Consultants LLC) is a small NY restructuring advisory firm. Qualifying it now.

1. `qualify_firm` RK Consultants LLC (rkconsultantsllc.com) → **review**: no_site_content · 1.6 s
   - raw Tavily responses: `tavily/0030-search.json`, `tavily/0031-extract.json`

_After this turn: qualified 1/2; checked and not returned 12; searches left 5; page reads left 9; qualify calls left 1; tool calls left 13._

### Turn 13 · at 1324.4 s · 16,936 in / 989 out tokens · 204.8 s

> One qualify call remains, so I need a near-certain candidate. Checking HQs of Speyside Partners and Rosenthal Capital Group via third-party sources first.

1. `web_search` ""Rosenthal Capital Group" New York restructuring turnaround advisory firm" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] Rosenthal, Michael A. - Gibson Dunn
    https://www.gibsondunn.com/lawyer/rosenthal-michael-a
    Michael A. Rosenthal is a retired partner in the New York and Texas offices of Gibson, Dunn & Crutcher. He was previously Co-Chair of Gibson Dunn’s Business Restructuring and Reorganization Practice Group for over 30 years. Mr. Rosenthal has extensive experience in reorganizing distressed businesses
[1] Robert Martucci - Executive Vice President at Rosenthal Capital ...
    https://www.linkedin.com/in/rmartucci
    ## Recommendations (2) - Jack Hendler: “Robert; is one of the best ABL in the business, he has great experience and is very forthright, creative in structuring and is a closer.” - Anne Roslin: “I attended the NYSCPA panel discussion last night where Rob was one of the esteemed speakers. Rob is a res
[2] Rosenthal Capital Group
    https://tavily.com/knowledge/company/LzX1ctRlotFv
    # Rosenthal Capital Group ID: LzX1ctRlotFv Website: www.rosenthalcapitalgroup.com Legal name: Rosenthal & Rosenthal, Inc Headquarters: New York, NY, United States LinkedIn: www.linkedin.com/company/rosenthal-%26-rosenthal · 5,781 followers Industry: Financial Services Company type: Privately Held Fo
[3] Commercial Finance Professionals on the Move - Blog | ABL Advisor
    https://www.abladvisor.com/blogs/42791/commercial-finance-professionals-on-the-move
    situations, and restructuring, announced that Rob Schwartz has joined the firm as Managing Director. Schwartz, based in Cleveland, Ohio, brings... Joyner Joins Rosenthal Capital Group as Senior Business Development Officer in Charlotte Rosenthal Capital Group (RCG) announced that Luke Joyner has joi
[4] Restructuring and Turnaround Strategy Consulting | EY - Global
    https://www.ey.com/en_gl/services/strategy/restructuring-turnaround-strategy
    ### Angela Ee Photographic portrait of Michael Dine ### Michael Diné Photographic portrait of Martin Rosenthal ### Martin Rosenthal How EY-Parthenon can help Corporate Structure Simplification Consulting Discover restructuring strategies for corporate structure simplification to improve transparency
[5] Jeffrey M. Rosenthal - Mandelbaum Barrett PC
    https://mblawfirm.com/professionals/jeffrey-m-rosenthal
    He has represented lenders in matters that range from $200,000 to $500,000,000. He recently closed an asset based loan to a Business Development Corporation for $80,000,000 and a $6,000,000 loan to a dessert manufacturer. He represented a lender to distressed companies in a $17,000,000 loan to fund 
[6] NYIC Leadership - New York Institute of Credit (NYIC)
    https://www.instituteofcredit.org/nyic-leadership
    Cassie Rosenthal is a third-generation stakeholder and the chief marketing officer of her family’s commercial finance firm, Rosenthal Capital Group—the largest privately held lending company in the nation. Before this, she co-owned and directed the New York City and Berlin outposts of Goff + Rosenth
[7] 13<sup>TH</sup> ANNUAL TURNAROUND AWARD 
... (409 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0033-search.json`

2. `web_search` "Speyside Partners headquarters New York restructuring turnaround firm" → 8 results · 4.3 s

<details><summary>Results</summary>

```text
[0] Speyside Partners
    https://tavily.com/knowledge/company/N3420ZkDrpGn
    # Speyside Partners ID: N3420ZkDrpGn Website: www.speysidepartners.com Headquarters: Dallas, TX, United States LinkedIn: www.linkedin.com/company/speyside-partners · 25 followers Industry: Banking Company type: Privately Held Founded: 2017 Business model: B2B SaaS: no Social profiles: www.crunchbase
[1] Speyside Equity – Acquisition Solutions. Business Transformations.
    https://speysideequity.com
    HEADQUARTERS Speyside Equity is a private equity firm that makes control investments in middle-market businesses. Taking an operationally intensive approach, we transform these businesses into well-run organizations. #### Learn more #### TRANSACTION TYPES Platforms for Consolidation Public-to-Privat
[2] Speyside Equity
    https://www.linkedin.com/company/speyside-equity
    chemicals, and related sectors, targeting companies with defensible market positions and clear opportunities for transformational operational improvement. Speyside partners with management teams to address unsustainable legacy costs, optimize asset utilization, and drive sustainable EBITDA margin ex
[3] Speyside closes Fund I on $130 mln in less than four months
    https://www.privateequityinternational.com/3326131
    Speyside Private Fund Advisers closed its debut fund on $130 million to focus on the specialty chemicals, industrials/metal forming and food
[4] James E. Baker | Quinn Emanuel Urquhart & Sullivan, LLP
    https://www.quinnemanuel.com/attorneys/baker-james-e
    - Representing Defendant Sarepta Therapeutics in patent actions related to the gene therapy ELEVIDYS (delandistrogene-moxeparvovec-rokl), a lifesaving gene therapy treatment for Duchenne Muscular Dystrophy. - Represented Plaintiff Speyside Medical against Medtronic in patent action related to transc
[5] Ramya S. Tiller | Professionals | Debevoise & Plimpton LLP
    https://www.debevoise.com/ramyatiller
    Ramya S. Tiller is a corporate partner based in the New York office. Ms. Tiller is Co-Chair of the Fund Finance practice and a member of the firm’s Finance Group and the Liability Management & Special Situations team. Her practice covers a broad range of financings, including complex acquisition and
[6] Adam Tope | DLA Piper
    https://www.dlapiper.com/en/people/t/tope-adam
    ## Connect #### Phone [phone] (Work, New York) [...] - Notable Practitioner, Nationwide Private Equity: Secondaries, (2025) - Band 4, Nationwide Private Equity: Fund Formation, (2025 –2026) - Band 2, Nationwide Venture Capital: Fund Formation, (2024 – 2026) - Band 3, Nationwide Venture Capit
[7] Top Research & Consulting Services Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/research-consulting-services-investment-banks
    Recent Transactions View All - Jun 2026 Advised Dirty Mids in its sale to Optimal Investment Group + Wayfinder Capital Partners - Sep 2025 Advised Confidential Company in its 
... (125 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0032-search.json`

_After this turn: qualified 1/2; checked and not returned 12; searches left 3; page reads left 9; qualify calls left 1; tool calls left 11._

### Turn 14 · at 1550.0 s · 18,682 in / 1,792 out tokens · 221.3 s

> Still need a verified NY HQ candidate. Checking Millstein & Co and MERU headquarters via third-party sources.

1. `web_search` ""Millstein & Co" restructuring advisory New York headquarters" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] Millstein - Stone Point
    https://www.stonepoint.com/company/millstein
    Millstein & Co.’s principal group deploys capital across the capital structure on behalf of and alongside clients. The firm, which was founded by Jim Millstein, the former Chief Restructuring Officer at the U.S. Department of the Treasury, has offices in Washington, D.C. and New York City. Fund VI i
[1] Guggenheim Securities Completes Acquisition of Millstein & Co. | Guggenheim Securities
    https://www.guggenheimsecurities.com/about/news/press-release/guggenheim-securities-completes-acquisition-of-millstein-co
    NEW YORK, NY – Guggenheim Securities, the investment banking and capital markets division of Guggenheim Partners, announced today that it completed its previously announced acquisition of Millstein & Co., a leading advisor to companies, investors, governments and other stakeholders facing complex fi
[2] Jim Millstein – Northwest Connecticut Land Conservancy
    https://ctland.org/board_of_directors/jim-millstein
    Jim Millstein is the co-chairman of Guggenheim Securities, the investment banking and capital markets business of Guggenheim Partners, a global investment and advisory firm. Prior to joining Guggenheim in 2018, Jim was the founder and chief executive officer at Millstein & Co., a financial advisory 
[3] Guggenheim Securities to Acquire Millstein & Co., Jim Millstein to Join as Co-Chairman of Guggenheim Securities - Stone Point
    https://www.stonepoint.com/news/guggenheim-securities-to-acquire-millstein-co-jim-millstein-to-join-as-co-chairman-of-guggenheim-securities
    NEW YORK, July 12, 2018 (GLOBE NEWSWIRE) — Guggenheim Securities, the investment banking and capital markets division of Guggenheim Partners, announced today that it has entered into a definitive agreement to acquire Millstein & Co., a leading advisor to companies, investors, and sovereigns with exp
[4] Guggenheim Agrees to Buy Millstein & Co. - WSJ
    https://www.wsj.com/articles/guggenheim-agrees-to-buy-millstein-co-1531329948
    Guggenheim Partners has agreed to buy Millstein & Co., the advisory firm led by famed restructuring banker Jim Millstein, people familiar with the matter said. Mr. Millstein will serve as co-chairman of Guggenheim’s securities business with Alan Schwartz, the people said. Mr. Schwartz, the former ch
[5] Investment Banking Experienced Analyst - Capital Structure Advisory ...
    https://www.efinancialcareers.com/jobs-United_States-NY-New_York-Investment_Banking_Experienced_Analyst_-_Capital_Structure_Advisory_Restructuring.id24888521
    The Capital Structure Advisory Group is a critically important strategic initiative for Guggenheim Securities, which in 2018 acquired Millstein & Co., a leading
[6] MILLSTEIN & CO., L.P
    https://tavily.com/knowledge/company/RaZdI7m9mT9D
    # MILLSTEIN & CO., L.P ID: RaZdI7m9mT9D Headquarters: Washington, Washington DC, United States LinkedIn: www.linkedin.com/company/millstein-%26-co.-l.p · 1 followers Industr
... (592 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0034-search.json`

2. `web_search` ""MERU" turnaround restructuring advisory firm headquarters Chicago New York offices "wearemeru"" → 8 results · 2.0 s

<details><summary>Results</summary>

```text
[0] MERU - Leading Organizations Through Change
    https://wearemeru.com
    Skip to content logo Services Services Transaction Services Financial Due Diligence Operational Due Diligence Integrations, Carveouts & Divestitures Performance Improvement MERU 360° Assessment Transformation Leadership Turnaround & Restructuring Liquidity Management Turnaround Plan Development Data
[1] Director, Marketing & Business Development - MERU | Built In
    https://builtin.com/job/director-marketing-business-development/7272562
    Implementation performance management Turnaround and Restructuring: Liquidity & liability management Diligence strategic options Turnaround plan development Capital Advisory Stakeholder comms / negotiations Chief Restructuring Officer Contingency planning Chapter 11 administration Debt restructuring
[2] MERU - LinkedIn
    https://www.linkedin.com/company/meru-llc
    Implementation performance management Turnaround and Restructuring: Liquidity & liability management Diligence strategic options Turnaround plan development Capital Advisory Stakeholder comms / negotiations Chief Restructuring Officer Contingency planning Chapter 11 administration Debt restructuring
[3] Christopher Cee - NYU Stern MBA - LinkedIn
    https://www.linkedin.com/in/chris-cee
    Headline: Transaction Services | Performance Improvement | Turnarounds & Restructuring | MERU | NYU Stern MBA Current role: Vice President Seniority: President/Vice President, General Management Location: New York, New York, United States Experience: 8 years 1 month LinkedIn: · 1,324 followers [...]
[4] Sean E. McLoughlin - President & Principal Consultant at Cypress ...
    https://www.linkedin.com/in/seanemcloughlin
    - Sean E. Mcloughlin Shared: We are hiring -- come join the team. #wearemeru - Sean E. Mcloughlin Shared: We are thrilled to welcome Rob Montgomery as MERU’s newest Partner! Rob joins Tanner MacDiarmid in our San Francisco office, and brings... - Sean E. Mcloughlin Shared: Great conversation centere
[5] Senior Director, Turnaround and Restructuring - MERU - Built In
    https://builtin.com/job/senior-director-turnaround-and-restructuring/8444677
    MERU is hiring for a Senior Director, Turnaround and Restructuring in San Francisco, CA, USA. Find more details about the job and how to apply at Built In.
[6] Justin Owens, CFA - Financial Advisor | Strategic Finance - LinkedIn
    https://www.linkedin.com/in/justincowens
    # Justin Owens Headline: Office of the CFO & Transformation Consultant at Ankura Current role: Senior Director Seniority: Senior, General Management Location: New York City Metropolitan Area United States Experience: 21 years LinkedIn: · 1,642 followers Description: [email] At MERU, I c
[7] Meru
    https://tavily.com/knowledge/company/SfY6vKqK1W2i
    # Meru ID: SfY6vKqK1W2i Website: www.mahindralogistics.com/mobility-solutions/alyte/ Legal name: Meru Cab Company Pvt. Ltd. Headquarters: Mumbai, India LinkedIn: www.linkedin.com/company/meru-by-mah
... (102 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0035-search.json`

_After this turn: qualified 1/2; checked and not returned 12; searches left 1; page reads left 9; qualify calls left 1; tool calls left 9._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 406 | 361 | 10.6 s |
| act | 14 | 0 | 151,663 | 12,339 | 1059.0 s |
| classify_firm | 9 | 0 | 35,581 | 20,193 | 1016.5 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 14 | 0 | 35.5 s |
| read_page | 3 | 0 | 3.8 s |
| qualify_firm | 14 | 0 | 1051.1 s |

Totals: 1552.0 s; 187,650 input and 32,893 output tokens; 0 model calls without token counts; about 35 Tavily credits.
