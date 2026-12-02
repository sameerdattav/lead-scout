# Run ny-8

> **Partial**: 7 of 8 firms found. Stopped because: model_finished. 738.0 s, 22 model calls, 133,530 tokens, 21 tool calls, about 28 Tavily credits.

| Criteria | |
|---|---|
| States | NY |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 8 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | ny-8, 9897a74 |

## Result

Shortfall: 7 of 8 firms verified; stopped because model_finished; 7 checked firms did not pass, 0 checks failed with errors

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Windsor Drake | https://windsordrake.com | boutique_investment_bank | New York, NY | - | 6 of 6 |
| 2 | Drake Star | https://drakestar.com | boutique_investment_bank | New York, NY | - | 4 of 5 |
| 3 | FE International | https://feinternational.com | boutique_investment_bank | New York, NY | - | 6 of 7 |
| 4 | Berkery Noyes (Berkery, Noyes & Co., LLC) | https://berkerynoyes.com | boutique_investment_bank | New York, NY | 30-? | 4 of 4 |
| 5 | The NYBB Group | https://thenybbgroup.com | boutique_investment_bank | Melville, NY | 11-17 | 5 of 6 |
| 6 | CSG Partners | https://csgpartners.com | boutique_investment_bank | New York, NY | - | 4 of 4 |
| 7 | Northeastern Advisors | https://northeasternadvisors.com | ma_advisory | New York City, NY | - | 5 of 6 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Ondra | ondra.com | rejected | hq_outside_us:United Kingdom |
| Stifel Healthcare Investment Banking Group (torreya.com) | torreya.com | rejected | large_bank_denylist:stifel |
| Simplicity Payments (M3P) | m3p.com | rejected | type:software_or_data_vendor |
| Synergy Business Brokers | synergybusinessbrokers.com | review | type:business_broker |
| Waveup | waveup.com | review | hq_unverified |
| SierraConstellation Partners | sierraconstellation.com | rejected | outside_criteria:state:CA |
| Province | provincefirm.com | review | headcount_300_over_200 |

**Tool calls that failed**

| Tool | Input | Domain | Error |
|---|---|---|---|
| read_page | https://dealprincipal.com/locations/investment-bank-new-york-city/page/8 | - | ValueError: could not read the page: Failed to fetch url |

## Plan

Plan:
1. Search directories/rankings of NYC boutique investment banks and M&A advisory firms to harvest candidates.
2. Search restructuring/capital advisory firm lists for additional names.
3. Read the most promising list pages (not firm websites) to extract firm names.
4. Call qualify_firm in batches on candidates, prioritizing known small NY-based boutiques.
5. If short of 8, run varied follow-up searches (advisor-named press releases, association member lists).
6. Stop once 8 firms are qualified, or when searches/qualify budget are exhausted.

_Planning call: 437 in / 238 out tokens, 6.2 s._

## Steps

### Turn 1 · at 13.1 s · 979 in / 84 out tokens · 6.8 s

> I'll start with searches for rankings and directories of NYC boutique investment banks and M&A advisors.

1. `web_search` "best M&A advisory firms New York boutique rankings" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] Best Boutique M&A Advisory Firms (2026): 12 Ranked
    https://windsordrake.com/best-boutique-ma-firms
    | 1\. Windsor Drake | Specialist, fintech & software | Founder-led fintech, payments and B2B software companies at $5M to $300M EV wanting a managing-director-led, sell-side-only process | "$5 million to $300 million" in enterprise value | Fintech, payments, B2B software, cybersecurity, AI software 
[1] Top 30 M&A Advisory Boutiques 2026 | Advisory Ranking — The Economy Rankings
    https://rankings.economy.ac/advisory/news/2026/04/202604288578
    Ondra Partners fits Tier II because it is active, independent, and clearly aligned with M&A and strategic advisory. It is smaller and more discreet than many peers, but its profile is sufficiently serious for this ranking. #### Perella Weinberg Partners Headquarters: New York, United States Founded:
[2] Top New York M&A Advisory Firms with Recent Private M&A Activity
    https://www.axial.net/forum/companies/new-york-m-a-advisory-firms
    Torreya Partners is a boutique advisory firm focused on healthcare and the life sciences and was formed in January 2008. We have offices in New York, Philadelphia and San Francisco. Our goal is to create a collegial, user-friendly firm that provides the life science community with first-quality advi
[3] Best M&A Advisors for Startups and Small Companies (2026) | Waveup
    https://waveup.com/blog/best-m-and-a-advisors-for-startups
    It depends on deal size. Under about $5M, use a marketplace or broker: Acquire.com, Empire Flippers, FE International. In the boutique bracket above that, Waveup, Windsor Drake or Vista Point Advisors. In the mid-market, Houlihan Lokey, GP Bullhound and Drake Star. At the top end, Qatalyst, Centervi
[4] Top M&A Advisors in New York | Lower Middle Market
    https://northeasternadvisors.com/top-ma-advisors-new-york
    | Private and lower middle market | Northeastern Advisors, Synergy Business Brokers, Morgan & Westfield, NYBB Group, A. Neumann & Associates | Founder owned companies, selective sell side mandates and acquisition searches | [...] | Advisor segment | Typical mandate | Core strengths | Key diligence q
[5] Top Boutique M&A Consulting Firms
    https://exit-boston.com/feeds/blog/boutique-ma
    ### Calder Capital Calder blends business brokerage with M&A advisory, using a tech-driven, marketing-intensive approach to reach buyers. It reports a proprietary database of over 200,000 potential buyers it can market a deal to. | Category | Details | --- | | Typical Deal Size | $1M–$100M enterpris
[6] AI Search Blog, GEO, AEO & AI Optimization Insights
    https://procloser.ai/blog/best-ma-advisory-firms-new-york
    The top M&A advisory firms in New York City ranked by deal expertise, AI search visibility, and client outcomes. Covers bulge bracket, boutique, and lower middle-market specialists. Read Article → ### Best M&A Advisory Firms in Chicago (2026) Top M&A advisory firms in Chicago ranked for industrial, 
[7] M&A Advis
... (411 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

2. `web_search` "top boutique investment banks New York City list 2024" → 8 results · 2.7 s

<details><summary>Results</summary>

```text
[0] Top 15 Boutique Investment Banks 2024
    https://www.advratings.com/boutique-investment-banks/top-boutique-banks
    Allen & Company LLC (Allen & Co.) is a family-run boutique financial adviser. It was established in 1922 and is headquartered in New York City. Greenhill & Co is a leading boutique investment bank and advisory firm. It was founded by M&A veteran Robert Greenhill in 1996. The company was acquired by 
[1] List of Boutique Investment Banks 2024
    https://www.advratings.com/boutique-investment-banks
    Greenhill & Co is one of the leading boutique investment banks with headquarters at Manhattan, New York City and locations in Dallas, Chicago, Houston, San Francisco, London, Toronto, Melbourne, Sydney, Frankfurt, Madrid, Tel Aviv, Tokyo, Sao Paulo, Singapore, Stockholm and Hong Kong. It was founded
[2] Boutique Investment Banks in New York City - Find the right match for your business
    https://dealprincipal.com/locations/investment-bank-new-york-city/page/8
    ## Boutique Investment Banks New York City. Find the right **Investment Bank**. These are the leading **lower and middle market Boutique Investment Banks** in New York City. If you are looking to connect with a Boutique Investment Banks in New York City we can help you find the right Bank according 
[3] Boutique Investment Banks in New York - Top 18 Best Banks !
    https://www.bestofhealthindia.com/finance/boutique-investment-banks-in-new-york
    Title: Boutique Investment Banks in New York - Top 18 Best Banks ! # Boutique Investment Banks in New York. ### **Boutique Investment Banks in New York** – When it comes to high-stakes financial services, New York City stands as the undisputed capital of investment banking. While major firms like Go
[4] Top 20 Boutique investment banks based in New York, United States
    https://revenuebase.ai/companies/boutique-investment-banks/united-states/new-york
    This list uses Exact for “boutique investment banks”. Each Exact match badge shows membership in that saved search; it is not an individual similarity score or a service-quality rating. Recorded descriptions are shown where available. ## Showing 20 of 1,032 boutique investment banks based in New Yor
[5] Top 25 Boutique investment banks based in New York, United States
    https://revenuebase.ai/companies/boutique-investment-banks/united-states/new-york-city
    Title: Top 25 Boutique investment banks based in New York, United States Compiled by the RevenueBase Data Team Data refreshed Sep 16, 2026 1,035 companies tracked. RevenueBase identified **1,035 company matches for boutique investment banks** associated with New York, United States as of September 2
[6] Top 15 Boutique Investment Banks 2024
    https://advratings.com/boutique-investment-banks/top-boutique-banks
    Title: Top 15 Boutique Investment Banks 2024 # Top Boutique Investment Banks. Below you will find a list of the largest boutique investment banks in the United States and worldwide. *Last updated November
... (472 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

_After this turn: qualified 0/8; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 19.9 s · 2,751 in / 122 out tokens · 4.1 s

> I'll read the Axial directory of New York M&A advisory firms and a list of boutique investment banks in NYC to gather candidate names.

1. `read_page` https://www.axial.net/forum/companies/new-york-m-a-advisory-firms → 71,191 characters (model saw 6,000), stored as `pages/cb0e27e88eab.txt` · 0.5 s

<details><summary>Page text the model saw</summary>

```text
![Image 1](https://cdn-cookieyes.com/assets/images/close.svg)

We value your privacy

We use cookies to improve your experience on our site. These help us understand how visitors use Axial and remember your preferences when you submit forms.   
By clicking 'Accept All', you consent to our use of these analytical cookies.

Reject All Accept All

Customise Consent Preferences![Image 2](https://cdn-cookieyes.com/assets/images/close.svg)

We use cookies to help you navigate efficiently and perform certain functions. You will find detailed information about all cookies under each consent category below.

The cookies that are categorised as "Necessary" are stored on your browser as they are essential for enabling the basic functionalities of the site. ...Show more

Necessary Always Active

Necessary cookies are required to enable the basic features of this site, such as providing secure log-in or adjusting your consent preferences. These cookies do not store any personally identifiable data.

*   Cookie __cf_bm 
*   Duration 1 hour 
*   Description This cookie, set by Cloudflare, is used to support Cloudflare Bot Management.  

*   Cookie _cfuvid 
*   Duration session 
*   Description Calendly sets this cookie to track users across sessions to optimize user experience by maintaining session consistency and providing personalized services 

*   Cookie __hssrc 
*   Duration session 
*   Description This cookie is set by Hubspot whenever it changes the session cookie. The __hssrc cookie set to 1 indicates that the user has restarted the browser, and if the cookie does not exist, it is assumed to be a new session. 

*   Cookie __hssc 
*   Duration 1 hour 
*   Description HubSpot sets this cookie to keep track of sessions and to determine if HubSpot should increment the session number and timestamps in the __hstc cookie. 

*   Cookie wpEmojiSettingsSupports 
*   Duration session 
*   Description WordPress sets this cookie when a user interacts with emojis on a WordPress site. 
... (3,999 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

2. `read_page` https://dealprincipal.com/locations/investment-bank-new-york-city/page/8 → error: ValueError: could not read the page: Failed to fetch url · 0.8 s
   - raw Tavily responses: `tavily/0004-extract.json`

_After this turn: qualified 0/8; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 38.4 s · 4,270 in / 778 out tokens · 17.7 s

> The Axial page was mostly cookie text. I'll qualify several NY-based boutique candidates surfaced by the searches, in one batch.

1. `qualify_firm` Windsor Drake (windsordrake.com) → **qualified** · 25.7 s
   - classifier: 5,439 in / 1,585 out tokens, 24.6 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | an independent sell-side M&A advisory firm built for a single purpose, advising exclusively on sell-side mergers and acquisitions | https://windsordrake.com/sell-side-mergers-and-acquisitions |
| firm_type | yes | Windsor Drake acts for sellers only. No lending relationships, no buy-side mandates and | https://windsordrake.com |
| hq | yes | Windsor Drake advises founders and owners on the sale of their companies. Sell-side only, led by senior bankers on every mandate, with offices in New York and T | https://windsordrake.com |
| hq | yes | New York (375 Park Avenue) and Toronto | https://windsordrake.com/best-ma-advisors-new-york |
| sectors | yes | Windsor Drake works on the sell side only, for founder-led software, fintech and technology companies with enterprise values between $5 million and $300 million | https://windsordrake.com/sell-side-mergers-and-acquisitions |
| sectors | yes | Fintech, payments, software (plus medtech, consumer and specialty finance) | https://windsordrake.com/best-ma-advisors-new-york |

   - raw Tavily responses: `tavily/0006-search.json`

2. `qualify_firm` Drake Star (drakestar.com) → **qualified** · 38.7 s
   - classifier: 6,463 in / 2,036 out tokens, 36.4 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Drake Star is a leading global investment banking firm serving the technology sector. | https://www.drakestar.com/leadership |
| firm_type | yes | Drake Star was honored in the category **Boutique Investment Banking Firm of the Year.** | https://www.drakestar.com/news/drake-star-wins-boutique-investment-banking-firm-of-the-year |
| sectors | yes | Drake Star is a leading tech-focused investment bank with deep sector expertise across Artificial Intelligence, Software/SaaS, FinTech, Digital Media, HR Tech,  | https://www.drakestar.com/news/drake-star-wins-boutique-investment-banking-firm-of-the-year |
| hq | **no: does not name the claimed city, state or an address** | With offices in the United States, United Kingdom, France, and Germany, Drake Star extends its global presence to serve our clients’ strategic and financial obj | https://www.drakestar.com/leadership |
| hq | yes | **New York, Munich \| June 26th, 2026 –** | https://www.drakestar.com/news/drake-star-wins-boutique-investment-banking-firm-of-the-year |

   - raw Tavily responses: `tavily/0007-search.json`

3. `qualify_firm` FE International (feinternational.com) → **qualified** · 40.2 s
   - classifier: 6,031 in / 966 out tokens, 37.6 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Boutique strategic advisor offering a multitude of services. | https://www.feinternational.com |
| firm_type | yes | FE International, a leading technology M&A advisory firm | https://www.feinternational.com/blog/allan-mooney-partner-fe-international |
| firm_type | **no: not on the pages** | FE Capital Markets LLC, an SEC-registered broker-dealer and FINRA member, provides full service investment banking to middle market technology transactions and  | - |
| hq | yes | With its headquarters in New York and locations in London, Miami, San Francisco, Warsaw, and Mumbai | https://www.feinternational.com/about-us |
| sectors | yes | Founded in 2010, FE International is an award-winning strategic advisor for technology businesses. | https://www.feinternational.com/about-us |
| sectors | yes | We have a deep level of expertise representing owners of agency and marketing solutions. | https://www.feinternational.com/industries/agency-marketing-solutions |
| sectors | yes | Covering the full spectrum of global financial technology and cybersecurity services. | https://www.feinternational.com |

   - raw Tavily responses: `tavily/0009-search.json`

4. `qualify_firm` Ondra Partners (ondrapartners.com) → **rejected**: hq_outside_us:United Kingdom · 77.1 s
   - classifier: 4,256 in / 2,427 out tokens, 72.5 s
   - pages read from the firm's site: 6
   - ondrapartners.com gave no site; looked up by name: ondra.com

Classified as firm_type: boutique_investment_bank, hq_city: London, hq_state: null, headcount: 11-11.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | As a fully independent, advisory-only firm our advice is objective, discreet, conflict-free and has no bias towards any particular solution or transaction | https://www.ondra.com/expertise |
| firm_type | yes | Balanced and diverse skill sets evenly spread across capital markets, M&A and restructuring | https://www.ondra.com/about-us |
| hq | yes | Ondra UK Limited is a limited liability company registered in England and Wales (No. 15554069) registered at 125 Old Broad Street, London, City Of London, EC2N  | https://www.ondra.com/modern-slavery-statement |
| sectors | yes | Ondra emphasises industry agnostic financial and problem-solving expertise | https://www.ondra.com/about-us |

   - raw Tavily responses: `tavily/0008-search.json`, `tavily/0010-extract.json`, `tavily/0011-search.json`, `tavily/0012-search.json`

5. `qualify_firm` Torreya Partners (torreya.com) → **rejected**: large_bank_denylist:stifel · 80.8 s
   - classifier: 4,889 in / 2,419 out tokens, 76.7 s
   - pages read from the firm's site: 6

Classified as firm_type: bulge_bracket_or_large_bank, hq_city: New York, hq_state: NY, headcount: 47-47.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Stifel’s Global Healthcare Investment Banking Group is comprised of 47 professionals covering all segments of the healthcare industry. | https://torreya.com/team/bio.php?person=opler |
| firm_type | yes | We offer equity and debt capital markets services, including book running leading IPOs, follow-ons, and convertible note issuances. The Global Healthcare Group  | https://torreya.com/team/bio.php?person=opler |
| hq | yes | The team, located in New York, San Francisco, London, Toronto, and Montreal, has substantial experience in assisting companies with all types of financing and M | https://torreya.com/team/bio.php?person=opler |
| headcount | yes | Stifel’s Global Healthcare Investment Banking Group is comprised of 47 professionals | https://torreya.com/team/bio.php?person=opler |
| sectors | yes | A full-service healthcare investment banking practice offering a best-in-class combination of deep sector knowledge, strong industry relationships, and broad pr | https://torreya.com/team/bio.php?person=opler |
| sectors | yes | Stifel’s Biopharma team is uniquely positioned to serve the needs of our clients in all types of financing and M&A assignments | https://torreya.com/team/bio.php?person=opler |
| sectors | yes | Stifel’s Healthcare Technology team brings a wealth of M&A and financing experience | https://torreya.com/team/bio.php?person=opler |

   - raw Tavily responses: `tavily/0005-search.json`

_After this turn: qualified 3/8; checked and not returned 2; searches left 13; page reads left 10; qualify calls left 10; tool calls left 31._

### Turn 4 · at 165.6 s · 4,936 in / 2,144 out tokens · 46.4 s

> Three qualified so far (Windsor Drake, Drake Star, FE International). Torreya was rejected (Stifel) and Ondra is UK-based. Next I'll read the advratings boutique list and search for NY restructuring advisory boutiques for more candidates.

1. `read_page` https://www.advratings.com/boutique-investment-banks → 12,451 characters (model saw 6,000), stored as `pages/00d4be81e8b4.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
[ADV Ratings](/ "ADV Ratings")

# List of Boutique Investment Banks

Boutique investment banks are specialized financial institutions that focus on providing a range of financial services to a specific group of clients or industries. They usually offers M&A advisory services, capital raising, financial restructuring and other types of corporate finance advice. In addition, they can offer research and analysis, trading and asset management services. Here's a list of boutique investment banks in the U.S. and worldwide.

## Global Boutique Investment Banks

* PJT Partners Inc, founded by Paul J. Taubman, is a global advisory-focused elite boutique investment bank. Formerly it was a M&A advisory arm of [Blackstone Inc](/company/blackstone-group).
* [Cantor Fitzgerald](/company/cantor-fitzgerald) is a global financial services firm and middle-market investment bank with more than 5,000 institutional clients worldwide. The company was established in 1945 and is one of the few remaining private partnerships left on Wall Street.
* [Cowen Inc](/company/cowen) is an international investment bank with full year revenue of over $2.1 billion and assets under management (AUM) of $16 billion. It was founded in 1918 and is headquartered in New York City. Today, it operates as a subsidiary of TD Securities.
* [Evercore Inc](/company/evercore) (formerly known as Evercore Partners) is a global boutique investment bank with more than 1,900 employees and over $5 trillion in announced M&A transactions.
* Centerview Partners is an independent investment banking firm headquartered in New York, with additional offices in Los Angeles, San Francisco, Chicago, Palo Alto and London.
* [Guggenheim Partners](/company/guggenheim-partners) is a global investment firm with over 2,200 professionals and assets under management (AUM) of more than $330 billion as of December 31, 2024.
* [Houlihan Lokey Inc](https://hl.com) is an independent advisory-focused boutique investment bank. It was established i
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0013-extract.json`

2. `web_search` "New York restructuring advisory boutique firm turnaround "financial advisor" middle market" → 8 results · 2.1 s

<details><summary>Results</summary>

```text
[0] Association of Insolvency & Restructuring Advisors -
    https://aira.org/AC23/sponsors
    Restructuring Solutions, LLC is a boutique restructuring, bankruptcy, wind up and transaction support service provider to lower-middle market companies facing liquidity challenges. The company was formed with the underlying commitment to provide a level of personal service that cannot be found with 
[1] Top Restructuring Consulting Firms: The Ultimate Guide
    https://www.hackingthecaseinterview.com/pages/top-restructuring-consulting-firms
    | Tier 3: specialist boutiques | M3 Partners, SierraConstellation Partners, Accordion, Paladin Management | Small teams, sponsor-backed and middle-market distress, heavy CRO work | | Tier 4: practices inside larger firms | McKinsey RTS, BCG TURN, Deloitte, EY-Parthenon, KPMG, PwC, Grant Thornton, BD
[2] Turnaround & Restructuring consulting | AlixPartners
    https://www.alixpartners.com/what-we-do/turnaround-restructuring
    Advising middle-market players takes a special balance of strategic insight and practical execution. Often, it’s about plugging in to broaden a mid-cap company’s capability when they need to act fast. Maximizing value during critical times requires a firm with broad capabilities and experienced prof
[3] Restructuring and Turnaround Consulting: Career Guide
    https://mergersandinquisitions.com/restructuring-turnaround-consulting
    Great information! I’m not a fan of the “last chance” type of enthusiasm though. Take me for example. I went to a Big 10 school and didn’t want to do banking upon graduation. I worked as a financial analyst for 6 months after college (started the first week of June). Once I realized I wanted to do I
[4] Top 30 Restructuring & Special Situations Advisory 2026 | Advisory Ranking — The Economy Rankings
    https://rankings.economy.ac/advisory/news/2026/04/202604288583
    Lazard fits Tier I because it remains one of the leading global advisory names with a recognizable power, energy, and infrastructure platform. It is broader than a pure infrastructure boutique, but its advisory-led model and infrastructure transaction experience make it a strong top-tier benchmark. 
[5] Special Situations Investment Banking | Harney Capital
    https://www.harneycapital.com
    One relationship gives a client both the operational work of a turnaround and the execution of a transaction. Turnaround & restructuring advisory Direct lenders, credit funds, specialty finance and ABL providers, SBIC funds, family offices, and sale-leaseback investors, engaged regularly rather than
[6] Restructuring and Turnaround Strategy Consulting | EY - US
    https://www.ey.com/en_us/services/strategy/restructuring-turnaround-strategy
    When time is important, our experienced problem-solvers provide restructuring advisory to move quickly from ideas to implementation. With access to an unrivalled bench of restructuring and turnaround professionals with industry experience, our global reach and rapi
... (431 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0014-search.json`

_After this turn: qualified 3/8; checked and not returned 2; searches left 12; page reads left 9; qualify calls left 10; tool calls left 29._

### Turn 5 · at 177.5 s · 7,209 in / 410 out tokens · 9.8 s

> The lists surfaced several candidates. I'll qualify a batch of NY-based mid-market/restructuring candidates: M3 Partners, Berkery Noyes, Synergy Business Brokers, Waveup, and NYBB Group.

1. `qualify_firm` Berkery, Noyes & Co (berkerynoyes.com) → **qualified** · 26.4 s
   - classifier: 4,521 in / 1,507 out tokens, 23.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 30-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | As an independent, privately held investment bank, Berkery Noyes is free to focus on delivering superior service to clients seeking M&A, debt and equity financi | https://berkerynoyes.com/about-berkery-noyes |
| hq | yes | Berkery, Noyes & Co., LLC, the New York-based investment bank, is relocating its headquarters to 245 Park Avenue | https://berkerynoyes.com/pr_officemove |
| headcount | yes | The firm’s managing directors are experts in their particular vertical markets, supported by a staff of more than 30 transaction management professionals. | https://berkerynoyes.com/pr_officemove |
| sectors | yes | eight core industries: software, online & mobile, media & marketing, education, financial technology, healthcare, human capital, and consumer & retail | https://berkerynoyes.com/about-berkery-noyes |

   - raw Tavily responses: `tavily/0016-search.json`

2. `qualify_firm` M3 Partners (m3p.com) → **rejected**: type:software_or_data_vendor · 41.2 s
   - classifier: 2,081 in / 613 out tokens, 36.6 s
   - pages read from the firm's site: 2

Classified as firm_type: software_or_data_vendor.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | **no: has no banking or advisory term** | SimplicityRx expands the existing Simplicity platform to meet the new mandate for The Centers for Medicaid and Medicare Services (CMS) Medicare Prescription Pay | https://m3p.com |
| firm_type | **no: has no banking or advisory term** | Our end-to-end solution allows full service and support – enabling enrollment, billing, accounting, and reporting in one place. | http://www.m3p.com |
| sectors | yes | SimplicityRx supports Medicare Part D sponsors with fully compliant capabilities including a ledger accounting system | https://m3p.com |

   - raw Tavily responses: `tavily/0015-search.json`, `tavily/0020-extract.json`

3. `qualify_firm` Synergy Business Brokers (synergybusinessbrokers.com) → **review**: type:business_broker · 70.7 s
   - classifier: 3,918 in / 1,844 out tokens, 65.7 s
   - pages read from the firm's site: 2

Classified as firm_type: business_broker, hq_city: null, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Experienced M&A Business Brokers | https://synergybusinessbrokers.com |
| firm_type | **no: has no banking or advisory term** | Synergy Business Brokers is the #1 rated Business Broker that specializes in selling companies in the following industries: | https://synergybusinessbrokers.com |
| firm_type | **no: has no banking or advisory term** | We are members of the International Business Brokers Association, which has a network of over 1,000 Brokers worldwide. | https://synergybusinessbrokers.com |
| sectors | yes | Synergy Business Brokers sells construction companies that have an annual owner’s net income (including salary and benefits) of $250,000 to $7 Million. | https://synergybusinessbrokers.com |
| sectors | yes | We sell distribution companies that have an annual owner’s net income (including salary and benefits) of $250,000 to $7 Million. | https://synergybusinessbrokers.com |
| sectors | yes | We handle the sale of different types of transportation companies, including trucking companies for sale | https://synergybusinessbrokers.com |
| sectors | yes | We sell many different types of Health Care companies, including Medical Practices, Pharmaceutical companies, Mental Health Facilities, Home Health Care Compani | https://synergybusinessbrokers.com |

   - raw Tavily responses: `tavily/0017-search.json`, `tavily/0021-extract.json`

4. `qualify_firm` Waveup (waveup.com) → **review**: hq_unverified · 217.8 s
   - classifier: 6,435 in / 2,018 out tokens, 214.8 s
   - pages read from the firm's site: 6

Classified as firm_type: capital_advisory, hq_city: null, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | The advisory firm behind $3B+ in funding and 20+ exits | https://waveup.com |
| firm_type | yes | Fundraising advisories like Waveup tie investor relations to the next round. | https://waveup.com/blog/best-investor-relations-firms |
| firm_type | **no: has no banking or advisory term** | One subscription that ships outputs across fundraising, finance, GTM, sales, ops, and product. | https://waveup.com/what-we-do |
| sectors | yes | Early-stage to Series D+ across 90+ industries | https://waveup.com |
| sectors | yes | VC-backed startups between rounds; core focus Series A and B, and funds | https://waveup.com/blog/best-investor-relations-firms |

   - raw Tavily responses: `tavily/0018-search.json`

5. `qualify_firm` NYBB Group (nybbgroup.com) → **qualified** · 466.3 s
   - classifier: 4,786 in / 2,180 out tokens, 457.4 s
   - pages read from the firm's site: 6
   - nybbgroup.com gave no site; looked up by name: thenybbgroup.com

Classified as firm_type: boutique_investment_bank, hq_city: Melville, hq_state: NY, headcount: 11-17.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | The NYBB Group is a full-service, boutique merger and acquisition and business advisory firm dedicated to serving the lower middle market | https://thenybbgroup.com |
| firm_type | yes | NYBB was established in 2003 and specializes in the confidential sale, acquisition, and valuation of small to mid-sized privately held businesses. | https://thenybbgroup.com/join-us |
| hq | yes | Mailing Address: 25 Melville Park Road Suite. 82, Melville, New York 11747 | https://thenybbgroup.com/cpe-contact-us |
| headcount | **no: not on the pages** | Our Professionals Managing Partners Anthony J. Citrolo, CEPA, CPA, CM&AA, CEMC Managing Partner ... Luis de la Prida, MBA Managing Partner ... Kyle Griffith, MC | - |
| sectors | yes | Specializing in the healthcare and business services sectors, Luis represents clients with annual revenues ranging from $5 million to $50 million | https://thenybbgroup.com/about-us/our-professionals/luis-de-la-prida-mba-managing-partner |
| sectors | yes | Geri Gregor, CPA Construction Practice Leader | https://thenybbgroup.com/about-us/our-professionals |

   - raw Tavily responses: `tavily/0019-search.json`, `tavily/0022-extract.json`, `tavily/0023-search.json`, `tavily/0024-search.json`

_After this turn: qualified 5/8; checked and not returned 5; searches left 12; page reads left 9; qualify calls left 5; tool calls left 24._

### Turn 6 · at 650.0 s · 7,891 in / 211 out tokens · 6.2 s

> Now at 5 qualified (Windsor Drake, Drake Star, FE International, Berkery Noyes, NYBB Group). M3 Partners hit the wrong domain (m3p.com is a payments vendor); the actual firm is m3p3.com. I'll retry it and qualify more NY candidates: Solomon Partners (large, likely over headcount), Province, SierraConstellation, CSG Partners, and Northeastern Advisors.

1. `qualify_firm` M3 Partners (m3p3.com) → already_checked: rejected · 0.0 s

2. `qualify_firm` CSG Partners (csgpartners.com) → **qualified** · 20.9 s
   - classifier: 4,593 in / 1,224 out tokens, 19.1 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | It's one of the many ways we've earned our reputation as the nation's leading ESOP investment bank. | https://www.csgpartners.com |
| firm_type | yes | From plan formations to M&A, we cover the full range of ESOP transactions. | https://www.csgpartners.com/esop-advisory-team/steve-berman |
| hq | yes | Headquarters  40 Fulton Street New York, NY 10038 | https://www.csgpartners.com/contact |
| sectors | yes | Michael has structured transactions, secured financing, and led extensive due diligence and valuation exercises for closely-held healthcare, consumer goods, and | https://www.csgpartners.com/esop-advisory-team/michael-bannon |

   - raw Tavily responses: `tavily/0027-search.json`

3. `qualify_firm` SierraConstellation Partners (sierraconstellation.com) → **rejected**: outside_criteria:state:CA · 46.8 s
   - classifier: 4,975 in / 1,514 out tokens, 43.4 s
   - pages read from the firm's site: 6

Classified as firm_type: restructuring_advisory, hq_city: Los Angeles, hq_state: CA.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | SierraConstellation Partners, LLC (SCP), a national interim management and advisory firm to middle-market companies in transition, has been honored with a Turna | https://sierraconstellation.com/sierraconstellation-partners-wins-turnaround-award-from-the-ma-advisor-for-second-consecutive-year |
| firm_type | yes | SCP received their coveted Boutique Turnaround Consulting Firm of the Year Award as well | https://sierraconstellation.com/team/lawrence-perkins |
| hq | yes | SierraConstellation Partners (SCP) is a national interim management and advisory firm headquartered in Los Angeles with offices in Houston and Boston. | https://sierraconstellation.com/sierraconstellation-partners-wins-turnaround-award-from-the-ma-advisor-for-second-consecutive-year |
| sectors | yes | especially in the retail sector which continues to face unprecedented challenges | https://sierraconstellation.com/sierraconstellation-partners-announced-as-winner-of-the-16th-annual-ma-advisor-turnaround-awards |
| sectors | yes | Information Technology Deal of the Year' for Wave Computing | https://sierraconstellation.com/team/lawrence-perkins |
| sectors | yes | Served as CEO and CRO of a publicly traded, United States-based cannabis company | https://sierraconstellation.com/team/tom-lynch |

   - raw Tavily responses: `tavily/0026-search.json`

4. `qualify_firm` Northeastern Advisors (northeasternadvisors.com) → **qualified** · 52.9 s
   - classifier: 4,472 in / 3,027 out tokens, 49.8 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: New York City, hq_state: NY.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Northeastern Advisors is a New York-based M&A advisory firm providing merger and acquisition advisory, business brokerage, consulting, and valuation services to | https://northeasternadvisors.com/contact |
| firm_type | yes | Northeastern Advisors is the first AI-native M&A advisor and business broker that has combined over 30 years of lower middle market M&A experience with next-gen | https://northeasternadvisors.com |
| hq | yes | Headquartered in New York City, Northeastern Advisors provides M&A advisory and business brokerage services | https://northeasternadvisors.com |
| hq | yes | Address: 10 Bond Street, Suite 313, Great Neck, NY 11021 | https://northeasternadvisors.com/contact |
| sectors | **no: not on the pages** | Our core sector focus is home health and home care M&A, along with other healthcare and professional services businesses. | - |
| sectors | yes | Since 2002, we've represented clients across healthcare, professional services, manufacturing, retail, and other middle-market sectors | https://northeasternadvisors.com/sellers |

   - raw Tavily responses: `tavily/0028-search.json`

5. `qualify_firm` Province (provincefirm.com) → **review**: headcount_300_over_200 · 73.6 s
   - classifier: 3,959 in / 1,636 out tokens, 69.8 s
   - pages read from the firm's site: 6

Classified as firm_type: restructuring_advisory, hq_city: Las Vegas (Henderson), hq_state: NV, headcount: 300-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Province's Restructuring Advisory practice provides comprehensive advisory services to companies, creditors and stakeholders navigating financial distress and c | https://provincefirm.com |
| firm_type | yes | Province is ranked as the #1 financial advisor to unsecured creditors' committees by Debtwire. Province has remained the #1 financial advisor to unsecured credi | http://provincefirm.com/about-us |
| headcount | yes | With over 300 professionals, 19 offices and globally diversified experience spanning across 100+ countries, Province delivers unparalleled results to its client | https://provincefirm.com/about |
| hq | yes | Province was founded in Las Vegas (Henderson) by Paul Huygens and Paul Hamilton. | http://provincefirm.com/about-us |
| sectors | yes | Province is ranked as the #1 financial advisor in the retail sector by Debtwire. | http://provincefirm.com/about-us |

   - raw Tavily responses: `tavily/0025-search.json`

_After this turn: qualified 7/8; checked and not returned 7; searches left 12; page reads left 9; qualify calls left 0; tool calls left 19._

### Turn 7 · at 738.0 s · 8,583 in / 673 out tokens · 14.4 s

> I've now used all 15 qualify_firm calls. Seven firms qualified (Windsor Drake, Drake Star, FE International, Berkery Noyes, NYBB Group, CSG Partners, Northeastern Advisors) — the qualification budget is exhausted before reaching 8, so further searching cannot add qualified firms.

1. `finish` → "Seven firms qualified and all 15 qualify_firm calls are exhausted, so the 8-firm target is no longer reachable in this run."

_After this turn: qualified 7/8; checked and not returned 7; searches left 12; page reads left 9; qualify calls left 0; tool calls left 19._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 437 | 238 | 6.2 s |
| act | 7 | 0 | 36,619 | 4,422 | 105.4 s |
| classify_firm | 14 | 0 | 66,818 | 24,996 | 1228.0 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 3 | 0 | 6.5 s |
| read_page | 3 | 1 | 1.6 s |
| qualify_firm | 15 | 0 | 1279.0 s |
| finish | 1 | 0 | 0.0 s |

Totals: 738.0 s; 103,874 input and 29,656 output tokens; 0 model calls without token counts; about 28 Tavily credits.
