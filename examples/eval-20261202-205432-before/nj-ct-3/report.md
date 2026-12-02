# Run nj-ct-3

> **Complete**: 3 of 3 firms found. Stopped because: target_reached. 296.6 s, 9 model calls, 46,759 tokens, 9 tool calls, about 9 Tavily credits.

| Criteria | |
|---|---|
| States | CT, NJ |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | nj-ct-3, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Chatsworth Securities LLC | https://chatsworthgroup.com | boutique_investment_bank | Greenwich, CT | - | 4 of 4 |
| 2 | Carter Morse & Goodrich | https://cartermorse.com | boutique_investment_bank | Southport, CT | - | 6 of 8 |
| 3 | M.M. Dillon & Co. | https://mmdillon.com | boutique_investment_bank | Greenwich, CT | 3-? | 7 of 7 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| MidCap Advisors | midcapadvisors.com | rejected | outside_criteria:state:NY |
| The DAK Group | dakgroup.com | qualified | ok |

## Plan

Plan:
1. Search for boutique investment banks / M&A advisory firms headquartered in Connecticut and New Jersey (directories, rankings, association lists).
2. Read 1–2 list pages to collect candidate firm names with HQ state evidence.
3. Run qualify_firm on the most promising candidates in batches (small, CT/NJ-based, ≤200 headcount).
4. If short of 3 qualified firms, run additional varied searches (press releases naming financial advisors, M&A league tables by state).
5. Stop as soon as 3 firms return status "qualified", or when searches/qualify budget is likely exhausted.

_Planning call: 441 in / 186 out tokens, 6.1 s._

## Steps

### Turn 1 · at 12.0 s · 990 in / 88 out tokens · 5.8 s

> Starting with web searches for boutique investment banks and M&A advisors based in Connecticut and New Jersey.

1. `web_search` "boutique investment banks headquartered in Connecticut M&A advisory firm" → 8 results · 2.4 s

<details><summary>Results</summary>

```text
[0] M.M. Dillon & Co. Investment Banking & M&A Advisory
    https://auxocapitaladvisors.com/directory/m-m-dillon-and-co
    # M.M. Dillon & Co. M.M. Dillon & Co. is a healthcare- and technology-focused boutique investment bank founded in 2004 and headquartered in Greenwich, Connecticut. Its stated services include M&A advisory, financing, restructuring, fairness and solvency opinions, private placements, and related advi
[1] Chatsworth Securities | Investment Banking & Advisory | Greenwich, CT
    https://www.chatsworthgroup.com
    Chatsworth Securities is a FINRA-member, SEC-registered boutique investment bank, founded in 1996 and headquartered in Greenwich, Connecticut, advising companies, boards, sponsors, and institutional investors on mergers and acquisitions, rights offerings, private placements, and cross-border strateg
[2] M.M. Dillon & Co.
    https://www.mmdillon.com
    M.M. Dillon is a Leading Healthcare and Technology Focused Boutique Investment Bank that offers a unique blend of extraordinary senior transaction execution capabilities combined with extensive C-Suite corporate sector experience. Founded in 2004, headquartered in Greenwich Connecticut in the heart 
[3] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Backbone Capital Advisors | Studio City, CA | | | Bailey Southwell & Co. | Nashville, TN | | | Baker Pacific | San Francisco, CA | | | Baker Tilly Capital | Philadelphia, PA | | | Baldwin M&A Partners | Seattle, WA | | | Balmoral Advisors | Chicago, IL | | | Bank Street Holdings | Stamford, CT | |
[4] Top Connecticut Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/connecticut-investment-banks
    Recent Transactions View All - Apr 2024 Advised Confidential Company in its sale to Confidential Company - Aug 2023 Advised Microlution, Inc. in its sale to Georg Fischer AG - Aug 2023 Advised Heartland Water Technology, Inc. in its sale to Private Equity Investor - Jun 2022 Advised Body Sculpt Intl
[5] Merger and Acquisition Services | Carter Morse & Goodrich
    https://www.cartermorse.com
    About us Services Transactions Our Team CMG Foundation International Privacy Policy # M&A Expertise ## for Founders & Families ### Experience. Expertise. Results. #### Carter Morse & Goodrich is a boutique M&A advisory firm that specializes in representing founder-led and family-held businesses that
[6] Home | Piper Sandler
    https://www.pipersandler.com
    Business people standing and talking # A leading investment bank connecting capital with opportunity since 1895 ### No. 2 Advisor in U.S. M&A for announced deals &lt;$2B ### No. 1 Bank M&A advisor by number of deals for the 13th consecutive year\ ### No. 2 Senior underwriter of municipal negotiated 
[7] Global Investment Bank | M&A Advisory
    https://www.harriswilliams.com
    # A Global Investment Bank We are a global investment bank 
... (241 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "New Jersey based M&A advisory firm financial advisor middle market" → 8 results · 2.8 s

<details><summary>Results</summary>

```text
[0] The DAK Group Investment Banking & M&A Advisory
    https://auxocapitaladvisors.com/directory/the-dak-group
    The DAK Group is a boutique investment bank specializing in middle-market mergers and acquisitions and headquartered in Ridgewood, New Jersey. The firm publicly describes services for business owners and other clients across M&A advisory, strategic leadership advisory, valuation, and fairness opinio
[1] Top New Jersey M&A Advisory Firms with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/new-jersey-m-a-advisory-firms
    A Neumann & Associates, LLC - Middle Market M&A ProfessionalsA Neumann & Associates, LLC is a professional mergers & acquisitions advisory firm headquartered in New Jersey that has assisted business owners and buyers in the business valuation and business transfer process nationwide through its affi
[2] Compare Top Vetted Financial Advisors in New Jersey | WiserAdvisor
    https://www.wiseradvisor.com/financial-advisors/new-jersey
    Overview Traphagen Financial Group is a comprehensive financial services firm comprised of accounting and wealth management departments located in , Oradell, NJ. Our Accounting department specializes in taxation, financial reporting & advisory services, including financing and M&A. Our wealth manage
[3] MidCap Advisors | Lower Middle Market M&A Advisory
    https://midcapadvisors.com
    Click here to view the article and more from Healthcare Business International ROI-NJ: Pavese-McCormick Insurance, in 90th year, sold to Florida firm ### Pavese-McCormick Insurance, in 90th year, sold to Florida firm Currently in its 90th year of operation, PMA provides commercial and personal lines
[4] Generational Group - M&A Advisory Services
    https://www.generational.com
    Experience you can trust ## Generational is a leading, full-service M&A advisory firm for the middle-market [...] At Generational, we empower business owners to shape their future through customized, strategic exit plans. Our seasoned M&A professionals specialize in maximizing business valuation and
[5] Home | Business Brokers | A Neumann & Associates, LLC
    https://neumannassociates.com
    We devote senior level management attention to every transaction regardless of size. We don’t delegate the work to a junior level staff or back-office person. You will have access to a dedicated experienced professional throughout the process. ##### Specialized Middle Market We are specialized M&A A
[6] Calder Capital: Axial Top 10 Lower Middle Market M&A Advisor
    https://www.caldergr.com/calder-capital-recognized-by-axial-as-a-top-10-lower-middle-market-ma-advisor
    Founded in 2013, Calder Capital, LLC is a lower middle market investment bank providing mergers and acquisitions advisory services to business owners, entrepreneurs, family offices, and investors across the United States. Calder’s services include mergers and acquisitions advisory, private funds and
[7] Home
    https://hl.com
    ## Ser
... (294 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 20.6 s · 2,546 in / 229 out tokens · 5.5 s

> Good initial candidates found (M.M. Dillon, Chatsworth, DAK Group, Carter Morse, MidCap Advisors). Let me read the Axial directory pages for CT and NJ to gather more names and confirm headquarters.

1. `read_page` https://www.axial.net/forum/companies/new-jersey-m-a-advisory-firms → 30,311 characters (model saw 6,000), stored as `pages/ce1155ff275b.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
[Sign In](https://network.axial.net/sign-in)
[Get Started](https://www.axial.net/request-information?utm_campaign=navbar-join)

## Axial Insights

New Jersey M&A Advisory Firms


Active Firms

TTM Deal Flow

$3M-$9M

Core Revenue Range

$500K-$2M

Core EBITDA Range

---

Top Sectors by Activity

Industrials
46%

Consumer Goods
11%

Food & Hospitality
8%

Healthcare
8%

Transportation
8%

---

Key Attributes

Best For:
Owner-Led Companies
|

Typical Fee:
Retainer & Success fee
|

Coverage:
Sector Expertise With Hands-On Execution

Showing 1-20 of 33
M&A Advisory Firms

Sorted by recent activity

![](https://s3.amazonaws.com/axialmarket/thumb/logo/46c73b8decb3456b8959e4c03066cc8a.thumb.png)

[A Neumann Associates, LLC](https://www.axial.net/company/a-neumann-associates-llc)

![](https://www.axial.net/wp-content/themes/axial-2020/assets/images/badge-gold.svg?v=2)
3 Closed Deals via Axial


![](https://www.axial.net/wp-content/themes/axial-2020/assets/images/trophy-silver.svg)
45 Total Closed Deals

[View Full Profile](https://www.axial.net/company/a-neumann-associates-llc)

A Neumann & Associates, LLC - Middle Market M&A ProfessionalsA Neumann & Associates, LLC is a professional mergers & acquisitions advisory firm headquartered in New Jersey that has assisted business owners and buyers in the business valuation and business transfer process nationwide through its affiliation for the past 30 years. With an A+ Better Business Bureau Rating for 18+ years in a row, and over 5,000 business valuations performed through its affiliations, the company maintains its corporate offices in Atlantic Highlands, NJ approximately 45 minutes south of New York…

Recent Transactions

[View All](https://www.axial.net/company/a-neumann-associates-llc)

* Aug 2026
  Advised **Remodeling Contractor (High End Kitchen & Bath)** in its sale to **Confidential Company**
* Jul 2026
  Advised **Heavy Construction Company (Paving/Concrete)** in its sale to **Private Investor**
* Jul 2026
  Advised *
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

2. `read_page` https://www.axial.net/forum/companies/connecticut-investment-banks → 528 characters (model saw 528), stored as `pages/0efd54b2326e.txt` · 0.6 s

<details><summary>Page text the model saw</summary>

```text
![](https://s3.amazonaws.com/axialmarket/thumb/logo/edddf18d896741a5aee35df15914e387.thumb.png)

Recent Transactions

[View All](https://www.axial.net/company/westbury-group-llc)

- Apr 2024 Advised **Confidential Company** in its sale to **Confidential Company**
- Aug 2023 Advised **Microlution, Inc.** in its sale to **Georg Fischer AG**
- Aug 2023 Advised **Heartland Water Technology, Inc.** in its sale to **Private Equity Investor**
- Jun 2022 Advised **Body Sculpt Intl LLC** in its sale to **BODY CONTOUR CENTERS, LLC**
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 28.4 s · 4,542 in / 340 out tokens · 7.2 s

> I have several strong candidates. Now I'll qualify the most promising CT and NJ firms in one batch.

1. `qualify_firm` Chatsworth Securities (chatsworthgroup.com) → **qualified** · 27.9 s
   - classifier: 4,991 in / 1,298 out tokens, 25.8 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Greenwich, hq_state: CT.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Chatsworth Securities is a FINRA-member, SEC-registered boutique investment bank, founded in 1996 and headquartered in Greenwich, Connecticut, advising companie | https://www.chatsworthgroup.com |
| hq | yes | SEC Registered Broker-Dealer · Greenwich, CT · Est. 1996 | https://www.chatsworthgroup.com |
| sectors | yes | Team members bring experience across technology, applied AI, energy transition, real assets, financial services, and institutional sectors | https://www.chatsworthgroup.com/our-team |
| sectors | yes | Focused on software, SaaS, AI, fintech, infrastructure, cybersecurity, and technology-enabled businesses | https://www.chatsworthgroup.com |

   - raw Tavily responses: `tavily/0006-search.json`

2. `qualify_firm` Carter Morse & Goodrich (cartermorse.com) → **qualified** · 31.2 s
   - classifier: 5,813 in / 1,790 out tokens, 29.3 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Southport, hq_state: CT.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Our core focus is providing M&A advisory for founders & families pursuing their once-in-a-lifetime transaction. | https://www.cartermorse.com/about-us |
| firm_type | yes | Carter Morse & Goodrich is expanding its investment banking team with the addition of a Vice President in our Southport, Connecticut office. | https://www.cartermorse.com/careers/vice-president-investment-banking |
| hq | yes | expanding its investment banking team with the addition of a Vice President in our Southport, Connecticut office | https://www.cartermorse.com/careers/vice-president-investment-banking |
| sectors | yes | Manufacturing | https://www.cartermorse.com/our-team/jon-michaels |
| sectors | **no** | Consumer | - |
| sectors | yes | Food & Beverage | https://www.cartermorse.com/our-team/jon-michaels |
| sectors | yes | Specialized Services | https://www.cartermorse.com/our-team/jon-michaels |
| sectors | **no** | HVAC | - |

   - raw Tavily responses: `tavily/0008-search.json`

3. `qualify_firm` MidCap Advisors (midcapadvisors.com) → **rejected**: outside_criteria:state:NY · 50.2 s
   - classifier: 6,910 in / 1,223 out tokens, 47.6 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY, headcount: 25-25.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | MidCap Advisors is a boutique investment banking firm built on the principle that true guidance comes from experience. | https://midcapadvisors.com/about-us |
| firm_type | yes | We are one of the few firms that unite three disciplines under one roof-M&A advisory, diligence and consulting, and direct investing. | https://midcapadvisors.com/about-us |
| hq | yes | 675 Third Avenue, 28th Floor New York, NY 10017 | https://midcapadvisors.com/contact-us |
| headcount | yes | ### 25  [Team members](https://midcapadvisors.com/our-team/) | https://midcapadvisors.com/about-us |
| sectors | yes | MidCap has advised entrepreneurs and management teams across industries including insurance, retirement and wealth advisory, healthcare, industrials and service | https://midcapadvisors.com/about-us |

   - raw Tavily responses: `tavily/0009-search.json`

4. `qualify_firm` M.M. Dillon & Co. (mmdillon.com) → **qualified** · 55.2 s
   - classifier: 4,147 in / 2,704 out tokens, 52.9 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Greenwich, hq_state: CT, headcount: 3-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | M.M. Dillon is a Leading Healthcare and Technology Focused Boutique Investment Bank | https://www.mmdillon.com |
| firm_type | yes | M.M. Dillon & Co. (formerly CRT Investment Banking LLC) is an employee owned partnership where industry and product specialists collaborate closely to provide c | https://www.mmdillon.com/m-m-dillon-co-serves-as-financial-advisor-to-support-a-litigation-team-representing-morgan-stanley-j-p-morgan-bear-sterns-and-credit-suisse-first-boston |
| hq | yes | Founded in 2004, headquartered in Greenwich Connecticut in the heart of the majority of hedge fund investors | https://www.mmdillon.com |
| headcount | yes | #### Michiel McCarty | https://www.mmdillon.com/team |
| headcount | yes | #### George Bickerstaff | https://www.mmdillon.com/team |
| sectors | yes | with a primary focus on Biotech, Biopharma, Specialty Pharma, Devices, Software, Security and Equipment | https://www.mmdillon.com |
| sectors | yes | M.M. Dillon is a Leading Healthcare and Technology Focused Boutique Investment Bank | https://www.mmdillon.com |

   - raw Tavily responses: `tavily/0005-search.json`

5. `qualify_firm` The DAK Group (dakgroup.com) → **qualified** · 268.2 s
   - classifier: 6,270 in / 2,251 out tokens, 264.1 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Ridgewood, hq_state: NJ, headcount: 11-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | The DAK Group, a boutique investment bank specializing in mergers, acquisitions and business succession planning for middle-market companies | https://dakgroup.com/the-dak-group-adds-two-new-hires-to-meet-mid-market-ma-growth |
| hq | yes | The DAK Group is headquartered in Ridgewood, NJ. | https://dakgroup.com/the-dak-group-adds-two-new-hires-to-meet-mid-market-ma-growth |
| headcount | yes | Alan Scharfstein   CEO | https://dakgroup.com/about-us/our-team |
| headcount | yes | Stephen Raymond   Managing Director | https://dakgroup.com/about-us/our-team/stephen-raymond |
| headcount | yes | Nikita Trusov   Dir | https://dakgroup.com/about-us/our-team |
| sectors | yes | His experience spans a wide spectrum of industries such as: manufacturing, distribution, health care, and technology | https://dakgroup.com/about-us/our-team/stephen-raymond |
| sectors | **no** | ##### Consumer | - |
| sectors | yes | ##### Industrials, Manufacturing & Distribution | https://dakgroup.com |
| sectors | yes | ##### Integrated Systems & Live Experiences | https://dakgroup.com |

   - raw Tavily responses: `tavily/0007-search.json`

_After this turn: qualified 3/3; checked and not returned 1; searches left 13; page reads left 10; qualify calls left 10; tool calls left 31._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 441 | 186 | 6.1 s |
| act | 3 | 0 | 8,078 | 657 | 18.5 s |
| classify_firm | 5 | 0 | 28,131 | 9,266 | 419.6 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 2 | 0 | 5.3 s |
| read_page | 2 | 0 | 1.0 s |
| qualify_firm | 5 | 0 | 432.7 s |

Totals: 296.6 s; 36,650 input and 10,109 output tokens; 0 model calls without token counts; about 9 Tavily credits.
