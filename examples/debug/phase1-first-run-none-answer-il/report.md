# Run 20261202-112207-il

> **Complete**: 2 of 2 firms found. Stopped because: target_reached. 128.7 s, 17 model calls, 94,750 tokens, 16 tool calls, about 19 Tavily credits.

| Criteria | |
|---|---|
| States | IL |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | none |
| Firms wanted (N) | 2 |
| Models | agent: `nvidia/nemotron-3.5-super-vl:free`, classifier: `nvidia/nemotron-3.5-super-vl:free` |
| Input id, code version | -, 3a7f4e3 |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Auctus Capital Partners | https://auctuscapitalinc.com | boutique_investment_bank | Chicago, IL | 13-13 | 6 of 6 |
| 2 | Livingstone Partners | https://livingstonepartners.com | boutique_investment_bank | Chicago, IL | 37-37 | 6 of 6 |

**Checked, not returned**

| Firm | Domain | Result | Reason |
|---|---|---|---|
| Colonnade Advisors LLC | colonnadeadvisors.com | review | no_site_content |
| Fort Dearborn Advisors | fortdearbornadvisors.com | review | no_site_content |

**Tool calls that failed**

| Tool | Input | Domain | Error |
|---|---|---|---|
| qualify_firm | Harrington Park Advisors | harringtonparkadvisors.com | output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') |
| qualify_firm | The Peakstone Group | peakstone.com | output did not match the schema: sectors should be a valid list (got None); headcount_min should be a valid integer (got 'None') |
| qualify_firm | Dresner Partners | dresnerpartners.com | output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') |
| qualify_firm | Madison Street Capital | madisonstreetcapital.com | output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') |
| qualify_firm | Harrington Park Advisors | harringtonparkadvisors.com | output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') |
| qualify_firm | DSI Global M&A | dsiglobal.com | output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') |
| qualify_firm | Legacy Capital Advisors | legacycapitaladvisors.com | output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') |
| qualify_firm | Harney Capital | harneycapital.com | output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') |
| qualify_firm | Balmoral Advisors | balmoraladvisors.com | output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') |

## Plan

1. Search web for boutique investment banks, M&A advisors, and restructuring advisors headquartered in Illinois (Chicago), using directories, rankings, and association lists.
2. Read result/list pages to extract candidate firm names and domains.
3. Run qualify_firm on candidates, excluding large banks, PE funds, and law/accounting/consulting firms.
4. Vary queries (e.g., "middle market investment bank Illinois", "boutique M&A advisory Chicago") if initial candidates fail.
5. Stop when 2 firms are qualified or searches are unlikely to add new candidates.

_Planning call: 467 in / 295 out tokens, 4.5 s._

## Steps

### Turn 1 · at 11.6 s · 1,197 in / 85 out tokens · 0.8 s

1. `web_search` "boutique investment bank Chicago Illinois M&A advisory" → 8 results · 2.4 s

<details><summary>Results</summary>

```text
[0] Harrington Park Advisors | Multi-Unit M&A Advisor
    https://www.harringtonparkadvisors.com
    # A Leading M&A Advisor for Multi-Unit Consumer Services Companies ## + ABOUT US Harrington Park Advisors is a leading Chicago-based boutique investment bank with a focus on multi-unit consumer services companies. Our focus, experience, creativity, and network bring brands to life and deliver superi
[1] Chicago Boutique Investment Bank | Auctus Capital Partners
    https://auctuscapitalinc.com
    Transactions, Acquisitions, Advisory Role, and More Financial Advisory Secured Growth Capital From transaction details Financial Advisory Secured Growth Capital From transaction details M&A Advisory Acquired by transaction details M&A Advisory Acquired by transaction details M&A Advisory Acquired by
[2] Chicago Boutique Investment Banks | Street Of Walls
    https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/chicago-boutique-investment-banks
    China-America Capital Company, LLC | Chicago, IL Citadel Securities, LLC | Chicago, IL City Capital Advisors | Chicago, IL Cognient Group, LLC | Chicago, IL Colonnade Advisors LLC | Chicago, IL Cook Associates, Inc. | Chicago, IL David A. Noyes & Co | Chicago, IL Davis Capital Corporation | Chicago,
[3] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | Backbone Capital Advisors | Studio City, CA | | | Bailey Southwell & Co. | Nashville, TN | | | Baker Pacific | San Francisco, CA | | | Baker Tilly Capital | Philadelphia, PA | | | Baldwin M&A Partners | Seattle, WA | | | Balmoral Advisors | Chicago, IL | | | Bank Street Holdings | Stamford, CT | |
[4] Boutique and Middle-Market Investment Banks Last Updated
    https://mendoza-mbacareers.nd.edu/assets/465448/wsp_boutique_middle_market_investment_banks_vf.pdf
    Columbus, OH League Park Advisors Cleveland, OH Legacy Capital New Orleans, LA Livingstone Partners Chicago, IL LockeBridge Burlington, MA LRG Capital Los Angeles, CA LSH Partners New York, NY M&A Capital Westlake Village, CA Madeira Partners Wayzata, MN Madison Street Capital Austin, TX Marathon Ca
[5] Top Chicago Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/chicago-investment-banks
    Recent Transactions View All - Jan 2026 Advised Confidential Company in its sale to Confidential Company - Dec 2025 Advised Confidential Company in its sale to Confidential Company - Oct 2025 Advised Confidential Company in its sale to Confidential Company - Sep 2025 Advised Confidential Company in 
[6] Mesirow Investment Banking | We invest in what matters
    https://www.mesirow.com/investment-banking
    # Investment Banking ## M&A advisory, corporate finance, and capital markets services for entrepreneurs, private equity firms, family offices, and corporations. Our sector expertise, long-standing relationships and entrepreneurial culture position us
... (444 more characters in run.jsonl)
```

</details>


2. `web_search` "middle market investment bank Illinois headquarters boutique" → 8 results · 1.9 s

<details><summary>Results</summary>

```text
[0] List of Investment Banks | Boutique and Middle-Market
    https://www.wallstreetprep.com/knowledge/boutique-middle-market-investment-banks
    | The McLean Group | McLean, VA | | | The Orr Group | Winston Salem, NC | | | The Peakstone Group | Chicago, IL | | | The Pullman Group | Los Angeles, CA | | | The Sage Group | Los Angeles, CA | | | The Spartan Group | Los Angeles, CA | | | The Vant Group | Dallas, TX | | | The Walden Group | Tarryt
[1] Boutique and Middle-Market Investment Banks Last Updated
    https://mendoza-mbacareers.nd.edu/assets/465448/wsp_boutique_middle_market_investment_banks_vf.pdf
    CT The Capital Corporation Greeneville, SC The Chicago Corporation Chicago, IL The DAK Group Rochelle Park, NJ The Frazer Lanier Company Montgomery, AL The GreensLedge Group New York, NY The Greystone Group Southlake, TX The Kinetic Group New York, NY The Lenox Group Atlanta, GA The McLean Group McL
[2] Cleveland M&A Middle Market Investment Bank - MelCap Partners
    https://melcap.com
    What We Do For more than two decades, MelCap Partners has fueled the Cleveland M&A community with a comprehensive range of advisory services. We’re the middle market investment bank with a boutique touch and a global reach. Sell-Side M&A Buy-Side M&A Capital Raising Special Situations Valuations ## 
[3] Home - Meridian Capital Group
    https://www.meridiancapital.com
    Learn More ## Meridian Investment Sales Meridian Investment Sales is comprised of leading investment sales professionals who have extensive institutional and middle-market experience. Clients rely on our team not only to sell property, but also for advice on portfolio management, risk mitigation, an
[4] Mesirow Investment Banking | We invest in what matters
    https://www.mesirow.com/investment-banking
    # Investment Banking ## M&A advisory, corporate finance, and capital markets services for entrepreneurs, private equity firms, family offices, and corporations. Our sector expertise, long-standing relationships and entrepreneurial culture position us to drive exceptional outcomes for our clients. ##
[5] Top Chicago Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/chicago-investment-banks
    Recent Transactions View All - Jan 2026 Advised Confidential Company in its sale to Confidential Company - Dec 2025 Advised Confidential Company in its sale to Confidential Company - Oct 2025 Advised Confidential Company in its sale to Confidential Company - Sep 2025 Advised Confidential Company in 
[6] Evercore
    https://www.evercore.com
    # Client-Focused, Values-Driven. ## Who We Are We are a leading global independent investment bank. Our success begins and ends with a relentless commitment to delivering world-class strategic and financial advice. ~2,600 Current Employees 1995 Year Founded 16 Countries with Evercore Offices $5T+ An
[7] Special Situations Investment Banking | Harney Capital
    https://harneycapital.com
    Transactions he h
... (283 more characters in run.jsonl)
```

</details>


_After this turn: qualified 0/2; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 17.0 s · 2,960 in / 450 out tokens · 2.9 s

> I found several Illinois-based candidates. Let me qualify the most promising ones and read a directory page for more names.

1. `read_page` https://www.streetofwalls.com/articles/investment-banking/learn-the-basics/chicago-boutique-investment-banks → 5,043 characters (model saw 5,043), stored as `pages/83653190923b.txt` · 0.8 s

<details><summary>Page text the model saw</summary>

```text
# [STREETOFWALLS](/ "Street Of Walls")

# [SOW](/ "Street Of Walls")

Follow Site Founder & Author on      [Twitter](https://twitter.com/adcock_brett)

# Chicago Boutique Investment Banks

Here is a breakdown of a 92 Chicago Boutique Investment Banks. [**Boutique’s**](/articles/investment-banking/learn-the-basics/top-boutique-investment-banks/) are a great way to get your foot in the door if you’re trying to break into investment banking. Use this as a guide as you scout out interviews in the Chicago area.

**Other articles of interest:**

* [**New York Boutique Investment Banks**](/articles/investment-banking/learn-the-basics/new-york-boutique-investment-banks/)
* [**Boston Boutique Investment Banks**](/articles/investment-banking/learn-the-basics/boston-boutique-investment-banks/ "Boston Boutique Investment Banks")
* [**Top Boutique Investment Banks**](/articles/investment-banking/learn-the-basics/top-boutique-investment-banks/)
* [**How They Did it: Boutique to Bulge Bracket**](/articles/investment-banking/how-they-did-it/boutique-to-bulge-bracket-investment-bank/)

**Chicago Boutique Investment Banks:**

Abrams & Jossel Consulting, Inc. | Chicago, IL

AG Becker & Co. | Chicago, IL

Arnstein & Company, LLC | Chicago, IL

Arvon Advisors, LLC | Chicago, IL

Ashland Capital Partners | Chicago, IL

Augustine Capital Management, LLC | Chicago, IL

Barrington Research Associates, Inc. | Chicago, IL

BDT Capital Partners LLC | Chicago, IL

Billow Butler & Company, L.L.C. | Chicago, IL

Blackmore Partners Ltd. | Chicago, IL

Blackwater Capital Group, Inc. | Chicago, IL

Blue Stone International, LLC | Chicago, IL

Blue Vista Capital Partners | Chicago, IL

Cabrera Capital Markets, Inc. | Chicago, IL

Caledonia Capital Partners, LLC | Chicago, IL

Cargill Investor Services Inc | Chicago, IL

Chicago Asset Funding LLC | Chicago, IL

Chicago Investment Group, L.L.C. | Chicago, IL

China-America Capital Company, LLC | Chicago, IL

Citadel Securities, LLC | Chicago, IL

City 
... (3,040 more characters in run.jsonl)
```

</details>


2. `qualify_firm` Harrington Park Advisors (harringtonparkadvisors.com) → **error**: output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') · 7.9 s
   - classifier: 5,557 in / 799 out tokens, 5.9 s (failed)
   - pages read from the firm's site: 6

3. `qualify_firm` Auctus Capital Partners (auctuscapitalinc.com) → **qualified** · 16.9 s
   - classifier: 5,436 in / 1,966 out tokens, 14.8 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Chicago, hq_state: IL, headcount: 13-13.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Auctus Capital Partners is a leading investment banking and financial advisory firm focused exclusively on serving lower middle-market companies. The firm speci | https://auctuscapitalinc.com/transactions/engage-cx |
| firm_type | yes | a boutique investment bank serving the lower middle market from offices in Chicago, Pittsburgh, Palm Beach, Boston, and LA/New York. | https://auctuscapitalinc.com/professionals/muhammad-azfar |
| hq | yes | a boutique investment bank serving the lower middle market from offices in Chicago, Pittsburgh, Palm Beach, Boston, and LA/New York. | https://auctuscapitalinc.com/professionals/muhammad-azfar |
| headcount | yes | 13 team members shown | https://auctuscapitalinc.com/professionals |
| sectors | yes | We advise founder-owners of lower middle market companies on sell-side M&A, private placements, financial restructuring, and valuation. | https://auctuscapitalinc.com/professionals |
| sectors | yes | technology, healthcare, industrials, business services, and food & beverage | https://auctuscapitalinc.com/professionals/muhammad-azfar |


_After this turn: qualified 1/2; checked and not returned 0; searches left 13; page reads left 11; qualify calls left 13; tool calls left 35._

### Turn 3 · at 36.7 s · 4,788 in / 332 out tokens · 2.9 s

> Auctus Capital Partners is qualified (1/2). Now I'll qualify several more candidates from the Chicago list to find the second firm.

1. `qualify_firm` Colonnade Advisors LLC (colonnadeadvisors.com) → **review**: no_site_content · 6.8 s

2. `qualify_firm` The Peakstone Group (peakstone.com) → **error**: output did not match the schema: sectors should be a valid list (got None); headcount_min should be a valid integer (got 'None') · 7.9 s
   - classifier: 3,135 in / 974 out tokens, 6.6 s (failed)
   - pages read from the firm's site: 3

3. `qualify_firm` Dresner Partners (dresnerpartners.com) → **error**: output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') · 17.6 s
   - classifier: 4,647 in / 2,036 out tokens, 15.9 s (failed)
   - pages read from the firm's site: 6

4. `qualify_firm` Madison Street Capital (madisonstreetcapital.com) → **error**: output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') · 40.8 s
   - classifier: 5,577 in / 4,466 out tokens, 36.7 s (failed)
   - pages read from the firm's site: 6

_After this turn: qualified 1/2; checked and not returned 1; searches left 13; page reads left 11; qualify calls left 9; tool calls left 31._

### Turn 4 · at 79.5 s · 5,267 in / 250 out tokens · 2.0 s

> Several qualify calls errored. Let me try more candidates from the Chicago list.

1. `qualify_firm` Fort Dearborn Advisors (fortdearbornadvisors.com) → **review**: no_site_content · 1.8 s

2. `qualify_firm` Harrington Park Advisors (harringtonparkadvisors.com) → **error**: output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') · 6.2 s
   - classifier: 5,557 in / 878 out tokens, 5.0 s (failed)
   - pages read from the firm's site: 6

3. `qualify_firm` DSI Global M&A (dsiglobal.com) → **error**: output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') · 7.0 s
   - classifier: 2,713 in / 708 out tokens, 5.6 s (failed)
   - pages read from the firm's site: 6

4. `qualify_firm` Legacy Capital Advisors (legacycapitaladvisors.com) → **error**: output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') · 15.7 s
   - classifier: 3,726 in / 1,682 out tokens, 12.7 s (failed)
   - pages read from the firm's site: 2

_After this turn: qualified 1/2; checked and not returned 2; searches left 13; page reads left 11; qualify calls left 5; tool calls left 27._

### Turn 5 · at 97.0 s · 5,740 in / 207 out tokens · 1.8 s

> Let me try more candidates, including ones from the Wall Street Prep list.

1. `qualify_firm` Harney Capital (harneycapital.com) → **error**: output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') · 16.3 s
   - classifier: 5,170 in / 1,878 out tokens, 14.1 s (failed)
   - pages read from the firm's site: 6

2. `qualify_firm` Livingstone Partners (livingstonepartners.com) → **qualified** · 29.4 s
   - classifier: 4,804 in / 4,084 out tokens, 26.7 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Chicago, hq_state: IL, headcount: 37-37.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Livingstone is an independent, global M&A and debt advisory firm with a proven track record of delivering exceptional outcomes for private and public businesses | https://livingstonepartners.com |
| hq | yes | Partner Chicago | https://livingstonepartners.com/en/team |
| headcount | yes | Meet the Livingstone team. | https://livingstonepartners.com/en/team |
| sectors | yes | Our Business & Technology Services bankers understand the intricacies of advising both service and technology-enabled companies on successful transaction proces | https://livingstonepartners.com/en |
| sectors | yes | David leads client engagements within Livingstone's Industrial practice. | https://livingstonepartners.com/en/insights/livingstone-elevates-senior-talent-across-u-s-offices |
| sectors | yes | executing M&A transactions across the firm's Consumer and Business & Technology Services practices. | https://livingstonepartners.com/en/insights/livingstone-elevates-senior-talent-across-u-s-offices |


3. `qualify_firm` Balmoral Advisors (balmoraladvisors.com) → **error**: output did not match the schema: headcount_min should be a valid integer (got 'None'); headcount_max should be a valid integer (got 'None') · 31.7 s
   - classifier: 5,199 in / 1,720 out tokens, 28.2 s (failed)
   - pages read from the firm's site: 6

_After this turn: qualified 2/2; checked and not returned 2; searches left 13; page reads left 11; qualify calls left 2; tool calls left 24._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 467 | 295 | 4.5 s |
| act | 5 | 0 | 19,952 | 1,324 | 10.3 s |
| classify_firm | 11 | 9 | 51,521 | 21,191 | 172.1 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 2 | 0 | 4.3 s |
| read_page | 1 | 0 | 0.8 s |
| qualify_firm | 13 | 9 | 205.9 s |

Totals: 128.7 s; 71,940 input and 22,810 output tokens; 0 model calls without token counts; about 19 Tavily credits.
