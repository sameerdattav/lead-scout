# Run ca-any-3

> **Complete**: 3 of 3 firms found. Stopped because: target_reached. 112.5 s, 8 model calls, 35,830 tokens, 7 tool calls, about 13 Tavily credits.

| Criteria | |
|---|---|
| States | CA |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | ca-any-3, 9897a74 |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Takenaka Partners | https://takenakapartners.com | boutique_investment_bank | El Segundo, CA | - | 3 of 3 |
| 2 | Bardi Co. | https://bardico.com | boutique_investment_bank | Los Angeles, CA | - | 9 of 10 |
| 3 | Meritage Partners | https://meritage-partners.com | ma_advisory | Newport Beach, CA | 6-6 | 6 of 10 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Backbone Partners | backbonepartners.com.au | review | hq_unverified |

## Plan

Plan:
1. Search directories/rankings of boutique investment banks and M&A advisors with California headquarters (SF, LA, SD).
2. Read 1–2 promising list pages to extract candidate firm names.
3. Run qualify_firm on candidates in small batches (2–3 at a time).
4. If fewer than 3 qualify, vary searches (restructuring advisory CA, capital advisory boutiques, press releases naming CA financial advisors).
5. Stop as soon as 3 firms return "qualified", or when budget (~15 searches/15 qualify calls) is spent.

_Planning call: 437 in / 253 out tokens, 7.1 s._

## Steps

### Turn 1 · at 13.4 s · 978 in / 94 out tokens · 4.6 s

> I'll start with searches for California-based boutique investment banks and M&A advisory directories.

1. `web_search` "boutique investment banks San Francisco Los Angeles list top middle market M&A advisors California" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Backbone Capital Advisors | Studio City, CA | | | Bailey Southwell & Co. | Nashville, TN | | | Baker Pacific | San Francisco, CA | | | Baker Tilly Capital | Philadelphia, PA | | | Baldwin M&A Partners | Seattle, WA | | | Balmoral Advisors | Chicago, IL | | | Bank Street Holdings | Stamford, CT | |
[1] Boutique and Middle-Market Investment Banks Last Updated
    https://mendoza-mbacareers.nd.edu/assets/465448/wsp_boutique_middle_market_investment_banks_vf.pdf
    Nashville, TN Baker Pacific San Francisco, CA Baker Tilly Capital Philadelphia, PA Baldwin M&A Partners Seattle, WA Balmoral Advisors Chicago, IL Bank Street Holdings Stamford, CT Bankers Advocate Group Fort Lauderdale, FL Bardi Co. Los Angeles, CA Barman Capital New York, NY Barnard/Montague Capita
[2] M&A Advisors 2026: Fees and 56 Boutique Investment Banks
    https://privateequitylist.com/intelligence/m-and-a-advisors
    | Lightyear Capital | New York | Lightyear Fund VI | $2.5B | Closed, 15 April 2026 | | L Squared Capital Partners | Newport Beach | L Squared Capital Partners V | $2B | Closed, 3 April 2026 | | SkyKnight Capital | San Francisco | SkyKnight Capital Fund V | $2B | Closed, 8 July 2026 | | Levine Leicht
[3] Los Angeles-based Global M&A Firm | Intrepid Investment Bankers
    https://intrepidib.com
    Intrepid Investment Bankers Intrepid provides M&A and capital advisory services to middle-market companies. Our own entrepreneurial roots, combined with MUFG (Mitsubishi UFJ Financial Group), one of the largest financial institutions in the world, unlocks the best of both worlds for our clients: hum
[4] Top Investment Banks: Rankings of Banks by Tier and Category
    https://mergersandinquisitions.com/top-investment-banks
    Up-and-Coming Elite Boutique Investment Banks (UCEBs) – LionTree Advisors, Zaoui & Co., Robey Warshaw, Lakeside Capital Advisers, and Dyal Co. Middle Market Banks (MMs) – Baird, Brown Gibbons Lang & Commpany, Cowen, Harris Williams, Houlihan Lokey, Janney, Jefferies, JMP, Lincoln International, Macq
[5] Top California Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/california-investment-banks/4
    Recent Transactions View All - Apr 2014 Advised Paradise Foods, Inc. on an investment from City National Bank - Apr 2014 Advised Realty Resources Hospitality LLC on an investment from Confidential / Undisclosed - Apr 2014 Advised Tacala, LLC and Boom Foods, LLC in its sale to Altamont Capital Partne
[6] FT Partners | Financial Technology Investment Bank San Francisco
    https://ftpartners.com
    The firm was founded by Steve McLaughlin, Managing Partner, formerly a senior investment banker in Goldman Sachs & Co's Financial Technology Group and Financial Institutions Group in New York and San Francisco. The firm's Founder and senior bankers are all highly exper
... (394 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "best boutique investment banks California 2024 M&A advisory firms headquartered" → 8 results · 2.0 s

<details><summary>Results</summary>

```text
[0] HOME - Regent Financial, LLP
    https://www.theregentfinancial.com
    $4.8B+ Transactions Completed #### CAPITAL IN MARKET Awarded as a “Top 10 Investment Bank for 2024” by Financial Services Review\\, Regent Financial is an independent investment banking and advisory firm based in Irvine, California. The firm provides advice on mergers and acquisitions, financial res
[1] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Stonecroft Capital | Bethesda, MD | | | Stonegate Securities | Dallas, TX | | | Strategic Exit Advisors | Ambler, PA | | | Sutter Securities | Irvine, CA | | | SVB Leerink | Boston, MA | | | Synergy Advisors | El Segundo, CA | | | Takenaka Partners | Los Angeles, CA | | | TAP Advisors | New York, 
[2] Top Lower Middle Market Investment Banks 2026 | Salt Creek
    https://saltcreekadvisory.com/articles/top-lower-middle-market-investment-banks-2026
    Meritage Partners is a multi-disciplined M&A advisory firm based in Newport Beach, California. The firm reports that its team brings more than 130 combined years of experience across entrepreneurship, investment banking, corporate finance, private equity, law, and accounting, and that it has worked 
[3] Top Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/investment-banks
    With more than three decades of experience, FOCUS Investment Banking is a trusted name in M&A advisory services with a nationwide footprint and a global reach. Headquartered in the Washington, DC metro area, FOCUS also has corporate offices in Atlanta and the Los Angeles metro area. Its team of 35+ 
[4] Top Investment Banks: Rankings of Banks by Tier and Category
    https://mergersandinquisitions.com/top-investment-banks
    ## Elite Boutique Investment Banks (EBs) These firms, with a few exceptions, focus on M&A Advisory and Restructuring rather than debt and equity, and they often work on the same deals that the bulge brackets advise on. You’ll see at least one elite boutique on almost any huge M&A deal in the U.S. or
[5] Top California Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/california-investment-banks/4
    Recent Transactions View All - Apr 2014 Advised Paradise Foods, Inc. on an investment from City National Bank - Apr 2014 Advised Realty Resources Hospitality LLC on an investment from Confidential / Undisclosed - Apr 2014 Advised Tacala, LLC and Boom Foods, LLC in its sale to Altamont Capital Partne
[6] Investment Banking & M&A Advisors | Capstone Partners
    https://www.capstonepartners.com
    Capstone Partners provides experienced M&A Advisory Services to middle-market business owners and investors pursuing a sale transaction. We are experienced in generating shareholder wealth, either through a full or partial exit. ### Debt & Equity Capital Advisory Services Our Capital Advisory Servic
[7] 
... (420 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 21.4 s · 2,726 in / 227 out tokens · 5.7 s

> I found several CA candidates (Backbone Capital, Baker Pacific, Bardi Co., Takenaka, Meritage). Let me read the Wall Street Prep list for more CA-based boutiques.

1. `read_page` https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks → 58,624 characters (model saw 6,000), stored as `pages/2a9681cecfb0.txt` · 0.4 s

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

   - raw Tavily responses: `tavily/0003-extract.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 11; qualify calls left 15; tool calls left 37._

### Turn 3 · at 32.4 s · 4,660 in / 304 out tokens · 10.6 s

> The list page confirms several CA candidates. Now I'll qualify a first batch of CA-based boutiques.

1. `qualify_firm` Takenaka Partners (takenakapartners.com) → **qualified** · 22.8 s
   - classifier: 3,519 in / 1,256 out tokens, 20.8 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: El Segundo, hq_state: CA.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Takenaka Partners LLC is a distinguished LA-based boutique investment banking and consulting advisory firm, specializing in global cross-border M&A transactions | https://takenakapartners.com/careers |
| hq | yes | This is a full-time position based in our **El Segundo, CA** office | https://takenakapartners.com/careers |
| sectors | yes | our team members are exposed to a wide array of sectors, from technology and manufacturing to food & beverage and automotive | https://takenakapartners.com/careers |

   - raw Tavily responses: `tavily/0006-search.json`

2. `qualify_firm` Bardi Co. (bardico.com) → **qualified** · 33.6 s
   - classifier: 5,681 in / 1,990 out tokens, 30.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Los Angeles, hq_state: CA.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Bardi Co. is an investment bank and asset manager implementing the highest standards of quality, analytical rigor, ethics and insight. | https://www.bardico.com/about |
| firm_type | yes | On the investment baking side, Bardi Co. specializes in M&A advisory services both sell-side and buy-side as well as capital raises for middle market companies  | https://www.bardico.com/about |
| hq | yes | Headquarters -  Los Angeles (CA). | https://www.bardico.com/contact |
| hq | **no: not on the pages** | Bardi Co. LLC is a California limited liability company, and a Financial Industry Regulatory Authority (FINRA) and a Securities Investor Protection Corporation  | - |
| sectors | yes | While being industry agnostic, Bardi Co. offers expertise in the following sectors: | https://www.bardico.com/about |
| sectors | yes | Media, Tech & Entertainment | https://www.bardico.com/about |
| sectors | yes | Manufacturing, Engineering  & Aerospace | https://www.bardico.com/about |
| sectors | yes | Healthcare & Wellness  Food & Beverage | https://www.bardico.com/about |
| sectors | yes | Apparel & Accessories | https://www.bardico.com/about |
| sectors | yes | Real Estate, Hospitality | https://www.bardico.com/about |

   - raw Tavily responses: `tavily/0005-search.json`

3. `qualify_firm` Backbone Capital Advisors (backbonecapital.com) → **review**: hq_unverified · 67.2 s
   - classifier: 2,536 in / 2,690 out tokens, 58.9 s
   - pages read from the firm's site: 6
   - backbonecapital.com gave no site; looked up by name: backbonepartners.com.au

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | We work with founders, management teams and venture capital investors to ​ maximise shareholder value by optimising outcomes, whether that's exits, capital rais | https://www.backbonepartners.com.au |
| firm_type | yes | Our goal is to maximise shareholder value. We can run global searches for the right acquirer or a small bespoke processes with known parties. | https://www.backbonepartners.com.au |
| firm_type | yes | Backbone Partners advised us on a timely and successful transaction. They contacted over 80 companies globally to find the right fit | https://www.backbonepartners.com.au/advisory |
| firm_type | yes | Investing in, empowering and actively supporting immigrant founders at pre-seed stage. | https://www.backbonepartners.com.au/investment |
| sectors | yes | Our relationships with venture capital investors in the USA, UK and South-East Asia make us uniquely placed to assist in finding the right investor | https://www.backbonepartners.com.au |
| sectors | yes | 16+ years experience encompassing VC investments, corporate and technology company advisory, funds management and as a tech company founder. | https://www.backbonepartners.com.au |

   - raw Tavily responses: `tavily/0004-search.json`, `tavily/0009-extract.json`, `tavily/0010-search.json`, `tavily/0011-search.json`

4. `qualify_firm` Meritage Partners (meritagepartners.com) → **qualified** · 80.1 s
   - classifier: 5,607 in / 2,872 out tokens, 63.5 s
   - pages read from the firm's site: 6
   - meritagepartners.com gave no site; looked up by name: meritage-partners.com

Classified as firm_type: ma_advisory, hq_city: Newport Beach, hq_state: CA, headcount: 6-6.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Meritage Partners, Inc. (“Meritage Partners”), a leading, boutique, middle-market mergers and acquisitions advisory, is pleased to announce the successful sale  | https://meritage-partners.com/projects/rce-consultants |
| firm_type | yes | Meritage Partners was retained as RCE’s exclusive M&A advisor and investment banker. | https://meritage-partners.com/projects/rce-consultants |
| hq | **no: not on the pages** | Based in Newport Beach, California, Meritage Partners is a mergers and acquisitions advisory firm serving SMBs in a variety of industries throughout North Ameri | - |
| hq | yes | **NEWPORT BEACH, CA –** Meritage Partners, Inc. | https://meritage-partners.com/projects/rce-consultants |
| headcount | **no: gives no number** | Founder & CEO Brian T. Franco provides Meritage Partners with over a decade of experience in Mergers & Acquisitions and Business Financing | https://meritage-partners.com/team/michael-pring |
| headcount | **no: gives no number** | Chief Operations Officer Daniel Robosky is an operations-focused executive | https://meritage-partners.com/team/michael-pring |
| headcount | **no: gives no number** | Vice President, Deal Execution and Diligence | https://meritage-partners.com/team/jacob-franco |
| sectors | yes | Architecture, Engineering, Construction (“AEC”) | https://meritage-partners.com/team/jacob-franco |
| sectors | yes | Software & Technology | https://meritage-partners.com/team/jacob-franco |
| sectors | yes | Industrial Services | https://meritage-partners.com/team/jacob-franco |

   - raw Tavily responses: `tavily/0007-search.json`, `tavily/0008-extract.json`, `tavily/0012-search.json`, `tavily/0013-search.json`

_After this turn: qualified 3/3; checked and not returned 1; searches left 13; page reads left 11; qualify calls left 11; tool calls left 33._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 437 | 253 | 7.1 s |
| act | 3 | 0 | 8,364 | 625 | 20.9 s |
| classify_firm | 4 | 0 | 17,343 | 8,808 | 173.3 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 2 | 0 | 3.9 s |
| read_page | 1 | 0 | 0.4 s |
| qualify_firm | 4 | 0 | 203.8 s |

Totals: 112.5 s; 26,144 input and 9,686 output tokens; 0 model calls without token counts; about 13 Tavily credits.
