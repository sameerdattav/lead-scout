# Run ny-any-3

> **Complete**: 3 of 3 firms found. Stopped because: target_reached. 339.1 s, 9 model calls, 46,610 tokens, 10 tool calls, about 12 Tavily credits.

| Criteria | |
|---|---|
| States | NY |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | ny-any-3, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | MidCap Advisors | https://midcapadvisors.com | boutique_investment_bank | New York, NY | 25-25 | 4 of 4 |
| 2 | Oberon Securities, LLC | https://oberonsecurities.com | boutique_investment_bank | New York, NY | 70-? | 10 of 10 |
| 3 | Bradley Woods & Co. | https://bradleywoods.com | boutique_investment_bank | New York, NY | 5-5 | 12 of 12 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Stifel (torreya.com – Healthcare Investment Banking Group) | torreya.com | rejected | large_bank_denylist:stifel |
| EC Mergers & Acquisitions | ecm-ma.com | review | no_site_content |
| Messier Partners | messierpartners.com | review | no_site_content |
| Edgemont Partners | edgemont.com | qualified | ok |

## Plan

Plan:
1. Search rankings/directories of boutique investment banks and M&A advisors in New York City.
2. Search association member lists (e.g., middle-market M&A associations) for NY-based boutiques.
3. Read 1–2 list pages to collect candidate firm names.
4. Run qualify_firm on the most promising NY candidates (several per turn).
5. Repeat searches with different queries if fewer than 3 qualify.
6. Stop once 3 firms are qualified or the budget (~15 searches/15 qualify calls) is exhausted.

_Planning call: 437 in / 197 out tokens, 6.8 s._

## Steps

### Turn 1 · at 21.3 s · 974 in / 87 out tokens · 12.9 s

> I'll start with two searches for NY boutique investment bank directories and rankings.

1. `web_search` "boutique investment banks New York list middle market M&A advisory firms" → 8 results · 1.8 s

<details><summary>Results</summary>

```text
[0] Boutique Investment Banks: 2026 List | Articuler
    https://www.articuler.ai/resources/guides/boutique-investment-banks
    - Elite boutiques compete with Goldman Sachs and JPMorgan on large-cap M&A, restructuring and board advice. Evercore alone reported $3.27 billion in 2025 advisory fees. - Most elite boutiques are run from New York. Evercore, Moelis and PJT Partners all name New York as headquarters, and the rest hav
[1] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | EBB Group of Texas | Frisco, TX | | | EBIT Associates | Lake Forest, IL | | | EC Mergers & Acquisitions | New York, NY | | | ECHELON Partners | Manhattan Beach, CA | | | Edge Healthcare Partners | Atlanta, GA | | | Edgemont Capital Partners | New York, NY | | | EdgePoint Capital Advisors | Beechwo
[2] Top Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/investment-banks
    Oberon Securities is a New York based boutique investment bank that addresses the financial needs of emerging and mid-size businesses across a broad range of industries. Our company was founded in 2001 by senior professionals who have extensive Wall Street experience in investment banking, venture c
[3] New York Boutique Investment Banks | Street Of Walls
    https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/new-york-boutique-investment-banks
    Merchant & Schumacher Associates, LLC | New York, NY Mercury Capital Advisors, LLC | New York, NY Meredith Financial Group Inc. | New York, NY MESA | New York, NY Messier Partners, LLC | New York, NY Meyers Associates, L.P. | New York, NY MGN Capital | New York, NY Mid-Market Securities, LLC | New Y
[4] Middle Market Investment Banks | PRIME exits
    https://www.pexits.com/post/top-middle-market-investment-banks
    William Blair is often considered a top-tier boutique investment bank with a firm grip on the middle market. They have a particularly strong reputation in M&A, equity capital markets, and private equity advisory. Their specialized approach allows them to provide highly tailored and effective advice 
[5] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    For example, Robey Warshaw has fewer than 20 employees, but it has advised on M&A deals worth tens of billions of dollars, including Comcast’s acquisition of Sky. This explains why you sometimes see these firms on the league tables, comparing favorably with BB and EB banks in terms of deal values: E
[6] Middle market investment bank — Bradley Woods & Co.
    https://bradleywoods.com/middle-market-investment-bank
    financial needs. We invite you to explore our services and discover how we can assist in your company’s growth journey. Whether you need expert advice on mergers and acquisitions or tailored industry insights, our team is ready to he
... (522 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "top M&A advisory firms headquartered in New York City boutique" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] Top New York M&A Advisory Firms with Recent Private M&A Activity
    https://www.axial.net/forum/companies/new-york-m-a-advisory-firms
    Torreya Partners is a boutique advisory firm focused on healthcare and the life sciences and was formed in January 2008. We have offices in New York, Philadelphia and San Francisco. Our goal is to create a collegial, user-friendly firm that provides the life science community with first-quality advi
[1] M&A Advisors 2026: Fees and 56 Boutique Investment Banks
    https://privateequitylist.com/intelligence/m-and-a-advisors
    | Bank | HQ | Tier | Known for | ------| | Evercore | New York | Elite boutique | Large M&A and restructuring; its Private Funds Group raised 4 private equity funds worth $14.2B in 2026 | | Lazard | New York | Elite boutique | Cross-border M&A and restructuring; placement agent on 5 private equity f
[2] Best M&A Advisors in New York 2026 | Windsor Drake
    https://windsordrake.com/best-ma-advisors-new-york
    These four independent advisory firms, all headquartered in Manhattan and all founded between 1995 and 2015, represent New York’s elite large-cap tier. Evercore has advised on more than $4.7 trillion in cumulative transaction value and Moelis on more than $4 trillion, while Centerview ranked fourth 
[3] Top M&A Advisory Firms in the US for 2026 | MYCPE ONE
    https://my-cpe.com/blogs/merger-and-acquisition-advisory-firms-us
    8. Oliver Wyman Oliver Wyman provides specialized M&A consulting services, focusing primarily on the financial services and healthcare industries. The firm typically handles mid-market deals. Headquartered in New York City, Oliver Wyman has a strong presence in the USA and Europe, with operations gl
[4] Top Boutique M&A Consulting Firms
    https://exit-boston.com/feeds/blog/boutique-ma
    ### Calder Capital Calder blends business brokerage with M&A advisory, using a tech-driven, marketing-intensive approach to reach buyers. It reports a proprietary database of over 200,000 potential buyers it can market a deal to. | Category | Details | --- | | Typical Deal Size | $1M–$100M enterpris
[5] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    For example, Robey Warshaw has fewer than 20 employees, but it has advised on M&A deals worth tens of billions of dollars, including Comcast’s acquisition of Sky. This explains why you sometimes see these firms on the league tables, comparing favorably with BB and EB banks in terms of deal values: E
[6] AI Search Blog, GEO, AEO & AI Optimization Insights
    https://procloser.ai/blog/best-ma-advisory-firms-new-york
    The top M&A advisory firms in New York City ranked by deal expertise, AI search visibility, and client outcomes. Covers bulge bracket, boutique, and lower middle-market specialists. Read Article → ### Best M&A Advisory Firms in Chicago (2026) Top M&A advisory firms in Chicago ranked for industrial, 
[7] MidCap Advisor
... (341 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 31.9 s · 2,722 in / 252 out tokens · 8.7 s

> The Axial NY list looks promising; I'll read it while qualifying three strong candidates from the search results.

1. `read_page` https://www.axial.net/forum/companies/new-york-m-a-advisory-firms → 71,191 characters (model saw 6,000), stored as `pages/cb0e27e88eab.txt` · 0.6 s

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

2. `qualify_firm` MidCap Advisors (midcapadvisors.com) → **qualified** · 22.9 s
   - classifier: 6,910 in / 1,148 out tokens, 21.5 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 25-25.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | MidCap Advisors is a boutique investment banking firm built on the principle that true guidance comes from experience. | https://midcapadvisors.com/about-us |
| hq | yes | ### New York  675 Third Avenue, 28th Floor New York, NY 10017 | https://midcapadvisors.com/contact-us |
| headcount | yes | ### 25  [Team members](https://midcapadvisors.com/our-team/) | https://midcapadvisors.com/about-us |
| sectors | yes | industries including insurance, retirement and wealth advisory, healthcare, industrials and services, and education | https://midcapadvisors.com/about-us |

   - raw Tavily responses: `tavily/0006-search.json`

3. `qualify_firm` Oberon Securities (oberonsecurities.com) → **qualified** · 39.1 s
   - classifier: 5,088 in / 2,430 out tokens, 38.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 70-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | to become the “go to” investment bank for middle market businesses – capable of closing exceptional M&A and financing transactions | https://oberonsecurities.com/about-us |
| firm_type | yes | Oberon provides (i) sell-side advisory services to middle market business owners seeking a sale transaction or other liquidity event; and (ii) buy-side advisory | https://oberonsecurities.com |
| headcount | yes | bringing together approximately 70 seasoned professionals in our offices in the heart of New York City | https://oberonsecurities.com/about-us |
| headcount | yes | With 70+ senior people (and growing rapidly), Oberon is based in NYC | https://oberonsecurities.com |
| hq | yes | Oberon Securities, LLC 445 Park Avenue Suite 4B New York, NY 10022 | https://oberonsecurities.com |
| sectors | yes | Aerospace, Defense, Government & Security | https://oberonsecurities.com/industries |
| sectors | yes | Business Services | https://oberonsecurities.com/team |
| sectors | yes | Consumer & Retail | https://oberonsecurities.com/industries |
| sectors | yes | advising financial institutions, fintech companies, asset managers, and specialty finance platforms | https://oberonsecurities.com/team |
| sectors | yes | extensive experience across technology, business services, healthcare, and industrials | https://oberonsecurities.com/team |

   - raw Tavily responses: `tavily/0004-search.json`

4. `qualify_firm` Torreya Partners (torreya.com) → **rejected**: large_bank_denylist:stifel · 64.6 s
   - classifier: 4,747 in / 2,255 out tokens, 63.0 s
   - pages read from the firm's site: 6

Classified as firm_type: bulge_bracket_or_large_bank, hq_city: New York, hq_state: NY.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | We offer equity and debt capital markets services, including book running leading IPOs, follow-ons, and convertible note issuances. | https://torreya.com/team/bio.php?person=opler |
| firm_type | yes | Stifel’s Global Healthcare Investment Banking Group is comprised of 47 professionals covering all segments of the healthcare industry. | https://torreya.com/team/bio.php?person=opler |
| hq | yes | The team, located in New York, San Francisco, London, Toronto, and Montreal | https://torreya.com/team/bio.php?person=opler |
| sectors | yes | A full-service healthcare investment banking practice offering a best-in-class combination of deep sector knowledge, strong industry relationships, and broad pr | https://torreya.com/team/bio.php?person=opler |

   - raw Tavily responses: `tavily/0005-search.json`

_After this turn: qualified 2/3; checked and not returned 1; searches left 13; page reads left 11; qualify calls left 12; tool calls left 34._

### Turn 3 · at 121.7 s · 4,556 in / 693 out tokens · 25.2 s

> Oberon Securities and MidCap Advisors are qualified; Torreya was rejected as part of Stifel. I need one more — I'll try several NY candidates from the directory results.

1. `qualify_firm` EC Mergers & Acquisitions (ecm-ma.com) → **review**: no_site_content · 1.7 s
   - raw Tavily responses: `tavily/0007-search.json`, `tavily/0011-extract.json`

2. `qualify_firm` Messier Partners (messierpartners.com) → **review**: no_site_content · 4.5 s
   - raw Tavily responses: `tavily/0010-search.json`, `tavily/0012-extract.json`

3. `qualify_firm` Bradley Woods & Co. (bradleywoods.com) → **qualified** · 49.4 s
   - classifier: 4,682 in / 2,951 out tokens, 48.1 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 5-5.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Bradley Woods & Co. is a boutique investment banking firm founded in 1970, proudly one of the oldest firms on Wall Street today. | https://bradleywoods.com/about-us-1 |
| hq | yes | BRADLEY WOODS & CO. LTD. 711 3rd Avenue, Suite 1802 New York, NY 10017 | https://bradleywoods.com/middle-market-m-and-a-advisory-firms |
| headcount | yes | Daniel RippPresident | https://bradleywoods.com/management-team-1 |
| headcount | yes | Brian YeeChief Operating Officer | https://bradleywoods.com/management-team-1 |
| headcount | yes | Howard Fischer | https://bradleywoods.com/team-1 |
| headcount | yes | Dana Levy-Germain | https://bradleywoods.com/team-1 |
| headcount | yes | Peter Rosenberg | https://bradleywoods.com/team-1 |
| sectors | yes | serves as one of Bradley Woods' lead healthcare investment bankers | https://bradleywoods.com/team-1 |
| sectors | yes | middle market technology investment bank | https://bradleywoods.com/middle-market-m-and-a-advisory-firms |
| sectors | yes | advises companies in the cannabis industry | https://bradleywoods.com/team-1 |
| sectors | yes | expertise in the energy sector | https://bradleywoods.com/management-team-1 |
| sectors | yes | retail, media and entertainment, financial services, and energy | https://bradleywoods.com/team-1 |

   - raw Tavily responses: `tavily/0009-search.json`

4. `qualify_firm` Edgemont Capital Partners (edgemont.com) → **qualified** · 217.4 s
   - classifier: 4,840 in / 1,641 out tokens, 214.4 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 22-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | a premier healthcare investment bank and a leading M&A and capital raising advisor exclusively serving healthcare companies | https://www.edgemont.com/news/edgemont-partners-advises-ridgemont-equity-partners-on-its-acquisition-of-agape-care-group |
| firm_type | yes | Edgemont ranks among the most active and best-performing independent healthcare M&A and financial advisors in the U.S. | https://www.edgemont.com/news/edgemont-partners-advises-ridgemont-equity-partners-on-its-acquisition-of-agape-care-group |
| hq | yes | 787 Seventh Avenue | https://www.edgemont.com/contact |
| hq | yes | New York, NY 10019 | https://www.edgemont.com/contact |
| headcount | yes | #### Matthew Amendola  Analyst | https://www.edgemont.com/team |
| headcount | yes | #### Aubrey Lair  Executive Assistant | https://www.edgemont.com/team |
| sectors | yes | exclusively serving healthcare companies | https://www.edgemont.com/news/edgemont-partners-advises-ridgemont-equity-partners-on-its-acquisition-of-agape-care-group |
| sectors | yes | Pharmaceutical Services & Technology, Diagnostics & Life Science Tools | https://www.edgemont.com/team/david-blume |
| sectors | yes | lead its Healthcare Technology coverage | https://www.edgemont.com/team/taylor-gillan |

   - raw Tavily responses: `tavily/0008-search.json`

_After this turn: qualified 3/3; checked and not returned 3; searches left 13; page reads left 11; qualify calls left 8; tool calls left 30._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 437 | 197 | 6.8 s |
| act | 3 | 0 | 8,252 | 1,032 | 46.8 s |
| classify_firm | 5 | 0 | 26,267 | 10,425 | 385.6 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 2 | 0 | 3.5 s |
| read_page | 1 | 0 | 0.6 s |
| qualify_firm | 7 | 0 | 399.6 s |

Totals: 339.1 s; 34,956 input and 11,654 output tokens; 0 model calls without token counts; about 12 Tavily credits.
