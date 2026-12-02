# Run wy-2

> **Complete**: 2 of 2 firms found. Stopped because: target_reached. 278.6 s, 17 model calls, 81,940 tokens, 18 tool calls, about 18 Tavily credits.

| Criteria | |
|---|---|
| States | WY |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 2 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | wy-2, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Yellowstone Capital Advisors | https://yellowstonecapitaladvisors.com | boutique_investment_bank | Jackson Hole, WY | 3-? | 4 of 5 |
| 2 | OPC Capital Partners (Opulentia Capital LLC) | https://opccapitalpartners.com | ma_advisory | Sheridan, WY | - | 4 of 4 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Jackson Hole Advisors | jacksonholeadvisors.com | review | type:other_or_unclear |
| Alpina Capital, LLC | alpinacapital.com | review | hq_unverified |
| Rockingstone Advisors LLC | rockingstoneadvisors.com | rejected | type:hedge_fund_or_asset_manager |
| Tidal Partners LLC | tidalpartners.com | rejected | outside_criteria:state:CA |
| CT Acquisitions | - | unresolved | could not find the firm's own website |

**Tool calls that failed**

| Tool | Input | Domain | Error |
|---|---|---|---|
| read_page | https://www.alpinacapital.com/about | - | ValueError: could not read the page: 404 page not found |

## Plan

Plan:
1. Search for boutique investment banks / M&A advisory firms headquartered in Wyoming (Jackson Hole, Casper, Cheyenne, Cody).
2. Search state-level directories/rankings of M&A advisors and capital advisors for WY firms.
3. Use press releases naming financial advisors based in Wyoming as a cross-check.
4. Read promising list pages to collect candidate names and domains.
5. Run qualify_firm on candidates in batches; adjust queries if too few candidates.
6. Stop once 2 firms return "qualified" or when searches are unlikely to help.

_Planning call: 439 in / 305 out tokens, 9.1 s._

## Steps

### Turn 1 · at 18.6 s · 979 in / 90 out tokens · 9.4 s

> I'll start with searches for Wyoming-based boutique investment banks and M&A advisory firms.

1. `web_search` ""M&A advisory firm" Wyoming Casper Cheyenne investment banking boutique" → 8 results · 2.5 s

<details><summary>Results</summary>

```text
[0] Sell Your Business in Jackson Hole | M&A Outlook for Hospitality ...
    https://www.williamandwall.com/blog/jackson-holes-ma-outlook-why-hospitality-tourism-outdoor-recreation-are-attracting-buyer-interest
    William & Wall is a Scottsdale-based boutique investment bank advising business owners across Jackson Hole, Cheyenne, Casper ... M&A advisory and investment
[1] Q Advisors – Transactions
    https://www.qllc.com/transactions
    Visionary is actively constructing FTTP projects in several markets in its existing footprint. The initial builds include the Wyoming communities of Casper, Cheyenne, Gillette, Lander, Laramie, and Lusk, and Marble, Gunnison, and Walden in Colorado. Previously, Visionary completed FTTP projects in D
[2] Blog – The Bank Slate
    https://www.thebankslate.com/blog
    Hilltop Bank in Casper, Wyo., has agreed to buy Cheyenne State Bank in Wyoming. The $1 billion-asset Hilltop did not Banking-focused technology firms UFS and BankOnIT have merged. UFS, which specializes in core banking solutions, managed IT services and cybersecurity, and FirstSun Capital Bancorp in
[3] Track Record - Harvey & Company LLC
    https://harveyllc.com/industries/track-record-2
    Erich Garcia has been with Harvey & Company for the past 8 years and specializes in physician practice management, behavioral health, business services, and technology. Erich has closed transactions in dental, allergy, behavioral health, software, and business process outsourcing (BPO). Prior to Har
[4] Cheyenne, WY Intellectual Property Lawyers | Axiom Law
    https://www.axiomlaw.com/practice-areas/intellectual-property/wyoming/cheyenne
    Commercial Real Estate Lawyers Corporate & Commercial Lawyers Data Privacy & Cybersecurity Lawyers Energy Lawyers Finance & Capital Markets Lawyers Healthcare & Life Sciences Lawyers Labor & Employment Lawyers Legal Support Professionals Litigation & Dispute Resolution Lawyers M&A Lawyers Regulatory
[5] Business Services Business Brokers | Buy or Sell with the IBBA
    https://www.ibba.org/industry/business-services
    #### Lauren Altschuler CBI M&AMI CMAP #### Michael Shea #### Rick Gardner #### Peter Goodman #### Tim Blais #### Kathryn Guthrie #### Ken Oppeltz #### James Benincasa #### Mike Lenz #### Nanda Nandkishore #### Lou Sabbagh #### Marc Lazarus #### Nick Fares #### Denise Houghtaling, CMAP, CBI, CEPA, AB
[6] Raymond James | The power of personal
    https://www.raymondjames.com
    When care, insight and expertise come together, advice becomes more than a plan – it becomes a path forward built around what matters most. Since our founding in 1962, Raymond James has taken a uniquely human approach to the complex work of investment management and wealth planning, matching robust 
[7] Best Law Firms® - Ranked by Best Lawyers | Best Law Firms
    https://www.bestlawfirms.com
    SCOTUS Weighs Ending Birthright Citizenship. Now What? Will the Meta-YouTube Verdict Be Tech's Big Tobacco Moment? Texas Court Axes FinCEN'
... (161 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

2. `web_search` "boutique investment bank headquartered in Wyoming Jackson Hole M&A advisory" → 8 results · 3.5 s

<details><summary>Results</summary>

```text
[0] Who We Are - Jackson Hole Advisors
    https://jacksonholeadvisors.com/whoweare.php
    Jackson Hole Advisors is a "boutique" firm located just outside of Jackson Hole, Wyoming. Acquisitions/Mergers and Spin Offs.
[1] Yellowstone Capital Advisors | Based in Jackson Hole, Wyoming
    https://yellowstonecapitaladvisors.com
    WHAT WE DO Helping companies strategize, prepare, and execute Buy-Side and Sell-Side M&A transactions by using our extensive industry experience and connections to run a customized and hyper-relevant M&A process. A MESSAGE FROM OUR FOUNDER Welcome to our family, thank you for visiting our firm. We k
[2] Tyler Case - Investment Banking Associate at Yellowstone Capital ...
    https://www.linkedin.com/in/tylerscase
    Description: Yellowstone Capital Advisors is a M&A advisory firm exclusively for the Customer Experience, Business Process Outsourcing, and Third Party Fulfillment & Logistics industries. Based out of Jackson, Wyoming the firm was created by industry insiders to provide a better investment banking e
[3] Strategic M&A Advisory Firm | Tidal Partners
    https://www.tidalpartners.com
    Matt is a Board Member of the Grand Teton Music Festival in Jackson Hole, Wyoming, where he serves on the Audit and Finance Committees; a Board Member of The Van Cliburn in Fort Worth, Texas, where he serves on the Finance Committee; an Advisory Board Member of the Hoover Institution 1919 Society; a
[4] Sell Your Business in Jackson Hole | M&A Outlook for Hospitality ...
    https://www.williamandwall.com/blog/jackson-holes-ma-outlook-why-hospitality-tourism-outdoor-recreation-are-attracting-buyer-interest
    William & Wall's Jackson Hole M&A Outlook explains why hospitality, luxury real estate, and outdoor recreation companies are attracting private equity and
[5] Investment Banking Firm for the Telecom Industry | Alpina Capital
    https://www.alpinacapital.com
    George worked as a fly fishing guide in Jackson Hole, Wyoming and managed a premier fly fishing lodge in Mexico. [...] Leveraging operational, financial and investment expertise, our team focuses on strategy, valuation, transaction structure and execution. # Strategic Advisory Overall capital struct
[6] D.A. Davidson | The Strength of Advice
    https://www.dadavidson.com
    Fixed Income Banking & Public Finance Bringing decades of deep and proven experience across diverse public finance sectors. Join Our Team We have access to resources clients expect, delivered through a firm that truly puts clients first. Davidson Investment Advisors Our research-based approach adds 
[7] Raymond James | The power of personal
    https://www.raymondjames.com
    When care, insight and expertise come together, advice becomes more than a plan – it becomes a path forward built around what matters most. Since our founding in 1962, Raymond James has taken a uniquely human approach to the complex work of investment management and wealth planning, matching robust
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 28.2 s · 2,491 in / 203 out tokens · 6.1 s

> The first search surfaced two promising Wyoming candidates: Jackson Hole Advisors and Yellowstone Capital Advisors. I'll qualify both now.

1. `qualify_firm` Yellowstone Capital Advisors (yellowstonecapitaladvisors.com) → **qualified** · 20.3 s
   - classifier: 3,121 in / 1,026 out tokens, 19.1 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Jackson Hole, hq_state: WY, headcount: 3-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | We keep clients first through specialized investment banking services to help business owners with successful exits. | https://yellowstonecapitaladvisors.com |
| firm_type | yes | Yellowstone Capital Advisors principals are licensed investment banking agents and members of the Alliance for Mergers and Acquisitions Advisors. | https://yellowstonecapitaladvisors.com/who-we-are |
| hq | yes | BASED IN JACKSON HOLE, WYOMING | https://yellowstonecapitaladvisors.com |
| headcount | **no** | TREVOR ALLEN Managing Director ... SAM SCHWARTZ Director ... Tyler Case Investment Banking Associate | - |
| sectors | yes | specialists in Mergers & Acquisitions who have succeeded as industry executives and operators within the Customer Experience, Business Process Outsourcing, and  | https://yellowstonecapitaladvisors.com |

   - raw Tavily responses: `tavily/0004-search.json`

2. `qualify_firm` Jackson Hole Advisors (jacksonholeadvisors.com) → **review**: type:other_or_unclear · 35.0 s
   - classifier: 2,835 in / 1,702 out tokens, 28.9 s
   - pages read from the firm's site: 1

Classified as firm_type: other_or_unclear, hq_city: Grover, hq_state: WY.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | **no** | CAPITAL MARKET ADVISORY SERVICE  The most comprehensive stock management program available including capital market strategies | - |
| firm_type | yes | Our mission is to assist public companies in understanding the market and those market specific conditions that affect value and provide the direction and suppo | https://jacksonholeadvisors.com |
| hq | yes | 700 Private Treaty Lane  P.O. Box 38  Grover, WY  83122 | https://jacksonholeadvisors.com |
| sectors | yes | Our understanding of the needs of pubicly traded companies and our depth and understanding of the markets allows us to excel in what we do. | https://jacksonholeadvisors.com |

   - raw Tavily responses: `tavily/0003-search.json`, `tavily/0005-extract.json`

_After this turn: qualified 1/2; checked and not returned 1; searches left 13; page reads left 12; qualify calls left 13; tool calls left 36._

### Turn 3 · at 70.0 s · 2,783 in / 217 out tokens · 6.8 s

> Yellowstone Capital Advisors qualified (1/2). Jackson Hole Advisors was unclear, so I'll check Alpina Capital (Jackson Hole mention) and search for more Wyoming capital/restructuring advisory firms.

1. `web_search` "capital advisory firm based in Wyoming "headquartered" investment banking small firm" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] CANNELL CAPITAL LLC - Investment Advisor Firm in Alta, Wyoming
    https://www.retirementplanning.net/retirement-planners/wyoming/alta/cannell-capital-llc/2007499
    Title: CANNELL CAPITAL LLC - Investment Advisor Firm in Alta, Wyoming LogoDirectory of Professional Retirement Planners. Home > Retirement Planners > wyoming > alta > CANNELL CAPITAL LLC. # CANNELL CAPITAL LLC. **CANNELL CAPITAL LLC,** formally registered with the SEC as **CANNELL CAPITAL LLC.** The
[1] Investment Banking (Service Type: Private Capital Advisory) - Reviews 2026 | BankerAdvisor
    https://bankeradvisor.com/investment-banking/private-financing/page-21
    Intellective is a boutique investment banking firm, headquartered in Dallas, Texas, which offers business advisory, merger & acquisition advisory and fundraising services for the middle market. At Intellective we focus on specific client-centric engagements such as raising capital, transaction struc
[2] CoView Capital | Investment Banking and Advisory Firm News - CoView Capital | Investment Banking and Advisory Firm
    https://coviewcapital.com/news
    Robert Beckman, Founder and Managing Partner of TCG added, “We are enthusiastic about our new alliance with CoView as it enables both organizations the ability to provide managements of healthcare companies with access to a broader range of services, particularly in obtaining capital to finance the 
[3] Investment Banking (Service Type: M & A Advisory) - Reviews 2026 | BankerAdvisor
    https://bankeradvisor.com/investment-banking/merger-advisory/page-21
    Elmcore Securities Elmcore Group is a private investment firm headquartered in Chicago, Illinois founded in 2011. Elmcore Securities provides investment banking and advisory services to clients and portfolio investments including mergers and acquisitions advisory services, debt and equity capital ra
[4] CoView Capital | Investment Banking and Advisory Firm CoView Capital, Inc. | Investment Banking and Advisory Firm
    https://www.coviewcap.com
    Title: CoView Capital | Investment Banking and Advisory Firm CoView Capital, Inc. | Investment Banking and Advisory Firm # Welcome to CoView Capital. CoView Capital, Inc. is a leading New York based, FINRA registered investment banking and advisory firm. We were founded in 1993 by senior professiona
[5] PWL Capital acquires N.S.-based independent advisory firm - Investment Executive
    https://www.investmentexecutive.com/news/industry-news/pwl-capital-acquires-n-s-based-independent-advisory-firm
    EB Wealth is led by Trevor Daigle and Brett Watt. The independent wealth management firm was founded in 2019. Daigle said in the release that joining PWL allows EB Wealth to stay true to its philosophy that financial planning should be “personal and principled,” while “gaining the tools, research, a
[6] Investment Banking Veterans Launch Los Angeles-based Advisory Firm: Intrepid Investment Bankers LLC
    https://www.prnewswire.com/news-releases/investment-banking-vete
... (829 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0007-search.json`

2. `qualify_firm` Alpina Capital (alpinacapital.com) → **review**: hq_unverified · 24.2 s
   - classifier: 4,847 in / 1,159 out tokens, 22.4 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Alpina Capital is an investment banking firm offering customized approaches to achieving value. We specialize in mergers, acquisitions, private placements of eq | https://www.alpinacapital.com |
| firm_type | yes | ### Specialized Investment Banking Services | https://www.alpinacapital.com/services |
| sectors | yes | for both domestic and international companies in the telecommunications markets | https://www.alpinacapital.com |
| sectors | **no** | # Telecom ... # Wireless Spectrum ... # Tower Infrastructure ... # Fiber | - |

   - raw Tavily responses: `tavily/0006-search.json`

_After this turn: qualified 1/2; checked and not returned 2; searches left 12; page reads left 12; qualify calls left 12; tool calls left 34._

### Turn 4 · at 104.3 s · 3,851 in / 96 out tokens · 10.1 s

> Alpina Capital is unverified on HQ; the general search missed. I'll read Alpina's Who We Are page for HQ details and search a Wyoming-specific directory of M&A firms.

1. `read_page` https://www.alpinacapital.com/about → error: ValueError: could not read the page: 404 page not found · 0.7 s
   - raw Tavily responses: `tavily/0008-extract.json`

2. `web_search` "Wyoming-based boutique investment bank "Cheyenne" OR "Cody" OR "Sheridan" mergers acquisitions advisory firm" → 8 results · 3.3 s

<details><summary>Results</summary>

```text
[0] M&A Advisor: Definitive 2026 Guide for LMM Sellers | CT Acquisitions
    https://ctacquisitions.com/m-and-a-advisory
    | Middle market | $5M to $50M | $50M to $500M | Middle-market bank (Piper Sandler, William Blair, Baird) | PE platform, strategic | 7x to 12x EBITDA | | Upper middle market | $50M to $100M | $500M to $1B | Elite boutique (Houlihan Lokey, Lincoln, Lazard MM) | Large PE, public strategics | 10x to 15x
[1] Paul Smith - M&A | Project Finance | Investing | C-Suite | Advisory
    https://www.linkedin.com/in/psmith2301
    # Paul Smith [...] Languages: English (Native or bilingual proficiency), Spanish (Professional working proficiency), Portuguese (Native or bilingual proficiency), English (Native or bilingual proficiency), Portuguese (Native or bilingual proficiency), Spanish (Professional working proficiency) [...]
[2] M&A & Business Sale Guides: Owner-Focused Resources from CT Acquisitions
    https://ctacquisitions.com/guides
    31 CFR 850 effective Jan 2 2025. MineOne Wyoming AFB = FIRST EVER real-property divestment (NOT ‘Bagdad Capital’). T-Mobile $60M penalty 2024 (NOT Sprint). BIOTECH NOT in 850 (BIOSECURE Act Dec 18 2025). TikTok USDS closed Jan 22 2026 (Oracle+SilverLake+MGX 15% each = 80.1% US). Suirui-Jupiter Feb 9
[3] Meet the Judges Handling Thousands of Tariff Refund Suits
    https://assets.alm.com/c0/fe/a802525a411a928c8d6cafea701d/nylj030426a.pdf
    Epstein said that the firm has made and added more partners to the mergers and acquisitions and private equity team than it has lost. He said competition for strong talent remains robust, and the firm is itself in talks with more potential laterals for the mergers and acquisitions and private equity
[4] AMERICAN ELECTRIC POWER CO INC (Form: 10-K, Received: 02/12/2026 10:14:40)
    https://content.edgar-online.com/ExternalLink/EDGAR/0000004904-26-000013.html?hash=c1d1b2b22102695e3c18d4ceffcc391bec37a47b42609a2f1355900bab0de156&dest=aep-20251231_htm
    4(e)1Distribution Agreement, dated November 25, 2025, among AEP and Barclays Capital Inc., BofA Securities, Inc., Citigroup Global Markets Inc., J.P. Morgan Securities LLC, Mizuho Securities USA LLC, MUFG Securities Americas Inc., Scotia Capital (USA) Inc., Wells Fargo Securities LLC, Barclays Bank 
[5] Form 10-K for Dorchester Minerals LP filed 02/24/2026
    https://www.dmlp.net/static-files/a4cbd05f-7d84-4ff2-850b-f2c4158b07e4
    mergers, acquisitions or dispositions, investigation and assessment of cybersecurity incidents or new commercial developments) may be pending and not be publicly disclosed. While such material nonpublic information is pending, the Partnership may impose special blackout periods during which Covered 
[6] Class Notes | The Scranton Journal
    https://journal.scranton.edu/class-notes.shtml
    CLASS OF ’80 In September of 2018, Al Russo, CPA (80) and Tom Schaible, CPA (80) marked the 30th anniversary of their business partnership (and 42 years of friendship!) with a trip to Tuscany and the
... (483 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0009-search.json`

_After this turn: qualified 1/2; checked and not returned 2; searches left 11; page reads left 11; qualify calls left 12; tool calls left 32._

### Turn 5 · at 113.3 s · 5,001 in / 76 out tokens · 5.7 s

> The page read failed and that search was unproductive. I'll try alternate Alpina URLs and a LinkedIn search for Wyoming-based M&A advisors.

1. `read_page` https://www.alpinacapital.com/team → 5,849 characters (model saw 5,849), stored as `pages/2902dd6ffef0.txt` · 1.0 s

<details><summary>Page text the model saw</summary>

```text
![Investment Banking Firm for the Telecom Industry | Alpina Capital](//images.squarespace-cdn.com/content/v1/612022df0bb4677a4e88e246/75c24929-7020-4963-8533-a1ed78fb3714/Alpina+Capital+Logo+Navy.png)
![Investment Banking Firm for the Telecom Industry | Alpina Capital](//images.squarespace-cdn.com/content/v1/612022df0bb4677a4e88e246/75c24929-7020-4963-8533-a1ed78fb3714/Alpina+Capital+Logo+Navy.png)

### An Experienced, Trusted, and Proven Team

Having previously founded, managed and owned companies in the financial, energy, media and communications sectors, we provide knowledgeable and creative solutions along with an exceptional transaction closure rate. Our team brings strong insight and fundamental skills to the telecom industry, capitalizing on opportunities, risks and weaknesses in the market. The combination of industry knowledge and execution strength provides our clients with a proven and committed partner in the growth and support of their businesses.  
  
Our accomplished team of professionals assists clients with a range of services centered on the telecommunications industry.

Every assignment receives the active involvement, unparalleled expertise, and unwavering integrity of our senior partners. By consistently demonstrating an expert ability to craft effective and comprehensive solutions to complex business problems, Alpina builds client trust, maintains confidentiality and achieves value.  
  
With experience that includes working with some of the world’s most respected financial and multi-national companies, the team at Alpina Capital provides clients with an in-depth level of operational understanding and integrity in the financial advisory industry. This awareness equips us with an exclusive level of insight into the needs of each client, achieving extensive value throughout the deal process.

# Scott Soden

Managing Principal
  
  
Mobile: [phone]
  
[[email]](mailto:[email])
  
  
Mr. Soden has more than 35 years of financial and deal-making exp
... (3,849 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0010-extract.json`

2. `web_search` ""Jackson, Wyoming" investment banking firm M&A advisor site:linkedin.com/company" → 8 results · 1.3 s

<details><summary>Results</summary>

```text
[0] Yellowstone Capital Advisors - LinkedIn
    https://www.linkedin.com/company/yellowstone-capital-advisors
    LinkedIn: · 314 followers Industry: Investment Banking Type: Privately Held Headquarters: Jackson, Wyoming, United States [...] Description: Helping BPO and CX companies strategize, prepare, and execute Buy-Side and Sell-Side M&A transactions by using our extensive industry experience and connection
[1] Wharton Gladden & Company - Higher Standards. Better Relationships.
    https://www.linkedin.com/company/wharton-gladden-&-company
    North Carolina); Investment Boutique (Business Consulting and Services): (Asuncion, Capital); Boutique Investment (Investment Management): (N/A); Yellowstone Capital Advisors (Investment Banking): (Jackson, Wyoming); GenCrest Capital Partners (Investment Management): (Greensboro, NC) [...] with disc
[2] Rockingstone Advisors | LinkedIn
    https://www.linkedin.com/company/rockingstone-advisors
    Description: Rockingstone Advisors LLC is a Registered Investment Advisor. We provide sophisticated, multi-asset investment solutions to individuals, families and small institutions. The firm's Corporate Advisory business provides investment banking services (M&A advisory, capital structure analysis
[3] JAM Capital Partners - LinkedIn
    https://ae.linkedin.com/company/jam-capital-partners
    ## Products and services Keywords: finance, financial advisory, private equity, strategic advisory, capital raising, investment banking, corporate finance, capital markets, m&a advisory, private capital, strategic consulting, asset management [...] Description: JAM Capital Partners is a global and i
[4] Compass Advisors | LinkedIn
    https://il.linkedin.com/company/compass-advisors
    ## Products and services Keywords: consulting, business sales, mergers, acquisitions, valuations, exit planning, m&a advisor, business intermediary, outdoor industry, sporting goods industry, mergers and acquisitions advisory, personal liquidity [...] # Compass Advisors Description: Compass Advisors
[5] Hillandale Advisors - LinkedIn
    https://www.linkedin.com/company/hillandale-advisors
    ## Products and services Keywords: financial services, m&a advisory, deal origination, family office, merchant bank, business valuation [...] Description: 🏙️Helping Owners Scale & Exit 🏙️ Top Advisory Firm in Southeast by Axial. Owner of 7 Businesses & Founder of Private Business Roundtable. We inve
[6] Axcel - LinkedIn
    https://www.linkedin.com/company/axcelcp
    Description: Axcel combines the power of a traditional investment bank with deep experience in emerging consumer and a culture steeped in startups and venture. We've spent the last decade at the forefront of emerging consumer working alongside founders and investors to navigate M&A, capital raising,
[7] Callisto Partners - LinkedIn
    https://www.linkedin.com/company/callisto-partners
    Description: Callisto Partners is a successful boutique investment bank serving emerging growth 
... (204 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0011-search.json`

_After this turn: qualified 1/2; checked and not returned 2; searches left 10; page reads left 10; qualify calls left 12; tool calls left 30._

### Turn 6 · at 119.5 s · 7,267 in / 89 out tokens · 4.9 s

> Alpina's site shows no WY HQ. I'll qualify Rockingstone Advisors (M&A + corporate advisory, possibly Wyoming) and search a press-release database for Wyoming-based financial advisors.

1. `web_search` ""financial advisor" press release Wyoming-based firm merger acquired "based in Jackson" OR "headquartered in Jackson"" → 8 results · 5.0 s

<details><summary>Results</summary>

```text
[0] BEDDOW CAPITAL MANAGEMENT INC - Financial Advisor in Wyoming, Jackson | WiserAdvisor
    https://www.wiseradvisor.com/financial-advisors/wyoming/jackson/beddow-capital-management-inc/2002160
    Title: BEDDOW CAPITAL MANAGEMENT INC - Financial Advisor in Wyoming, Jackson | WiserAdvisor Are you a financial advisor? # BEDDOW CAPITAL MANAGEMENT INC. Tel: [phone] 199 East Pearl Avenue Suite 102 Jackson, Wyoming 83001. BEDDOW CAPITAL MANAGEMENT INC is a Jackson, Wyoming based financial advi
[1] GREYBULL ADVISORS, LLC - Financial Advisor in Wyoming, Jackson | WiserAdvisor
    https://www.wiseradvisor.com/financial-advisors/wyoming/jackson/greybull-advisors-llc/2013737
    Title: GREYBULL ADVISORS, LLC - Financial Advisor in Wyoming, Jackson | WiserAdvisor Are you a financial advisor? # GREYBULL ADVISORS, LLC. Tel: [phone] 1115 Maple Way Suite B Jackson, Wyoming 83011. GREYBULL ADVISORS, LLC is a Jackson, Wyoming based financial advisory firm with nearly $263,2
[2] INCOME FOCUS PORTFOLIO MANAGEMENT - Investment Advisor Firm in Jackson, Wyoming
    https://www.retirementplanning.net/retirement-planners/wyoming/jackson/income-focus-portfolio-management/2008427
    Title: INCOME FOCUS PORTFOLIO MANAGEMENT - Investment Advisor Firm in Jackson, Wyoming # INCOME FOCUS PORTFOLIO MANAGEMENT. **INCOME FOCUS PORTFOLIO MANAGEMENT,** formally registered with the SEC as **INCOME FOCUS PORTFOLIO MANAGEMENT.** The firm was established in **10/09/2012**. They have over 1 o
[3] GREYBULL ADVISORS, LLC - Investment Advisor Firm in Jackson, Wyoming
    https://www.retirementplanning.net/retirement-planners/wyoming/jackson/greybull-advisors-llc/2013737
    Title: GREYBULL ADVISORS, LLC - Investment Advisor Firm in Jackson, Wyoming # GREYBULL ADVISORS, LLC. **GREYBULL ADVISORS, LLC,** formally registered with the SEC as **GREYBULL ADVISORS, LLC.** The firm was established in **05/02/2022**. They have over 1 offices throughout the country. **GREYBULL AD
[4] Grasshopper Escapement - Financial Advisory Firm in Jackson, WY | Indyfin
    https://indyfin.com/financial-advisor-firm/wyoming/jackson/grasshopper-escapement-162089
    Title: Grasshopper Escapement - Financial Advisory Firm in Jackson, WY | Indyfin 3. Select the Advisor That is Right For You. Your Information is Safe and Secure. Grasshopper Escapement is a firm with its principal office and place of business in Jackson, WY. Based on the firm's most recently-filed 
[5] Patricia Cook - Financial Advisor in Jackson, WY | Indyfin
    https://indyfin.com/financial-advisor/wyoming/jackson/patricia-cook-5705636
    Title: Patricia Cook - Financial Advisor in Jackson, WY | Indyfin Personalized Advice For Portfolio Size of 100k And Above. 3. Select the Advisor That is Right For You. Your Information is Safe and Secure. Overview of experience, roles, and areas of focus based on public registration information. Pa
[6] Bank of Jackson Hole acquired by Colorado company - Buckrail
    https://buckrail.com/bank-of-jackson-hole-acq
... (860 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0013-search.json`

2. `qualify_firm` Rockingstone Advisors → **rejected**: type:hedge_fund_or_asset_manager · 30.4 s
   - classifier: 1,572 in / 1,417 out tokens, 26.4 s
   - pages read from the firm's site: 6

Classified as firm_type: hedge_fund_or_asset_manager, hq_city: null, hq_state: null.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | As an SEC-registered investment advisor, we provide multi-asset investment strategies to individuals, families and small institutions through separate accounts. | https://rockingstoneadvisors.com |
| sectors | yes | covering IT and Business Services, Transactional Processors, and Information Services | https://rockingstoneadvisors.com/about-us |

   - raw Tavily responses: `tavily/0012-search.json`, `tavily/0014-search.json`

_After this turn: qualified 1/2; checked and not returned 3; searches left 9; page reads left 10; qualify calls left 11; tool calls left 28._

### Turn 7 · at 165.8 s · 8,511 in / 467 out tokens · 15.9 s

> Rockingstone was rejected. Next I'll qualify Tidal Partners (Jackson Hole ties) and search for investment banks in other Wyoming towns.

1. `web_search` ""Sheridan, Wyoming" OR "Cody, Wyoming" OR "Gillette, Wyoming" investment banking M&A advisory firm" → 8 results · 1.5 s

<details><summary>Results</summary>

```text
[0] CT Acquisitions M&A Advisory & Services
    https://auxocapitaladvisors.com/directory/ct-acquisitions
    CT Acquisitions is the public-facing name of CT Strategic Partners LLC, which identifies itself as a buy-side M&A firm based in Sheridan, Wyoming. The official About page identifies Christoph Totter as founder. The firm states that it connects founder-owned businesses with private equity firms, fami
[1] Savile Capital Group LLC to Acquire Farmers State Bankshares, Inc.
    https://www.businesswire.com/news/home/20230802271315/en/Savile-Capital-Group-LLC-to-Acquire-Farmers-State-Bankshares-Inc.
    Savile Capital Group LLC, headquartered in Sheridan, Wyoming, provides wealth management, risk management, and financial advisory services (307
[2] OPC Capital Partners - LinkedIn
    https://www.linkedin.com/company/opc-capital-partners
    LinkedIn: · 1,770 followers Industry: Financial Services Type: Privately Held Headquarters: Sheridan, Wyoming, United States Social Profiles: [...] Description: OPC Capital Partners is a global corporate finance and M&A advisory platform helping companies acquire, fund, scale, and exit. We combine i
[3] Q4 2025 Wyoming M&A Investment Banking Trends | Strategic ...
    https://www.williamandwall.com/wyoming/q4-2025-wyoming-ma-insights
    Explore William & Wall's Q4 2025 Wyoming M&A Insights, highlighting transaction activity across energy, industrial services, agriculture, and financial
[4] Transactions - Evercore
    https://www.evercore.com/our-transactions
    | April 2, 2020 | Closed | Advised NES Financial on its sale to JTC | ~$116 | | March 27, 2020 | Closed | Advised GreyCastle Holdings on its sale to Monument Re | NA | | March 24, 2020 | Closed | Advised Sheridan Holding Company I on its comprehensive financial restructuring | $615 | | March 23, 202
[5] Post Oak Group
    https://www.postoakgroup.co
    ## Our Services The Post Oak Group offers a comprehensive suite of advisory and research services across mergers and acquisitions, capital markets, wealth advisory, and institutional research. We combine deep industry insight, rigorous analysis, and disciplined execution to support companies, invest
[6] Vortex Capital
    https://www.vortexcapital.io
    We provide comprehensive advisory services across mergers, acquisitions, and divestitures, helping clients navigate complex transactions with precision and clarity. Our team delivers end-to-end support throughout the process, from opportunity identification and valuation to structuring, negotiation,
[7] D.A. Davidson | The Strength of Advice
    https://www.dadavidson.com
    Fixed Income Banking & Public Finance Bringing decades of deep and proven experience across diverse public finance sectors. Join Our Team We have access to resources clients expect, delivered through a firm that truly puts clients first. Davidson Investment Advisors Our research-based approach adds
```

</details>

   - raw Tavily responses: `tavily/0016-search.json`

2. `qualify_firm` Tidal Partners (tidalpartners.com) → **rejected**: outside_criteria:state:CA · 37.6 s
   - classifier: 3,232 in / 1,680 out tokens, 35.8 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Palo Alto, hq_state: CA.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Tidal Partners is a next-generation M&A strategic advisory boutique driving long-term value creation for its clients against the backdrop of accelerating digita | https://www.tidalpartners.com/rajeev-singh-molares-joins-tidal-partners |
| firm_type | yes | Tidal Partners LLC, member FINRA / SIPC | https://www.tidalpartners.com/team/matt-stoner |
| hq | yes | PALO ALTO, Calif.--(BUSINESS WIRE)--Tidal Partners co-founders David Handler and David Neequaye are pleased to announce | https://www.tidalpartners.com/category/press-release |
| sectors | yes | start a firm focused on advising technology companies on mergers and acquisitions | https://www.tidalpartners.com/category/press-release |

   - raw Tavily responses: `tavily/0015-search.json`

_After this turn: qualified 1/2; checked and not returned 4; searches left 8; page reads left 10; qualify calls left 10; tool calls left 26._

### Turn 8 · at 211.7 s · 9,390 in / 119 out tokens · 8.2 s

> Two new Sheridan, WY candidates surfaced: OPC Capital Partners and CT Acquisitions. I'll qualify both now.

1. `qualify_firm` OPC Capital Partners (linkedin.com/company/opc-capital-partners) → refused: that domain is a directory, news or data site, not a firm's own website · 0.0 s

2. `qualify_firm` CT Acquisitions → **unresolved**: could not find the firm's own website · 17.4 s
   - resolve_domain: 598 in / 545 out tokens, 16.1 s
   - raw Tavily responses: `tavily/0017-search.json`

_After this turn: qualified 1/2; checked and not returned 5; searches left 8; page reads left 10; qualify calls left 8; tool calls left 24._

### Turn 9 · at 239.3 s · 9,612 in / 142 out tokens · 10.2 s

> Both need proper domains. I'll retry with their likely own websites.

1. `qualify_firm` CT Acquisitions (ctacquisitions.com) → refused: that domain is a directory, news or data site, not a firm's own website · 0.0 s

2. `qualify_firm` OPC Capital Partners (opccapitalpartners.com) → **qualified** · 39.3 s
   - classifier: 4,010 in / 2,068 out tokens, 37.3 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Sheridan, hq_state: WY.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | OPC CAPITAL PARTNERS IS A BUY-SIDE ADVISORY AND ACQUISITION FIRM WITH A TRACK RECORD OF 100+ BUSINESSES, IN 32 DIFFERENT INDUSTRIES AND 12 DIFFERENT COUNTRIES. | https://opccapitalpartners.com/about-us2 |
| firm_type | yes | OPC Capital Partners is a purely buy-side focused advisory and investment firm that deploys its resources into buy & build strategies with ambitious entrepreneu | https://opccapitalpartners.com/about-us2 |
| hq | yes | USA – 1309 Coffeen Avenue, STE 1200, Sheridan, WY82801. USA. | https://opccapitalpartners.com/goranpregelj-our-people |
| sectors | yes | As an industry agnostic company, over the last 14 years we have invested across 32 different industries | https://opccapitalpartners.com/our-business |

   - raw Tavily responses: `tavily/0018-search.json`

_After this turn: qualified 2/2; checked and not returned 5; searches left 8; page reads left 10; qualify calls left 6; tool calls left 22._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 439 | 305 | 9.1 s |
| act | 9 | 0 | 49,885 | 1,499 | 77.3 s |
| classify_firm | 6 | 0 | 19,617 | 9,052 | 169.8 s |
| resolve_domain | 1 | 0 | 598 | 545 | 16.1 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 7 | 0 | 18.7 s |
| qualify_firm | 9 | 0 | 204.3 s |
| read_page | 2 | 1 | 1.7 s |

Totals: 278.6 s; 70,539 input and 11,401 output tokens; 0 model calls without token counts; about 18 Tavily credits.
