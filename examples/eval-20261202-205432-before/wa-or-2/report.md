# Run wa-or-2

> **Complete**: 2 of 2 firms found. Stopped because: target_reached. 126.2 s, 7 model calls, 36,631 tokens, 7 tool calls, about 8 Tavily credits.

| Criteria | |
|---|---|
| States | OR, WA |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 2 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | wa-or-2, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Cascadia Capital | https://cascadiacapital.com | boutique_investment_bank | Seattle, WA | 70-100 | 8 of 8 |
| 2 | Liberty Ridge Advisors | https://libertyra.com | boutique_investment_bank | Seattle, WA | 2-2 | 9 of 9 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Baldwin M&A Partners | baldwinmapartners.com | review | no_site_content |
| Tullius Partners | tullius.com | qualified | ok |
| Alexander Hutton | alexanderhutton.com | qualified | ok |

## Plan

Plan:
1. Search directories/rankings of boutique investment banks in Seattle and Washington state.
2. Search M&A advisory firms in Portland/Oregon and the Pacific Northwest.
3. Read 1–2 list pages to collect candidate firm names (not firm websites).
4. Qualify promising candidates in batches with qualify_firm, using known domains.
5. If short, vary queries (restructuring advisory, middle-market bankers, press-release "financial advisor" mentions).
6. Stop once 2 firms return status "qualified" or budget is spent.

_Planning call: 441 in / 248 out tokens, 7.1 s._

## Steps

### Turn 1 · at 11.6 s · 976 in / 88 out tokens · 4.5 s

> I'll begin with two parallel searches for boutique investment banks and M&A advisors in Seattle and Portland.

1. `web_search` "Portland Oregon boutique investment bank middle market M&A advisory firm" → 8 results · 1.3 s

<details><summary>Results</summary>

```text
[0] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Tully & Holland | Boston, MA | | | Two Roads Advisors | New York, NY | | | Unbridled Capital | Gulf Breeze, FL | | | Uni Advisors | Dallas, TX | | | Union Gaming Securities | Las Vegas, NV | | | Union Square Advisors | San Francisco, CA | | | Univest Securities | New York, NY | | | Upcountry Advis
[1] Boutique and Middle-Market Investment Banks Last Updated
    https://mendoza-mbacareers.nd.edu/assets/465448/wsp_boutique_middle_market_investment_banks_vf.pdf
    Atlanta, GA Tobin & Company Charlotte, NC Torreya Partners New York, NY Transitus Capital Dallas, TX Tremont Capital Group Boston, MA Triangle Capital New York, NY Trinity Capital Los Angeles, CA TrueNorth Capital Partners Stamford, CT Tullius Partners Portland, OR Tully & Holland Boston, MA Two Roa
[2] M&A Advisory Firm for Middle Market Companies | Parkland
    https://parklandcp.com
    Additional Sector Coverage HVAC Plumbing Electrical Construction Facilities Management Engineering Services Energy Infrastructure Manufacturing View All Industries Why Parkland ## Investment Banking Execution. Boutique-Level Attention. We’re not business brokers. We run institutional-quality M&A pro
[3] Middle Market Investment Banking & M&A Expertise | Corporate Finance Associates
    https://www.cfaw.com
    Corporate Finance Associates Worldwide (CFAW) is an independent international investment banking firm serving middle-market businesses. For over 70 years CFAW has been advocating on behalf of business owners who are restructuring a company, either through divestiture, merger, acquisition, or recapit
[4] CLA Meridian Capital: Trusted Middle Market Investment Bank
    https://meridianib.com
    CLA Meridian Capital has served as a trusted advisor to business owners on complex merger and acquisition (M&A), corporate finance, and strategic challenges for over 30 years. The firm differentiates itself through its deep industry insights, highly customized transaction approach, and end-to-end co
[5] 25 of the Best Investment Banks for Selling Your Business (+ How to Find the Right One for You)
    https://www.axial.net/forum/best-investment-banks
    Ad Astra Equity Advisors is a boutique merger and acquisition advisory firm that offers sell-side advisors. They guide business owners through strategic planning, marketing, and closing a deal to transition their company. Ad Astra has successfully closed a combined $500 million of transaction value.
[6] Oppenheimer & Co. Inc. | The Power of Oppenheimer Thinking
    https://www.oppenheimer.com
    Our proven team of experienced investment banking professionals deliver strategic advisory and capital markets solutions that help enable emerging-growth and mid-sized businesses to achieve their goals. Whether it’s raising capital, restructuring operations and finances, or pursuing a merger or acqu
[7] Home - Imperial C
... (347 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

2. `web_search` "boutique investment banks Seattle Washington list M&A advisory firms" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] M&A Advisors 2026: Fees and 56 Boutique Investment Banks
    https://privateequitylist.com/intelligence/m-and-a-advisors
    | Cascadia Capital | Seattle | Middle-market investment bank founded in 1999; M&A, capital raising and strategic advice for private and public growth companies. | $10–50M | | Leerink Partners | Boston | Healthcare investment bank founded in 1995; M&A, capital raising and strategic advice for healthc
[1] Seattle Investment Bank & M&A Advisor | Liberty Ridge Advisors
    https://libertyra.com
    Liberty Ridge Advisors is a boutique investment bank in Seattle. Leif Johnson and Michael Bennett founded it in 2017. The firm advises owners of privately held companies with $10 million to $200 million in revenue on sales, recapitalizations, acquisitions and divestitures. Between them, the partners
[2] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Backbone Capital Advisors | Studio City, CA | | | Bailey Southwell & Co. | Nashville, TN | | | Baker Pacific | San Francisco, CA | | | Baker Tilly Capital | Philadelphia, PA | | | Baldwin M&A Partners | Seattle, WA | | | Balmoral Advisors | Chicago, IL | | | Bank Street Holdings | Stamford, CT | |
[3] Boutique and Middle-Market Investment Banks Last Updated
    https://mendoza-mbacareers.nd.edu/assets/465448/wsp_boutique_middle_market_investment_banks_vf.pdf
    Nashville, TN Baker Pacific San Francisco, CA Baker Tilly Capital Philadelphia, PA Baldwin M&A Partners Seattle, WA Balmoral Advisors Chicago, IL Bank Street Holdings Stamford, CT Bankers Advocate Group Fort Lauderdale, FL Bardi Co. Los Angeles, CA Barman Capital New York, NY Barnard/Montague Capita
[4] Cascadia Capital: M&A Advisory for 3PLs | Fulfill
    https://www.fulfill.com/partners/cascadia-capital
    Cascadia Capital stands as a premier middle-market investment banking firm that has been serving entrepreneurs, family-owned businesses, and private equity sponsors since 1999. Based in Seattle, Washington, the firm has built a reputation for delivering sophisticated financial advisory services with
[5] Middle Market Investment Banking Seattle | Alexander Hutton
    https://alexanderhutton.com
    ##### Turn to the most trusted M&A advisors. ## Led by a team of former business operators and executives, we are advocates to the capital markets for entrepreneurs and family businesses. We offer a unique understanding of what it takes to run a business, an accessible team dedicated to client servi
[6] Home | Piper Sandler
    https://www.pipersandler.com
    Business people standing and talking # A leading investment bank connecting capital with opportunity since 1895 ### No. 2 Advisor in U.S. M&A for announced deals &lt;$2B ### No. 1 Bank M&A advisor by number of deals for the 13th consecutive year\ ### No. 2 Senior underwriter of municipal negotiated 
[7] Home
    https://hl.com
    ## Services Corporate Finance Mergers and Acqu
... (254 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 25.0 s · 2,549 in / 217 out tokens · 11.7 s

> Good initial candidates: Cascadia Capital, Liberty Ridge Advisors, Baldwin M&A Partners, Alexander Hutton (all Seattle) and Tullius Partners (Portland). I'll qualify these five now.

1. `qualify_firm` Baldwin M&A Partners (baldwinmapartners.com) → **review**: no_site_content · 2.5 s
   - raw Tavily responses: `tavily/0005-search.json`, `tavily/0008-extract.json`

2. `qualify_firm` Cascadia Capital (cascadiacapital.com) → **qualified** · 59.2 s
   - classifier: 5,673 in / 3,517 out tokens, 57.6 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Seattle, hq_state: WA, headcount: 70-100.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | We are a trusted financial advisor and leading independent investment bank for founder, family owned, and private equity-backed companies. We provide capital ma | https://www.cascadiacapital.com |
| firm_type | yes | We are different from most investment banks because we are not conflicted by trading, lending, research, or cross-selling business. | https://www.cascadiacapital.com/team |
| firm_type | yes | Leading diversified investment bank • M&A, private placements, advisory services | https://www.cascadiacapital.com/wp-content/uploads/2022/02/Cascadia-Energy-Transition-Climate-Tech-Overview-Summer-2022.pdf |
| hq | yes | Headquartered in Seattle, with bankers in Los Angeles, Minneapolis, and Nashville | https://www.cascadiacapital.com/wp-content/uploads/2022/02/Cascadia-Energy-Transition-Climate-Tech-Overview-Summer-2022.pdf |
| headcount | yes | investment banking professionals transactions completed, with more than $17.8 billion in aggregate value 70 18 440+ | https://www.cascadiacapital.com/wp-content/uploads/2022/02/Cascadia-Energy-Transition-Climate-Tech-Overview-Summer-2022.pdf |
| sectors | yes | Michael Del Pero Managing Director Engineered Products & Solutions Material Technology Specialty Electronics | https://www.cascadiacapital.com/team |
| sectors | yes | John Dean Managing Director Aesthetic Medicine Healthcare Products & Distribution Healthcare Services | https://www.cascadiacapital.com/team |
| sectors | yes | Everett W. Currier III Managing Director Renewable Power: Solar/BESS Energy Transition Services Energy Transition Supply Chain/Grid Products | https://www.cascadiacapital.com/team |

   - raw Tavily responses: `tavily/0003-search.json`

3. `qualify_firm` Liberty Ridge Advisors (libertyra.com) → **qualified** · 61.5 s
   - classifier: 5,857 in / 3,756 out tokens, 59.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Seattle, hq_state: WA, headcount: 2-2.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Liberty Ridge Advisors provides merger and acquisition advisory services for Pacific Northwest privately held businesses including capital transactions, mergers | https://www.libertyra.com/latest-news/2022/1/4/liberty-ridge-advisors-announces-the-sale-of-axi-education-solutions |
| firm_type | yes | I don't believe I could have selected a better investment bank to work with through this transaction. | https://www.libertyra.com/latest-news/2022/1/4/liberty-ridge-advisors-announces-the-sale-of-axi-education-solutions |
| firm_type | yes | Michael holds FINRA Series 7, 63, 65 and 79 licenses, and is responsible for M&A execution as well as leading valuation, research, and financial analysis functi | https://www.libertyra.com/about-index |
| hq | yes | 500 Union Street, Suite 1005Seattle, WA 98101 | https://www.libertyra.com/contact |
| hq | yes | Liberty Ridge Advisors works with business owners across the country from one office in downtown Seattle. | https://www.libertyra.com/contact |
| headcount | yes | Leif Johnson and Michael Bennett, Managing Partners | https://www.libertyra.com/contact |
| headcount | yes | Meet the leadership team | https://www.libertyra.com/about-index |
| sectors | yes | Liberty Ridge Advisors offers concentrated experience and expertise in key industries including food products, aerospace, building materials and cons | https://www.libertyra.com/latest-news/2022/1/4/liberty-ridge-advisors-announces-the-sale-of-axi-education-solutions |
| sectors | yes | including Aerospace, Food/Beverage Production & Distribution, Manufacturing, and Building Products and Services | https://www.libertyra.com/about-index |

   - raw Tavily responses: `tavily/0004-search.json`

4. `qualify_firm` Tullius Partners (tullius.com) → **qualified** · 85.4 s
   - classifier: 3,584 in / 1,416 out tokens, 82.6 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Seattle, hq_state: WA.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Tullius Partners is a strategic Financial and M&A Advisory firm headquartered in Seattle, WA. With decades of experience in mergers and acquisitions (M&A), our  | https://tullius.com/seattle-ma-advisory |
| firm_type | yes | Tullius Partners Raises Capital for Values Identifier | https://tullius.com/home |
| hq | yes | headquartered in Seattle, WA | https://tullius.com/seattle-ma-advisory |
| hq | yes | Mailing Address: 4742 42nd Ave SW #102 Seattle, WA 98116 | https://tullius.com/transactions |

   - raw Tavily responses: `tavily/0007-search.json`

5. `qualify_firm` Alexander Hutton (alexanderhutton.com) → **qualified** · 101.2 s
   - classifier: 5,926 in / 2,383 out tokens, 98.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Seattle, hq_state: WA, headcount: 12-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | We are an independent middle market investment banking firm with 230+ completed transactions totaling $4.5 billion in value. Founded in 1986 | https://alexanderhutton.com/about |
| hq | yes | SEATTLE, WA – Alexander Hutton is pleased to announce the acquisition of its client Collinear Group by Capgemini | https://alexanderhutton.com/transactions |
| headcount | **no** | #### James Thompson Managing Director & CEO ... #### Tony Richardson Managing Director ... #### Stephen Humphreys Managing Director ... #### Scott Hardman Chair | - |
| sectors | yes | Business Services | https://alexanderhutton.com/transactions |
| sectors | **no** | Industrials | - |
| sectors | yes | Manufacturing | https://alexanderhutton.com/transactions |
| sectors | yes | Strategic Advisor \| Technology | https://alexanderhutton.com/team |

   - raw Tavily responses: `tavily/0006-search.json`

_After this turn: qualified 2/2; checked and not returned 1; searches left 13; page reads left 12; qualify calls left 10; tool calls left 33._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 441 | 248 | 7.1 s |
| act | 2 | 0 | 3,525 | 305 | 16.2 s |
| classify_firm | 4 | 0 | 21,040 | 11,072 | 298.5 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 2 | 0 | 3.0 s |
| qualify_firm | 5 | 0 | 309.8 s |

Totals: 126.2 s; 25,006 input and 11,625 output tokens; 0 model calls without token counts; about 8 Tavily credits.
