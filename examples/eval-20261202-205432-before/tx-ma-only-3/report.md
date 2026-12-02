# Run tx-ma-only-3

> **Partial**: 2 of 3 firms found. Stopped because: model_finished. 458.5 s, 24 model calls, 150,192 tokens, 23 tool calls, about 26 Tavily credits.

| Criteria | |
|---|---|
| States | TX |
| Firm types | ma_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | tx-ma-only-3, 4424ad9-dirty |

## Result

Shortfall: 2 of 3 firms verified; stopped because model_finished; 13 checked firms did not pass, 0 checks failed with errors

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | VERTESS | https://vertess.com | ma_advisory | Fort Worth, TX | 10-15 | 4 of 5 |
| 2 | The Vant Group | https://thevantgroup.com | ma_advisory | Dallas, TX | - | 5 of 5 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Focus Strategies Investment Banking | focusstrategies.com | review | no_site_content |
| Elliott Baxter & Company Ltd | ebbgroup.com | rejected | hq_outside_us:United Kingdom |
| The Post Oak Group | postoakgroup.co | rejected | outside_criteria:type:boutique_investment_bank |
| Allegiance Capital Corporation | allcapcorp.com | rejected | outside_criteria:type:boutique_investment_bank |
| PPHB, LP | pphb.com | review | hq_unverified |
| Harney Capital | harneycapital.com | review | hq_unverified |
| Generational Group | generational.com | review | headcount_350_over_200 |
| Corporate Investment | corpinvest.com | review | type_evidence_unverified |
| Westlake Securities | westlakegroup.com | review | no_site_content |
| Isagani Yorke Capital Partners | iy-cp.com | review | no_site_content |
| GulfStar Group | gulfstargroup.com | rejected | outside_criteria:type:boutique_investment_bank |
| ScaleView Partners | scaleviewpartners.com | rejected | outside_criteria:type:boutique_investment_bank |
| Westlake Securities | westlakesecurities.com | rejected | outside_criteria:type:boutique_investment_bank |

## Plan

Plan:
1. Search rankings/directories of boutique M&A advisory firms in Texas (Houston, Dallas, Austin).
2. Read 1–2 list/ranking pages to extract candidate firm names.
3. Qualify candidates in batches via qualify_firm (avoid large banks, PE funds, law/consulting firms).
4. If short of 3, run varied queries: press releases naming Texas financial advisors, AM&AA/association member lists.
5. Stop once 3 firms return "qualified" or search budget is nearly exhausted.

_Planning call: 405 in / 278 out tokens, 8.3 s._

## Steps

### Turn 1 · at 13.4 s · 939 in / 78 out tokens · 5.0 s

> I'll start with searches for Texas-based boutique M&A advisory firms.

1. `web_search` "Texas middle market investment banking firms ranking list" → 8 results · 1.2 s

<details><summary>Results</summary>

```text
[0] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | EBB Group of Texas | Frisco, TX | | | EBIT Associates | Lake Forest, IL | | | EC Mergers & Acquisitions | New York, NY | | | ECHELON Partners | Manhattan Beach, CA | | | Edge Healthcare Partners | Atlanta, GA | | | Edgemont Capital Partners | New York, NY | | | EdgePoint Capital Advisors | Beechwo
[1] Top Lower Middle Market Investment Banks 2026 | Salt Creek
    https://saltcreekadvisory.com/articles/top-lower-middle-market-investment-banks-2026
    Vertess (Vertess Healthcare Advisors) is a healthcare-only M&A advisory firm headquartered in Fort Worth, Texas, with additional offices around the country including Boston, Denver, Pittsburgh, and Tucson (Vertess). Its distinguishing claim is operational credibility: every Managing Director has per
[2] Focus Strategies Investment Banking M&A Advisory & Services
    https://auxocapitaladvisors.com/directory/focus-strategies-investment-banking
    ## What does Focus Strategies Investment Banking do? Focus Strategies Investment Banking is based at 7600 N. Capital of Texas Highway, Building B, Suite 345, Austin, Texas 78731, and describes itself as a middle-market investment bank serving privately held businesses seeking capital or ownership tr
[3] The Top Lower Middle Market Investment Banks – 2025 – First Page Sage
    https://firstpagesage.com/business/the-top-lower-middle-market-investment-banks
    Unlike most of the other participants on this list, The Hatteras Group specializes in buy-side advisory services for companies seeking to grow their company through acquisition. # Annual Deals: 5-15 Executive Experience Score: 4.0 Success Rate: 87% Notable Rankings & Awards: #12 in Top 25 Lower Midd
[4] Top Texas Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/texas-investment-banks
    Recent Transactions View All - Oct 2026 Advised IEM Electric, Inc. in its sale to Norlee Investments, LLC. - Apr 2026 Advised TID Inc. in its sale to EIS Operating Enterprises LLC - Sep 2025 Advised Pittsburgh Electrical Insulation in its sale to EIS, Inc. - Aug 2025 Advised American Anchor Bolt Mfg
[5] BGL | Brown Gibbons Lang & Company | Middle Market Investment Bank
    https://www.bglco.com
    ranking No. 2 for Finance Internships and No. 13 for Best Internships nationwide across all industries and categories, while also receiving recognition in seven quality-of-life categories. [...] BGL is pleased to announce that Vault has ranked BGL’s Investment Banking Summer Analyst Program #2 on it
[6] Home | Piper Sandler
    https://www.pipersandler.com
    \\\Source: LSEG \\\\Piper Sandler internal database & Bloomberg league tables as of September 16, 2025. Totals exclude non-M&A, midstream, downstream, E&P and convergence transactions. [...] Business people standing and talking # A leading investment bank connecting capital 
... (419 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

2. `web_search` "boutique M&A advisory firms Houston Dallas Texas investment bank middle market" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] Best M&A Firms in Texas (2026): Top 5 Advisory Firms Ranked
    https://texasdealmakers.com
    | 3 | Isagani Yorke Capital Partners | Dallas (HQ) | Lower-middle-market boutique | Consumer products, retail, sell-side and buy-side M&A, Quality of Earnings | Founder-owned consumer brands that need the finance function built before the exit | | 4 | Stephens | Dallas | National middle-market bank 
[1] Investment Banks in Dallas and Houston | Articuler
    https://www.articuler.ai/resources/guides/investment-banks-in-texas
    | Firm | Type | Focus | Dallas-area office | ------| | Texas Capital Securities | Bank-owned investment bank | M&A, capital markets, equity research | Dallas headquarters | | Generational Group | Middle-market M&A advisor | Selling privately held businesses | Headquarters in Richardson | | Allegianc
[2] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | EBB Group of Texas | Frisco, TX | | | EBIT Associates | Lake Forest, IL | | | EC Mergers & Acquisitions | New York, NY | | | ECHELON Partners | Manhattan Beach, CA | | | Edge Healthcare Partners | Atlanta, GA | | | Edgemont Capital Partners | New York, NY | | | EdgePoint Capital Advisors | Beechwo
[3] Post Oak Group
    https://www.postoakgroup.co
    The Post Oak Group is a Houston-based investment bank serving the middle market with a comprehensive suite of capital markets and M&A advisory services. Our team of seasoned practitioners delivers institutional-grade guidance to founders, principals, shareholders, and investors with a focus on clari
[4] Boutique and Middle-Market Investment Banks Last Updated
    https://mendoza-mbacareers.nd.edu/assets/465448/wsp_boutique_middle_market_investment_banks_vf.pdf
    Raleigh, NC EA Markets New York, NY EarlyBirdCapital New York, NY East Wind Advisors New York, NY EBB Group of Texas Frisco, TX EBIT Associates Lake Forest, IL EC Mergers & Acquisitions New York, NY ECHELON Partners Manhattan Beach, CA Edge Healthcare Partners Atlanta, GA Edgemont Capital Partners N
[5] Investment Banking & M&A Advisors | Capstone Partners
    https://www.capstonepartners.com
    Capstone Partners provides experienced M&A Advisory Services to middle-market business owners and investors pursuing a sale transaction. We are experienced in generating shareholder wealth, either through a full or partial exit. ### Debt & Equity Capital Advisory Services Our Capital Advisory Servic
[6] Top Texas M&A Advisory Firms with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/texas-m-a-advisory-firms
    Recent Transactions View All - Apr 2026 Advised Confidential Company in its sale to Confidential Company - Jan 2026 Advised Confidential Company in its sale to Confidential Company - Jan 2026 Advised Confidential Company in its sale to Confidential Company - Dec 2025 Advised Kepco, Inc. in its sale 
[7] Special Situations Investment Banking | Harn
... (349 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 23.1 s · 2,645 in / 274 out tokens · 7.8 s

> The searches surfaced several Texas candidates (Post Oak Group, EBB Group of Texas, Vertess, Focus Strategies, Generational Group). Let me read the Axial Texas M&A advisory directory for more names.

1. `read_page` https://www.axial.net/forum/companies/texas-m-a-advisory-firms → 519 characters (model saw 519), stored as `pages/85b2f9f397eb.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
![](https://s3.amazonaws.com/axialmarket/thumb/logo/e910f3cec8d24806b40977d55a36b0b4.thumb.png)

Recent Transactions

[View All](https://www.axial.net/company/generational-equity)

- Apr 2026 Advised **Confidential Company** in its sale to **Confidential Company**
- Jan 2026 Advised **Confidential Company** in its sale to **Confidential Company**
- Jan 2026 Advised **Confidential Company** in its sale to **Confidential Company**
- Dec 2025 Advised **Kepco, Inc.** in its sale to **High Performance Metal Finishing**
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 11; qualify calls left 15; tool calls left 37._

### Turn 3 · at 30.6 s · 2,962 in / 286 out tokens · 7.2 s

> Now I'll qualify several Texas candidates found so far: Post Oak Group (Houston), Vertess (Fort Worth), Focus Strategies (Austin), and EBB Group of Texas (Frisco).

1. `qualify_firm` Focus Strategies Investment Banking (focusstrategies.com) → **review**: no_site_content · 3.2 s
   - pages read from the firm's site: 1
   - raw Tavily responses: `tavily/0006-search.json`, `tavily/0008-extract.json`

2. `qualify_firm` EBB Group of Texas (ebbgroup.com) → **rejected**: hq_outside_us:United Kingdom · 16.2 s
   - classifier: 4,900 in / 681 out tokens, 13.7 s
   - pages read from the firm's site: 6

Classified as firm_type: other_or_unclear, hq_city: Farnborough, hq_state: null.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Elliott Baxter & Company Ltd is the UK and Ireland's leading independent paper and board supplier. | https://www.ebbgroup.com |
| firm_type | yes | We are comprised of four divisions stocking and supplying paper, board and office products across the UK and Ireland from eleven state-of-the-art distributions  | https://www.ebbgroup.com |
| hq | yes | **Head Office** Farnborough | http://www.ebbgroup.com/contact-us.html |
| hq | yes | Elliott Baxter and Company Limited Nexus Park Lysons Avenue Ash Vale Farnborough GU12 5QE | https://www.ebbgroup.com/ebb-head-office.html |

   - raw Tavily responses: `tavily/0007-search.json`

3. `qualify_firm` Vertess (vertess.com) → **qualified** · 43.1 s
   - classifier: 4,967 in / 1,497 out tokens, 39.0 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Fort Worth, hq_state: TX, headcount: 10-15.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Sell side or buy side, we’re on your side. Healthcare mergers and acquisitions done right. | https://vertess.com |
| firm_type | yes | Healthcare mergers and acquisitions are our specialty. | https://vertess.com/buy-business |
| sectors | **no** | Healthcare Sectors We Serve ... Medical Billing/RCM ... Dental ... Veterinary ... SUD/Behavioral Health | - |
| sectors | yes | Is it time to sell your health IT business? | https://vertess.com/service/health-it |
| hq | yes | Headquarters **Fort Worth** Texas 1455 W. Magnolia Ave., Suite 301 Fort Worth, TX 76104 | https://vertess.com/contact |

   - raw Tavily responses: `tavily/0005-search.json`

4. `qualify_firm` Post Oak Group (postoakgroup.co) → **rejected**: outside_criteria:type:boutique_investment_bank · 88.9 s
   - classifier: 6,299 in / 1,769 out tokens, 88.3 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Houston, hq_state: TX, headcount: 9-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | As a Houston-based boutique investment bank, we work on transactions that define industries and transform businesses | https://postoakgroup.co/careers |
| hq | yes | As a Houston-based boutique investment bank | https://postoakgroup.co/careers |
| headcount | yes | Managing Partner, Capital Markets Learn More | https://postoakgroup.co/team |
| headcount | yes | Executive Director, Mergers & Acquisitions Learn More | https://postoakgroup.co/team |

   - raw Tavily responses: `tavily/0004-search.json`

_After this turn: qualified 1/3; checked and not returned 3; searches left 13; page reads left 11; qualify calls left 11; tool calls left 33._

### Turn 4 · at 145.5 s · 3,487 in / 859 out tokens · 26.1 s

> Vertess qualified. Now I'll read the Texas investment bank guide for more names and search for Dallas/Austin M&A advisory candidates like MHT Partners and Westlake Securities.

1. `read_page` https://www.articuler.ai/resources/guides/investment-banks-in-texas → 12,992 characters (model saw 6,000), stored as `pages/084fd13c429e.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
![](https://assets-prod.personalcrm.io/blog-images/investment-banks-in-texas-1794282011425-qqf4e1.jpg)

Texas has two very different banking markets, and most lists mash them together. **Dallas** is a generalist market: a Texas-headquartered bank with its own investment banking arm, plus middle-market M&A firms that sell private companies. **Houston** is an energy market: many of its best-known banks advise oil, gas, power and energy services companies and little else.

If you're raising capital, selling a company or trying to break into the industry, that split decides where you should start.

This guide covers:

- **Investment banks in Dallas**, from Texas Capital Securities to middle-market M&A advisors
- **Investment banks in Houston, Texas**, with a focus on the energy boutiques and energy groups
- **Global banks with Texas offices**, and which city each one is in
- **How to reach the right banker** once you've picked a firm

Every office, focus and founding detail below comes from the firm's own website, a press release or a news report linked in the text. We left out firms we couldn't confirm.

## Investment banks in Dallas at a glance

| Firm | Type | Focus | Dallas-area office |
|---|---|---|---|
| Texas Capital Securities | Bank-owned investment bank | M&A, capital markets, equity research | Dallas headquarters |
| Generational Group | Middle-market M&A advisor | Selling privately held businesses | Headquarters in Richardson |
| Allegiance Capital | Middle-market M&A advisor | Privately held and family-run businesses | Dallas Parkway |
| Piper Sandler | National investment bank | Multi-sector | Preston Road, Dallas, plus Frisco |
| Evercore | Global independent advisor | Investment banking and equities | Maple Avenue, Dallas |
| Moelis & Company | Global independent advisor | Investment banking | McKinney Avenue, Dallas |

Two things stand out. First, Dallas has a home-grown bank-owned platform, which Houston doesn't. Second, much of the local independent 
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0009-extract.json`

2. `web_search` "MHT Partners Dallas M&A advisory firm headcount" → 8 results · 1.8 s

<details><summary>Results</summary>

```text
[0] MHT Partners
    https://tavily.com/knowledge/company/9mguzIanmSSn
    # MHT Partners ID: 9mguzIanmSSn Website: www.tdsecurities.com/ca/en Headquarters: Dallas, TX, United States LinkedIn: www.linkedin.com/company/mht-partners · 1,773 followers Industry: Investment Banking Company type: Privately Held Parent company: Cowen, Inc. (www.cowen.com/) Founded: 2001 Business 
[1] MHT Partners Company Overview, Contact Details & Competitors | LeadIQ
    https://leadiq.com/c/mht-partners/5a1d8a45240000240063876b
    # MHT Partners Investment BankingTexas, United States2-10 Employees [...] and information services, education, consumer, healthcare services, and energy services. Based in Dallas, Texas, it is a small team dedicated to serving middle-market clients. Investment banking activities are conducted throug
[2] 135 Investment Banks in Dallas, United States (Oct, 2026) - Tracxn
    https://tracxn.com/d/investor-lists/investment-banks-in-dallas-united-states/__MJS9KqwKcJUAjXpth8sqtoKiF55r3e3sqEP5BVivpF0
    MHT Partners is a middle market focused investment bank. It provides services such as M&A advisory, strategic, and corporate finance. The firm provides its services across sectors like Education, Healthcare and Consumer Growth. The company has 3 offices located in Boston, Dallas, and San Francisco. 
[3] MA13 - Mergers and Acquisitions | UT Law CLE
    https://utcle.org/conferences/MA13
    Noelle M. Reed Skadden, Arps, Slate, Meagher & Flom LLP & Affiliates Houston, TX Paul J. Shim Cleary Gottlieb Steen & Hamilton LLP New York, NY Tom Spivey Deloitte Corporate Finance LLC Dallas, TX Stephen M. Straty Jefferies & Company, Inc. Dallas, TX Shawn D. Terry MHT Partners, LP Dallas, TX Patri
[4] Asset Based Lending Industry News, Financial Articles, Blogs, Economic Data, Deal Tables, Company Directories for ABL Professionals
    https://www.abladvisor.com/news/category/4/3/mergers-acquisitions
    Atar Capital’s acquisition of WinCup.Headquartered in Georgia, WinCup employs nearly 1,000 people across eight manufacturing facilities that provide... Read Story September 16, 2020, 08:00 AM Cowen to Acquire Investment Banking Business of MHT Partners Cowen Inc. announced that it has signed a defin
[5] [PDF] 8TH ANNUAL EMERGING LEADERS AWARDS NEW YORK
    https://maadvisor.com/EL/2017-EL/8th_annual_emerging_leaders_awards.pdf
    equal emphasis to local business relationships and networks. The Generational Group (comprised of Generational Equity, Generational Capital Markets, and Generational DealForce), headquartered in Dallas with over 200 professional located through North America, is one of the leading middle-market M&A 
[6] Freeman Finds Deal in its Wheelhouse
    https://www.privateequityinternational.com/freeman-finds-deal-in-its-wheelhouse
    # Freeman Finds Deal in its Wheelhouse Freeman, the Dallas-based marketing and conference coordinator, has acquired Wheelhouse Solutions, a parent company to several companies to which the Texas company is a cli
... (476 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0010-search.json`

_After this turn: qualified 1/3; checked and not returned 3; searches left 12; page reads left 10; qualify calls left 11; tool calls left 31._

### Turn 5 · at 160.0 s · 5,909 in / 308 out tokens · 12.6 s

> MHT Partners was absorbed into Cowen/TD, so I'll skip it. I'll qualify three Dallas/Houston candidates: PPHB, Allegiance Capital, and The Vant Group.

1. `qualify_firm` The Vant Group (thevantgroup.com) → **qualified** · 36.9 s
   - classifier: 6,193 in / 2,100 out tokens, 35.4 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Dallas, hq_state: TX.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | The Vant Group is a renowned M&A Advisory firm that is highly experienced in Mergers and Acquisitions (M&A) advisory, providing services to businesses with reve | https://www.thevantgroup.com |
| firm_type | yes | Mergers & Acquisitions Advisory for Entrepreneurs | https://www.thevantgroup.com/team/michael-horn |
| hq | yes | Corporate Office : [17766 Preston Rd,  Dallas, TX 75252] | https://www.thevantgroup.com/team/michael-horn |
| hq | yes | He founded and continues to shape a uniquely configured company, The Vant Group, based in Dallas, Texas | https://www.thevantgroup.com/team/alex-vantarakis |
| sectors | yes | he advises founders, operators, and investors on acquisitions, exits, and succession transitions in the lower middle market | https://www.thevantgroup.com/team/michael-horn |

   - raw Tavily responses: `tavily/0013-search.json`

2. `qualify_firm` Allegiance Capital (allcapcorp.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 53.9 s
   - classifier: 1,989 in / 949 out tokens, 50.4 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Dallas, hq_state: TX.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Selling A Business Buying A Business Get Financing | https://peg.allcapcorp.com |
| firm_type | yes | Allegiance advises A-Z Wireless in acquisition of 4G Wireless | https://allcapcorp.com/industries/technology-media-telecommunications-saas/a-z-wireless-2 |
| firm_type | yes | Securities offered through ACC Securities, LLC, member FINRA / SIPC | https://allcapcorp.com/industries/technology-media-telecommunications-saas/a-z-wireless-2 |
| hq | yes | Dallas, Texas. 14180 Dallas Parkway Suite 350 | https://info.allcapcorp.com/contactus |
| sectors | yes | Allegiance advises Elcom Technologies on debt financing from Frequency Electronics | https://allcapcorp.com/industries/technology-media-telecommunications-saas/elcom-technologies-provided-debt-financing-frequency-electronics-inc |
| sectors | yes | Explore additional Consumer & Retail M&A Advisors transactions with Allegiance | https://allcapcorp.com/industries/technology-media-telecommunications-saas/a-z-wireless-2 |
| sectors | yes | Explore additional Manufacturing M&A Advisors transactions with Allegiance | https://allcapcorp.com/industries/technology-media-telecommunications-saas/elcom-technologies-provided-debt-financing-frequency-electronics-inc |

   - raw Tavily responses: `tavily/0012-search.json`

3. `qualify_firm` PPHB (pphb.com) → **review**: hq_unverified · 60.4 s
   - classifier: 4,457 in / 3,564 out tokens, 58.1 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null, headcount: 10-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | PPHB is an independent investment banking firm providing financial advisory services exclusively to clients in the oilfield equipment and service industry. | https://www.pphb.com/prod_announcement_1 |
| firm_type | yes | PPHB provides advisory services for mergers & acquisitions (both sell-side and buy-side), raises institutional private equity, offers debt advisory services, an | https://www.pphb.com |
| sectors | yes | our focus and passion for the energy services and equipment industry | https://www.pphb.com |
| sectors | yes | We focus on Aerospace & Defense, Advanced Manufacturing & Engineered Products, Building Products, Chemicals & Advanced Materials, Engineering & Construction, In | https://www.pphb.com |
| headcount | yes | Joe Hoepfl  Partner | https://www.pphb.com/meet-the-team |
| headcount | yes | Corey Corbit  Vice President | https://www.pphb.com/meet-the-team |

   - raw Tavily responses: `tavily/0011-search.json`

_After this turn: qualified 2/3; checked and not returned 5; searches left 12; page reads left 10; qualify calls left 8; tool calls left 28._

### Turn 6 · at 248.2 s · 6,325 in / 969 out tokens · 27.8 s

> Two qualified so far (Vertess, The Vant Group). PPHB is under review and Allegiance/Post Oak were type-rejected. I'll try Harney Capital and Generational Group, and search for another Austin candidate.

1. `web_search` ""Corporate Investment" Austin Texas M&A advisory middle market firm" → 8 results · 2.3 s

<details><summary>Results</summary>

```text
[0] Corporate Investment
    https://www.linkedin.com/company/corporate-investment
    Description: Corporate Investment is a financial advisory company specializing in business sales and mergers and acquisitions. Our objective since 1984 has been to obtain the maximum value and best terms possible for our business owner clients. Turn to CI for professional business broker services an
[1] Austin M&A Advisory Firm
    https://corpinvest.com/austin-ma-advisors
    Corporate Investment provides sell side advisory services to successful lower middle-market business owners with values between $2 million and $20 million. The
[2] Westlake Securities Investment Banking & M&A Advisory
    https://auxocapitaladvisors.com/directory/westlake-securities
    # Westlake Securities Westlake Securities is an Austin, Texas-based middle-market investment bank founded in 2003. Its publicly stated services include sell-side M&A advisory, buy-side acquisition support, capital placements, growth capital raises, minority recapitalizations, and debt advisory. ## W
[3] Central Texas Business Brokers | Sell Side M&A Advisors
    https://corpinvest.com
    Corporate Investment provides sell-side M&A advisory services to successful lower middle-market business owners with values between $2 million and $20 million. You can trust our senior dealmakers to guide you through the often difficult M&A advisory process and achieve your goals. Lower middle-marke
[4] Corporate Investment
    https://tavily.com/knowledge/company/p4hjagHmRVxy
    # Corporate Investment ID: p4hjagHmRVxy Website: www.corpinvest.com Legal name: Austin Certified Business Brokers, Ltd Headquarters: Austin, TX, United States LinkedIn: www.linkedin.com/company/corporate-investment · 371 followers Industry: Financial Services Industry codes: SIC 62, 621, NAICS 52, 5
[5] Top Austin M&A Advisory Firms with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/austin-m-a-advisory-firms
    Recent Transactions View All - Mar 2024 Advised Confidential Company on an investment from Confidential Company - Feb 2024 Advised 1888 Industrial Services in its sale to Red River Equity Partners
[6] Generational Group - M&A Advisory Services
    https://www.generational.com
    Experience you can trust ## Generational is a leading, full-service M&A advisory firm for the middle-market [...] At Generational, we empower business owners to shape their future through customized, strategic exit plans. Our seasoned M&A professionals specialize in maximizing business valuation and
[7] Corporate Investment Brokers
    https://tavily.com/knowledge/company/W3Sj6BIzYyMz
    # Corporate Investment Brokers ID: W3Sj6BIzYyMz Website: www.ciworldwide.com Headquarters: Beltsville, Maryland, United States LinkedIn: www.linkedin.com/company/corporate-investment-brokers · 0 followers Industry: Advertising Services Industry codes: SIC 67, 679, NAICS 52, 523 Company type: Private
```

</details>

   - raw Tavily responses: `tavily/0016-search.json`

2. `qualify_firm` Harney Capital (harneycapital.com) → **review**: hq_unverified · 22.4 s
   - classifier: 4,852 in / 1,014 out tokens, 20.0 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | **no** | Harney Capital is a boutique investment banking firm that specializes in mergers and acquisitions, raising debt or equity capital, and providing strategic optio | - |
| firm_type | yes | Special situations investment banking — Refinancings, rescue capital, and sale processes for overlooked credits and assets — for companies, lenders, and sponsor | https://www.harneycapital.com |
| sectors | yes | Industry agnostic. Underwritten on capital structure, collateral, and liquidity rather than sector. | https://www.harneycapital.com |

   - raw Tavily responses: `tavily/0014-search.json`

3. `qualify_firm` Generational Group (generational.com) → **review**: headcount_350_over_200 · 44.0 s
   - classifier: 5,701 in / 2,604 out tokens, 40.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Dallas, hq_state: TX, headcount: 350-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Generational Group, a leading investment bank for middle market businesses is pleased to announce its acquisition of M&A advisory firm The 86 Group. | https://www.generational.com/insights/generational-group-continues-strategic-expansion-with-acquisition-of-ma-firm-86-group-2 |
| firm_type | yes | Generational Group, Generational Capital Markets (member FINRA/SIPC), Generational Wealth Advisors, Generational Consulting Group and DealForce are part of Gene | https://www.generational.com/insights/generational-group-continues-strategic-expansion-with-acquisition-of-ma-firm-86-group-2 |
| hq | yes | Headquartered in Dallas, Texas, the firm now has 17 offices throughout North America. | https://www.generational.com/insights/generational-continues-expansion-with-denver-colorado-office |
| hq | yes | 3400 North Central Expressway #100 Richardson, Texas 75080 | https://www.generational.com/people/ryan-binkley |
| headcount | yes | Generational has over 350 professionals across 17 offices in North America. | https://www.generational.com/insights/generational-continues-expansion-with-new-office-in-spokane-washington |

   - raw Tavily responses: `tavily/0015-search.json`

_After this turn: qualified 2/3; checked and not returned 7; searches left 11; page reads left 10; qualify calls left 6; tool calls left 25._

### Turn 7 · at 305.2 s · 7,359 in / 131 out tokens · 12.9 s

> Generational is too large. I'll qualify Corporate Investment (Austin) as the third candidate.

1. `qualify_firm` Corporate Investment (corpinvest.com) → **review**: type_evidence_unverified · 33.1 s
   - classifier: 3,867 in / 1,456 out tokens, 30.9 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Austin, hq_state: TX, headcount: 4-4.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | **no** | Corporate Investment provides sell-side M&A advisory services to successful lower middle-market business owners with values between $2 million and $20 million | - |
| hq | yes | 7000 North Mopac Expressway, Suite 200 Austin, TX 78731 | https://corpinvest.com/join-our-team |
| headcount | **no** | Our Team ... Scott Sternstein Rob Smithson Larry Schumann Phillip Wilhite | - |

   - raw Tavily responses: `tavily/0017-search.json`

_After this turn: qualified 2/3; checked and not returned 8; searches left 11; page reads left 10; qualify calls left 5; tool calls left 24._

### Turn 8 · at 349.3 s · 7,509 in / 305 out tokens · 11.0 s

> Corporate Investment needs type evidence. I'll try more candidates in one batch: Westlake Securities (Austin), GulfStar Group (Houston), and Isagani Yorke Capital Partners (Dallas).

1. `qualify_firm` Westlake Securities (westlakegroup.com) → **review**: no_site_content · 1.8 s
   - pages read from the firm's site: 1
   - raw Tavily responses: `tavily/0018-search.json`, `tavily/0021-extract.json`

2. `qualify_firm` Isagani Yorke Capital Partners (iy-cp.com) → **review**: no_site_content · 2.1 s
   - raw Tavily responses: `tavily/0020-search.json`, `tavily/0022-extract.json`

3. `qualify_firm` GulfStar Group (gulfstargroup.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 21.7 s
   - classifier: 5,358 in / 1,034 out tokens, 21.0 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Houston, hq_state: TX.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | GulfStar is one of the leading middle market investment banking firms in the United States | https://gulfstargroup.com/about |
| firm_type | yes | create a dominant, advisory-only investment banking boutique in the Southwest | https://gulfstargroup.com/about |
| hq | yes | GulfStar Group \| 700 Louisiana Street, Suite 3800, Houston, Texas 77002 | https://gulfstargroup.com/app/uploads/2026/10/GulfStar-Overview.pdf |
| hq | yes | GulfStar is a leading middle market investment bank headquartered in Houston | https://gulfstargroup.com/abl-management-inc-has-been-acquired-by-elior-north-america |
| sectors | yes | Energy, Power & Infrastructure e Consumer Products & Services e Industrial Services & Manufacturing e Specialty Distribution e Environmental & Sustainability e  | https://gulfstargroup.com/app/uploads/2026/10/GulfStar-Overview.pdf |

   - raw Tavily responses: `tavily/0019-search.json`

_After this turn: qualified 2/3; checked and not returned 11; searches left 11; page reads left 10; qualify calls left 2; tool calls left 21._

### Turn 9 · at 381.7 s · 7,881 in / 349 out tokens · 10.7 s

> Two are qualified; I need one more. I'll read the Texas dealmakers list for exact domains and search for Westlake Securities' real website.

1. `read_page` https://texasdealmakers.com → 15,837 characters (model saw 6,000), stored as `pages/618a65ffa19f.txt` · 1.1 s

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

   - raw Tavily responses: `tavily/0023-extract.json`

2. `web_search` ""Westlake Securities" Austin investment banking official website" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] Westlake Securities
    https://tavily.com/knowledge/company/5k8KGGjY9LaT
    # Westlake Securities ID: 5k8KGGjY9LaT Website: www.westlakesecurities.com Headquarters: Austin, Texas, United States LinkedIn: www.linkedin.com/company/westlake-securities · 13,463 followers Industry: Investment Banking Industry codes: SIC 62, 621, NAICS 52, 523 Company type: Privately Held Founded
[1] Westlake Securities Investment Banking & M&A Advisory
    https://auxocapitaladvisors.com/directory/westlake-securities
    # Westlake Securities Westlake Securities is an Austin, Texas-based middle-market investment bank founded in 2003. Its publicly stated services include sell-side M&A advisory, buy-side acquisition support, capital placements, growth capital raises, minority recapitalizations, and debt advisory. ## W
[2] Westlake Securities | ACG Austin/San Antonio
    https://www.acg.org/asa/sponsorship/westlake-securities
    Westlake Securities helps CEOs, company owners, founders, and leadership teams make confident decisions during the moments that define enterprise value, when they are looking to exit, acquire another entity, raise capital, or prepare for a future transaction. Clients work with Westlake because they 
[3] Westlake Securities
    https://www.linkedin.com/company/westlake-securities
    Description: Westlake Securities is an award winning middle market investment bank founded in 2003 and headquartered in Austin, Texas. We focus on assisting companies through capital and M&A activities tied to intentional growth or liquidity strategies. Our experienced team and client centered proce
[4] Middle Market Investment Bank | Westlake Securities
    https://westlakesecurities.com
    [phone] Austin | San Antonio | Houston | Boerne | Tampa | Greenville 314.0716 Our team is here to help you navigate growth, transitions, and strategic opportunities through tailored advisory solutions. When the stakes are high, our team brings the experience to move with confidence. Middle Ma
[5] Investment Banking - Westlake Securities
    https://westlakesecurities.com/category/investment-banking
    #### 6 Lessons from Intentional Growth | Westlake Securities Intentional Growth | Lessons from Fastest Growing Companies | Middle Market Most companies stop growing. A… View more November 12, 2026 0 November 4, 2026 0 Construction Services | Middle Market | Growth Recapitalization | Texas AUSTIN, Te
[6] Westlake Securities LLC - Company Profile and News - Bloomberg Markets
    https://www.bloomberg.com/profile/company/0283760D:US
    # Westlake Securities LLC Westlake Securities, LLC operates as an investment banking firm that provides financial advisory services. The Company offers strategic planning, consolidations, reorganization, mergers and acquisitions advisory, capital raising, fairness opinions, and valuation services. W
[7] Deal Announcement - Westlake Securities
    https://westlakesecurities.com/category/investment-banking/deal-announcement/page/4
    February 15,
... (287 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0024-search.json`

_After this turn: qualified 2/3; checked and not returned 11; searches left 10; page reads left 9; qualify calls left 2; tool calls left 19._

### Turn 10 · at 391.1 s · 10,272 in / 119 out tokens · 7.6 s

> I found Westlake Securities' real domain. With two qualify calls left, I'll try both Westlake Securities and ScaleView Partners (Austin boutique).

1. `qualify_firm` ScaleView Partners (scaleviewpartners.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 27.8 s
   - classifier: 5,282 in / 1,144 out tokens, 25.0 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Austin, hq_state: TX, headcount: 8-8.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Based in Austin, TX, Scaleview Partners offers dedicated technology investment banking services with a global vision and a local focus. | https://scaleviewpartners.com/why-austin |
| firm_type | yes | We guide tech founders to raise growth capital or achieve an exceptional exit. Don’t leave your outcome to chance—partner with an expert team. | https://scaleviewpartners.com |
| hq | yes | 3755 S Capital of Texas Hwy     Suite 105     Austin, TX 78704 | https://scaleviewpartners.com/contact |
| headcount | yes | CO-FOUNDER & PARTNER Gabe Wilcox Linkedin CO-FOUNDER & PARTNER Jay Snodgrass Linkedin CO-FOUNDER & PARTNER Jordan Davidson Linkedin DIRECTOR Adam Keesling Linke | https://scaleviewpartners.com/team |
| sectors | yes | Our focus on software and technology-enabled services makes us an ideal partner to have by your side | https://scaleviewpartners.com/why-austin |

   - raw Tavily responses: `tavily/0026-search.json`

2. `qualify_firm` Westlake Securities (westlakesecurities.com) → **rejected**: outside_criteria:type:boutique_investment_bank · 52.6 s
   - classifier: 4,942 in / 2,804 out tokens, 49.9 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Austin, hq_state: TX, headcount: 4-?.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Westlake Securities is an award-winning, top boutique middle-market investment bank headquartered in Austin, Texas. | https://westlakesecurities.com/frequently-asked-questions |
| hq | yes | headquartered in Austin, Texas | https://westlakesecurities.com/frequently-asked-questions |
| headcount | yes | ### Wilson Allen, Managing Director | https://westlakesecurities.com/our-team |
| headcount | **no** | ### Kevin Brady | - |
| sectors | yes | Manufacturing & Industrials, Consumer Packaged Goods, Food & Beverage, Business Services, Infrastructure Services, Construction Services, Technology & Fintech,  | https://westlakesecurities.com/frequently-asked-questions |

   - raw Tavily responses: `tavily/0025-search.json`

_After this turn: qualified 2/3; checked and not returned 13; searches left 10; page reads left 9; qualify calls left 0; tool calls left 17._

### Turn 11 · at 458.5 s · 10,578 in / 542 out tokens · 14.8 s

> Budget check: all 15 qualify_firm calls are used, so no further candidates can be verified. More searching cannot add a qualified firm.

1. `finish` → "Qualify-call budget is exhausted with only 2 of 3 target firms qualified (VERTESS, The Vant Group), so further searching cannot produce additional verified results."

_After this turn: qualified 2/3; checked and not returned 13; searches left 10; page reads left 9; qualify calls left 0; tool calls left 17._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 405 | 278 | 8.3 s |
| act | 11 | 0 | 65,866 | 4,220 | 143.5 s |
| classify_firm | 12 | 0 | 58,807 | 20,616 | 472.3 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 5 | 0 | 9.0 s |
| read_page | 3 | 0 | 1.8 s |
| qualify_firm | 15 | 0 | 508.1 s |
| finish | 1 | 0 | 0.0 s |

Totals: 458.5 s; 125,078 input and 25,114 output tokens; 0 model calls without token counts; about 26 Tavily credits.
