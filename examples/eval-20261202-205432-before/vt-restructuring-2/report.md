# Run vt-restructuring-2

> **Partial**: 0 of 2 firms found. Stopped because: max_consecutive_errors. 363.7 s, 13 model calls, 130,511 tokens, 24 tool calls, about 23 Tavily credits.

| Criteria | |
|---|---|
| States | VT |
| Firm types | restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 2 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | vt-restructuring-2, 4424ad9-dirty |

## Result

Shortfall: 0 of 2 firms verified; stopped because max_consecutive_errors; 0 checked firms did not pass, 0 checks failed with errors

**Tool calls that failed**

| Tool | Input | Domain | Error |
|---|---|---|---|
| read_page | https://en.wikipedia.org/wiki/List_of_investment_banks | - | ValueError: refused: this site is on the never-read list |
| read_page | https://www.yellowpages.com/burlington-vt/business-coaches-consultants | - | ValueError: could not read the page: Failed to fetch url |
| read_page | https://www.expertise.com/vt/burlington/business-consultants | - | ValueError: could not read the page: 404 page not found |
| read_page | https://www.manta.com/mb_5_EF0000000N00/vermont/business_consulting_services | - | ValueError: could not read the page: Failed to fetch url |
| read_page | https://www.bizbuysell.com/vermont/business-brokers/ | - | ValueError: could not read the page: 404 page not found |

## Plan

Plan:
1. Search for restructuring/turnaround advisory firms headquartered in Vermont (Burlington, Montpelier, etc.).
2. Search boutique investment bank and M&A/restructuring directories for VT-listed advisors.
3. Check Turnaround Management Association / association member lists for Vermont members.
4. Search press releases naming Vermont-based financial/restructuring advisors on debt deals.
5. Qualify each promising candidate with qualify_firm; read list pages only, not firm sites.
6. Stop once 2 firms return "qualified" or further searching is unlikely to help.

_Planning call: 406 in / 323 out tokens, 10.2 s._

## Steps

### Turn 1 · at 13.5 s · 945 in / 62 out tokens · 3.3 s

> I'll start by searching for restructuring advisory firms based in Vermont.

1. `web_search` "boutique investment bank Vermont bankruptcy restructuring financial advisor" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] iSun, Inc. Chapter 11 Sale to Clean Royalties, LLC - England & Company
    https://englandco.com/isun
    Based in Williston, VT, iSun filed for Chapter 11 protection in the U.S. Bankruptcy Court for the District of Delaware in June 2024. England was retained as iSun’s investment banker and financial advisor for the purpose of arranging DIP financing, soliciting offers for iSun’s assets, and advising th
[1] Restructuring Investment Banking: Everything You Need to Know – Restructuring Interviews
    https://restructuringinterviews.com/blogs/restructuring/restructuring-investment-banking-101
    Unlike in M&A where you'll have a number of different investment banks working together on a transaction, in restructuring the debtor will often just have a sole advisor (for example, PJT). [...] Restructuring investment bankers will be hired by the debtor (the company) and a different set of restru
[2] Asset Based Lending Industry News, Financial Articles, Blogs, Economic Data, Deal Tables, Company Directories for ABL Professionals
    https://www.abladvisor.com/news/tags/3/442/NewsList.aspx
    contemplated by a Restructuring Support Agreement ("RSA") the Company previously entered into with more... Read Story August 28, 2023, 07:48 AM | | Ravinia Capital Completes Sale of Allied Healthcare Products through Chapter 11 Section 363 Bankruptcy Ravinia Capital, a Chicago-based boutique investm
[3] Financial Advisor for Bankruptcy: Services and Examples
    https://smartasset.com/financial-advisor/financial-advisor-for-bankruptcy
    A financial advisor, by contrast, does not provide legal services. Instead, their work centers on the client’s financial health before, during and after bankruptcy. While an attorney focuses on resolving debt within the legal framework, an advisor looks at how the filing will affect the client’s ove
[4] Finance, Bankruptcy and Restructuring Services
    https://www.womblebonddickinson.com/us/services/finance-bankruptcy-and-restructuring
    Need legal advice and guidance in finance, bankruptcy and restructuring? Our team is able to help provide solutions to you and your organization.
[5] Christopher Koenig - Managing Director - New England, Asset Based ...
    https://www.linkedin.com/in/christopherkoenig
    Description: Financial professional with nearly 20 years of banking, credit, restructuring and investment industry experience as well as an extensive knowledge of the capital markets. Strong relationships with various financial, private equity and restructuring institutions as well as related profes
[6] Investment Banking & M&A Advisors | Capstone Partners
    https://www.capstonepartners.com
    Over the past two decades, thousands of owners, investors, and creditors have trusted Capstone Partners to advise with their strategic decision-making in order to maximize financial outcomes at every stage of the corporate lifecycle. We have developed a fully integrated range of investment banking a
[7] Financial Institutions | M
... (387 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

2. `web_search` "restructuring advisory firm headquartered in Vermont turnaround" → 8 results · 2.5 s

<details><summary>Results</summary>

```text
[0] Turnaround Strategy 101: How to Turn Around a Business Effectively - Avant Advisory Group - Financial Advisory And Management Consulting
    https://avantadvisory.com/turnaround-strategy-101-how-to-turn-around-a-business-effectively
    Restructuring debt with lenders – Renegotiate terms to improve cash flow, avoid covenant breaches, and maintain credibility with creditors. Exiting non-core business units – Divest or shut down underperforming or non-strategic divisions to focus resources on high-value areas. Streamlining operations
[1] Raju Patel - Turnaround & Restructuring M&A/Transaction Advisory ...
    https://www.linkedin.com/in/rgpatel75
    Description: Trusted management advisor with broad experience across restructuring and turnaround, M&A advisory, corporate finance services, and public accounting. Works hands-on with management and finance organizations of companies facing strategic, financial and operational challenges across a wi
[2] Traverse LLC: Business Consulting & Restructuring Services
    https://www.traversellc.com
    Traverse provides restructuring and turnaround services to assist underperforming organizations in a financial and operational capacity. [...] Traverse is a consulting firm dedicated to providing corporate restructuring, interim management and transaction support. Our expert team has over 103 years 
[3] Chart a New Course - Opus Consulting
    https://opuscg.com/services/chart-a-new-course
    Thanks to our deep, real-world experience in senior operational roles (CEO, CFO. COO, CMO), Opus Consulting’s pragmatic approach drives meaningful operational improvements and helps stabilize your finances. We work directly with senior management and all key internal and external stakeholders to ens
[4] Turnaround Consulting Services to Revive Your Business Now
    https://www.caycon.com/turnaround-consulting
    Skip to content 2,400+ Clients since 2001 • $4.3+ Billion Raised CONTACT US NOW For a complimentary assessment of your situation and needs Cayenne Consulting # Business Turnaround Consulting Services Home » Services » Turnaround Consulting ## Business Has Changed. Now What? [...] Assessments of prob
[5] Business Debt Relief & Turnaround | Second Wind Consultants
    https://secondwindconsultants.com
    # Resolving business distress, preserving value. ##### Debt Resolution & Business Relaunch Preservation of Business Value No longer reserved for the largest corporations, restructuring techniques fully resolve debt to preserve business value, jobs and owners—while avoiding the pitfalls of judicial p
[6] Turnaround Consulting & Investment Services | PDF | Companies
    https://www.scribd.com/document/97822594/The-Tron-Group-Mark-Ting-Doc
    Providing turnaround consulting and investment capital to underperforming and financially distressed businesses and real estate. About Us The Tron Group,
[7] Restructuring Consulting vs Banking and How to Prepare for Interviews – Restructuring Interviews
    https://restru
... (415 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 24.8 s · 2,467 in / 290 out tokens · 8.8 s

> The first searches surfaced leads but not Vermont-based firms yet. I'll drill into firm locations (Traverse LLC, Second Wind) and search for Vermont-specific advisors.

1. `web_search` ""Second Wind Consultants" Springfield Massachusetts business debt restructuring location" → 8 results · 1.7 s

<details><summary>Results</summary>

```text
[0] Second Wind Consultants Reviews: Fees, Model & Fit
    https://clearbizdebt.com/second-wind-consultants-reviews
    SpecialtyCorporate restructuring and distressed business debt, including merchant cash advance debt, SBA debt, bank and vendor obligations, and Article 9 workouts. ApproachFull balance sheet restructuring rather than negotiating a settlement position by position. The firm describes its own process a
[1] Second Wind Consultants
    https://tavily.com/knowledge/company/6hkRaGU4hHSR
    # Second Wind Consultants ID: 6hkRaGU4hHSR Website: www.secondwindconsultants.com Legal name: Second Wind Consultants Inc. Headquarters: Northampton, Massachusetts, United States LinkedIn: www.linkedin.com/company/second-wind-consultants · 1,642 followers Industry: Financial Services Industry codes:
[2] Nikita Perez - "People start to heal the moment they feel heard."
    https://www.linkedin.com/in/nikita-perez-a21719312
    ## Experience - Case Manager at Second Wind Consultants (Jul 2024 to present) - Special Education Teacher at Phoenix Charter Academy (Jan 2023 to Jan 2024) - Substance Use Counselor at Heath Care Resource Centers (Jan 2022 to Jan 2023) - Family Recovery Support Specialist Supervisor at Square One (S
[3] william (bill) a. brandt, jr. - DSI Consulting
    https://dsiconsulting.com/wp-content/uploads/2020/10/Bill-Brandt-Biography-2020.pdf
    Beard Group’s 21st Annual Distressed Investing Conference. Topic: “Municipal Debt Restructuring.” November 18: Newton, Massachusetts. Guest Lecturer, Boston College School of Law, Professor Ingrid Hillinger’s Business Bankruptcy Course. September 19: Chicago, Illinois. Luncheon Speaker, Chicago Club
[4] Illinois Lobbyist List
    https://www.ilsos.gov/content/dam/departments/index/lobbyist/lobbyistlist.pdf
    CHICAGO, IL 60640 TELEPHONE: [phone] FAX: CONTRACTUAL LAZARE, BEN RESILIENCE HEALTHCARE - WEST SUBURBAN MEDICAL CENTER, LLC 3 ERIE COURT OAK PARK, IL 60302 TELEPHONE: [phone] FAX: CONTRACTUAL LAZARE, BEN RESPIRATORY HEALTH ASSOCIATION 1440 W. WASHINGTON CHICAGO, IL 60607 TELEPHONE: (312)
[5] - EXAMINING CHALLENGES IN PUERTO RICO'S RECOVERY AND THE ROLE OF THE FINANCIAL OVERSIGHT AND MANAGEMENT BOARD
    https://www.govinfo.gov/content/pkg/CHRG-115hhrg27491/html/CHRG-115hhrg27491.htm
    much information on him. He is a debt restructuring director, is that correct? Ms. Jaresko. Yes, sir. Dr. Hice. OK. A little bit of his background, who is he? Ms. Jaresko. He is a Puerto Rican financial expert. He has worked for city, as well as for a few other investment banks. He has both municipa
[6] Untitled
    https://www.uscis.gov/sites/default/files/document/data/h-1b-fy09%20counts-employers.csv
    UPWIND TECH INC,1 UQUALITY AUTOMOTIVE PARTS CORP,1 UR INTERNATIONAL INC,1 URBAN COLLAGE INC,1 URBAN GREEN ENERGY INC,1 URBAN LIVING,1 URBAN LOGIC CONSULTANTS INC,1 URBAN PROMISE MINSTRIES,1 URBAN SANTUARY LLC,1 URBAN STRATEGIES INC,1 URBAN TECH ELECTRIC INC,1 URBANALL DEVOLPMENT GROUP LLC,1 URC ENTE
[
... (435 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0003-search.json`

2. `web_search` ""Traverse LLC" restructuring turnaround consulting firm location headquarters" → 8 results · 2.2 s

<details><summary>Results</summary>

```text
[0] Traverse LLC
    https://tavily.com/knowledge/company/CrN2ipW7VRO1
    # Traverse LLC ID: CrN2ipW7VRO1 Website: www.traversellc.com Legal name: Traverse LLC. Headquarters: Irvine, California, United States LinkedIn: www.linkedin.com/company/traverse-advisors · 32 followers Industry: Professional Services Company type: Privately Held Founded: 2005 Business model: B2B Sa
[1] Traverse LLC: Business Consulting & Restructuring Services
    https://www.traversellc.com
    Traverse is a consulting firm dedicated to providing corporate restructuring, interim management and transaction support. Our expert team has over 103 years of combined experience, which allows us to provide the highest quality advice, service and support to underperforming organizations seeking to 
[2] Traverse Consulting – Case Study – scotthillDesign – Graphic Design Atlanta & Photography
    https://scotthilldesign.com/portfolio_page/traverse-consulting-case-study
    ### Re-Branding – Website Design – Development Solutions ## Traverse LLC provides the highest quality advice, executable solutions, personalized service and support to middle market clients in order to help them achieve their goals with restructuring, interim management, and litigation support and f
[3] IN THE UNITED STATES BANKRUPTCY COURT FOR THE DISTRICT OF DELAWARE
    https://veritaglobal.net/yardbird/document/2611479260920000000000011
    1. I am a Managing Director of Traverse, LLC (“Traverse”) and the Chief Restructuring Officer (the “CRO”) for each of the Debtors in the above-captioned chapter 11 cases (the “Chapter 11 Cases”). I was appointed CRO of the Debtors on or around September 1, 2026. 2. I have over 28 years of experience
[4] Restructuring of Kerzner International Holdings ... - The M&A Advisor
    https://maadvisor.com/DITA/2013-DITA/7th_Annual_%20MA_%20Advisor_Turnaround_Awards_finalists_list.pdf
    GE Capital King & Spalding Lowenstein Sandler The Wicks Group Acquisition of American Laser Centers by Versa Capital Management, LLC Affiliate Greenberg Traurig, LLP American Laser Centers Bellus ALC Investments 1, LLC Landis, Rath & Cobb, LLP Mesirow Financial Consulting SSG Capital Advisors LLC Tr
[5] Team - Traverse Pointe Partners
    https://www.traversepointe.com/team
    to middle market companies. Prior to joining Mesirow Financial, Michael was in the Restructuring Advisory Services group at Giuliani Capital Advisors, where he provided turnaround consulting and crisis management advisory services to industrial and manufacturing clients, both in and out of bankruptc
[6] Home | Plante Moran
    https://www.plantemoran.com
    Restructuring & Turnaround Services Risk Management Senior Living Development Consulting (Living Forward) Strategy Supply Chain & Operations Technology Consulting Transaction Advisory Services Valuation Services [...] Restructuring & Turnaround Services Risk Management Senior Living Development Cons
[7] Roberta Cleary - LinkedIn
    https://www.linkedin.com/showcase/for
... (322 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 11; page reads left 12; qualify calls left 15; tool calls left 36._

### Turn 3 · at 41.3 s · 4,374 in / 359 out tokens · 14.2 s

> Neither Traverse (Irvine, CA) nor Second Wind (Northampton, MA) is Vermont-based. I'll search for Burlington-area distressed advisors and TMA Vermont connections.

1. `web_search` "financial advisor distressed company Burlington Vermont turnaround firm" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] ROCK POINT ADVISORS, LLC - Financial Advisor in Vermont, Burlington | WiserAdvisor
    https://www.wiseradvisor.com/financial-advisors/vermont/burlington/rock-point-advisors-llc/2004765
    Title: ROCK POINT ADVISORS, LLC - Financial Advisor in Vermont, Burlington | WiserAdvisor ## Financial Advisor. ## Retirement. ## Investing. ## Blog. ## Advisor Program. ## News. ## Contact. # ROCK POINT ADVISORS, LLC. About ROCK POINT ADVISORS, LLC. ROCK POINT ADVISORS, LLC is a Burlington, Vermont
[1] Hans Thomas - Financial Advisor in BURLINGTON, Vermont | AdvisorOS
    https://www.theadvisoros.com/advisors/vermont/burlington/hans-thomas-4187
    Title: Hans Thomas - Financial Advisor in BURLINGTON, Vermont | AdvisorOS # Hans Thomas. GAINGELS 10X CAPITAL DIVERSITY MANAGEMENT LLC·BURLINGTON, Vermont. GAINGELS 10X CAPITAL DIVERSITY MANAGEMENT LLC. 3 MAIN STREET, BURLINGTON, VT 05401CRD# 7564187Firm CRD# 319530. ### Profile Verification. Source
[2] Marc Bianchi - Financial Advisor in BURLINGTON, Vermont | AdvisorOS
    https://www.theadvisoros.com/advisors/vermont/burlington/marc-bianchi-4057
    Title: Marc Bianchi - Financial Advisor in BURLINGTON, Vermont | AdvisorOS # Marc Bianchi. 44 NORTH CAPITAL, LLC·BURLINGTON, Vermont. Clean record44 NORTH CAPITAL, LLC. 431 PINE STREET, BURLINGTON, VT 05401CRD# 7784057Firm CRD# 327552. ### Profile Verification. CRD #7784057 · 44 NORTH CAPITAL, LLC. 
[3] Burlington, Vermont Financial Firm | Vermont Financial Advisor | Financial Advisor Burlington VT
    https://www.onedayinjuly.com/burlington-vt-investment-office
    Title: Burlington, Vermont Financial Firm | Vermont Financial Advisor | Financial Advisor Burlington VT Foliage on the Burlington Vermont financial advisor office. ###### Our Financial Advisor Office at 77 College Street, Burlington VT. Foliage on the Lake Champlain Waterfront in Vermont. ###### Lak
[4] Find the Best Financial Advisors in Burlington, Vermont | Indyfin
    https://indyfin.com/financial-advisor/vermont/burlington
    ### Find a Financial Advisor near you. ### Best Financial Advisors in Burlington, Vermont. Living in Burlington, Vermont, can be a dream, but without a financial advisor in Burlington looking after your finances, you may have a rude awakening. Whether saving for a large expenditure or retirement pla
[5] Patricia Nebel Sokolowski - Financial Advisor in BURLINGTON, Vermont | AdvisorOS
    https://www.theadvisoros.com/advisors/vermont/burlington/patricia-sokolowski-8173
    Title: Patricia Nebel Sokolowski - Financial Advisor in BURLINGTON, Vermont | AdvisorOS # Patricia Nebel Sokolowski. WESTVIEW INVESTMENT ADVISORS, LLC·BURLINGTON, Vermont. Series 65Clean record19 years registeredWESTVIEW INVESTMENT ADVISORS, LLC. 95 COLLEGE ST, BURLINGTON, VT 05401CRD# 5338173Firm C
[6] PATHWAY FINANCIAL ADVISORS, LLC - Investment Advisor Firm in South Burlington, Vermont
    https://www.retirementplanning.net/retirement-planners/vermont/south-burlington/pathway-financial-advisors-llc/200428
... (807 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0005-search.json`

2. `web_search` "Turnaround Management Association Vermont chapter restructuring firm member" → 8 results · 2.0 s

<details><summary>Results</summary>

```text
[0] Certification Directory - TMA Member Portal
    https://my.turnaround.org/Directories/Certification-Directory
    The Turnaround Management Association (TMA) is the most professionally diverse organization in the corporate restructuring, renewal, and corporate health space.
[1] Britton, Robert A. | Paul, Weiss
    https://www.paulweiss.com/professionals/partners-and-counsel/robert-a-britton
    for the board of directors of Sears. Turnaround Management Association honored Bob with its 2020 “Transaction of the Year: Large Company” award for his work in the chapter 11 case of Trident USA. Bob’s work advising an ad hoc committee of senior secured noteholders in the successful chapter 11 reorg
[2] Turnaround Management Association
    https://tavily.com/knowledge/company/k7Q20ekLvTMF
    # Turnaround Management Association ID: k7Q20ekLvTMF Website: www.turnaround.org Headquarters: Chicago, Illinois, United States LinkedIn: www.linkedin.com/company/turnaround-management-association · 22,370 followers Industry: Non-profit Organizations Industry codes: SIC 86, 864, NAICS 81, 813 Compan
[3] TMA-New Jersey - Turnaround Management Association
    https://www.turnaround.org/newjersey
    The Turnaround Management Association (TMA) is the most professionally diverse organization in the corporate restructuring, renewal, and corporate health space.
[4] David Eaton - Independent Director and Restructuring Advisor
    https://www.linkedin.com/in/david-eaton
    ## Skills independent director, consumer products, guiding, crisis management, air operations, advisory, interim ceo, operations, turnaround management, investment banking, ceo, director, managing director, conflict resolution, retail ## Certifications - Prince2 Practitioner, AXELOS Global Best Prac
[5] Chapter Home Page
    https://my.turnaround.org/Chapters/Chapter-Home-Page?pa_chapterid=30200680-95CC-EC11-A7B5-0022482F86EF
    TMA-Northeast - About Us For businesses navigating critical turning points and transitions, TMA Northeast helps companies improve and get to the next level from any starting point. Inspired by the belief that every company can perform better with the right resources, TMANE is New England’s premier m
[6] Member Companies
    https://my.turnaround.org/Directories/Member-Companies
    SC SD TN TX UM UT VT VI VA WA WV WI WY YT {1} ##LOC\[OK]## {1} ##LOC\[OK]## ##LOC\[Cancel]## {1} ##LOC\[OK]## ##LOC\[Cancel]## [...] Member Login Not a Member Yet? Join Today My Cart Register Subscribe to Our Newsletter | Contact Us About Membership Chapters Directories Events Shop Education Directo
[7] Sign In
    https://my.turnaround.org/Security/Sign-In
    Member Login Not a Member Yet? Join Today My Cart Register Subscribe to Our Newsletter | Contact Us About Membership Chapters Directories Events Shop Education Have an account? Please sign in. Username / Email Password Remember Me Verification Code For your security, verification is required to acce
```

</details>

   - raw Tavily responses: `tavily/0006-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 9; page reads left 12; qualify calls left 15; tool calls left 34._

### Turn 4 · at 57.2 s · 6,216 in / 402 out tokens · 14.0 s

> The TMA directory has state filtering. I'll try reading it filtered to VT, and also search press releases naming Vermont-based restructuring advisors.

1. `read_page` https://my.turnaround.org/Directories/Member-Companies?state=VT → 910 characters (model saw 910), stored as `pages/7741ea220c88.txt` · 1.9 s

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

# Directories

### Search our Member Directory

|  |  |
| --- | --- |
|  | select |

##### About Us

![TMA Member Portal](/Portals/0/assets/images/logos/tma-logo-main.svg?ver=9iho8PcFF1LVZhnoncFAMw%3d%3d)

##### Site Links

##### Contact Info
```

</details>

   - raw Tavily responses: `tavily/0007-extract.json`

2. `web_search` ""Vermont" firm retained as financial advisor chapter 11 debtor bankruptcy "Vermont-based"" → 8 results · 3.4 s

<details><summary>Results</summary>

```text
[0] iSun, Inc. Chapter 11 Sale to Clean Royalties, LLC - England & Company
    https://englandco.com/isun
    Based in Williston, VT, iSun filed for Chapter 11 protection in the U.S. Bankruptcy Court for the District of Delaware in June 2024. England was retained as iSun’s investment banker and financial advisor for the purpose of arranging DIP financing, soliciting offers for iSun’s assets, and advising th
[1] Document1
    https://veritaglobal.net/zhi/document/2490377240622000000000001
    t. Such other functions as requested by the Committee or its counsel to assist the Committee in these chapter 11 case that are consistent with the role of a financial advisor and not duplicative of services provided by other professionals in this proceeding. 5. I believe that it is necessary for the
[2] Basics of Professional Retention and Compensation
    https://www.kirkland.com/sitefiles/kirkexp/publications/2361/document1/chapter%2011_2-05.pdf
    Special Counsel For one, §327(e) authorizes the trustee to appoint a firm as special counsel for a particular purpose. The typical example would be the case where debtor’s counsel is in the midst of litigation on the debtor’s behalf when the chapter 11 begins. The debtor wants to use that same couns
[3] Bankruptcy in Vermont FAQs | VTLawHelp.org
    https://vtlawhelp.org/bankruptcy-faqs
    Chapter 11 is also known as “reorganization.” This Chapter is usually used by businesses to give them a chance to catch-up on late payments while they continue to operate their businesses; sometimes, persons with very large debts will also file under this Chapter. Chapter 12 is a special chapter for
[4] In re KELTON MOTORS, INC., Debtor. - Bankruptcy Court
    https://www.vtb.uscourts.gov/sites/vtb/files/opinions/8800255_19891208.pdf
    family, DIP, and related Kelton family businesses: 1. Mr. Kelton and his family are shareholders of at least eight other Vermont corporations. Millions of dollars have circulated among and between these corporations. Issues of fraudulent conveyances, preferential transfers, and substantive consolida
[5] IN THE UNITED STATES BANKRUPTCY COURT FOR THE DISTRICT OF DELAWARE
    https://dfr.vermont.gov/sites/finreg/files/doc_library/LEAR-CAPITAL,-INC-694-SBRA--Chapter-11-Plan-Small-Business-Subchapter-V.pdf
    ## <u>Retention of Professionals</u> During the Chapter 11 Case, the Bankruptcy Court entered various orders authorizing the employment of various professionals to assist with the conduct and administration of the Chapter 11 Case and reorganization efforts, including but not limited to the following
[6] Dentons - Andrew Helman
    https://www.dentons.com/en/andrew-helman
    Email_me Connect on LinkedIn vcard Andrew Helman regularly serves as lead counsel to companies and official committees of unsecured creditors in chapter 11 cases, as well as borrowers and court-appointed fiduciaries in out-of-court restructurings and receiverships. He has particular experience in he
[7] Prescriptions for
... (382 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0008-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 8; page reads left 11; qualify calls left 15; tool calls left 32._

### Turn 5 · at 77.0 s · 7,530 in / 334 out tokens · 16.3 s

> The "veritaglobal.net" domain hosting CRO/financial advisor declarations looks like a restructuring firm itself. I'll check Verita Global's location and search for other Vermont-based CRO firms.

1. `web_search` ""Verita Global" restructuring CRO firm headquarters location" → 8 results · 1.6 s

<details><summary>Results</summary>

```text
[0] KCC
    https://tavily.com/knowledge/company/NO5bzdDiRebt
    # KCC ID: NO5bzdDiRebt Website: www.veritaglobal.com Headquarters: El Segundo, CA, United States LinkedIn: www.linkedin.com/company/kcc-llc · 4,016 followers Industry: Legal Services Industry codes: SIC 67, 673, NAICS 52, 525 Company type: Privately Held Parent company: GCP Capital Partners Holdings
[1] TROUBLED COMPANY REPORTER
    https://www.mckoolsmith.com/assets/htmldocuments/2025%2009%2009%20TOPS%20HOLDING%20Trustee%20Morgan%20Stanley%20d%20HSBC%20Agree%20to%20Settle.pdf
    If by mail, delivery, or delivered by hand: Powin LLC., et al. Claims Processing Center c/o KCC dba Verita Global 222 N Pacific Coast Highway Suite 300 El Segundo, CA 90245 Case Hotline: Toll-Free: [phone] International: [phone] If delivered by hand: Powin LLC., et al. Claims Processin
[2] Gibson Dunn and Moelis top their respective league tables in 1Q26 - US and Canada Restructuring Advisory Mandates Report - ION Analytics
    https://ionanalytics.com/insights/debtwire/gibson-dunn-and-moelis-top-their-respective-league-tables-in-1q26-us-and-canada-restructuring-advisory-mandates-report
    Moelis remained at the top of both the 1Q26 financial advisor rankings and the investment banking subcategory. FTI retained second place in the quarterly financial advisor ranking and first in the restructuring advisor / CRO subcategory with eight engagements. Claims agents Epiq Corporate Restructur
[3] [PDF] in the united states bankruptcy court - Stretto
    https://cases.stretto.com/public/x459/13912/PLEADINGS/1391210302580000000093.pdf
    with the Bankruptcy Code, the Bankruptcy Rules, the Bankruptcy Local Rules and further orders of the Court. 36. The employment and retention of FTI and the designation of Mr. Gray as the CRO are in the best interests of the Debtors and their estates and is a sound exercise of the Debtors’ business j
[4] Case Summary: First Brands Group Chapter 11
    https://bondoro.com/first-brands-group
    was appointed Chief Restructuring Officer (CRO) to guide the Company through its restructuring. [...] ##### Initial DIP Budget Source: Court filings ##### Key Parties Weil, Gotshal & Manges LLP (counsel); Alvarez & Marsal North America, LLC (financial advisor / CRO, Charles M. Moore); Lazard Frères 
[5] Team | Veritas Capital
    https://www.veritascapital.com/team
    Madison Miller is an Associate on the Private Equity team at Veritas Capital. Prior to joining Veritas, Madison was an Investment Banking Analyst at Perella Weinberg Partners in the Restructuring Group, where she focused on Chapter 11 and out-of-court restructurings. Madison holds a B.S., magna cum 
[6] ¨2¤G x7". c2«
    https://veritaglobal.net/avaya/document/2390088230214000000000067
    I am the Chief Restructuring Officer (“CRO”) of Avaya Holdings Corp. (“HoldCo”) and its affiliated debtors and debtors in possession
[7] ROLAND BERGER POSTS RECORD REVENUE IN A MORE DEMANDING MARKET ENVIRONMENT
    https://pressreleasehub.pa
... (404 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0009-search.json`

2. `web_search` "chief restructuring officer firm based in Vermont "VT" distressed advisory boutique" → 8 results · 2.8 s

<details><summary>Results</summary>

```text
[0] Asset Based Lending Industry News, Financial Articles, Blogs, Economic Data, Deal Tables, Company Directories for ABL Professionals
    https://www.abladvisor.com/news/category/37/3/bankruptcy
    Appointed Chief Restructuring Officer PKF Clear Thinking, the award-winning business advisory firm and subsidiary of PKF O’Connor Davies, one of the nation’s largest accounting, tax and advisory practices, announced that Joseph Marchese has been appointed Chief Restructuring Officer of... Read Story
[1] TROUBLED COMPANY REPORTER
    https://www.mckoolsmith.com/assets/htmldocuments/2025%2009%2009%20TOPS%20HOLDING%20Trustee%20Morgan%20Stanley%20d%20HSBC%20Agree%20to%20Settle.pdf
    The Debtors hired Weil, Gotshal & Manges LLP as their legal counsel; Hilco Real Estate, LLC as real estate advisor; Evercore Group L.L.C. as investment banker; FTI Consulting, Inc., and Michael Buenzow as chief restructuring officer; and Epiq Bankruptcy Solutions, LLC, as their claims and noticing a
[2] Our People - Blackstone
    https://www.blackstone.com/the-firm/our-people
    Prior to joining Blackstone in 2025, Ms. Chambers was a Managing Director at Guggenheim Securities, where she advised companies, sponsors, and creditors on restructuring, liability management, M&A, and financing transactions. Prior to that, she was a Vice President at Millstein & Company, a boutique
[3] About Us | WilliamsMarston
    https://williamsmarston.com/about-us
    Tim brings over 20 years of accounting and advisory experience to WilliamsMarston. Prior to WilliamsMarston, Tim was a Senior Consultant at Paradigm Advisory, LLC, a boutique advisory firm that provides complex accounting advisory solutions to middle market companies that are going through change, w
[4] Patrick Lagrange - Retired. Volunteering.
    https://www.linkedin.com/in/patrick-lagrange-29057711
    Headline: Retired. Volunteering. Current role: Select Board Member Seniority: Specialist, General Management Location: West Dover, Vermont, United States Experience: 29 years 1 month LinkedIn: · 1,144 followers Description: Seasoned executive with expertise in starting and building early-stage servi
[5] PERE America Summit 2022 | Events EN
    https://www.peievents.com/en/event/pere-america-2022/speakers/pratik-patel-pere-america22
    investment fund manager focused on distressed and deep value opportunities, where his role was to source, evaluate and restructure real estate debt investments and value assets. He was previously a vice president at Starwood Capital Group and an associate at Brown Brothers Harriman [...] Committed t
[6] the advisors' inner circle fund ii
    https://www.sec.gov/Archives/edgar/data/890540/000139834426007912/fp0098577-1_485bposixbrl.htm
    or the taking of similar action and where default on an obligation is a virtual certainty, for example due to automatic stay provisions. A rating on an obligation is lowered to ‘D’ if it is subject to a distressed debt restructuring. [...] or the taking of sim
... (424 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0010-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 6; page reads left 11; qualify calls left 15; tool calls left 30._

### Turn 6 · at 100.3 s · 9,435 in / 702 out tokens · 20.6 s

> Verita is KCC (CA) — a dead end. I'll search directly for M&A/restructuring boutiques located in Vermont cities.

1. `web_search` "investment banking boutique "Burlington, Vermont" M&A advisory firm" → 8 results · 2.1 s

<details><summary>Results</summary>

```text
[0] CHAMPLAIN INVESTMENT PARTNERS, LLC - Financial Advisor in Vermont, Burlington | WiserAdvisor
    https://www.wiseradvisor.com/financial-advisors/vermont/burlington/champlain-investment-partners-llc/2004911
    Title: CHAMPLAIN INVESTMENT PARTNERS, LLC - Financial Advisor in Vermont, Burlington | WiserAdvisor # CHAMPLAIN INVESTMENT PARTNERS, LLC. CHAMPLAIN INVESTMENT PARTNERS, LLC is a Burlington, Vermont based financial advisory firm with nearly $17,319,756,035 in assets under management and provides inve
[1] Investment Banking Firm of the Year (M&A Advisor Awards) — Grokipedia
    https://grokipedia.com/page/Investment_Banking_Firm_of_the_Year_MA_Advisor_Awards
    Investment Banking Firm of the Yearcategory has been part of the M&A Advisor Awards since the program's establishment in the early 2000s. The award reached its 23rd edition in 2024, providing a sustained annual recognition for excellence in middle-market and boutique investment banking advisory serv
[2] CHILDS Wins The M&A Advisor's Boutique Investment Banking Firm of the Year
    https://www.prnewswire.com/news-releases/childs-wins-the-ma-advisors-boutique-investment-banking-firm-of-the-year-300385713.html
    Title: CHILDS Wins The M&A Advisor's Boutique Investment Banking Firm of the Year Return to PR Newswire homepage. ## News Releases Overview. ## Multimedia Gallery. ## Auto & Transportation. ## View All Auto & Transportation. ## Business Technology. ## View All Business Technology. ## Entertain­ment 
[3] Investment Banking (Service Type: M & A Advisory) - Reviews 2026 | BankerAdvisor
    https://bankeradvisor.com/investment-banking/merger-advisory/page-11
    Title: Investment Banking (Service Type: M & A Advisory) - Reviews 2026 | BankerAdvisor # Investment Banking (Service Type: M & A Advisory). BCP Securities is a boutique investment banking firm based in Greenwich, Connecticut, founded in 1989. BDA is a premium provider of Asia-related advice to soph
[4] Nelson Advisors: Boutique European MedTech Investment Banking specialising in M&A Advisory
    https://www.healthcare.digital/single-post/nelson-advisors-boutique-european-medtech-investment-banking-specialising-in-m-a-advisory
    Title: Nelson Advisors: Boutique European MedTech Investment Banking specialising in M&A Advisory This report provides a detailed analysis of Nelson Advisors, a highly specialised mergers and acquisitions (M&A), partnerships and investment advisory firm. This model enables a nuanced understanding of
[5] Boutique Investment Banking Firm Jobs in United States (3,000+ Open Roles) | LinkedIn
    https://www.linkedin.com/jobs/boutique-investment-banking-firm-jobs
    Title: Boutique Investment Banking Firm Jobs in United States (3,000+ Open Roles) | LinkedIn Get notified about new Boutique Investment Banking Firm jobs in **United States**. # 3,000+ Boutique Investment Banking Firm Jobs in United States. - Vice President of Investor Relations. - Services and Infr
[6] Investment Banking Analyst, Stra
... (1,050 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0011-search.json`

2. `web_search` ""restructuring" OR "turnaround" advisory firm "Vermont" "LLC" -law -attorney boutique advisor" → 8 results · 2.4 s

<details><summary>Results</summary>

```text
[0] Home - Restructuring Law Advisory P.C.
    https://www.rla-pc.com
    Skip to content []( # We Solve Your Complex Problems # Who We Are Restructuring Law Advisory P.C. and RLA Consulting LLC are boutique legal and consulting practices specializing in bankruptcy and restructuring. Dan Kamensky, an Attorney and Founder of Restructuring Law Advisory P.C. and RLA Consulti
[1] Home - Restructuring Law Advisory P.C.
    https://rla-pc.com
    # We Solve Your Complex Problems # Who We Are Restructuring Law Advisory P.C. and RLA Consulting LLC are boutique legal and consulting practices specializing in bankruptcy and restructuring. Dan Kamensky, an Attorney and Founder of Restructuring Law Advisory P.C. and RLA Consulting LLC, is a tireles
[2] BDO USA Strengthens Turnaround & Restructuring Services with Acquisition of Loughlin Management Partners - Article | ABL Advisor
    https://www.abladvisor.com/articles/16802/bdo-usa-strengthens-turnaround-restructuring-services-with-acquisition-of-lough
    BDO USA, LLP, one of the nation’s leading accounting and advisory firms, announced the acquisition of Loughlin Management Partners & Co, Inc. (“LM+Co”), a boutique business advisory firm focused on corporate restructuring and turnaround services, interim management, as well as operational value crea
[3] PORTAGE POINT ADDS ROBIN CHIU FURTHER STRENGTHENING TURNAROUND & RESTRUCTURING PRACTICE
    https://www.prnewswire.com/news-releases/portage-point-adds-robin-chiu-further-strengthening-turnaround--restructuring-practice-301825146.html
    Title: PORTAGE POINT ADDS ROBIN CHIU FURTHER STRENGTHENING TURNAROUND & RESTRUCTURING PRACTICE # PORTAGE POINT ADDS ROBIN CHIU FURTHER STRENGTHENING TURNAROUND & RESTRUCTURING PRACTICE. Portage Point Partners (PRNewsfoto/Portage Point Partners)"). CHICAGO, May 16, 2023 /PRNewswire/ -- Portage Point 
[4] Keen-Summit Capital Partners Named "USA Real Estate Restructuring Advisor of the Year" by Global M&A Network - Keen-Summit Capital Partners LLC
    https://www.keen-summit.com/keen-summit-capital-partners-named-usa-real-estate-restructuring-advisor-of-the-year-by-global-ma-network
    Title: Keen-Summit Capital Partners Named "USA Real Estate Restructuring Advisor of the Year" by Global M&A Network - Keen-Summit Capital Partners LLC Keen-Summit Capital Partners Named “USA Real Estate Restructuring Advisor of the Year” by Global M&A Network. Keen-Summit Capital Partners has been n
[5] Attorney Jeffrey Goetz to be Honored by M&A Advisor | Blog Regarding Iowa Bankruptcy Law
    https://www.dickinsonbradshaw.com/blogs-articles/iowa-bankruptcy-law-blog/2024/01/25/attorney-jeffrey-goetz-to-be-honored-by-ma-advisor
    Title: Attorney Jeffrey Goetz to be Honored by M&A Advisor | Blog Regarding Iowa Bankruptcy Law Dickinson, Bradshaw, Fowler & Hagen, P.C. Dickinson, Bradshaw, Fowler & Hagen, P.C. Attorney Jeffrey Goetz to be Honored by M&A Advisor. Your use of the Dickinson Bradshaw blog postings does NOT create an
[6] MACCO Restruc
... (943 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0012-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 4; page reads left 11; qualify calls left 15; tool calls left 28._

### Turn 7 · at 137.1 s · 11,603 in / 1,336 out tokens · 34.4 s

> Still no Vermont HQ. I'll search business-for-sale/M&A advisory directories in Vermont and tavily company profiles for restructuring firms in VT.

1. `web_search` "restructuring advisory company Vermont crunchbase OR "company profile" headquarters Burlington" → 8 results · 1.3 s

<details><summary>Results</summary>

```text
[0] Outplacement Services In Burlington | Relevante
    https://relevante.com/outplacement-services/vermont/burlington
    Outplacement in Burlington, Vermont, is an employer-sponsored career transition program for employees leaving through a layoff, reduction in force, restructuring, merger, acquisition, site closure, or voluntary separation. Relevante pairs every Burlington participant with their own Certified Career 
[1] <u>Table of Contents</u>
    https://www.burlingtoninvestors.com/static-files/beb60404-8211-41c1-a4bc-dce48a1ffe10
    We own approximately 97 acres of land in Burlington and Florence, New Jersey on which we have constructed our corporate headquarters campus, which includes our new corporate headquarters, our previous corporate headquarters and our Burlington warehouse facility. We also own approximately 43 acres of
[2] Leonine Public Affairs: company profile, people and news · Leadbay
    https://www.leadbay.ai/company/leoninepublicaffairs.com
    Locations Headquarters: montpelier, vermont, united states (US) Offices: montpelier, vermont, united states (US), minneapolis, minnesota, united states (US), arlington, virginia, united states (US) Recent posts [...] Founders Steve Kimbell (co-founder, former cabinet member under Gov. Madeleine Kuni
[3] CWT
    https://tavily.com/knowledge/company/3EVOu799KMA7
    # CWT ID: 3EVOu799KMA7 Website: www.cwtv.com Legal name: Crunchbase Headquarters: Minnetonka, Minnesota, United States LinkedIn: www.linkedin.com/company/mycwt · 253,864 followers Industry: Travel Arrangements Company type: Privately Held Parent company: Global Business Travel Group, Inc. (www.amexg
[4] Investment Banking & M&A Advisors | Capstone Partners
    https://www.capstonepartners.com
    Over the past two decades, thousands of owners, investors, and creditors have trusted Capstone Partners to advise with their strategic decision-making in order to maximize financial outcomes at every stage of the corporate lifecycle. We have developed a fully integrated range of investment banking a
[5] Malory Lea - A&O Shearman
    https://www.aoshearman.com/en/people/malory-lea
    Our advice is informed by decades of experience working alongside the leading industry players in energy, life sciences, technology, financial services, private capital and more. Through our office network and our relationships with the world's best local law firms, we support our clients wherever t
[6] David Levy, Keen-Summit Capital Partners Summit Investment Management - National Association of Bankruptcy Trustees
    https://www.nabt.com/members?id=56188228
    | | | David Levy, Keen-Summit Capital Partners Summit Investment Management | | Profile Pages | | | | | | | | | --- | | | | | | | | | My Engagement | Groups Conferences Annual Conference 2021 Last updated: 12/27/2025 David Levy, Keen-Summit Capital Partners Summit Investment Management Business Part
[7] Careers | Raymond James
    https://www.raymondjames.com/careers
    Explore job opening
... (281 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0014-search.json`

2. `web_search` ""Vermont" business valuation M&A advisory boutique firm "distressed" OR "restructuring" OR "turnaround" company -wealth" → 8 results · 2.9 s

<details><summary>Results</summary>

```text
[0] Michael S. Stamer, Partner, Financial Restructuring | Akin
    https://www.akingump.com/en/lawyers-advisors/michael-s-stamer
    "Michael has the experience, vision and expertise to steer investors through the most complex restructurings." Chambers USA ## Education J.D., Rutgers School of Law - Newark, 1989 B.A., University of Vermont, 1986 - J.D., Rutgers School of Law - Newark, 1989 - B.A., University of Vermont, 1986 ## Cl
[1] News | National Franchise Sales
    https://www.nationalfranchisesales.com/news
    Thu, 1/8/2026 National Franchise Sales Vice President Michael Ingram outlines how franchise owners should proactively evaluate market conditions, operational readiness, and portfolio strategy to determine whether holding, divesting, or exiting makes sense heading into 2026. ### Restaurant M&A in 202
[2] Fenwick 2026 CLE Speaker Series | Fenwick
    https://www.fenwick.com/insights/events/2026-cle-speaker-series
    Join Fenwick M&A partner Victoria Lupu, M&A associate Zachary Portnoy, and Tax partner Will Skinner as we unpack the dynamics of a “merger of equals,” a structure that can offer strategic upside but requires careful planning and alignment. This session will walk through how companies evaluate whethe
[3] Form 10-K for United Airlines Holdings INC filed 02/12/2026
    https://chatnetzero.ai/pdf/United%20Airlines%20Holdings_10-K_2025.pdf
    |Changes in capacity or capacity issues|Financings (through Securities issuances or otherwise) and other events regarding the company’s Securities ( e.g., defaults on debt Securities, calls of Securities for redemption, repurchase plans, stock splits, public or private sales of additional Securities
[4] Bregal Milestone Backs Nethive and JoyComm Acquisition | Bregal Milestone
    https://www.bregalmilestone.com/news-insights/news/bregal-milestone-backs-nethive-with-majority-growth-investment-and-joycomm-acquisition
    Alvarez & Marsal, PedersoliGattai and Fineurop Soditic acted as financial, legal and M&A and debt advisors to Bregal Milestone, respectively. Deloitte acted as financial and legal advisor to Nethive's shareholders, assisting them on legal aspects and vendor due diligence. Klecha & Co. acted as the e
[5] Q1 Recap on Proposed Legislation Affecting Healthcare Consolidation | Insights | Holland & Knight
    https://www.hklaw.com/en/insights/publications/2026/03/q1-recap-on-proposed-legislation-affecting-healthcare-consolidation
    HB 7721 and SB 2459 expand on already-existing CPOM restrictions by expressly prohibiting unlicensed individuals, corporations, partnerships or other entities from owning a medical practice or employing healthcare licensees. The legislation also regulates contracts between medical practices and MSOs
[6] Holiday Payroll Schedule | CBIZ
    https://www.cbiz.com/services/advisory/human-capital-management/payroll/holiday-payroll-schedule
    CBIZ Benefits & Insurance Services is now a standalone company backed by New Mountain Capital. Building on a strong
... (617 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0013-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 2; page reads left 11; qualify calls left 15; tool calls left 26._

### Turn 8 · at 166.2 s · 13,379 in / 1,021 out tokens · 26.2 s

> Only 2 searches remain in budget. I'll use both to find VT-based distressed/turnaround advisory firms directly.

1. `web_search` "Burlington Vermont "crisis management" OR "interim management" OR "CRO" advisory firm small restructuring boutique" → 2 results · 4.0 s

<details><summary>Results</summary>

```text
[0] https://data.oregon.gov/api/views/q9zj-c8r2/rows.c...
    https://data.oregon.gov/api/views/q9zj-c8r2/rows.csv?accessType=DOWNLOAD
    ... MANAGEMENT AND INVESTMENT ADVICE,1-10,,1 SW COLUMBIA ST STE 500,PORTLAND,OR ... BURLINGTON WOODS DR STE 300,BURLINGTON,MA,01803,4543,PC1 1001007,1,08
[1] Panel of Appellate Heavyweights Review New York Top Court's ...
    https://assets.alm.com/32/3c/ca65f9d141f3b106715caf23f489/nylj022626a.pdf
    • Faegre Drinker has named partner Mike Pompeo as lead of the firm’s financial services sec-tor. He formerly led its finance and restructuring group. • Andrew Wein has joined Womble Bond Dickinson as a partner in the firm’s consumer financial services team. He joins from McGlinchey Stafford. • Nixon
```

</details>

   - raw Tavily responses: `tavily/0016-search.json`

2. `web_search` ""turnaround" OR "restructuring" consultants firm "Vermont" distressed business debt negotiation -bankruptcy court -law" → 1 results · 4.2 s

<details><summary>Results</summary>

```text
[0] assets
    https://www.sammonsfinancialgroup.com/docs/default-source/sfg-doc/2025-q1-nac.pdf?sfvrsn=cb091731_1
    May 15, 2025 — ... debt and equity was clarified. As a result of the adoption of the new guidance, the Company identified debt securities with an aggregate ...Read more
```

</details>

   - raw Tavily responses: `tavily/0015-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 0; page reads left 11; qualify calls left 15; tool calls left 24._

### Turn 9 · at 179.5 s · 13,876 in / 63 out tokens · 9.0 s

> I'll use my remaining page reads to mine lists of restructuring/turnaround firms and then screen any with Vermont ties.

1. `read_page` https://en.wikipedia.org/wiki/List_of_investment_banks → error: ValueError: refused: this site is on the never-read list · 0.0 s

2. `read_page` https://secondwindconsultants.com → 2,460 characters (model saw 2,460), stored as `pages/29a0b81d6672.txt` · 0.8 s

<details><summary>Page text the model saw</summary>

```text
# Resolving business distress, preserving value.

![](https://secondwindconsultants.com/wp-content/uploads/2025/12/ABFJTOPFIRMSRevitalizerBadge_New-300x300.png)

##### Debt Resolution & Business Relaunch

Preservation of Business Value

No longer reserved for the largest corporations, restructuring techniques fully resolve debt to preserve business value, jobs and owners—while avoiding the pitfalls of judicial processes.

##### Corporate Turnaround

The Point of Inflection

Turnaround defines the transitional moment between unsustainability and profitability; between stagnation and growth. Turnaround consulting and implementation are driven by fundamentals which clear the path to profitability.

##### Management Consulting

Accessible to all Businesses

Management consulting is structured as a partnership, offering transformative value without hourly fees. Performance, growth and sustainability are the results.

#### Merchant Cash Advance (MCA) Debt Resolution

## **Alliances**

An Alliance with Second Wind delivers a spectrum of benefits to any business professional by divorcing debt from the value of business operations.

#### ABL/Factor Alliance

Resolve subordinate debt to turn non transactable situations into pristine ones, putting you in first position.

#### Private Equity Alliance

Remove subordinate debt from assets to streamline transactions in your private equity model.

#### Trusted Advisor Alliance

Resolve unsupportable debt to preserve your clients and the value of their businesses.

#### Bank Special Assets Alliance

Exit underperforming / non-performing credits for maximum value—while fully avoiding the costs and reputational risk of formal liquidation.

#### M&A Alliance

Remove subordinate debt from assets to streamline closings and scale deal-flow.

## Industry **Leadership**

## Trusted **Media Resources**

## Success **Stories**

Learn how our methods deliver results with featured success stories and media highlights.

## Latest **Insights**

R
... (460 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0017-extract.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 0; page reads left 9; qualify calls left 15; tool calls left 22._

### Turn 10 · at 268.4 s · 14,565 in / 1,498 out tokens · 88.2 s

> Search budget is exhausted, so I'll mine directory pages directly for Vermont-listed advisors.

1. `read_page` https://www.turnaround.org/northeast → 5,408 characters (model saw 5,408), stored as `pages/76938367cfa9.txt` · 2.5 s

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

# Welcome To TMA-Northeast

### Chapter Events

##### [2026 TMA Northeast NOW Pre-Holiday Meetup](/Events/Calendar-Of-Events/Meeting-Home-Page?meetingid={274AAC44-1AE8-F111-84E9-00224821AB5A})

###### December 2026

**Tuesday, December 08, 2026 4:30 PM - 6:00 PM**
Eastern Standard Time

##### [2026 TMA Northeast Holiday Gala](/Events/Calendar-Of-Events/Meeting-Home-Page?meetingid={2AD4DED5-88C2-F111-AAAF-7C1E525B42BE})

###### December 2026

**Tuesday, December 08, 2026 6:00 PM - 9:00 PM**
Eastern Standard Time

The Langham Boston  
Boston, MA

[View All Events](/Events)

# CHAPTER SPONSORS[View All Chapter Sponsors](/Chapters/Chapter-Sponsors?pa_chapterid=30200680-95CC-EC11-A7B5-0022482F86EF)

![Blank Rome LLP](/Portals/0/assets/images/account/BlankRome2026.jpg)

##### Platinum

![Hollis Meddings Group](/Portals/0/assets/images/account/Hollis Meddings.jpg)

##### Platinum

![KCP Advisory Group LLC](/Portals/0/assets/images/account/KCPAltman.jpg)

##### Platinum

![Morgan Lewis & Bockius LLP](/Portals/0/assets/images/account/morganlewis1.jpg)

##### Platinum

![Opus Consulting Group](/Portals/0/assets/images/account/OpusConsultingGroup2026.png)

##### Platinum

![VRS Restructuring Services, LLC](/Portals/0/assets/images/account/VRS.png)

##### Platinum

![Armory Group, LLC](/Portals/0/assets/images/account/Armo
... (3,408 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0019-extract.json`

2. `read_page` https://bankeradvisor.com/investment-banking/vermont → 7,673 characters (model saw 6,000), stored as `pages/d88c15f50748.txt` · 2.9 s

<details><summary>Page text the model saw</summary>

```text
# Investment Banks

![AGC Partners logo](https://res.cloudinary.com/https-bankeradvisor-com/image/upload/q_auto:good,f_auto,c_limit,w_480/v1677076905/listingLogos/fmth60oz8s0lvjgi5x64.jpg "AGC Partners logo")

AGC Partners is a global technology focused investment banking firm based in Bostons and founded in 2003. AGC Partners has built a leading global tech boutique focused on the mid- and micro-cap M&A and growth financing markets. AGC Partners is the SaaS deal leader with 100 closed deals and 390 total completed transactions since its inception in 2003. AGC Partners has built a high-powered team of tech banking specialists with 20 partners across 10 offices, including London, New York, Boston, and San Francisco.

![Kuhn Capital logo](https://res.cloudinary.com/https-bankeradvisor-com/image/upload/q_auto:good,f_auto,c_limit,w_480/v1792868476/newsImages/file_pztmit.png "Kuhn Capital logo")

Kuhn Capital is an M&A advisor to owners of mid-market technology companies based in San Carlos, California, founded in 1987. Kuhn Capital offers buy-side and sell-side merger and acquisition advisory services, exit planning, sale readiness, valuations & fairness opinions, and other strategic advisory services.

Help others choose smarter — write a quick review!

![Wells Fargo logo](https://res.cloudinary.com/https-bankeradvisor-com/image/upload/q_auto:good,f_auto,c_limit,w_480/v1677077222/listingLogos/jd2miokp8oibpbbgicr6.jpg "Wells Fargo logo")

Wells Fargo & Company is a San Francisco-based multinational financial services firm providing consumer and commercial banking, wealth and investment management, and corporate and investment banking, including debt and equity capital markets and merger and acquisition advisory. Through Wells Fargo Capital Finance, the bank offers asset-based lending, factoring, and specialty finance, including revolving credit facilities, term loans, acquisition financing, and debtor-in-possession financing secured by accounts receivable, inventory, eq
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0018-extract.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 0; page reads left 7; qualify calls left 15; tool calls left 20._

### Turn 11 · at 327.6 s · 17,721 in / 2,393 out tokens · 56.3 s

> No VT firms so far. I'll mine local business directories (Expertise, Yellowpages) for Vermont turnaround/business consultants.

1. `read_page` https://www.yellowpages.com/burlington-vt/business-coaches-consultants → error: ValueError: could not read the page: Failed to fetch url · 0.9 s
   - raw Tavily responses: `tavily/0021-extract.json`

2. `read_page` https://www.expertise.com/vt/burlington/business-consultants → error: ValueError: could not read the page: 404 page not found · 1.2 s
   - raw Tavily responses: `tavily/0020-extract.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 0; page reads left 5; qualify calls left 15; tool calls left 18._

### Turn 12 · at 362.1 s · 17,913 in / 1,298 out tokens · 33.3 s

> Both directory reads failed. I'll try Manta's Vermont business-consulting category and BizBuySell's Vermont broker list.

1. `read_page` https://www.manta.com/mb_5_EF0000000N00/vermont/business_consulting_services → error: ValueError: could not read the page: Failed to fetch url · 0.9 s
   - raw Tavily responses: `tavily/0022-extract.json`

2. `read_page` https://www.bizbuysell.com/vermont/business-brokers/ → error: ValueError: could not read the page: 404 page not found · 1.5 s
   - raw Tavily responses: `tavily/0023-extract.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 0; page reads left 3; qualify calls left 15; tool calls left 16._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 406 | 323 | 10.2 s |
| act | 12 | 0 | 120,024 | 9,758 | 324.5 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 15 | 0 | 36.7 s |
| read_page | 9 | 5 | 12.8 s |

Totals: 363.7 s; 120,430 input and 10,081 output tokens; 0 model calls without token counts; about 23 Tavily credits.
