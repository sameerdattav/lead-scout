# Run us-healthcare-3

> **Complete**: 3 of 3 firms found. Stopped because: target_reached. 135.5 s, 8 model calls, 40,073 tokens, 9 tool calls, about 9 Tavily credits.

| Criteria | |
|---|---|
| States | any |
| Firm types | boutique_investment_bank, ma_advisory, capital_advisory, restructuring_advisory |
| Max headcount | 200 |
| Sector hints | healthcare |
| Firms wanted (N) | 3 |
| Models | agent: `glm-5.3-flash`, classifier: `glm-5.3-flash` |
| Input id, code version | us-healthcare-3, 4424ad9-dirty |

## Result

**Firms returned**

| # | Firm | Website | Type | HQ | Headcount | Quotes on page |
|---|---|---|---|---|---|---|
| 1 | Brentwood Capital Advisors | https://brentwoodcap.com | boutique_investment_bank | Franklin, TN | 29-29 | 5 of 5 |
| 2 | Bailey & Company | https://bnco.com | boutique_investment_bank | Brentwood, TN | - | 5 of 5 |
| 3 | M&A Healthcare Advisors (MAHA) | https://mahealthcareadvisors.com | boutique_investment_bank | Los Angeles, CA | 4-5 | 8 of 8 |

## Plan

Plan:
1. Search rankings/directories of boutique healthcare M&A advisors (e.g., "top healthcare investment banks boutique").
2. Search press releases naming healthcare M&A financial advisors for additional candidates.
3. Read 1–2 list pages to extract firm names (not firm websites).
4. Run qualify_firm on promising candidates (US-based, small, healthcare-focused boutiques) in batches.
5. Stop once 3 firms return status "qualified", or when budget/searches are exhausted.

_Planning call: 438 in / 159 out tokens, 6.0 s._

## Steps

### Turn 1 · at 10.6 s · 963 in / 70 out tokens · 4.5 s

> I'll start by searching for rankings of boutique healthcare M&A advisors and healthcare-focused investment banks.

1. `web_search` "top boutique healthcare investment banks M&A advisory firms" → 8 results · 2.4 s

<details><summary>Results</summary>

```text
[0] Top Healthcare Investment Banks: 10 Firms to Know
    https://www.wallstreetguide.net/post/top-healthcare-investment-banks-10-firms-to-know
    - Centerview: Best for large-cap biopharma and marquee M&A - Goldman Sachs: Best overall platform, relationships, and large deals - Jefferies: High deal volume and broad healthcare exposure - Leerink Partners: Best for pure healthcare specialization, especially biotech - Evercore: Elite large-cap he
[1] Boutique Investment Banks: Examples, Careers, Compensation, and More
    https://mergersandinquisitions.com/boutique-investment-banks
    Examples include SVB Leerink (Healthcare), Ziegler (Healthcare, Senior Living, and Education), FT Partners (Fintech), Raine Group and Allen & Co. (both TMT), Seabury (Transportation/Maritime/Aerospace & Defense), Telsey Advisory Group (Consumer/Retail), Valence Group (Chemicals), and dozens of other
[2] Healthcare Investment Banking | Piper Sandler
    https://www.pipersandler.com/healthcare/investment-banking
    ### 600+ M&A advisory transactions in healthcare since 2010\\ ### 40+ Senior bankers # Our Sectors ### Med-Tech #### No. 1 Med-Tech M&A financial advisor Piper Sandler ranks number one in Med-Tech M&A advisories by number of sell-side deals, cross border deals and buy-side deals.\ The firm is the le
[3] Brentwood Capital | Top Healthcare Investment Banking Advisors
    https://www.brentwoodcap.com
    # Premier Healthcare Investment Banking Advisors Trusted advisors in Mergers and Acquisitions and Capital Raising for innovators in healthcare services, healthcare technology, and business services. Total transactions closed Total transaction value + Years of average partner experience Year Founded 
[4] Top Health Care Investment Banks with Recent Private M&A Activity | Axial
    https://www.axial.net/forum/companies/health-care-investment-banks
    Recent Transactions View All - Jun 2026 Advised Dirty Mids in its sale to Optimal Investment Group + Wayfinder Capital Partners - Sep 2025 Advised Confidential Company in its sale to Confidential Company - Jul 2025 Advised Verigent in its sale to Allied Resources Group (“ARG”) - May 2025 Advised Foo
[5] Top Investment Banking Firms | Most Prestigious Banks
    https://vault.com/best-companies-to-work-for/banking/most-prestigious-banking-companies
    View Profile #43 ## Lincoln International Chicago-based Lincoln International provides mergers and acquisitions advisory, private funds and capital markets advisory, and valuation and fairness opinions to clients in healthcare, media, technology, energy, and many other industries.The firm is committ
[6] Middle Market Investment Banks | PRIME exits
    https://www.pexits.com/post/top-middle-market-investment-banks
    William Blair is often considered a top-tier boutique investment bank with a firm grip on the middle market. They have a particularly strong reputation in M&A, equity capital markets, and private equity advisory. Their specialized approach allows them to p
... (445 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0001-search.json`

2. `web_search` "healthcare M&A advisory firm financial advisor press release acquisition" → 8 results · 4.2 s

<details><summary>Results</summary>

```text
[0] Press Release: Successful Acquisition of PAPmed GmbH by Arsipa - CARL Acts as Exclusive Advisor | CARL Finance
    https://doubledigitgroup.com/news/papmed-arsipa-warburg-pincus-press-release
    Title: Press Release: Successful Acquisition of PAPmed GmbH by Arsipa - CARL Acts as Exclusive Advisor | CARL Finance PAPmed GmbH was founded in Berlin in 2012 and specializes in occupational health services. With locations in Berlin, Rostock, and Weißenfels, the company offers tailored solutions in
[1] Bailey & Company Advises Ronan Healthcare Compliance Acquisition by Marwood Group | Bailey & Company posted on the topic | LinkedIn
    https://www.linkedin.com/posts/bailey-southwell-%26-co._healthcareinvesting-privateequityhealthcare-activity-7515439738263101440-WQxR
    Click here to read the press release: We are proud to share that Bailey & Company served as the exclusive financial advisor to Ronan Healthcare Compliance, an outsourced compliance firm serving healthcare organizations, executives and private equity-backed platforms, on its acquisition by Marwood Gr
[2] M&A Healthcare Advisors (MAHA) Announces Launch of Boutique Merger & Acquisition Advisory Firm Focused on Healthcare
    https://www.prnewswire.com/news-releases/ma-healthcare-advisors-maha-announces-launch-of-boutique-merger--acquisition-advisory-firm-focused-on-healthcare-301371411.html
    CALABASAS, Calif., Sept. 8, 2021 /PRNewswire/ -- M&A Healthcare Advisors (MAHA), a national merger and acquisition (M&A) advisory group, is proud to announce the launch of a new boutique M&A advisory firm. Focused on serving the healthcare industry, MAHA specializes in sell-side representation, M&A 
[3] Healthcare Acquisition Group | M&A Advisory Firm on Axial
    https://www.axial.net/company/healthcare-acquisition-group
    Title: Healthcare Acquisition Group | M&A Advisory Firm on Axial Join Axial's Private M&A Platform. Healthcare Acquisition Group connects with qualified M&A advisors through the Axial Platform. Find the perfect advisor to help you sell your business. Grow your deal flow without more headcount.
[4] Acquisition Press Release - Further Advisory
    https://furtheradvisory.com/acquisition-press-release
    in Retail, CPG, Banking & Financial Services, Healthcare, Telecom, Travel & Hospitality, and Industrials as clients. [...] Further Advisory has been acquired by Tredence. Read more here. []( Menu Menu Contact Further Advisory has been acquired by Tredence. Read more here. 1057701_Logo_2_090721 Menu 
[5] Press Release: Clearstead Advisors Announces Acquisition of Wilbanks Smith and Thomas - Clearstead
    https://clearstead.com/press-release-clearstead-advisors-announces-acquisition-of-wilbanks-smith-and-thomas
    Title: Press Release: Clearstead Advisors Announces Acquisition of Wilbanks Smith and Thomas - Clearstead # Press Release: Clearstead Advisors Announces Acquisition of Wilbanks Smith and Thomas. **CLEVELAND, OH, April 01, 2024** — Clearstead Advisors, LLC, a leading
... (1,131 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0002-search.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 12; qualify calls left 15; tool calls left 38._

### Turn 2 · at 24.3 s · 2,796 in / 163 out tokens · 9.2 s

> Good initial candidates found (Brentwood Capital, Bailey & Company, MAHA). Let me read the Axial healthcare investment banks list for more boutique candidates.

1. `read_page` https://www.wallstreetguide.net/post/top-healthcare-investment-banks-10-firms-to-know → 13,443 characters (model saw 6,000), stored as `pages/f1503f614d50.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
# Top Healthcare Investment Banks: 10 Firms to Know

[Stephen Turban](https://www.wallstreetguide.net/profile/7e0ff861-4863-46cb-a96f-754d34c1030757839/profile)

Updated: Sep 14

**Healthcare M&A is running its best stretch since before Covid, with biotech deal value hitting $106 billion by early June 2026, and a specific set of banks is eating the fees.** The driver is brutal and public: large pharma faces a patent cliff with roughly $170 billion of revenue at risk by 2030, and only about 4 percent of global drug sales will still be patent-protected by then, down from 12 percent in 2022. Big pharma has to buy pipelines, and every acquisition needs bankers on both sides.

As a former McKinsey consultant who now runs WSG, healthcare is the sector I most often steer science-minded finance candidates toward, because the group rewards subject-matter interest faster than any other coverage area. These are the ten firms that matter, with deal receipts.

*Coverage-specific rankings only tell half the story, so it is worth seeing what actually separates the major banks from each other, covered* here*, plus how a similar sector list plays out for real estate, covered* here*.*

## **Which bank is best for healthcare investment banking?**

It depends on what you want:

- **Centerview:** Best for large-cap biopharma and marquee M&A
- **Goldman Sachs:** Best overall platform, relationships, and large deals
- **Jefferies:** High deal volume and broad healthcare exposure
- **Leerink Partners:** Best for pure healthcare specialization, especially biotech
- **Evercore:** Elite large-cap healthcare M&A and strategic advisory
- **Houlihan Lokey:** Deal-count leader in the middle market
- **William Blair:** Strong middle-market healthcare franchise

**Bottom line:** Centerview for mega-deals, Jefferies for reps, Leerink for healthcare specialization, Goldman for platform, and Houlihan for middle-market volume.

## **What does a healthcare banker actually cover?**

Four distinct lanes: 
... (4,000 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0004-extract.json`

2. `read_page` https://www.axial.net/forum/companies/health-care-investment-banks → 541 characters (model saw 541), stored as `pages/cd0f5115c20f.txt` · 0.3 s

<details><summary>Page text the model saw</summary>

```text
![](https://s3.amazonaws.com/axialmarket/thumb/logo/14663462bbdb3ec66fe84484c66a4544.thumb.png)

Recent Transactions

[View All](https://www.axial.net/company/focus-investment-banking1)

- Jun 2026 Advised **Dirty Mids** in its sale to **Optimal Investment Group + Wayfinder Capital Partners**
- Sep 2025 Advised **Confidential Company** in its sale to **Confidential Company**
- Jul 2025 Advised **Verigent** in its sale to **Allied Resources Group (“ARG”)**
- May 2025 Advised **FootingFirst LLC** in its sale to **Morton Buildings, Inc.**
```

</details>

   - raw Tavily responses: `tavily/0003-extract.json`

_After this turn: qualified 0/3; checked and not returned 0; searches left 13; page reads left 10; qualify calls left 15; tool calls left 36._

### Turn 3 · at 38.5 s · 4,660 in / 601 out tokens · 13.9 s

> The large-bank list isn't useful for boutiques. I'll qualify Brentwood Capital and find websites for Bailey & Company and MAHA.

1. `web_search` ""Bailey & Company" healthcare investment banking Nashville website" → 8 results · 1.4 s

<details><summary>Results</summary>

```text
[0] Bailey & Company: New Look, Name, Website, and Office Unveiled
    https://bnco.com/bailey-company-has-a-new-look-announces-new-name-new-website-and-new-office
    Bailey is a Nashville-based merchant banking platform focused on growth and late-stage healthcare and technology companies. Through the firm’s M&A advisory and strategic fund businesses, Bailey supports strong management teams that have built scalable platforms by providing strategic insights, world
[1] Bailey & Company - Nashville-headquartered healthcare and tech-enabled services middle-market investment bank with a client-first approach
    https://www.linkedin.com/company/bailey-southwell-&-co.
    ### Website ### Crunchbase N/A ### LinkedIn N/A ### Industry Investment Banking ### Company Size 11-50 employees 63 associated members (LinkedIn members who've listed Bailey & Company as their current workplace on their profile) ### Founded 2005 ### Funding Last Round Date: N/A Last Round Type: N/A 
[2] Bailey & Company Announces 2023 Promotion | Bailey & Company
    https://bnco.com/bailey-company-announces-2023-promotion
    Bailey is a Nashville-based merchant banking platform focused on growth and late-stage healthcare and technology companies. Through the firm’s M&A advisory and strategic fund businesses, Bailey supports strong management teams that have built scalable platforms by providing strategic insights, world
[3] Healthcare Investment Banking in Nashville, TN | Bailey & Co
    https://bnco.com/nashville-tn
    We’re here to help you achieve your strategic objectives. ### Get in touch with an investment professional. Please provide your information and one of our representatives will contact you soon. 5511 Virginia Way Suite 200, Brentwood, TN 37027 Monday – Friday: 8:30 am – 5:00 pm Saturday – Sunday: Clo
[4] Bailey & Company Expands Team to Accelerate Growth in New Sectors | Bailey & Company
    https://bnco.com/bailey-company-expands-healthcare-banking-team-2
    Bailey & Company is a Nashville-based merchant banking platform focused on middle market healthcare companies in the healthcare services, healthcare technology, payer services and pharma services/medtech/life sciences sectors. As one of the largest independent, sector-focused investment banking and 
[5] Bailey & Company Grows Healthcare Banking Team With Four New Managing Director Hires; Expands Presence Into NYC and LA Markets | Bailey & Company
    https://bnco.com/bailey-company-grows-healthcare-banking-team
    Bailey & Company is a Nashville-based merchant banking platform focused on growth and middle market healthcare and insurance businesses. Through the firm’s M&A advisory and principal investing businesses, Bailey supports strong management teams that have built scalable platforms by providing strateg
[6] Bailey & Company | Your Trusted Healthcare Investment Banking Company
    https://bnco.com
    We guide clients through mergers and acquisitions, equity and debt capital raises, private placements, a
... (576 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0006-search.json`

2. `web_search` ""M&A Healthcare Advisors" MAHA Calabasas official website" → 8 results · 3.1 s

<details><summary>Results</summary>

```text
[0] M&A Healthcare Advisors
    https://tavily.com/knowledge/company/L5EhlMing959
    # M&A Healthcare Advisors ID: L5EhlMing959 Website: www.mahealthcareadvisors.com Headquarters: Calabasas, CA, United States LinkedIn: www.linkedin.com/company/mahealthcareadvisors · 1,678 followers Industry: Investment Banking Company type: Privately Held Founded: 2021 Business model: B2B SaaS: no S
[1] M&A Healthcare Advisors (MAHA) Announces Launch of Boutique Merger & Acquisition Advisory Firm Focused on Healthcare
    https://www.prnewswire.com/news-releases/ma-healthcare-advisors-maha-announces-launch-of-boutique-merger--acquisition-advisory-firm-focused-on-healthcare-301371411.html
    The M&A Healthcare Advisors executive team continues to transform the M&A experience for lower-middle market healthcare business owners by providing highly accessible, transparent and experience driven seller-representation services throughout the entire sale process. For more information about the 
[2] M&A Healthcare Advisors - LinkedIn
    https://www.linkedin.com/company/mahealthcareadvisors
    LinkedIn: · 1,676 followers Industry: Investment Banking Type: Privately Held Headquarters: Calabasas, CA, United States Social Profiles: [...] value to every engagement. The founders of MAHA have successfully represented healthcare companies in the following verticals: Behavioral Health, Autism Ser
[3] Who We Are - M&A Healthcare Advisors
    https://mahealthcareadvisors.com/who-we-are
    Answered Instantly! # About M&A Healthcare Advisors (MAHA) is a boutique advisory firm focused on serving the healthcare industry. MAHA specializes in sell-side representation, M&A consulting, valuation services and investment banking to help middle market clients sell or merge their healthcare busi
[4] Transactions - M&A Healthcare Advisors
    https://mahealthcareadvisors.com/transactions
    M&A Healthcare Advisors is a FINRA-licensed boutique investment bank specializing in sell-side representation, M&A consultation, valuation, and other investment banking services. Founded by industry experts, MAHA is a recognized leader in lower-middle market healthcare M&A and the founders have part
[5] Home - M&A Healthcare Advisors
    https://mahealthcareadvisors.com
    ### Partner For A Successful Outcome Move forward confidently with a team of experienced advisors. SUCCESS STORIES ## Discover How Tailored Solutions Lead to Successful Outcomes Click on the following deals to read a case study on each successful transaction. ## Latest Insights & News from M&A Healt
[6] Contact Us - M&A Healthcare Advisors
    https://mahealthcareadvisors.com/contact-us
    big M&A questions Answered Instantly! # Contact Us ## Please connect with us here; we will be in touch shortly. ## Contact Form Privacy Policyand Terms of Serviceapply. The first step in any valuation is to explore what drives value within your specific market segment. In the healthcare sector, unde
[7] M&A Healthcare Advisors Becomes Agent of Brok
... (412 more characters in run.jsonl)
```

</details>

   - raw Tavily responses: `tavily/0007-search.json`

3. `qualify_firm` Brentwood Capital Advisors (brentwoodcap.com) → **qualified** · 35.2 s
   - classifier: 5,736 in / 1,880 out tokens, 32.5 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Franklin, hq_state: TN, headcount: 29-29.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | Brentwood Capital Advisors LLC (BCA), one of the nation’s premier independent investment banks serving growth-oriented, middle-market Healthcare Services, Healt | https://www.brentwoodcap.com/brentwood-capital-taps-dan-beuerlein-as-managing-director |
| hq | yes | Headquartered in Franklin, Tennessee, Brentwood Capital Advisors is one of the nation’s premier independent investment banks | https://www.brentwoodcap.com/brentwood-capital-taps-dan-beuerlein-as-managing-director |
| headcount | yes | Our Nashville TN Based Healthcare M&A Team | https://www.brentwoodcap.com/team |
| sectors | yes | specializing in providing innovative, actionable, and no-conflict strategic and financial advice on mergers and acquisitions, recapitalizations, corporate dives | https://www.brentwoodcap.com/brentwood-capital-taps-dan-beuerlein-as-managing-director |
| sectors | yes | Top middle market investment bank for Family-Owned Businesses | https://www.brentwoodcap.com/family-owned |

   - raw Tavily responses: `tavily/0005-search.json`

_After this turn: qualified 1/3; checked and not returned 0; searches left 11; page reads left 10; qualify calls left 14; tool calls left 33._

### Turn 4 · at 80.0 s · 6,461 in / 156 out tokens · 6.3 s

> Found domains for both. Now I'll qualify Bailey & Company (bnco.com) and M&A Healthcare Advisors (mahealthcareadvisors.com).

1. `qualify_firm` Bailey & Company (bnco.com) → **qualified** · 37.6 s
   - classifier: 5,453 in / 2,119 out tokens, 36.2 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Brentwood, hq_state: TN.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | one of the country’s largest independent healthcare-focused investment banks serving lower-middle and middle market companies | https://bnco.com/bailey-company-expands-healthcare-banking-team-2 |
| firm_type | yes | We guide clients through mergers and acquisitions, equity and debt capital raises, private placements, and financial restructurings. | https://bnco.com |
| hq | yes | relocated and expanded its Nashville presence with a new headquarters in the recently developed Virginia Springs II in Brentwood | https://bnco.com/bailey-company-has-a-new-look-announces-new-name-new-website-and-new-office |
| hq | yes | The company’s new office is located at 5511 Virginia Way, Suite 200, Brentwood, TN 37027. | https://bnco.com/bailey-company-has-a-new-look-announces-new-name-new-website-and-new-office |
| sectors | yes | active across four key verticals: healthcare services, healthcare IT, payer tech and services, and pharma tech and services | https://bnco.com/insights/bailey-company-2024-wrap-and-2025-outlook |

   - raw Tavily responses: `tavily/0008-search.json`

2. `qualify_firm` M&A Healthcare Advisors (mahealthcareadvisors.com) → **qualified** · 55.5 s
   - classifier: 5,306 in / 3,112 out tokens, 53.5 s
   - pages read from the firm's site: 6

Classified as firm_type: boutique_investment_bank, hq_city: Los Angeles, hq_state: CA, headcount: 4-5.

| Field | On page | Quote | Page |
|---|---|---|---|
| firm_type | yes | M&A Healthcare Advisors (MAHA) is a FINRA-licensed boutique investment bank providing merger & acquisition advisory services to owners and operators in the lowe | https://mahealthcareadvisors.com/who-we-are |
| firm_type | yes | M&A Healthcare Advisors (MAHA), is a boutique merger and acquisition (M&A) advisory group, focused on the lower-middle market healthcare industry | https://mahealthcareadvisors.com/ma-healthcare-advisors-maha-represents-serving-spirit-home-care-in-their-sale-to-pillar-health-group |
| hq | yes | Los Angeles, CA – July 11, 2023 – M&A Healthcare Advisors (MAHA) is pleased to announce | https://mahealthcareadvisors.com/ma-healthcare-advisors-maha-represents-serving-spirit-home-care-in-their-sale-to-pillar-health-group |
| headcount | yes | MIKE ABUD Senior Advisor | https://mahealthcareadvisors.com/who-we-are |
| headcount | yes | LEAH SIOBHAN Transaction Coordinator & Executive Assistant | https://mahealthcareadvisors.com/who-we-are |
| headcount | yes | Mark Thomas, Founder and Director of Operations | https://mahealthcareadvisors.com/agent-of-broker-dealer-announcement |
| sectors | yes | Behavioral Health, Autism Services, I/DD, Hospice, Home Health, Home Care, Private Duty, Physician Practices, Physical Therapy, Staffing/Medical Recruiting, Fac | https://mahealthcareadvisors.com/ma-healthcare-advisors-maha-represents-serving-spirit-home-care-in-their-sale-to-pillar-health-group |
| firm_type | yes | Our full suite of services includes sell-side representation, M&A consulting, valuation services, private placements, and restructuring assistance. | https://mahealthcareadvisors.com/who-we-are |

   - raw Tavily responses: `tavily/0009-search.json`

_After this turn: qualified 3/3; checked and not returned 0; searches left 11; page reads left 10; qualify calls left 12; tool calls left 31._

## Cost by step

| Model step | Calls | Failed | Input tokens | Output tokens | Time |
|---|---|---|---|---|---|
| plan | 1 | 0 | 438 | 159 | 6.0 s |
| act | 4 | 0 | 14,880 | 990 | 34.0 s |
| classify_firm | 3 | 0 | 16,495 | 7,111 | 122.3 s |

| Tool | Calls | Failed | Time |
|---|---|---|---|
| web_search | 4 | 0 | 11.1 s |
| read_page | 2 | 0 | 0.7 s |
| qualify_firm | 3 | 0 | 128.3 s |

Totals: 135.5 s; 31,813 input and 8,260 output tokens; 0 model calls without token counts; about 9 Tavily credits.
