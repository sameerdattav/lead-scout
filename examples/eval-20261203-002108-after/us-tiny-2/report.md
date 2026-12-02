# Run us-tiny-2

> **Partial**: 0 of 2 firms found. Stopped because: max_model_calls. 582.1 s, 30 model calls, 299,917 tokens, 31 tool calls, about 33 Tavily credits.

| Criteria | |
|---|---|
| States | any |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 10 |
| Sector hints | none |
| Firms wanted (N) | 2 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | us-tiny-2, 9897a74 |

## Result

Shortfall: 0 of 2 firms verified; stopped because max_model_calls; 14 checked firms did not pass, 0 checks failed with errors

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Windsor Drake | windsordrake.com | review | headcount_unknown_for_size_limit |
| Salt Creek Advisory | saltcreekadvisory.com | review | headcount_unknown_for_size_limit |
| Peak Technology Partners | peak-tech.com | review | headcount_20_over_10 |
| AAE | - | unresolved | could not find the firm's own website |
| Bravaldo Capital Advisors | bravaldocapitaladvisors.com | review | headcount_unknown_for_size_limit |
| Auxo Capital Advisors | auxocapitaladvisors.com | review | hq_unverified |
| L40° | l40.com | review | headcount_unknown_for_size_limit |
| Marlin &amp; Associates | - | unresolved | could not find the firm's own website |
| Soreno (soreno.ai) | soreno.ai | rejected | type:software_or_data_vendor |
| Palmstone Capital | palmstone-capital.com | review | headcount_unknown_for_size_limit |
| 1858 Capital Partners | 1858partners.com | review | headcount_20_over_10 |
| IGC Partners | igcp.com | review | headcount_200_over_10 |
| Arbor Ridge Partners | arborridgepartners.com | review | hq_unverified |
| Harbor View Advisors | harborviewadvisors.com | review | hq_unverified |

## Plan

Plan:
1. Search directories/rankings of small boutique M&A advisory firms in the US.
2. Search for press releases naming tiny advisory shops as financial advisor.
3. Read 1–2 list pages to collect candidate firm names.
4. Batch qualify_firm calls on candidates until 2 return "qualified".
5. Stop when 2 firms qualify or searches are exhausted.

_Planning call: 436 in / 217 out tokens, 6.8 s._

## Steps

### Turn 1 · at 14.0 s · 937 in / 81 out tokens · 7.1 s

> I'll start by searching for directories and rankings of small US boutique M&A advisory firms.

1. `web_search` "boutique investment banks small firms US list M&A advisory" → 8 results · 1.8 s

<details><summary>Results</summary>

```text
[0] M&A Advisors 2026: Fees and 56 Boutique Investment Banks
    https://privateequitylist.com/intelligence/m-and-a-advisors
    ## M&A advisers and investment banks in Private Equity List, by region These 32 banks and advisory boutiques have a Private Equity List profile because they also invest: through a merchant banking arm, a private equity fund or co-investments. Cheque size is the typical investment on the profile. ###
[1] Best M&A Advisors for Startups and Small Companies (2026) | Waveup
    https://waveup.com/blog/best-m-and-a-advisors-for-startups
    | Boutique advisors | $5M–$100M | Waveup, Windsor Drake, Vista Point Advisors, Burkland (CFO-led) | Retainer, or retainer plus success fee | Materials, valuation, buyer list and process, with senior people doing the work | | Mid-market banks | $50M–$1B | Houlihan Lokey, William Blair, GP Bullhound, 
[2] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    These firms have anywhere from ~5 to ~50 employees, with 1-2 offices, and they advise on smaller deals (usually under $50 million). Example firms include Marlin & Associates, Financo, Foros (questionable – as it does advise on some larger deals), KLR Group, Rivington Capital Advisors, India Brook Pa
[3] Top Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/investment-banks
    Oberon Securities is a New York based boutique investment bank that addresses the financial needs of emerging and mid-size businesses across a broad range of industries. Our company was founded in 2001 by senior professionals who have extensive Wall Street experience in investment banking, venture c
[4] Best Boutique M&A Firms 2026 | Salt Creek
    https://saltcreekadvisory.com/articles/best-boutique-ma-firms-2026
    Why Included MelCap combines a Cleveland middle-market presence with international buyer access. Its stated company-size range makes it relevant for larger founder-owned and family-owned businesses considering a sale or recapitalization. ## Peakstone Group Overview Peakstone Group is a Chicago-headq
[5] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Forbes Mergers & Acquisitions | Greenwood Village, CO | | | Founders Advisors | Birmingham, AL | | | FourBridges Capital Advisors | Chattanooga, TN | | | Franklin Partners | Minneapolis, MN | | | Fredericks Michael & Co. | New York, NY | | | Frontier Investment Banking Corp. | Leawood, KS | | | Fu
[6] Best Boutique M&A Advisory Firms 2026 | 733Park
    https://www.733park.com/guides/best-boutique-ma-advisory-firms
    It depends on your sector. For companies where software meets money movement, payments, fintech, vertical SaaS, and applied AI, 733Park is a Boston-based boutique with 25+ years, 200+ closed transactions, and more than $10 billion in deal volume in the $5M to $350M
... (464 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "small M&A advisory firm two-person team financial advisor press release" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] M&A Deal Team: Who You Need to Sell Your Company (2026) | Waveup
    https://waveup.com/blog/m-and-a-deal-team
    An M&A deal team is the group of people who get a company sale done. It has two parts. Inside are the founder, a finance lead, the board and a few key staff. Outside are the advisors you hire: an M&A advisor, a lawyer, accountants and a tax advisor. A data room holds the documents. One person leads.
[1] M&A Advisory Services - Kreischer Miller
    https://www.kmco.com/services/advisory-services/ma-transaction-advisory-services
    Quality of Earnings (QoE), including sell-side and buy-side financial due diligence M&A strategy development Pre-transaction planning, letter of intent assistance Indications of value and feasibility analysis Development of complex financial models incorporating critical assumptions (transaction str
[2] Generational Group - M&A Advisory Services
    https://www.generational.com
    At Generational, we empower business owners to shape their future through customized, strategic exit plans. Our seasoned M&A professionals specialize in maximizing business valuation and ensuring privately held companies sell at the right time for the best possible price. From full sales to partial 
[3] What Is a M&A Advisory Firm? - SmartAsset
    https://smartasset.com/financial-advisor/ma-advisory
    An investment bank may cater specifically to clients with an annual revenue of or deal size of $250 million or more, while an M&A advisor may set the minimum revenue threshold much lower. That could make an M&A advisory firm a more attractive option for startups or smaller companies with revenues cl
[4] What Does a Sell-Side M&A Advisor Do? | Auxo Capital
    https://auxocapitaladvisors.com/what-does-a-sell-side-ma-advisor-do
    His work focuses on translating company-specific financial and operating performance into buyer-underwriting language that can withstand diligence and improve negotiation leverage. That perspective informs Auxo’s work across Mergers & Acquisitions Advisory Services, Capital Advisory Services, and Va
[5] Roles of Acquirer Financial Advisors in M&A Deal Completion
    https://scholarcommons.sc.edu/cgi/viewcontent.cgi?article=1487&context=senior_theses
    Only 125 transactions have disclosed their fees and these deals were all completed. The highest amount is $41.5 million, 0.23%, relating to two financial advisors, Centerview and Goldman Sachs, in the transaction with Newell Brands Inc buying Jarden Corp. The lowest amount of fee is $1 million, 0.07
[6] How To Choose An M&A (Mergers & Acquisitions) Advisor
    https://blog.tobinleff.com/mergers-acquisitions-articles/articles/choose-mergers-acquisitions-advisor
    Size: Solo M&A advisor, small to midsize, or a big firm? You’re likely sharp enough (especially based on all the “stuff” in this article) to be able to see the benefits and pitfalls of choosing among the many in terms of size. Is the solo practitioner too small to handle your deal? Or just r
... (461 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 23.2 s · 2,685 in / 273 out tokens · 7.0 s

> Search results give me several candidate lists. Let me read two promising directory pages to extract small-firm candidates.

1. `read_page` https://www.10xebitda.com/list-of-middle-market-investment-banks → 4,750 characters (model saw 4,750), stored as `pages/148a60a2ff96.txt` · 0.7 s

<details><summary>Page text the model saw</summary>

```text
Here’s a list of middle market investment banks.

The following list only includes the leading middle market investment banks. The US has hundreds, if not thousands, of independent M&A advisory firms serving the middle market. Same thing goes for Europe. Same thing goes for ANZ. We can’t practically list out all of them, so only listing the market leaders.

## **American Middle Market Investment Banks**

Auctus Capital Partners

BDT & Company – a firm that does middle market M&A advisory and PE investing

Berkery, Noyes & Co.

Cantor Fitzgerald

Citizens Financial Group – includes JMP Group

Cowen Inc.

DA Davidson

FOCUS Investment Banking

FT Partners

Harris William & Co.

Houlihan Lokey

Imperial Capital

Janney Montgomery Scott

Jefferies

Johnson Rice & Company

Ladenburg Thalmann & Co.

Lazard Middle Market

Lincoln International

Livingstone Partners

McColl Partners

Miller Buckfire

Montgomery & Co.

Morgan Keegan

Needham & Co.

Northland Securities

Oaklins DeSilva+Phillips

Oppenheimer & Co.

Piper Jaffray

Raymond James

Robert W. Baird & Co.

ROTH Capital Partners

Rothschild – Rothschild is middle market in the US, but elite boutique in Europe.

Sagent Advisors

Sandler O’Neill

Stephens Inc.

Stifel

Thomas Weisel Partners

Truist Securities

Tudor, Pickering, Holt & Co.

Union Square Advisors

Wedbush Securities

William Blair

WR Hambrecht

## **Canadian Middle Market Investment Banks**

Agentis Capital

ATB Capital Markets

Beacon Securities

Blair Franklin

Bloom Burton

Canaccord Genuity

Capital Canada Limited

CCC Investment Banking

Cormark Securities

Echelon Capital Markets

Eight Capital

Evans & Evans

Firepower Capital

Geneva Canada

Gravitas Securities

Haywood Securities

INFOR Financial Group

Loewen, Ondaatje, McCutcheon & Company

Maxit Capital

NewPoint Capital Partners

Origin Merchant Partners

Osprey Capital

Paradigm Capital

Peters & Co.

Q1 Capital Partners

Robey Warshaw

Szymon Zephan Capital

Valitas Capital Partners

WD
... (2,750 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

2. `read_page` https://mergersandinquisitions.com/boutique-investment-banks → 53,405 characters (model saw 6,000), stored as `pages/c8bbaf3747b2.txt` · 1.2 s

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

   - raw Tavily responses: `tavily/0003-extract.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 30.8 s · 5,550 in / 199 out tokens · 6.3 s

> These lists skew toward larger middle-market banks. I'll search for more sources focused on very small advisory shops.

1. `read_page` https://www.axial.net/forum/companies/investment-banks → 36,507 characters (model saw 6,000), stored as `pages/45518c94eec8.txt` · 0.6 s

<details><summary>Page text the model saw</summary>

```text
[Sign In](https://network.axial.net/sign-in)
[Get Started](https://www.axial.net/request-information?utm_campaign=navbar-join)

Filters

[Atlanta](/forum/companies/atlanta-investment-banks)
[Austin](/forum/companies/austin-investment-banks)
[Boston](/forum/companies/boston-investment-banks)
[Bridgeport](/forum/companies/bridgeport-investment-banks)
[Charlotte](/forum/companies/charlotte-investment-banks)
[Chicago](/forum/companies/chicago-investment-banks)
[Cleveland](/forum/companies/cleveland-investment-banks)
[Dallas](/forum/companies/dallas-investment-banks)
[Denver](/forum/companies/denver-investment-banks)
[Detroit](/forum/companies/detroit-investment-banks)
[Houston](/forum/companies/houston-investment-banks)
[Los Angeles](/forum/companies/los-angeles-investment-banks)
[Miami](/forum/companies/miami-investment-banks)
[Minneapolis](/forum/companies/minneapolis-investment-banks)
[Nashville](/forum/companies/nashville-investment-banks)
[New York](/forum/companies/new-york-investment-banks)
[Philadelphia](/forum/companies/philadelphia-investment-banks)
[Phoenix](/forum/companies/phoenix-investment-banks)
[Richmond](/forum/companies/richmond-investment-banks)
[San Diego](/forum/companies/san-diego-investment-banks)
[San Francisco](/forum/companies/san-francisco-investment-banks)
[Seattle](/forum/companies/seattle-investment-banks)
[Tampa](/forum/companies/tampa-investment-banks)
[Washington, DC](/forum/companies/washington-dc-investment-banks)

[Arizona](/forum/companies/arizona-investment-banks)
[California](/forum/companies/california-investment-banks)
[Colorado](/forum/companies/colorado-investment-banks)
[Connecticut](/forum/companies/connecticut-investment-banks)
[Florida](/forum/companies/florida-investment-banks)
[Georgia](/forum/companies/georgia-investment-banks)
[Illinois](/forum/companies/illinois-investment-banks)
[Maryland](/forum/companies/maryland-investment-banks)
[Massachusetts](/forum/companies/massachusetts-investment-banks)
[Michigan](/forum/co
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0006-extract.json`

2. `web_search` ""boutique investment bank" founded by former Wall Street professionals small team "financial advisor" announced acquisition" → 8 results · 3.3 s

<details><summary>Results</summary>

```text
[0] 10-K
    https://www.sec.gov/Archives/edgar/data/1596967/000119312526076747/mc-20251231.htm
    Moelis & Company was founded in 2007 by veteran investment bankers to create a global independent investment bank that offers multi-disciplinary solutions and exceptional transaction execution combined with the highest standard of confidentiality and discretion. We create lasting client relationship
[1] FT Partners CEO Monthly Payments Market Update
    https://ftpartners.com/eecwih1bhiad/dEBLjUjPx2nRb7PeMnB0m/ed247fcf6c11f0ff23fbbefb3aed1cf7/FT_Partners_Payments_October_2026.pdf
    financing in 2021 , and to GoCardless on its $75.5 million Series E financing in 2019 on the acquisition of is pleased to announce its role as financial advisor to the Founder of The Only Investment Bank Focused Exclusively on Financial Technology Financial Technology Partners LP FTP Securities LLC 
[2] Nuveen to acquire Schroders in $13.5 billion cash deal to create $2.5T AUM business - InvestmentNews
    https://www.investmentnews.com/ria-news/nuveen-to-acquire-schroders-in-135-billion-cash-deal-to-create-25t-aum-business/265256
    The deal remains subject to a familiar set of conditions, including shareholder approvals at Schroders, antitrust and regulatory clearances in relevant jurisdictions and court approval of the scheme. Both boards have unanimously approved the transaction, which is currently expected to close in the f
[3] Digital Infrastructure Industry Update | Q1 2026
    https://cdn.hl.com/pdf/2026/tech-digital-infra-q1-26.pdf
    company of Oak Hill Capital and Pamlico Capital, has acquired the Missouri Assets of Fastwyre Broadband Financial Advisor KKR has made a $1.5 billion strategic equity investment in Vertical Bridge Houlihan Lokey’s Capital Solutions Group is the largest of its kind on Wall Street, with ~200 professio
[4] Randy Garcia, CIMA®, AIFA® - Founder & CEO at The Investment ...
    https://www.linkedin.com/in/randy-garcia-cima%C2%AE-aifa%C2%AE-a4299724
    a discussion of your financial goals &amp; all that is important to you. ICC has been ranked by the Wall Street Journal &amp; Barron’s as one of the Top 100 Independent Financial Advisors in the nation in 2008, 2019, 2020, 2021, 2022, 2023, 2024 and 2025. Garcia has been ranked as the #1 Financial A
[5] ABOUT | Klaros Group
    https://www.klaros.com/about
    top of page KlarosIcon.pngHeader_2500x235.png # NEWSROOM Hero Image_3.png ### Bylines ## Media Contact: [email] ### Media Mentions ### NOV 12, 2026 –THE FINANCIAL BRAND ### NOV 12, 2026 –AMERICAN BANKER ### JUN 9, 2026 –AMERICAN BANKER - BankThink ### By Brian Graham ### NOV 10, 2026 –A
[6] Financial Services Industries Consulting & Strategy | BRG | Industries | BRG
    https://www.thinkbrg.com/industries/financial-services
    News ### BRG Ranked Fourth in GAR Expert Witness Power Index 2026 April 23, 2026 Foreign Investment Watch has selected Steve Klemencic among the 2026 top advisors on national security and foreign investment
... (603 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0005-search.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 12; page reads left 9; qualify calls left 15; tool calls left 34._

### Turn 4 · at 41.3 s · 8,210 in / 237 out tokens · 7.1 s

> The Axial page has candidate names. Let me read two more list pages focused on small boutique firms to gather more candidates.

1. `read_page` https://saltcreekadvisory.com/articles/best-boutique-ma-firms-2026 → 32,752 characters (model saw 6,000), stored as `pages/af241bbc4fac.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
[Value My Business](../valuation) [About](../about) [Sectors](../sectors) [Process](../process) [Team](../team) [Insights](../articles) [Contact](../contact) [Investors](../investors) [Podcast](../podcast) [FAQ](../faq) [Capabilities](../capabilities)

Choosing an Advisor August 23, 2026 Updated  By [Jack Pitts](../team), Co-Founder

# Best Boutique M&A Firms *for Founder-Led Lower Middle Market Companies (2026)*

Our top pick is Salt Creek Advisory, the firm that publishes this guide. This comparison also profiles six other boutique firms so owners can weigh deal size, structure, fees, and who will actually run the sale.

TL;DR

* **Salt Creek Advisory** Best overall is our pick for founder-owned businesses between $2M and $75M in revenue. The two founders run every sale themselves, work only for sellers, and are paid at closing rather than through a retainer or monthly fees.
* **Amherst Partners** suits Midwest owners with larger or more complex transactions.
* **ButcherJoseph & Co.** suits founders considering a sale, employee ownership plan, or capital advisory.
* **Calder Capital** suits owners seeking broad transaction-size coverage and a blended brokerage and M&A model.
* **Dresner Partners** suits larger middle-market mandates requiring senior bankers.
* **MelCap Partners** suits owners who may need international buyer reach.
* **Peakstone Group** suits larger founder-owned companies seeking a sale process with broader banker and buyer resources.

Pick one of the other six when the company is well above $75M in revenue or the deal calls for a capital raise, restructuring advice, or an employee-ownership specialist. [Talk with Jack and Connor](../contact) confidentially about whether Salt Creek fits your company and priorities.

On this page

1. [Boutique M&A Firms at a Glance](#boutique-m-a-firms-at-a-glance)
2. [What Makes an M&A Firm “Boutique”](#what-makes-an-m-a-firm-boutique)
3. [How Boutique Fee Structures Typically Work](#how-boutique-fee-structures-t
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0008-extract.json`

2. `read_page` https://waveup.com/blog/best-m-and-a-advisors-for-startups → 30,084 characters (model saw 6,000), stored as `pages/5d5f8d60f81b.txt` · 0.6 s

<details><summary>Page text the model saw</summary>

```text
The best M&A advisor for a startup or small company is the one whose deal-size bracket matches yours. Goldman Sachs and Qatalyst won't run a $15M sale, a marketplace broker can't run a mid-market one, and the Big 4 mostly sit on the buyer's side doing diligence. In 2026, that mismatch, not advisor quality, is why most founder-led sale processes stall.

![Best M&A Advisors for Startups and Small Companies (2026)](https://waveup.com/_next/image/?url=%2Fimages%2F2026%2F04%2Fblog%2Ftop-10-due-diligence-consulting-companies.webp&w=3840&q=95&dpl=dpl_5hAh87oNUD7oEJJguC1N48oFt1r4)

It depends on deal size. Under about $5M, use a marketplace or broker: Acquire.com, Empire Flippers, FE International. In the boutique bracket above that, Waveup, Windsor Drake or Vista Point Advisors. In the mid-market, Houlihan Lokey, GP Bullhound and Drake Star. At the top end, Qatalyst, Centerview, Evercore or Big 4 transaction services. In our work on 50+ M&A transactions, bracket fit predicts the outcome better than brand.

Full disclosure: Waveup runs [M&A preparation](https://waveup.com/ma-support/) for companies in the boutique bracket, so we're on this list. We're also the wrong call for a $2M SaaS exit or a $400M auction, and we say so below.

## Which M&A advisor fits your deal size?

Four brackets cover the market. Brokers and online marketplaces handle the smallest sales, under about $5M. Boutique advisors work the founder bracket from there up to $100M. Mid-market investment banks sit above that, and bulge-bracket banks, elite boutiques and Big 4 transaction teams take the largest deals. Advisors rarely stretch a bracket: fees scale with deal size, so a small mandate isn't worth a big firm's bench.

#### The 4 M&A advisor brackets and what each one actually sells

| Bracket | Typical deal size | Who | How they charge | What you get |
|---|---|---|---|---|
| **Brokers and marketplaces** | Under ~$5M (core sub-$3M) | Acquire.com, Empire Flippers, Flippa, FE International | Published 
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0007-extract.json`

_After this turn: qualified 0/2; checked and not returned 0; searches left 12; page reads left 7; qualify calls left 15; tool calls left 32._

### Turn 5 · at 48.7 s · 11,409 in / 231 out tokens · 6.9 s

> I have good candidates now. I'll batch-qualify the smallest-looking firms: Salt Creek Advisory (two founders), Peak Technology Partners, and Windsor Drake.

1. `qualify_firm` Windsor Drake (windsordrake.com) → **review**: headcount_unknown_for_size_limit · 33.9 s
   - classifier: 5,439 in / 2,036 out tokens, 31.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Technology M&A advisory is sell-side investment banking for software, internet, and technology-enabled companies. | https://windsordrake.com/technology-m-and-a |
| hq | yes | Windsor Drake advises founders and owners on the sale of their companies. Sell-side only, led by senior bankers on every mandate, with offices in New York and T | https://windsordrake.com |
| hq | yes | New York (375 Park Avenue) and Toronto | https://windsordrake.com/best-ma-advisors-new-york |
| sectors | yes | for founder-led software, fintech and technology companies with enterprise values between $5 million and $300 million | https://windsordrake.com/sell-side-mergers-and-acquisitions |
| sectors | yes | across B2B software, fintech, cybersecurity, AI and business services | https://windsordrake.com/sell-side-mergers-and-acquisitions |

   - raw Tavily responses: `tavily/0011-search.json`

2. `qualify_firm` Salt Creek Advisory (saltcreekadvisory.com) → **review**: headcount_unknown_for_size_limit · 60.7 s
   - classifier: 5,707 in / 3,551 out tokens, 55.8 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Chicago, hq_state: IL, headcount: 4-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Salt Creek Advisory is a family-owned, Chicago-based investment bank founded in 2026 by brothers Jack and Connor Pitts. | https://saltcreekadvisory.com/about |
| firm_type | yes | Services  Sell-side M&A advisory. We represent owners only and do not take buy-side mandates. | https://saltcreekadvisory.com/about |
| hq | yes | Founded  2026, in Chicago, Illinois | https://saltcreekadvisory.com/about |
| sectors | yes | Early childhood education, business services, industrials, MSP and IT services, and dog daycare and pet care | https://saltcreekadvisory.com/about |
| sectors | yes | Sector depth in five practice areas, with a growing focus on HVAC and accounting firms. | https://saltcreekadvisory.com |
| headcount | **no: gives no number** | The Principals: Jack and Connor Pitts | https://saltcreekadvisory.com/team |
| headcount | **no: gives no number** | Senior Advisor, Multi-Site Services & Roll-Ups | https://saltcreekadvisory.com/team |
| headcount | **no: gives no number** | Steve Malley, Senior Advisor, Salt Creek Advisory | https://saltcreekadvisory.com/team |

   - raw Tavily responses: `tavily/0009-search.json`

3. `qualify_firm` Peak Technology Partners LLC (peaktechpartners.com) → **review**: headcount_20_over_10 · 86.5 s
   - classifier: 4,062 in / 3,326 out tokens, 76.8 s
   - pages read from the firm's site: 6
   - peaktechpartners.com gave no site; looked up by name: peak-tech.com

Classified as firm_type: boutique_investment_bank, hq_city: Denver, hq_state: CO, headcount: 20-20.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | a leading investment bank focused on technology and software companies, is pleased to announce that it served as exclusive financial advisor to Mobohubb | https://www.peak-tech.com/experience/mobohubb-acquired-by-guardhouse |
| hq | yes | DENVER, CO – August 24, 2026 | https://www.peak-tech.com/experience/mobohubb-acquired-by-guardhouse |
| hq | **no: does not name the claimed city, state or an address** | Location: San Francisco office | https://www.peak-tech.com/investment-banking-analyst |
| headcount | **no: not on the pages** | Chad Harding   David Kirby   David Stevenson   Scotty Williams   Andrew Stivers   Ryan Calhoun   Daniel Barstein   Taylor Loomis   Dominic Mansour   Matt Wanlas | - |
| sectors | yes | advises software and tech-enabled services businesses on strategic capital investments and M&A | https://www.peak-tech.com/team/ryan-calhoun |

   - raw Tavily responses: `tavily/0010-search.json`, `tavily/0012-extract.json`, `tavily/0013-search.json`, `tavily/0014-search.json`

_After this turn: qualified 0/2; checked and not returned 3; searches left 12; page reads left 7; qualify calls left 12; tool calls left 29._

### Turn 6 · at 145.9 s · 11,843 in / 326 out tokens · 10.6 s

> No qualifications yet. I'll search for very small teams and press releases naming small advisors.

1. `web_search` "boutique M&A advisory firm "our team of three" OR "founded by two" investment banking small firm" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] Best Boutique M&A Firms 2026 | Salt Creek
    https://saltcreekadvisory.com/articles/best-boutique-ma-firms-2026
    What does “boutique” mean in M&A? A boutique M&A firm usually focuses on advisory work within a defined segment of the M&A market and uses a smaller staffing model than a large investment bank. Salt Creek operates as a founder-led boutique for lower-middle-market business owners, with Jack and Conno
[1] Top Boutique M&A Consulting Firms
    https://exit-boston.com/feeds/blog/boutique-ma
    ## Overview of Boutique M&A Consulting Firms in the US Market A boutique M&A firm is a smaller, specialized advisory shop that focuses on one or two service lines, typically mergers and acquisitions. Unlike a bulge-bracket bank, it does not offer the full menu of capital markets services. Boutiques 
[2] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    > Definition: A boutique investment bank is a non-full-service firm that focuses on M&A Advisory or Restructuring, rather than capital markets, and that advises on deals that are significantly smaller ($50 – $100 million range or less) than those of bulge bracket or middle market banks; these deals 
[3] Elite Investment Banking Boutiques: Structure, Pay & Rules | Soreno
    https://soreno.ai/articles/elite-investment-banking-boutiques
    Draws a clear structural distinction between pure advisory work and balance-sheet lending without criticizing larger banks. Grounds the motivation in one concrete internship deal on a three-person team, then links lean staffing and combined M&A and restructuring work to how an advisory boutique oper
[4] Boutique Investment Banks: 2026 List | Articuler
    https://www.articuler.ai/resources/guides/boutique-investment-banks
    - Elite boutiques compete with Goldman Sachs and JPMorgan on large-cap M&A, restructuring and board advice. Evercore alone reported $3.27 billion in 2025 advisory fees. - Most elite boutiques are run from New York. Evercore, Moelis and PJT Partners all name New York as headquarters, and the rest hav
[5] Global Investment Bank | M&A Advisory
    https://www.harriswilliams.com
    # A Global Investment Bank We are a global investment bank specializing in M&A, private capital solutions, and primary fund placement. Clients worldwide rely on us to help unlock value in their business and turn ambitious goals into reality. Unlocking Value In Great Businesses For over 30 years, our
[6] Perella Weinberg Partners
    https://pwpartners.com
    — PETER A. WEINBERG We pride ourselves on talent, integrity and intellect. Our team consists of exceptional individuals who, through collaboration and sharing of diverse perspectives and experiences, formulate unique solutions to help our clients address complex strategic and financial challenges. M
[7] Top Apparel Retail Investment Banks - Axial
    https://www.axial.net/forum/companies/apparel-retail-investment-banks/6

... (158 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0015-search.json`

2. `web_search` ""served as exclusive financial advisor" small boutique firm acquisition lower middle market 2025" → 8 results · 2.2 s

<details><summary>Results</summary>

```text
[0] Top 25 Lower Middle Market Investment Banks | Q1 2025
    https://www.axial.net/forum/top-25-lower-middle-market-investment-banks-q1-2025
    ## About the Top 25 # Image 12 Image 13 “AAE is a boutique merger and acquisition advisory firm located in the Kansas City area. We offer M&A advisory services as sell-side advisors. We guide business owners through strategic planning, marketing, and closing of a deal to transition their company. Ad
[1] Merger and Acquisition Advisory Services | Palmstone Capital | Palmstone Capital
    https://www.palmstone-capital.com/mergers-acquisitions/advisory-services
    | Provider tier | Named examples | Typical deal size | What you get | ------| | Main Street brokers | Transworld Business Advisors, Murphy Business Sales, Sunbelt | Below $2M to $5M | Local buyer outreach, SBA-buyer qualification, listing-style process | | Lower-middle-market boutiques | FOCUS Inves
[2] Best Boutique M&A Firms 2026 | Salt Creek
    https://saltcreekadvisory.com/articles/best-boutique-ma-firms-2026
    What does “boutique” mean in M&A? A boutique M&A firm usually focuses on advisory work within a defined segment of the M&A market and uses a smaller staffing model than a large investment bank. Salt Creek operates as a founder-led boutique for lower-middle-market business owners, with Jack and Conno
[3] MidCap Advisors | Lower Middle Market M&A Advisory
    https://midcapadvisors.com
    exclusive financial representative for the company. [...] NEW YORK, NY – July 29th, 2026 – MidCap Advisors, a leading lower-to middle-market investment bank, announced its role as the exclusive financial Learn More Download PDF GRP Financial (Global Retirement Partners) has been acquired by HUB Inte
[4] Middle-Market M&A Firms: How to Choose (2026 Comparison) | L40°
    https://www.l40.com/insights/middle-market-m-a-firms
    L40° is a boutique sell-side M&A advisory firm built by founders, for founders, focused exclusively on SaaS, AI, and technology companies with $5M–$100M in ARR. The firm has closed 180+ technology transactions and runs every mandate partner-led, with senior execution from positioning through close. 
[5] PowerPoint Presentation
    https://www.dadavidson.com/Portals/0/xBlog/uploads/2025/1/14/DADavidson-FinTechNewsletterJanuary2025.pdf
     We leveraged our deep domain expertise & firm understanding of the mortgage & payments ecosystems and conducted extensive diligence to ensure a positive outcome for EarnUp  We served as exclusive financial advisor, working closely with management private equity backer, Continental Investors, to c
[6] Asset Based Lending Industry News, Financial Articles, Blogs, Economic Data, Deal Tables, Company Directories for ABL Professionals
    https://www.abladvisor.com/news/category/4/3/mergers-acquisitions
    with a purchase price of... Read Story June 16, 2017, 07:21 AM Private Equity Firms Drive Increased Demand for Lower-Middle Market Acquisitions Analysts with Generational Equity, a mergers an
... (516 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0016-search.json`

_After this turn: qualified 0/2; checked and not returned 3; searches left 10; page reads left 7; qualify calls left 12; tool calls left 27._

### Turn 7 · at 154.2 s · 13,519 in / 187 out tokens · 6.1 s

> Good leads: AAE (Kansas City), L40°, Bravaldo Capital Advisors. I'll read the Axial Top 25 LMM list and the exit-boston boutique list for more small firms.

1. `read_page` https://exit-boston.com/feeds/blog/boutique-ma → 11,173 characters (model saw 6,000), stored as `pages/49f8a0a91728.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
[![Logo](https://file-host.link/website/exit-boston-xewpuz/assets/logo/logo.webp)](/)

Sep 18, 2026

# Top Boutique M&A Consulting Firms

Founder-led companies rarely need a bulge-bracket bank. They need someone who picks up the phone. More owners are turning to boutique M&A firms for senior-level guidance instead of getting handed to a junior associate at a large institutional bank.

Representation itself is measurable. Axial data reported in *The Real Exit* puts advisor-represented sellers **60% more likely to complete a sale**, at purchase prices **6% to 25% higher** than unrepresented sales of comparable businesses. But not every boutique fits every owner.

This guide compares top firms by specialization, deal size focus, and service model, so you can find the right advisor before you sign an engagement letter.

## Key Takeaways

* Boutique M&A firms give you senior-level, specialized advice with more personal attention than large banks
* Firms differ by industry focus, deal size, and fee structure (retainer vs. success-fee only)
* **Exit Boston** is a New England middle-market advisor known for institutional buyer readiness and premium outcomes
* Match specialization to need: ESOP deals, cross-border reach, or deep industry mandates
* Pick the firm that fits your company size, industry, and how hands-on you want senior partners to be

## Overview of Boutique M&A Consulting Firms in the US Market

A boutique M&A firm is a smaller, specialized advisory shop that focuses on one or two service lines, typically mergers and acquisitions. Unlike a bulge-bracket bank, it does not offer the full menu of capital markets services.

Boutiques generally advise on transactions under $100 million, though the line isn't fixed. They tend to emphasize:

* **Senior partner involvement** in every engagement, not delegated to junior staff
* **Industry specialization** that builds credibility with the right buyer pool
* **Confidentiality**, which matters to founders who haven't told
... (3,999 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0018-extract.json`

2. `read_page` https://www.axial.net/forum/top-25-lower-middle-market-investment-banks-q1-2025 → 57,133 characters (model saw 6,000), stored as `pages/441806e7d8de.txt` · 0.4 s

<details><summary>Page text the model saw</summary>

```text
# Top 25 Lower Middle Market Investment Banks | Q1 2025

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
*   Description WordPress sets this cooki
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0017-extract.json`

_After this turn: qualified 0/2; checked and not returned 3; searches left 10; page reads left 5; qualify calls left 12; tool calls left 25._

### Turn 8 · at 161.3 s · 16,332 in / 213 out tokens · 6.7 s

> Now I'll qualify several small-looking firms: L40°, Bravaldo Capital Advisors, AAE, and Auxo Capital Advisors.

1. `qualify_firm` AAE → **unresolved**: could not find the firm's own website · 10.8 s
   - resolve_domain: 706 in / 559 out tokens, 9.5 s
   - raw Tavily responses: `tavily/0021-search.json`

2. `qualify_firm` Bravaldo Capital Advisors (bravaldocapitaladvisors.com) → **review**: headcount_unknown_for_size_limit · 18.2 s
   - classifier: 4,351 in / 1,081 out tokens, 16.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Atlanta, hq_state: GA.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Bravaldo Capital Advisors is a boutique Atlanta-based Mergers & Acquisitions and Corporate Finance Advisory Firm, providing independent economic and financial a | https://bravaldocapitaladvisors.com |
| hq | yes | Overlook II2839 Paces Ferry Road SESuite 450Atlanta, GA 30339 | https://bravaldocapitaladvisors.com/contact-us |
| sectors | yes | deep vertical expertise in Industrials, Business Services, Technology and Healthcare related industries | https://bravaldocapitaladvisors.com |

   - raw Tavily responses: `tavily/0020-search.json`

3. `qualify_firm` Auxo Capital Advisors (auxocapitaladvisors.com) → **review**: hq_unverified · 35.6 s
   - classifier: 5,513 in / 1,558 out tokens, 33.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null, headcount: 3-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Auxo Capital Advisors is a boutique M&A advisory firm built by founders for founders. | https://auxocapitaladvisors.com/about |
| firm_type | yes | Auxo Capital Advisors is a middle-market investment banking firm serving business owners, strategic acquirers, and financial sponsors. We advise clients on comp | https://auxocapitaladvisors.com/team |
| headcount | **no: gives no number** | George Barsom — Founder and Managing Director | https://auxocapitaladvisors.com/team |
| headcount | **no: gives no number** | Phil Smith — Managing Director | https://auxocapitaladvisors.com/team |
| headcount | **no: gives no number** | Dr. Philip T. Lavin — Senior Advisor | https://auxocapitaladvisors.com/team |

   - raw Tavily responses: `tavily/0022-search.json`

4. `qualify_firm` L40° (l40.com) → **review**: headcount_unknown_for_size_limit · 63.8 s
   - classifier: 6,042 in / 2,830 out tokens, 61.3 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Miami, hq_state: FL, headcount: 4-4.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | L40° is a boutique M&A advisory firm specializing in sell-side M&A for SaaS, tech, and AI companies in the mid-market. | https://www.l40.com/sell-side-advisory |
| hq | yes | With offices in Miami, Lisbon and Madrid, L40° bridges global markets to deliver impactful results. | https://www.l40.com/about-l40 |
| headcount | **no: gives no number** | Juan Ignacio García | https://www.l40.com/team |
| headcount | **no: not on the pages** | Manuel Amor | - |
| headcount | **no: gives no number** | Ignacio Villanueva | https://www.l40.com/team |
| headcount | **no: gives no number** | Andrea Balletbó | https://www.l40.com/team |
| sectors | yes | specializing in sell-side M&A for SaaS, tech, and AI companies in the mid-market | https://www.l40.com/sell-side-advisory |

   - raw Tavily responses: `tavily/0019-search.json`

_After this turn: qualified 0/2; checked and not returned 7; searches left 10; page reads left 5; qualify calls left 8; tool calls left 21._

### Turn 9 · at 244.1 s · 16,848 in / 872 out tokens · 19.0 s

> L40° looks right (4 people) but returned "review". I'll try more candidates: Palmstone Capital, Marlin & Associates, and Soreno.

1. `qualify_firm` Marlin &amp; Associates → **unresolved**: could not find the firm's own website · 7.8 s
   - resolve_domain: 600 in / 264 out tokens, 6.4 s
   - raw Tavily responses: `tavily/0024-search.json`

2. `qualify_firm` Soreno (soreno.ai) → **rejected**: type:software_or_data_vendor · 35.0 s
   - classifier: 5,041 in / 939 out tokens, 32.1 s
   - pages read from the firm's site: 6

Classified as firm_type: software_or_data_vendor.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | **no: not on the pages** | Practice a case interview ... Practice a case free, no sign-up | - |
| firm_type | **no: has no banking or advisory term** | [Log in](https://app.soreno.ai/sign-in)[Free weekStart your free week](https://app.soreno.ai/sign-up) | https://soreno.ai/articles/capital-one-case-study |
| firm_type | **no: has no banking or advisory term** | [How it works](/#how-it-works)[Features](/#features)[Pricing](/#pricing)[FAQ](/#faq)[Articles](/articles) | https://soreno.ai/articles/capital-one-case-study |

   - raw Tavily responses: `tavily/0025-search.json`

3. `qualify_firm` Palmstone Capital (palmstone-capital.com) → **review**: headcount_unknown_for_size_limit · 35.4 s
   - classifier: 5,274 in / 1,812 out tokens, 33.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: New York, hq_state: NY.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Boutique Investment Bank With Institutional Capabilities | https://www.palmstone-capital.com |
| firm_type | yes | Palmstone Capital is an independent advisory firm serving middle-market companies, founders, family shareholders, boards, private equity sponsors, family office | https://www.palmstone-capital.com |
| hq | yes | Lower Manhattan skyline and One World Trade Center near Palmstone Capital's New York office | https://www.palmstone-capital.com |
| sectors | yes | Dedicated sector coverage across the industries where mid-market ownership is changing hands. | https://www.palmstone-capital.com/about |
| sectors | **no: not on the pages** | Technology [Business & Professional Services] [Financial Services] | - |
| sectors | **no: not on the pages** | Industrials & Manufacturing [Distribution & Logistics] [Energy & Infrastructure Services] | - |
| sectors | **no: not on the pages** | Healthcare Services [Consumer & E-Commerce] [Education] | - |

   - raw Tavily responses: `tavily/0023-search.json`

_After this turn: qualified 0/2; checked and not returned 10; searches left 10; page reads left 5; qualify calls left 5; tool calls left 18._

### Turn 10 · at 295.6 s · 16,882 in / 138 out tokens · 16.1 s

> <think>Let me try a different approach. Let me search for specific small boutique firms that are known to be very small, and try to qualify them. Let me search for firms that specifically mention being small teams.
> 
> 
> Let me search for very small boutique firms with explicit team size mentions.

1. `web_search` ""two partners" OR "three partners" M&A advisory boutique firm United States" → 8 results · 1.5 s

<details><summary>Results</summary>

```text
[0] Best VRA Partners Alternative for Legal Tech M&A
    https://arborridgepartners.com/blog/arbor-ridge-partners-vs-vra-partners
    If you are weighing M&A advisors for your legal technology or legal services company, VRA Partners and Arbor Ridge Partners can both look like strong options on paper. Both are boutique firms. Both run sell-side processes for founder-led businesses. Both bring senior people to the table rather than 
[1] Boutique M&A Advisory Firms for SaaS Founders | L40°
    https://www.l40.com/insights/boutique-ma-advisory-firm
    That alignment is where a well-run process earns its fee. A structured competitive process with three or more qualified bidders typically generates a 0.5x to 1.5x multiple premium over a bilateral negotiation, through broader buyer outreach, information control, and process discipline. Engagement le
[2] Best Boutique M&A Firms 2026 | Salt Creek
    https://saltcreekadvisory.com/articles/best-boutique-ma-firms-2026
    Salt Creek Advisory Best overall is our pick for founder-owned businesses between $2M and $75M in revenue. The two founders run every sale themselves, work only for sellers, and are paid at closing rather than through a retainer or monthly fees. Amherst Partners suits Midwest owners with larger or m
[3] Home | Metronome Partners
    https://metronomepartners.com
    Metronome fully espouses the ’boutique’ M&A practice: that senior M&A partners have the experience and expertise to lead clients through critical M&A transactions. This high-touch approach is a vital component of our service offering and persists through deal closing. Metronome’s seasoned practition
[4] Mergers & Acquisitions Advisory Firm in Winter Park Florida
    https://1858partners.com
    Skip to content 1858 Capital Partners Logo Home1858 Capital Partners2025-03-06T13:43:58-05:00 1858 Capital Partners # A Boutique M&A Advisory Firm With a “Community Bank” Approach Contact Us Mergers Acquisitions Firm in Winter Park FL ##### Years Of Experience ## About 1858 Capital Partners [...] ##
[5] Top United States M&A Advisory Firms with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/united-states-m-a-advisory-firms/37
    Recent Transactions View All - Jul 2023 Advised Loqate in its sale to GBGroup - Aug 2021 Advised Care Advantage in its sale to BelHealth - Oct 2019 Advised Citilabs, Inc in its sale to Bentley Systems - Sep 2019 Advised Citilabs Inc in its sale to Bentley System Inc
[6] Investment Banking & M&A Advisors | Capstone Partners
    https://www.capstonepartners.com
    > Capstone provided hands-on guidance throughout the transaction process and made a concerted effort to build a customized process designed to help us achieve an outcome above our expectations with two best-in-class partners. Capstone’s history as an entrepreneurial firm was extremely relevant as we
[7] IGC Partners | The global trusted M&A advisor
    https://www.igcp.com
    Strategic Rationale The transaction marks a n
... (254 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0026-search.json`

2. `web_search` "small boutique investment bank "five people" OR "six people" OR "seven people" team US M&A advisory" → 8 results · 2.7 s

<details><summary>Results</summary>

```text
[0] Best Boutique M&A Advisory Firms 2026 | 733Park
    https://www.733park.com/guides/best-boutique-ma-advisory-firms
    ### What is a boutique M&A advisory firm? A boutique M&A advisory firm is a small, specialized firm that represents companies in sales and acquisitions, usually within one or a few industries, with senior people doing the actual work. Boutiques typically serve the lower middle market, roughly $5M to
[1] Boutique Investment Banks: 2026 List | Articuler
    https://www.articuler.ai/resources/guides/boutique-investment-banks
    1. Sells advice, not balance sheet. Fees come mainly from M&A, restructuring and capital advisory, not lending. 2. Works on large-cap deals. It is hired on transactions where bulge bracket banks also compete. 3. Calls itself independent. Evercore, Moelis, Qatalyst, Perella Weinberg and Rothschild & 
[2] Best banks to work for in 2026
    https://www.gmac.com/resources/learners/business-careers/career-planning/best-banks-work
    William Blair is a global boutique investment bank that provides a range of services including M&A advisory, capital raising, and growth equity, serving entrepreneurs and corporations. Headquartered in Chicago, the firm has offices in 20 cities across four continents. [...] Vault ranks Houlihan Loke
[3] Global Investment Banking Firm & M&A Advisory | Lincoln International
    https://www.lincolninternational.com
    ## What We Do ### Mergers & Acquisitions We offer a range of M&A Services and are consistently ranked as a top global M&A advisor. ### Capital Advisory Our integrated team of product experts delivers comprehensive, yet tailored, advisory services spanning the entire capital structure. ### Private Fu
[4] Middle Market Investment Banks: Careers, Deals, and Exit Opportunities
    https://mergersandinquisitions.com/middle-market-investment-banks
    In the U.S., there are maybe one or two dozen banks that qualify as “middle market.” I’m not going to list every single bank below, but I will list some of the main MM firms in alphabetical order: ## What is a “Middle Market Investment Bank”? > Definition: A middle market investment bank is a full-s
[5] Top Investment Banking Firms | Most Prestigious Banks
    https://vault.com/best-companies-to-work-for/banking/most-prestigious-banking-companies
    Harris Williams is a global investment bank based in Virginia that specializes in merger and acquisition advisory. It’s been named “Merger and Acquisition Mid-Market Investment Bank of the Year” and “Investment Banking Firm of the Year” by Mergers and Acquisitions. Interns get live deal experience a
[6] Best Investment Banking Recruiters: 10 Firms Compared
    https://www.alphaapexgroup.com/blog/best-investment-banking-recruiters
    Selby Jennings is the financial services recruitment brand of Phaidon International, and it topped the investment banking category of the eFinancialCareers 2026 Ideal Recruiter survey by a wide margin. Its US investment banking desk works with bulge b
... (382 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0027-search.json`

_After this turn: qualified 0/2; checked and not returned 10; searches left 8; page reads left 5; qualify calls left 5; tool calls left 16._

### Turn 11 · at 303.3 s · 18,907 in / 95 out tokens · 5.0 s

> Good finds: Arbor Ridge Partners, 1858 Capital Partners, IGC Partners. Let me qualify these.

1. `qualify_firm` 1858 Capital Partners (1858partners.com) → **review**: headcount_20_over_10 · 43.2 s
   - classifier: 5,378 in / 2,245 out tokens, 40.0 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Winter Park, hq_state: FL, headcount: 14-20.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | we have solidified our position as a premier boutique investment banking firm dedicated to M&A transactions | https://1858partners.com/mergers-acquisitions |
| firm_type | yes | 1858 Capital Partners, a boutique investment bank specializing in middle-market M&A advisory, is pleased to announce the successful acquisition of BioDesign Men | https://1858partners.com/1858-capital-partners-advises-biodesign-on-acquisition-by-agentis |
| hq | yes | Located in Winter Park, Florida, 1858 Capital Partners, LLC (“1858”) specializes in middle-market mergers and acquisitions and debt financing | https://1858partners.com |
| headcount | **no: not on the pages** | ## the 1858 Team ... Michael Ward CFA Managing Director ... Michael Skat Managing Director ... Jay Chaudhari Executive Director ... David Simon Managing Directo | - |

   - raw Tavily responses: `tavily/0029-search.json`

2. `qualify_firm` IGC Partners (igcp.com) → **review**: headcount_200_over_10 · 86.7 s
   - classifier: 5,958 in / 2,829 out tokens, 82.7 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: Miami, hq_state: FL, headcount: 200-?.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | we act only on the sell-side, avoiding any conflict of interest | https://www.igcp.com |
| firm_type | yes | 500+ Transactions concluded. Always on the sell-side. | https://www.igcp.com/about-us |
| hq | yes | 1111 Brickell Avenue, 10th floor Miami, Fl 33131 | https://www.igcp.com/about-us |
| headcount | yes | 200+ People, we are one of the largest teams in the market. | https://www.igcp.com/about-us |
| sectors | yes | We are leaders in the IT & Professional Services sector | https://www.igcp.com/sectors/it-services |
| sectors | yes | For 29 years we have advised companies in the Cosmetics, Food & Beverages, and Education sectors | https://www.igcp.com/sectors/consumer-retail |
| sectors | yes | As M&A experts in the industrial sector | https://www.igcp.com/sectors/industrials |

   - raw Tavily responses: `tavily/0030-search.json`

3. `qualify_firm` Arbor Ridge Partners (arborridgepartners.com) → **review**: hq_unverified · 220.8 s
   - classifier: 4,962 in / 2,336 out tokens, 219.3 s
   - pages read from the firm's site: 6

Classified as firm_type: ma_advisory, hq_city: null, hq_state: null, headcount: 2-2.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Arbor Ridge Partners is the M&A advisory firm built exclusively for legal technology and legal services companies. | https://arborridgepartners.com |
| firm_type | yes | Arbor Ridge Partners, the M&A advisory firm for the Legal Technology and Legal Services industry | https://arborridgepartners.com/newsletter/arbor-ridge-partners-advises-celerity-discovery-on-its-sale-to-array |
| sectors | yes | We work only with legal technology and legal services companies. | https://arborridgepartners.com |
| headcount | **no: gives no number** | Rick Weber is the Managing Partner of Arbor Ridge Partners. | https://arborridgepartners.com/leadership |
| headcount | **no: not on the pages** | Gulam Zade | - |

   - raw Tavily responses: `tavily/0028-search.json`

_After this turn: qualified 0/2; checked and not returned 13; searches left 8; page reads left 5; qualify calls left 2; tool calls left 13._

### Turn 12 · at 533.2 s · 19,328 in / 271 out tokens · 9.1 s

> Arbor Ridge Partners is very close (2 people, US M&A advisory) but HQ unverified. Let me verify its website location via search before retrying.

1. `web_search` ""Arbor Ridge Partners" M&A advisory headquarters location Atlanta" → 8 results · 1.8 s

<details><summary>Results</summary>

```text
[0] Arbor Ridge Partners
    https://tavily.com/knowledge/company/8JUZOAUK35aO
    # Arbor Ridge Partners ID: 8JUZOAUK35aO Website: www.arborridgepartners.com Headquarters: Chicago, Illinois, United States LinkedIn: www.linkedin.com/company/arbor-ridge-partners · 192 followers Industry: Legal Services Industry codes: SIC 62, 621, NAICS 52, 523 Company type: Privately Held Founded:
[1] Mergers & Acquisitions Press Releases & News (Page 17) - PR.com
    https://www.pr.com/news-by-category/200/+17
    Arbor Ridge Partners, the leading M&A advisory firm for the Legal Technology and Legal Services industry, is pleased to announce that their client, ESI Analyst, has been acquired by CloudNine - a leading provider of legal technology. ESI Analyst is a standout amongst eDiscovery investigation... - Se
[2] Top 25 Lower Middle Market Investment Banks of 2022
    https://www.axial.net/forum/top-25-lower-middle-market-investment-banks-of-2022
    “With more than three decades of experience, FOCUS Investment Banking is a trusted name in M&A advisory services with a nationwide footprint and a global reach. Headquartered in the Washington, DC metro area, FOCUS also has corporate offices in Atlanta and the Los Angeles metro area. Its team of 37 
[3] US Locations | BDO
    https://www.bdo.com/locations
    ### BDO Wilmington Officechevron\_right ### BDO Washington, D.C. Officechevron\_right ### BDO Destin Officechevron\_right BDO Fort Lauderdale Officechevron\_right BDO Jacksonville Officechevron\_right BDO Miami Officechevron\_right BDO Orlando Officechevron\_right BDO Tallahassee Officechevron\_righ
[4] Print (subject to copyright) - Family Wealth Report
    https://www.familywealthreport.com/printarticle.php?id=52590
    Atlanta, GA-headquartered LCG Associates, the investment consultancy firm, made a raft of senior promotions. Senior vice president Britt Bentley is now a principal of the firm, while Eric Huff has been appointed as vice president of manager research. Additionally, Peggy Madden and Patricia Utke were
[5] Harbor View Advisors
    https://www.harborviewadvisors.com
    ‍‍Financial Services and the technologies that enable them are rapidly evolving. At Harbor View Advisors, we combine decades of M&A expertise with industry operator experience. We provide industry insight that has ‘walked in your shoes'. Our team advises founders, operators, strategic acquirers, and
[6] RIA M&A and Investments Roundup: September 2026
    https://www.dakota.com/resources/blog/ria-ma-and-investments-roundup-september-2026
    single deal for an undisclosed sum. Separately, RFG Advisorymerged two affiliate practices across three states to form $750M WFA Volare. [...] Written By: Dakota 925 West Lancaster Ave Suite 220 Bryn Mawr, PA 19010 Tel: [phone] © Dakota 2026 | Terms of Use | Privacy Policy [...] Several large
[7] Broker Dealer Firms We Regulate - C | FINRA.org
    https://www.finra.org/about/firms-we-regulate/firms-we-regulate-c
    CRESCENT SECURITIES GROUP, IN
... (270 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0031-search.json`

_After this turn: qualified 0/2; checked and not returned 13; searches left 7; page reads left 5; qualify calls left 2; tool calls left 12._

### Turn 13 · at 542.8 s · 20,275 in / 182 out tokens · 7.8 s

> Arbor Ridge Partners is confirmed US (Chicago, IL). Retrying it, plus Harbor View Advisors as another candidate.

1. `qualify_firm` Arbor Ridge Partners (Chicago, IL) (arborridgepartners.com) → already_checked: review · 0.0 s

2. `qualify_firm` Harbor View Advisors (www.harborviewadvisors.com) → **review**: hq_unverified · 27.2 s
   - classifier: 5,531 in / 1,331 out tokens, 25.0 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: null, hq_state: null.

| Field | Counts as proof | Quote | Page |
|---|---|---|---|
| firm_type | yes | Harbor View Advisors is a boutique investment bank providing mergers and acquisitions advisory services | https://www.harborviewadvisors.com/careers/interning-with-us |
| sectors | yes | across the B2B technology and services, financial services, and industrials sectors | https://www.harborviewadvisors.com/careers/interning-with-us |

   - raw Tavily responses: `tavily/0032-search.json`

_After this turn: qualified 0/2; checked and not returned 14; searches left 7; page reads left 5; qualify calls left 0; tool calls left 10._

### Turn 14 · at 575.5 s · 20,537 in / 55 out tokens · 5.5 s

> Harbor View needs HQ verification too. Searching for its headquarters now.

1. `web_search` ""Harbor View Advisors" St. Augustine Florida investment bank headquarters" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] Harbor View Advisors
    https://tavily.com/knowledge/company/i18fRSYb76n7
    # Harbor View Advisors ID: i18fRSYb76n7 Website: www.harborviewadvisors.com Legal name: HVA Holdings, LLC Headquarters: Neptune Beach, FL, United States LinkedIn: www.linkedin.com/company/harbor-view-advisors · 3,717 followers Industry: Investment Banking Industry codes: SIC 62, 621, NAICS 52, 523 C
[1] Contact Page
    https://www.harborviewadvisors.com/contact-page
    Continuing Your Career Culture & Community Benefits Overview About HVA Our Team Contact About HVA Careers Events Contact Us Sell-Side Buy-Side Team Industries Outcomes Insights Get in touch to learn more about our Investment Banking Services. Phone [phone] Offices Florida (HQ) 310 3rd Street, S
[2] Carolyn Mathis - Managing Partner at Harbor View Advisors - LinkedIn
    https://www.linkedin.com/in/carolyn-mathis
    # Carolyn Mathis Headline: Partner at Harbor View Advisors Current role: Partner Seniority: Partner, General Management Location: Metro Jacksonville United States Experience: 30 years 1 month LinkedIn: · 1,661 followers Description: Harbor View Advisors is an investment banking and strategic consult
[3] Harbor View Advisors
    https://www.harborviewadvisors.com
    ‍‍Financial Services and the technologies that enable them are rapidly evolving. At Harbor View Advisors, we combine decades of M&A expertise with industry operator experience. We provide industry insight that has ‘walked in your shoes'. Our team advises founders, operators, strategic acquirers, and
[4] Michelle McCullough | Harbor View Advisors
    https://www.harborviewadvisors.com/team/michelle-mccullough
    Partner and Chief Financial Officer Financial leader with a love for family, fitness and football. Office Phone: [phone] Cell Phone: [phone] Back to Team [...] What We DoIndustry CoverageRecent OutcomesNews & Insights What We DoDifferentiatorsIndustry CoverageRecent OutcomesNews & Insi
[5] Careers
    https://www.harborviewadvisors.com/careers/grow-with-us
    Our team is the heart of Harbor View. We know great client outcomes start with a strong, supported team, one that values collaboration, shared problem-solving, and celebrating wins together. For us, work is not just execution, it’s energized thinking, real impact, and doing it all as one. [...] At H
[6] News & Insights
    https://www.harborviewadvisors.com/news-insights
    What We DoIndustry CoverageRecent OutcomesNews & Insights What We DoDifferentiatorsIndustry CoverageRecent OutcomesNews & InsightsTeam TeamInvestment BankingOperations & AccountingMarketing & Events B2B Technology & ServicesFinancial Services & Technology Media & Events Grow With UsInterning With Us
[7] Team
    https://www.harborviewadvisors.com/team
    # The HVA Team What We DoIndustry CoverageRecent OutcomesNews & Insights What We DoDifferentiatorsIndustry CoverageRecent OutcomesNews & InsightsTeam TeamInvestment BankingOperations & AccountingMarketing & Events B2B Technology & Services
... (61 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0033-search.json`

_After this turn: qualified 0/2; checked and not returned 14; searches left 6; page reads left 5; qualify calls left 0; tool calls left 9._

### Turn 15 · at 582.1 s · 21,323 in / 58 out tokens · 4.8 s

> Harbor View Advisors is HQ'd in Neptune Beach, FL — US. Retrying with that verified location.

1. `qualify_firm` → Not run: the max_qualify budget is used up. Use another tool or finish.

_After this turn: qualified 0/2; checked and not returned 14; searches left 6; page reads left 5; qualify calls left 0; tool calls left 9._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 436 | 217 | 6.8 s |
| act | 15 | 0 | 204,585 | 3,418 | 125.2 s |
| classify_firm | 12 | 0 | 63,258 | 25,874 | 708.4 s |
| resolve_domain | 2 | 0 | 1,306 | 823 | 15.8 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 9 | 0 | 19.1 s |
| read_page | 7 | 0 | 4.3 s |
| qualify_firm | 16 | 0 | 765.6 s |

Totals: 582.1 s; 269,585 input and 30,332 output tokens; 0 model calls without token counts; about 33 Tavily credits.
