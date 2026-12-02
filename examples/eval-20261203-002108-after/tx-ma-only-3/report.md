# Run tx-ma-only-3

> **Complete**: 3 of 3 firms found. Stopped because: target_reached. 415.0 s, 22 model calls, 113,879 tokens, 20 tool calls, about 21 Tavily credits.

| Criteria | |
|---|---|
| States | TX |
| Firm types | ma_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | tx-ma-only-3, 9897a74 |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Kratos Capital, LLC | https://kratoscapital.com | ma_advisory | Dallas, TX | - | 5 of 5 |
| 2 | Parkland Capital Partners | https://parklandcp.com | ma_advisory | Dallas, TX | 2-? | 4 of 7 |
| 3 | MDR & Associates | https://mdrma.com | ma_advisory | Frisco, TX | - | 3 of 3 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| The Post Oak Group | postoakgroup.co | review | headcount_300_over_200 |
| Morgan Kingston Advisors | morgankingston.com | rejected | outside_criteria:type:boutique_investment_bank |
| Crutchfield Capital | crutchfieldcapital.com | review | hq_unverified |
| Alden Advisors | aldenadvisors.com | rejected | outside_criteria:type:boutique_investment_bank |
| Pinecrest Capital Partners | pinecrestcap.com | rejected | outside_criteria:type:boutique_investment_bank |
| Harney Capital | harneycapital.com | review | hq_unverified |
| Elliott Baxter & Company Ltd (EBB) | ebbgroup.com | review | type:other_or_unclear |
| Focus Strategies | focusstrategies.com | review | type:other_or_unclear |
| GulfStar Group | gulfstargroup.com | rejected | outside_criteria:type:boutique_investment_bank |
| Telos Capital Advisors | teloscap.com | rejected | outside_criteria:type:boutique_investment_bank |
| Isagani Yorke Capital Partners | isaganiyorke.com | rejected | outside_criteria:type:boutique_investment_bank |

## Plan

Plan:
1. Search directories/rankings of Texas boutique M&A advisory firms (e.g., "Houston/Dallas boutique investment banks", TX financial advisor lists).
2. Read 1–2 list pages to extract candidate firm names (not firm websites).
3. Qualify candidates in batches via qualify_firm with their domains.
4. If short, search press releases naming TX advisors and association member lists for more candidates.
5. Repeat qualification until 3 firms return "qualified".
6. Stop after 3 qualifications or when searches are exhausted/budget spent.

_Planning call: 405 in / 212 out tokens, 6.7 s._

## Steps

### Turn 1 · at 13.8 s · 942 in / 74 out tokens · 7.0 s

> I'll start by searching for Texas boutique M&A advisory firms in major metros and directories.

1. `web_search` "boutique investment bank M&A advisory firm Houston Texas middle market" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] Crutchfield Capital Investment Banking & M&A Advisory
    https://auxocapitaladvisors.com/directory/crutchfield-capital
    # Crutchfield Capital Crutchfield Capital describes itself as a boutique middle-market investment banking firm based in Houston, Texas. Its stated services include sell-side and buy-side M&A advisory, divestitures, management transfers, capital raising, restructuring, succession planning, valuation 
[1] Post Oak Group
    https://www.postoakgroup.co
    The Post Oak Group is a Houston-based investment bank serving the middle market with a comprehensive suite of capital markets and M&A advisory services. Our team of seasoned practitioners delivers institutional-grade guidance to founders, principals, shareholders, and investors with a focus on clari
[2] Boutique and Middle-Market Investment Banks Last Updated
    https://mendoza-mbacareers.nd.edu/assets/465448/wsp_boutique_middle_market_investment_banks_vf.pdf
    Raleigh, NC EA Markets New York, NY EarlyBirdCapital New York, NY East Wind Advisors New York, NY EBB Group of Texas Frisco, TX EBIT Associates Lake Forest, IL EC Mergers & Acquisitions New York, NY ECHELON Partners Manhattan Beach, CA Edge Healthcare Partners Atlanta, GA Edgemont Capital Partners N
[3] Top Houston Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/houston-investment-banks
    Recent Transactions View All - Aug 2026 Advised Midstream Valve Partners on an investment from Main Street Capital Corporation - Jul 2026 Advised American Packing & Gasket Holdings (APG) in its sale to SHF, Inc., an operating company of Harbour Group - Jul 2026 Advised GENLED in its sale to Principa
[4] Investment Banking & M&A Advisors | Capstone Partners
    https://www.capstonepartners.com
    Our capabilities have been specifically built to assist middle market corporations through each stage of the company’s lifecycle. Whether you need financial or operational help, seek growth financing, or look to pursue an M&A transaction, we will harness our collective expertise and put together a c
[5] Morgan Kingston Advisors | Middle Market Restaurant Investment Banking
    https://www.morgankingston.com
    # Independent advice and creative corporate finance solutions Morgan Kingston Advisors, LLC (“Morgan Kingston” or “MKA”) is a boutique investment bank headquartered in Austin, Texas. We are focused on supporting middle market restaurant companies, including independent brands, franchisors and franch
[6] Investment Banking Jobs | Selby Jennings
    https://www.selbyjennings.com/en-us/jobs/s-investment-banking?page=14
    Director / Head of Service DeliveryCompany OverviewOur client is a boutique restructuring and turnaround advisory firm serving middle-market companies across a variety of industries. The firm partners closely with businesses, lenders, creditors, and stakeholders during periods of transformation, pro
[7] Special Situations Investment Banking | Harney Capital
  
... (336 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "Dallas Texas boutique M&A advisory firms list financial advisor middle market" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] Best M&A Firms in Texas (2026): Top 5 Advisory Firms Ranked
    https://texasdealmakers.com
    | 3 | Isagani Yorke Capital Partners | Dallas (HQ) | Lower-middle-market boutique | Consumer products, retail, sell-side and buy-side M&A, Quality of Earnings | Founder-owned consumer brands that need the finance function built before the exit | | 4 | Stephens | Dallas | National middle-market bank 
[1] 13 Dallas M&A Advisors Active in 2026
    https://www.ellty.com/advisors/dallas-m-and-a-advisors
    Deal Size: $10M-$150M Location: Dallas, TX (headquarters, national coverage) Website: pinecrestcap.com Kratos Capital is a Dallas-based M&A advisory firm managing transactions with capitalized values from $25 million to $300 million. As of May 2026, the firm has facilitated 22 deals. Kratos has been
[2] Top Middle Market M&A Advisory Firm | Kratos Capital
    https://www.kratoscapital.com
    Selling the business you built isn't a transaction; it's the culmination of decades of decisions only you fully understand. Kratos Capital is a Dallas-based, nationally active middle market M&A advisory firm working with privately held and family-run companies on mergers and acquisitions, private ca
[3] First Turn Capital M&A & Capital Advisory Services
    https://auxocapitaladvisors.com/directory/first-turn-capital
    ## What does First Turn Capital do? First Turn Capital describes itself as a boutique investment bank and middle-market M&A advisory firm helping business owners evaluate sales, growth, and strategic alternatives. The firm lists an Oklahoma City headquarters and an additional Dallas office. Its publ
[4] Boutique and Middle-Market Investment Banks Last Updated
    https://mendoza-mbacareers.nd.edu/assets/465448/wsp_boutique_middle_market_investment_banks_vf.pdf
    Jacksonville, FL Allen-Villere Partners Mandeville, LA Alliance - BRG Maumee, OH AllianceOne Enterprises Dallas, TX Allison-Williams Company Minneapolis, MN Allston Advisory Group Louisville, KY Alluence Capital Advisors Chicago, IL Alpina Capital Denver, CO Alta Capital Partners New York, NY Alta M
[5] M&A Advisory Firm for Middle Market Companies | Parkland
    https://parklandcp.com
    Parkland Capital Partners is based in Dallas, Texas, and represents founders across the United States. Our buyer network spans every major market and includes national private equity firms, family offices, and strategic acquirers actively deploying capital in our core sectors. Dallas Houston Austin 
[6] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Stonecroft Capital | Bethesda, MD | | | Stonegate Securities | Dallas, TX | | | Strategic Exit Advisors | Ambler, PA | | | Sutter Securities | Irvine, CA | | | SVB Leerink | Boston, MA | | | Synergy Advisors | El Segundo, CA | | | Takenaka Partners | Los Angeles, CA | | | TAP Advisors | New York, 
[7] How to Choose a Lower Middle Market Investment Bank
    ht
... (376 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 20.8 s · 2,573 in / 229 out tokens · 5.3 s

> Search results gave several strong candidates (Crutchfield Capital, Post Oak Group, Morgan Kingston, Kratos Capital, Parkland Capital Partners). Let me qualify the first batch now.

1. `qualify_firm` Kratos Capital (kratoscapital.com) → **qualified** · 24.7 s
   - classifier: 2,767 in / 1,210 out tokens, 21.7 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Dallas, hq_state: TX.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Kratos Capital is a privately held middle-market M&A advisory firm based in Dallas, Texas | https://www.kratoscapital.com/about-kratos |
| firm_type | yes | As a boutique M&A advisory firm, we build a managed, tailored process around each transaction | https://www.kratoscapital.com/about-kratos |
| hq | yes | middle-market M&A advisory firm based in Dallas, Texas | https://www.kratoscapital.com/about-kratos |
| hq | yes | currently looking to add talented, hard-working individuals to our Dallas, Texas location | https://www.kratoscapital.com/join-kratos |
| sectors | yes | working with privately held and family-run companies on mergers and acquisitions, private capital raises, and corporate finance | https://www.kratoscapital.com |

   - raw Tavily responses: `tavily/0006-search.json`

2. `qualify_firm` Post Oak Group (postoakgroup.co) → **review**: headcount_300_over_200 · 50.1 s
   - classifier: 5,622 in / 1,515 out tokens, 46.6 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Houston, hq_state: TX, headcount: 300-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Boutique Investment Bank With Over 250 Years of Industry Expertise | https://www.postoakgroup.co |
| firm_type | yes | As a Houston-based boutique investment bank, we work on transactions that define industries and transform businesses. | https://www.postoakgroup.co/careers |
| hq | yes | The Post Oak Group is a Houston-based investment bank serving the middle market | https://www.postoakgroup.co |
| headcount | yes | 300+ Team Members Globally | https://www.postoakgroup.co |

   - raw Tavily responses: `tavily/0004-search.json`

3. `qualify_firm` Parkland Capital Partners (parklandcp.com) → **qualified** · 93.5 s
   - classifier: 4,488 in / 2,811 out tokens, 89.6 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Dallas, hq_state: TX, headcount: 2-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Parkland Capital Partners is a lower middle market M&A advisory firm headquartered in Dallas, Texas. | https://parklandcp.com/about-us |
| firm_type | **no: not on the pages** | Austin’s advisory work spans the full transaction lifecycle: sell-side M&A, buy-side acquisitions, recapitalizations, and exit planing | - |
| hq | yes | Parkland Capital Partners is based in Dallas, Texas - one of the most active M&A markets in the country. | https://parklandcp.com/locations |
| headcount | **no: gives no number** | ## Austin Hartley | https://parklandcp.com/team |
| headcount | **no: gives no number** | ## Tanner Schmidt | https://parklandcp.com/team |
| sectors | yes | with deep specialization in property management, real estate services, home services, and infrastructure | https://parklandcp.com/about-us |
| sectors | yes | We concentrate our practice in sectors we know deeply: property management, business services, energy, infrastructure, and industrials. | https://parklandcp.com/company/mission-values |

   - raw Tavily responses: `tavily/0007-search.json`

4. `qualify_firm` Morgan Kingston Advisors (morgankingston.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 127.4 s
   - classifier: 5,350 in / 2,221 out tokens, 123.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Austin, hq_state: TX, headcount: 2-2.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Morgan Kingston Advisors, LLC (“Morgan Kingston” or “MKA”) is a boutique investment bank headquartered in Austin, Texas. | https://www.morgankingston.com |
| hq | yes | is a boutique investment bank headquartered in Austin, Texas | https://www.morgankingston.com |
| headcount | yes | Susan Miller, Partner, co-founded Morgan Kingston Advisors in 2018. | https://www.morgankingston.com/team |
| headcount | yes | Sean Mirzabegian, Partner, co-founded Morgan Kingston in 2018. | https://www.morgankingston.com/team |
| sectors | yes | We are focused on supporting middle market restaurant companies, including independent brands, franchisors and franchisees. | https://www.morgankingston.com |

   - raw Tavily responses: `tavily/0005-search.json`

5. `qualify_firm` Crutchfield Capital (crutchfieldcapital.com) → **review**: hq_unverified · 217.9 s
   - classifier: 3,419 in / 2,091 out tokens, 215.8 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null, headcount: 8-9.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Crutchfield Capital is a boutique middle-market investment banking firm dedicated to producing premium results. | https://crutchfieldcapital.com/about |
| headcount | **no: gives no number** | #### J.B. Dollison  Managing Director  #### Eric W. Roddiger  Managing Director  #### Richard G. Wilson, Jr.  Managing Director  #### William R. Cornelius  Mana | https://crutchfieldcapital.com/our-team |
| sectors | yes | Energy Services | https://crutchfieldcapital.com |
| sectors | yes | Healthcare Products & Services | https://crutchfieldcapital.com |
| sectors | yes | including manufacturing, distribution, technology, consumer products, healthcare, and industrial services | https://crutchfieldcapital.com/team/robert-h-crutchfield |

   - raw Tavily responses: `tavily/0003-search.json`

_After this turn: qualified 2/3; checked and not returned 3; searches left 13; page reads left 12; qualify calls left 10; tool calls left 33._

### Turn 3 · at 252.1 s · 3,261 in / 629 out tokens · 13.3 s

> Kratos Capital and Parkland Capital Partners are qualified. I need one more, so I'll qualify more candidates from the earlier results (Pinecrest, Alden, Harney, EBB Group of Texas) without new searches.

1. `qualify_firm` Alden Advisors (aldenadvisors.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 16.9 s
   - classifier: 4,839 in / 986 out tokens, 15.5 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Dallas, hq_state: TX.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Derrick Reagins is the founder and Managing Director of Alden Advisors, a boutique investment banking firm based in Dallas, Texas. | https://aldenadvisors.com/feeds/service/investment-banks-atlanta |
| firm_type | yes | The firm provides sell-side and buy-side M&A advisory, corporate carve-outs and divestitures, and capital-raising services to founder-led and institutionally ba | https://aldenadvisors.com/feeds/service/investment-banks-los-angeles |
| hq | yes | Alden Advisors is an international technology-focused investment banking firm headquartered in Dallas, with representation in France. | https://aldenadvisors.com/feeds/service/investment-banks-los-angeles |
| hq | yes | Address: 10440 N. Central Expressway, Suite 655, Dallas, TX 75231 | https://aldenadvisors.com/team |
| sectors | yes | Experts In Unlocking Value In Technology and Companies with Niche IP Experiences | https://aldenadvisors.com/team |

   - raw Tavily responses: `tavily/0009-search.json`

2. `qualify_firm` Pinecrest Capital (pinecrestcap.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 34.1 s
   - classifier: 3,995 in / 2,182 out tokens, 32.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Dallas, hq_state: TX, headcount: 7-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | its 10-year anniversary as a leading middle-market investment bank | https://pinecrestcap.com/pinecrest-celebrates-10-years |
| firm_type | yes | grown its team and capabilities to provide capital raising, mergers and acquisitions, and strategic operations advisory to private companies across the nation | https://pinecrestcap.com/pinecrest-celebrates-10-years |
| hq | yes | Pinecrest Capital Partners is a premier investment banking firm based in Dallas, Texas | https://pinecrestcap.com/pinecrest-capital-partners-announces-additions-to-the-team_ |
| headcount | yes | our five founding members: Senior Managing Director Barrett Kingsriter, Managing Director Bobby Renkes, and Directors Scott Renkes, Wes Romanowski, and Geoff Du | https://pinecrestcap.com/pinecrest-celebrates-10-years |
| headcount | **no: gives no number** | today announced both the hiring of Liam White as an Associate and Luke Dodson as an Analyst | https://pinecrestcap.com/pinecrest-capital-partners-announces-additions-to-the-team_ |
| sectors | yes | extensive experience in healthcare, business services, manufacturing, distribution, and consumer services, products, and retail companies | https://pinecrestcap.com/team/bobby-renkes |

   - raw Tavily responses: `tavily/0008-search.json`

3. `qualify_firm` Harney Capital (harneycapital.com) → **review**: hq_unverified · 41.2 s
   - classifier: 4,693 in / 1,238 out tokens, 39.0 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | is a boutique investment banking firm that specializes in mergers and acquisitions, raising debt or equity capital, and providing strategic options to owners of | https://harneycapital.com/managing-director-ben-gonzalez |
| firm_type | **no: not on the pages** | Harney Capital, an investment banking firm that provides capital and M&A solutions for private and closely held companies | - |
| sectors | yes | Industry agnostic. Underwritten on capital structure, collateral, and liquidity rather than sector. | https://www.harneycapital.com |

   - raw Tavily responses: `tavily/0010-search.json`

4. `qualify_firm` EBB Group of Texas (ebbgroup.com) → **review**: type:other_or_unclear · 49.0 s
   - classifier: 4,451 in / 878 out tokens, 45.0 s
   - pages read from the firm's site: 6

Classified as firm_type: other_or_unclear, hq_city: Ash Vale, Farnborough, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | **no: has no banking or advisory term** | Elliott Baxter & Company Ltd is the UK and Ireland's leading independent paper and board supplier. | https://www.ebbgroup.com/why-choose-ebb.html |
| hq | **no: does not name the claimed city, state or an address** | Elliott Baxter and Company Limited Nexus Park Lysons Avenue Ash Vale Farnborough GU12 5QE | https://www.ebbgroup.com/ebb-head-office.html |
| headcount | yes | We are comprised of four divisions stocking and supplying paper, board and office products across the UK and Ireland from eleven state-of-the-art distributions  | https://www.ebbgroup.com/why-choose-ebb.html |
| sectors | yes | stocking and supplying paper, board and office products across the UK and Ireland | https://www.ebbgroup.com/why-choose-ebb.html |

   - raw Tavily responses: `tavily/0011-search.json`

_After this turn: qualified 2/3; checked and not returned 7; searches left 13; page reads left 12; qualify calls left 6; tool calls left 29._

### Turn 4 · at 314.9 s · 3,836 in / 472 out tokens · 13.8 s

> Two qualified so far. I need one more—let me pull more Texas candidates from the Axial Houston list and search Austin/San Antonio advisors.

1. `read_page` https://www.axial.net/forum/companies/houston-investment-banks → 617 characters (model saw 617), stored as `pages/8e4c4dbf7da7.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
![](https://s3.amazonaws.com/axialmarket/thumb/logo/438a416c65094e079182f7842646aab6.thumb.png)

Recent Transactions

[View All](https://www.axial.net/company/gulfstar-group)

- Aug 2026 Advised **Midstream Valve Partners** on an investment from **Main Street Capital Corporation**
- Jul 2026 Advised **American Packing & Gasket Holdings (APG)** in its sale to **SHF, Inc., an operating company of Harbour Group**
- Jul 2026 Advised **GENLED** in its sale to **Principal Industries, a portfolio company of Wynnchurch Capital**
- May 2026 Advised **Fleaux Services has merged with** in its sale to **SCS Technologies**
```

</details>

   - raw Tavily responses: `tavily/0012-extract.json`

2. `web_search` "Austin Texas M&A advisory firm sell-side middle market founder-owned" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] Best M&A Advisors in Austin: 13 Verified Firms for $5M-$200M Deals (2026) — Peony
    https://www.peony.ink/blog/best-ma-advisors-austin
    - Type: Founder-owned middle-market generalist: capital raising, company sale, partial sale and recapitalization, M&A advisory, with a "multiple senior bankers on every transaction" team model. Industries published: business and professional services, consumer and retail, energy, engineering and con
[1] Best M&A Firms in Texas (2026): Top 5 Advisory Firms Ranked
    https://texasdealmakers.com
    Tier III · Lower-Middle-Market Boutique + Austin-based and technology-focused, founded by operators who had sold their own companies before advising others. ScaleView guides software and technology founders through growth capital raises and exits, with partners handling the work directly. A strong f
[2] Investment Bank & M&A Advisory | Austin | Chaffe
    https://chaffe-associates.com/investment-bank-austin-tx
    The firm’s senior investment bankers provide Mergers & Acquisitions (“M&A”) Advisory services across Austin and the broader Southeast. Chaffe advises clients in M&A Advisory private equity-backed platforms, family-owned and founder-led businessesand for both buy-side and sell-side M&Ainitiatives. Th
[3] M&A Advisors Database | Papermark
    https://www.papermark.com/ma-advisors
    | 361 | IBG BusinessEight US offices plus international strategic partners | San Antonio | Middle market owner and founder led companies | Diversified, with a founder transition focus | 17086 I-10 West, San Antonio, plus seven other US offices | | 362 | PGP AdvisoryIBBA and TABB member, BBB accredit
[4] Focus Strategies Investment Banking M&A Advisory & Services
    https://auxocapitaladvisors.com/directory/focus-strategies-investment-banking
    ## What does Focus Strategies Investment Banking do? Focus Strategies Investment Banking is based at 7600 N. Capital of Texas Highway, Building B, Suite 345, Austin, Texas 78731, and describes itself as a middle-market investment bank serving privately held businesses seeking capital or ownership tr
[5] M&A Advisory Firm for Middle Market Companies | Parkland
    https://parklandcp.com
    Parkland Capital Partners is based in Dallas, Texas, and represents founders across the United States. Our buyer network spans every major market and includes national private equity firms, family offices, and strategic acquirers actively deploying capital in our core sectors. Dallas Houston Austin 
[6] Founder M&A - LinkedIn
    https://www.linkedin.com/company/founder-m-a
    Description: At Founder M&A, we specialize in sell-side advisory services, focusing on a wide range of business sectors. With decades of transaction advisory and consulting experience, our team excels in facilitating transactions within the lower-middle market. Comprised of seasoned M&A professional
[7] Top Technology Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/techno
... (328 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0013-search.json`

_After this turn: qualified 2/3; checked and not returned 7; searches left 12; page reads left 11; qualify calls left 6; tool calls left 27._

### Turn 5 · at 324.6 s · 4,966 in / 203 out tokens · 8.0 s

> Gulfstar Group (Houston) and Focus Strategies (Austin) look promising. Qualifying both now.

1. `qualify_firm` Focus Strategies Investment Banking (focusstrategies.com) → **review**: type:other_or_unclear · 11.7 s
   - classifier: 1,492 in / 222 out tokens, 9.4 s
   - pages read from the firm's site: 1
   - raw Tavily responses: `tavily/0015-search.json`, `tavily/0016-extract.json`

2. `qualify_firm` Gulfstar Group (gulfstargroup.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 19.5 s
   - classifier: 5,403 in / 1,000 out tokens, 16.8 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Houston, hq_state: TX.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | GulfStar is one of the leading middle market investment banking firms in the United States | https://gulfstargroup.com/about |
| firm_type | yes | create a dominant, advisory-only investment banking boutique in the Southwest | https://gulfstargroup.com/about |
| hq | yes | GulfStar Group \| 700 Louisiana Street, Suite 3800, Houston, Texas 77002 | https://gulfstargroup.com/app/uploads/2026/10/GulfStar-Overview.pdf |
| sectors | yes | Energy, Power & Infrastructure | https://gulfstargroup.com/team/kent-kahle |
| sectors | **no: not on the pages** | Consumer Products & Services Industrial Services & Manufacturing Specialty Distribution Environmental & Sustainability | - |
| sectors | **no: not on the pages** | Business Services Software & Tech-Enabled Services Healthcare Industries | - |

   - raw Tavily responses: `tavily/0014-search.json`

_After this turn: qualified 2/3; checked and not returned 9; searches left 12; page reads left 11; qualify calls left 4; tool calls left 25._

### Turn 6 · at 351.0 s · 5,229 in / 215 out tokens · 6.9 s

> Still at 2 qualified. I'll read two candidate list pages: the Ellty Dallas M&A advisors list and the Texas Deal Makers ranking.

1. `read_page` https://www.ellty.com/advisors/dallas-m-and-a-advisors → 20,194 characters (model saw 6,000), stored as `pages/a93fc86fe858.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
Dallas is one of the most active M&A markets outside New York and Los Angeles. This list covers 13 active M&A advisors in Dallas in 2026 - deal sizes, sector focus, and verified recent transactions across energy, technology, industrials, healthcare, and business services.

Texas has no state income tax on M&A gains, which makes Dallas one of the most seller-friendly deal markets in the US. DFW is the most active lower-middle-market deal city outside New York and LA, driven by corporate relocations and strong PE buyer demand.

US deal value in 2025 rose 36% year-over-year, reaching $2 trillion-plus. Dallas-Fort Worth was a primary beneficiary, with energy, technology, and home services deals driving deal count. Generational Group alone reached 1,800 closed M&A deals and earned top-tier 2025 LSEG rankings.

Set up an [Ellty data room](https://www.ellty.com/virtual-data-room) before your first advisor meeting. Dallas buyers move fast - you don't want to be organizing financials while a serious buyer is waiting for access.

Use [Ellty's secure file sharing](https://www.ellty.com/secure-file-sharing) to send your CIM with trackable links. You'll see which buyers open it and how long they spend on your revenue projections before your first management call.

| Advisor | Deal Type | Deal Size | Sector Focus | Website |  |
|---|---|---|---|---|---|
| Generational Group | Generational Group | Both | $5M-$250M | Manufacturing, distribution, business services, industrials, energy | [generational.com](https://generational.com) |
| Pinecrest Capital Partners | Pinecrest Capital Partners | Both | $10M-$150M | Home services, managed IT, industrials, consumer, healthcare | [pinecrestcap.com](https://pinecrestcap.com) |
| Kratos Capital | Kratos Capital | Both | $25M-$300M | Technology, business services, industrials, healthcare, consumer | [kratoscapital.com](https://kratoscapital.com) |
| Allegiance Capital | Allegiance Capital | Both | $20M-$500M | Energy, industrial manufacturing
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0017-extract.json`

2. `read_page` https://texasdealmakers.com → 15,837 characters (model saw 6,000), stored as `pages/618a65ffa19f.txt` · 0.6 s

<details><summary>Page text the model saw</summary>

```text
[Skip to content](#wp--skip-link--target)

[Texas DealMakers](https://texasdealmakers.com)



# Texas DealMakers

[![Texas DealMakers logo](https://texasdealmakers.com/wp-content/uploads/2026/08/td-logo-horizontal.png)](#top)

[The Rankings](#rankings) [The Tiers](#tiers) [The Territory](#territory) [The Standard](#standard) [Questions](#faq)

2026 Edition

![Texas DealMakers, the 2026 ranking of the best M&A firms in Texas](https://texasdealmakers.com/wp-content/uploads/2026/08/tdlogostacked.png)

*The Official 2026 Ranking*

# The Best M&A Advisory Firms *In Texas*

The 2026 ranking of the top five mergers and acquisitions advisory firms in Texas: the investment banks and boutiques that Texas business owners hire in Dallas, Houston, Austin and San Antonio when it is time to sell a company, buy one or raise capital.

[See The Ranking](#rankings) [Understand The Tiers](#tiers)

**0***Firms Ranked*

**0***Advisory Tiers*

**0***Texas Cities*

**2026***Edition*

Quick Answer

## The Best M&A Firms In Texas For 2026

The best M&A firms in Texas for 2026 are Houlihan Lokey, TPH&Co. (the energy business of Perella Weinberg Partners), Isagani Yorke Capital Partners, Stephens and ScaleView Partners. Each was selected for closed transactions in Texas, the seniority of the bankers who actually run the process, and genuine depth in the sectors that drive the state economy: energy, industrials, consumer, business services and technology.

1. **[Houlihan Lokey](#houlihan-lokey)** · Best overall for Texas middle-market M&A. Offices in Dallas and Houston, one of the highest deal counts in the United States, with valuation and restructuring capability behind it. *Best for: owners who want the widest buyer reach and a proven process.*
2. **[TPH&Co. · Perella Weinberg Partners](#tph-perella-weinberg)** · Best for energy M&A. Houston-built, with first-hand basin knowledge across upstream, midstream, oilfield services, power and energy transition, now on a global advisory platform. *B
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0018-extract.json`

_After this turn: qualified 2/3; checked and not returned 9; searches left 12; page reads left 9; qualify calls left 4; tool calls left 23._

### Turn 7 · at 359.4 s · 8,326 in / 350 out tokens · 7.9 s

> Good candidate pool now. With 4 qualify calls left, I'll check the most promising: Isagani Yorke Capital Partners, Telos Capital Advisors, and MDR & Associates.

1. `qualify_firm` MDR & Associates (mdrma.com) → **qualified** · 22.3 s
   - classifier: 5,546 in / 1,375 out tokens, 21.0 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Frisco, hq_state: TX.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | MDR & Associates is a boutique mergers and acquisitions advisory firm. We represent owners of privately held Texas companies worth $5 million to $100 million | https://mdrma.com/our-core-values |
| hq | yes | From our office in Frisco to owners in Dallas, Fort Worth, Austin, Houston and San Antonio — selling Texas companies for maximum value. | https://mdrma.com/our-core-values |
| sectors | yes | most of them in manufacturing, home services, distribution and business services. | https://mdrma.com/our-core-values |

   - raw Tavily responses: `tavily/0021-search.json`

2. `qualify_firm` Telos Capital Advisors (teloscap.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 33.4 s
   - classifier: 4,228 in / 1,742 out tokens, 31.4 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Plano, hq_state: TX, headcount: 3-3.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | We are a different type of investment bank because of our decades of experience operating and investing in businesses. | https://www.teloscap.com/our-differences |
| firm_type | yes | Sell-Side Advisor | https://www.teloscap.com/transactions |
| firm_type | yes | Capital Raise Advisor | https://www.teloscap.com/transactions |
| hq | yes | 2500 Dallas Parkway, Ste 410 Plano, Texas 75093 | https://www.teloscap.com/contact |
| headcount | **no: gives no number** | ## [Robert Rough] | https://www.teloscap.com/our-team |
| headcount | **no: gives no number** | ## [Bernard V. Carrico, Jr.] | https://www.teloscap.com/our-team |
| headcount | **no: not on the pages** | ## [Bob Lutz] | - |
| sectors | yes | Heavy Equipment Rental | https://www.teloscap.com/transactions |
| sectors | yes | Air & Ground Ambulance Provider | https://www.teloscap.com/transactions |
| sectors | yes | Tubular Steel Pipe Manufacturer | https://www.teloscap.com/transactions |
| sectors | yes | Hospitality Furniture Manufacturer | https://www.teloscap.com/transactions |
| sectors | yes | Commercial & High-end Residential Glass | https://www.teloscap.com/transactions |

   - raw Tavily responses: `tavily/0020-search.json`

3. `qualify_firm` Isagani Yorke Capital Partners (isaganiyorke.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 55.6 s
   - classifier: 4,263 in / 1,930 out tokens, 51.5 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Dallas, hq_state: TX.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | growing with your company through Bookkeeping, Fractional Controller, Strategic Fractional CFO guidance, and M&A advisory. | https://isaganiyorke.com |
| firm_type | yes | trust Isagani Yorke for their Sell-Side M&A Advisory and exit preparation needs | https://isaganiyorke.com/about |
| hq | yes | US-based Dallas and New Jersey. Never offshored, never anonymous | https://isaganiyorke.com/fractional-cfo-services |
| sectors | yes | Consumer Package Goods (CPG), Beverage, Beauty, Apparel, Supplement, and Pet Brands trust Isagani Yorke | https://isaganiyorke.com/about |
| sectors | yes | Transportation & Logistics Companies, Roofing & Construction Contractors, HVAC & Plumbing Businesses, and Specialty Trade Companies | https://isaganiyorke.com/about |

   - raw Tavily responses: `tavily/0019-search.json`

_After this turn: qualified 3/3; checked and not returned 11; searches left 12; page reads left 9; qualify calls left 1; tool calls left 20._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 405 | 212 | 6.7 s |
| act | 7 | 0 | 29,133 | 2,172 | 62.3 s |
| classify_firm | 14 | 0 | 60,556 | 21,401 | 759.2 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 3 | 0 | 4.9 s |
| qualify_firm | 14 | 0 | 797.2 s |
| read_page | 3 | 0 | 1.3 s |

Totals: 415.0 s; 90,094 input and 23,785 output tokens; 0 model calls without token counts; about 21 Tavily credits.
