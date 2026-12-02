# Run us-tiny-2

> **Complete**: 2 of 2 firms found. Stopped because: target_reached. 70.4 s, 6 model calls, 22,489 tokens, 6 tool calls, about 6 Tavily credits.

| Criteria | |
|---|---|
| States | any |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 10 |
| Sector hints | none |
| Firms wanted (N) | 2 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | us-tiny-2, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | The Hatteras Group | https://hatterasgroup.com | ma_advisory | Morganton, NC | 4-? | 6 of 6 |
| 2 | Raincatcher | https://raincatcher.com | ma_advisory | Denver, CO | - | 4 of 4 |

## Plan

Plan:
1. Search directories/rankings of small US boutique investment banks and M&A advisory firms.
2. Search press releases and association lists naming small financial advisors.
3. Read 1–2 list pages to extract candidate firm names.
4. Batch qualify_firm calls on the most promising candidates.
5. If fewer than 2 qualify, run additional varied searches and qualify more.
6. Stop once 2 firms return "qualified" or budget is nearly spent.

_Planning call: 436 in / 286 out tokens, 7.3 s._

## Steps

### Turn 1 · at 12.2 s · 955 in / 94 out tokens · 4.8 s

> I'll start with searches for directories and rankings of small US boutique M&A advisory firms.

1. `web_search` "best boutique M&A advisory firms 2024 ranking small team" → 8 results · 1.4 s

<details><summary>Results</summary>

```text
[0] Top Boutique M&A Consulting Firms
    https://exit-boston.com/feeds/blog/boutique-ma
    In the Q2 2024 Axial League Table, Exit Boston ranked #1 in Massachusetts, #2 in New England, and among the top ten M&A advisory firms in the United States. In 2025 Rick McDonald was named individually to Axial's Top 10 Deals in Food and Beverage, one of ten advisors selected nationally from more th
[1] Best M&A Advisory Firms for Lower-Middle-Market Businesses
    https://chelsis.com/feeds/blog/best-m-a-advisory-firms-lower-middle-market-businesses
    A defining characteristic is that senior principals Mike Fletcher and Al Sica remain personally involved in every deal, ensuring clients receive experienced guidance throughout the transaction. This principal-led approach combined with small-team agility allows Sica|Fletcher to deliver responsive se
[2] Top 25 Lower Middle Market Investment Banks | 2024
    https://www.axial.net/forum/top-25-lower-middle-market-investment-banks-2024
    “AAE is a boutique merger and acquisition advisory firm located in the Kansas City area. We offer M&A advisory services as sell-side advisors. We guide business owners through strategic planning, marketing, and closing of a deal to transition their company. Ad Astra has successfully closed a combine
[3] Best Boutique M&A Advisory Firms (2026): 12 Ranked
    https://windsordrake.com/best-boutique-ma-firms
    In brief The best boutique M&A firm regularly closes deals at your company's size and in your sector, with a senior banker still running the process after the pitch. This guide ranks 12 firms for founder-led North American companies against seven weighted criteria. Windsor Drake ranks No. 1 for foun
[4] Best M&A Advisors for Startups and Small Companies (2026) | Waveup
    https://waveup.com/blog/best-m-and-a-advisors-for-startups
    | Firm | Bracket | Deal size and track record (as stated) | Fee model | Sector focus | Best for | ---------| | Waveup | Boutique | $5M–$100M; 50+ M&A transactions supported | From $10K retainer; no success fee on advisory | Tech, SaaS, fintech, e-commerce, real estate, industrials | Preparation-led 
[5] Top M&A advisory firms in the US
    https://firstpagesage.com/business/the-top-ma-advisory-firms-in-the-us
    | 6 | Murphy Business & Financial Corporation | $500K – $5M | 10-20 | 4.2 | “Best Franchise Companies” , The Franchise Business Review | Lower middle-market M&A services specializing in PE acquisitions | | 7 | Rain Catcher | $750k – $3 Million | 5-10 | 3.8 | #1 Inc.com’s Top 9 M&A Sell-Side Advisors
[6] Top 30 M&A Advisory Boutiques 2026 | Advisory Ranking — The Economy Rankings
    https://rankings.economy.ac/advisory/news/2026/04/202604288578
    Silverpeak fits Tier III because it is a focused technology M&A and financing boutique with a clear specialist identity. It is smaller than Torch or Drake Star, but its clean positioning makes it a useful addition to the specialist tier. #### Torch Partners Headquarters: London, United 
... (426 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

2. `web_search` "boutique investment banks list small M&A advisory firms US" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    These firms have anywhere from ~5 to ~50 employees, with 1-2 offices, and they advise on smaller deals (usually under $50 million). Example firms include Marlin & Associates, Financo, Foros (questionable – as it does advise on some larger deals), KLR Group, Rivington Capital Advisors, India Brook Pa
[1] Boutique Investment Banks: 2026 List | Articuler
    https://www.articuler.ai/resources/guides/boutique-investment-banks
    1. Sells advice, not balance sheet. Fees come mainly from M&A, restructuring and capital advisory, not lending. 2. Works on large-cap deals. It is hired on transactions where bulge bracket banks also compete. 3. Calls itself independent. Evercore, Moelis, Qatalyst, Perella Weinberg and Rothschild & 
[2] Best Boutique M&A Advisory Firms 2026 | 733Park
    https://www.733park.com/guides/best-boutique-ma-advisory-firms
    It depends on your sector. For companies where software meets money movement, payments, fintech, vertical SaaS, and applied AI, 733Park is a Boston-based boutique with 25+ years, 200+ closed transactions, and more than $10 billion in deal volume in the $5M to $350M range. Software Equity Group, iMer
[3] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Forbes Mergers & Acquisitions | Greenwood Village, CO | | | Founders Advisors | Birmingham, AL | | | FourBridges Capital Advisors | Chattanooga, TN | | | Franklin Partners | Minneapolis, MN | | | Fredericks Michael & Co. | New York, NY | | | Frontier Investment Banking Corp. | Leawood, KS | | | Fu
[4] Top Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/investment-banks
    Gratia Equity Partners is a boutique investment banking, private equity, and M&A advisory firm based in Frisco, TX. Our four verticals of interest are lower-middle market operating businesses, private aviation, oil and gas, and real estate development. We take great care to align ourselves strategic
[5] Middle Market Investment Banks | PRIME exits
    https://www.pexits.com/post/top-middle-market-investment-banks
    William Blair is often considered a top-tier boutique investment bank with a firm grip on the middle market. They have a particularly strong reputation in M&A, equity capital markets, and private equity advisory. Their specialized approach allows them to provide highly tailored and effective advice 
[6] Top Investment Banking Firms | Most Prestigious Banks
    https://vault.com/best-companies-to-work-for/banking/most-prestigious-banking-companies
    SCORE 5.183 2025 Ranking #20 Image 20: UBS View Profile #20 ## LionTree LLC LionTree is a prestigious investment banking boutique that closes high-profile media and entertainment transactions. Recently, its growing mergers and acquisitions unit worke
... (443 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 19.5 s · 2,756 in / 167 out tokens · 5.7 s

> Good candidates emerging. Let me read two list pages to collect more small-firm names with headcount hints.

1. `read_page` https://firstpagesage.com/business/the-top-ma-advisory-firms-in-the-us → 21,340 characters (model saw 6,000), stored as `pages/aa5a33fe9f3b.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
[Skip to footer](#brx-footer)

[![First Page Sage logo](https://firstpagesage.com/wp-content/uploads/2023/02/fps-logo.svg)](https://firstpagesage.com/)

[Get in Touch](https://firstpagesage.com/contact/)



# The Top M&A Advisory Firms in the US — 2025

[Business](https://firstpagesage.com/category/business/)

*Last Updated:* January 2, 2025

As crucial a role as M&A advisory firms play in the sale of private businesses, it’s a category with a somewhat opaque dataset surrounding it. While information on the size and deal terms of public sector transactions is widely available, the same isn’t true for the private sector.

Our research team created an algorithm based on data available for private sector-focused M&A advisory firms. We mainly chose firms that serve the lower middle market, ranging from $5M – $200M in revenue.

Our criteria for the rankings algorithm were as follows:

|  |  |  |
| --- | --- | --- |
| **Name** | **Description** | **Weight** |
| **Total Deals** | Total # M&A deals closed between Q2 2023 and Q2 2024 with the firm named as the advisor. | **50%** |
| **Principle Experience Score** | A multi-factor analysis calculating the experience of the firm’s principals, taking into account their tenure in M&A, the reputation of previous firms they were employed at, and the percentage of deals they touch on in their current firm. | **30%** |
| **Rankings in Major Publications** | Awards, accolades, or other notable mentions over the last calendar year from recognized M&A organizations. | **20%** |

For each criterion, we allocated points to the firms based on which percentile they fell within along the continuum of their peers after a normalization of the range.

## **The Top M&A Advisory Firms in the US – 202**5

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **Firm** | **EBITDA Range** | **Total Annual Deals** **(Estimated)** | **Principal Experience Score** | **Notable Rankings** **(****2023-2024)** | **Specialty** |
| 1 | [**Goldman Sachs
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

2. `read_page` https://mergersandinquisitions.com/boutique-investment-banks → 53,405 characters (model saw 6,000), stored as `pages/c8bbaf3747b2.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
Join 307,012+ Monthly Readers

[Mergers & Inquisitions](https://mergersandinquisitions.com/)

Join 307,012+ Monthly Readers

[Free Banker Blueprint](#)

+

Discover How To Break Into Investment Banking, Hedge Funds or Private Equity, The Easy Way.

![book image]()

###### Get Free and Instant Access To ***The Banker Blueprint***: 57 Pages Of Career Boosting Advice Already Downloaded By 115,341+ Industry Peers.

![]() We respect your privacy. Please refer to our full [privacy policy.](/privacy-policy/)

* [Learn How To…](#)
  + [Break Into Investment Banking](/how-to-get-into-investment-banking/)
  + [Write A Resume or Cover Letter](/investment-banking/recruitment/resumes/)
  + [Win Investment Banking Interviews](/investment-banking/recruitment/networking/)
  + [Ace Your Investment Banking Interviews](/investment-banking/recruitment/interviews/)
  + [Win Investment Banking Internships](/investment-banking-internship-guide/)
  + [Master Financial Modeling](/financial-modeling/)
  + [Get Into Private Equity](/private-equity/recruitment/)
  + [Get A Job At A Hedge Fund](/how-to-get-a-job-at-a-hedge-fund/)
* [Recent Posts](/recent-posts/)
* [Articles By Category](https://mergersandinquisitions.com/articles/)
* [YouTube](http://www.youtube.com/user/financialmodeling)
* [Courses](https://breakingintowallstreet.com/breaking-into-wall-street-courses/?utm_source=mandi_nav&utm_medium=referral&utm_campaign=mergersandinquisitionsreferral)
* [About](https://mergersandinquisitions.com/about/)

[HOME](https://mergersandinquisitions.com/) [Investment Banking](https://mergersandinquisitions.com/investment-banking/)

by Brian DeChesare [Comments (40)](https://mergersandinquisitions.com/boutique-investment-banks/#comments)

# Boutique Investment Banks: The Full Guide

If you're new here, [please click here to get my FREE 57-page investment banking recruiting guide - plus, get weekly updates so that you can break into investment banking](https://mergersandinquisitions.com/banker-bluepri
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 28.9 s · 5,955 in / 338 out tokens · 9.0 s

> Candidates with small headcounts: The Hatteras Group (5–10) and Rain Catcher (5–10). I'll qualify both now.

1. `qualify_firm` The Hatteras Group (hatterasgroup.com) → **qualified** · 38.8 s
   - classifier: 3,884 in / 1,913 out tokens, 35.5 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Morganton, hq_state: NC, headcount: 4-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | The Hatteras Group is a collaborative team of professional intermediaries and advisors, leading business owners and entrepreneurs as they navigate the complex a | https://hatterasgroup.com/nuts-bolts-and-fastener-company-for-sale |
| hq | yes | Drop us a line / Come see us:  300 Burke Drive Morganton NC 28655 | https://hatterasgroup.com/contact-us |
| headcount | yes | Alan Clark  Founder / Managing Partner | https://hatterasgroup.com/our-team |
| headcount | yes | Jason Pope  Managing Partner | https://hatterasgroup.com/our-team |
| headcount | yes | Jeff Pack  Managing Director | https://hatterasgroup.com/our-team |
| headcount | yes | Melinda Hubbard | https://hatterasgroup.com/our-team |

   - raw Tavily responses: `tavily/0005-search.json`

2. `qualify_firm` Rain Catcher (raincatcher.com) → **qualified** · 41.5 s
   - classifier: 3,377 in / 2,328 out tokens, 39.4 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Denver, hq_state: CO.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | At Raincatcher, we are dedicated to connecting small and mid-market businesses with the right buyers. | https://raincatcher.com/contact |
| firm_type | yes | Our team includes experienced former business owners, investment bankers, and accountants, with M&A advisors located across the U.S. We provide investment banki | https://raincatcher.com/contact |
| firm_type | yes | The mission of Raincatcher is to help founder-led and family-owned businesses maximize the value of their life's work through a competitive, transparent, and st | https://raincatcher.com/about-us |
| hq | yes | 7900 E. Union Ave.#1100, Denver, CO 80237 | https://raincatcher.com/contact |

   - raw Tavily responses: `tavily/0006-search.json`

_After this turn: qualified 2/2; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 13; tool calls left 34._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 436 | 286 | 7.3 s |
| act | 3 | 0 | 9,666 | 599 | 19.5 s |
| classify_firm | 2 | 0 | 7,261 | 4,241 | 74.9 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 2 | 0 | 3.1 s |
| read_page | 2 | 0 | 0.7 s |
| qualify_firm | 2 | 0 | 80.3 s |

Totals: 70.4 s; 17,363 input and 5,126 output tokens; 0 model calls without token counts; about 6 Tavily credits.
