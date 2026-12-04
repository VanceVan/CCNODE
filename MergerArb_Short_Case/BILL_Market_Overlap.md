# BILL / TPG + Corpay: market overlap and antitrust exposure

**As of:** 4 Dec 2026. Code: `scripts/overlap.py`.

**Tags.**
- **F**: filing or company-stated.
- **E**: my estimate.
- **R**: from the external research notes the user supplied, not independently verified.

## 1. Who would control what after closing

| Asset | TPG | Corpay | Others | Path to full Corpay ownership |
|---|---|---|---|---|
| BILL (this deal) | majority (F, 8-K) | ≈ one-third, $1.1bn; 34% of the termination-fee split (F, merger agreement) | — | Option for 100% "in 2030" (F, Corpay press release) |
| AvidXchange (closed Oct 2025, ≈$2.2bn) | ≈56% (F, Corpay 10-Q) | ≈35% (F, Corpay 10-Q) | management | Call on 100% ≈33 months after closing, so ≈Jul 2028, at ≈2.5× invested capital (F, Corpay 10-Q) |
| Corpay AP (Corpay Complete + Paymerang) | — | 100% | — | Paymerang bought Jul 2024: $179.2m net of $309m cash acquired (F, Corpay FY24 10-K). The ≈$475m gross figure in the research is about right. |

**Read-through.** One sponsor would control the two largest independent fintech AP platforms. A strategic buyer that already sells AP holds options to own both. Corpay management has said it will run the front ends separately "for now" and consolidate back offices (R, Corpay deal call). An agency will analyse this as the first step of a strategic combination, not a passive sponsor buyout.

## 2. Documents showing the parties treat each other as competitors

| Document | What it says | Tag |
|---|---|---|
| AvidXchange 10-K FY2021, FY2022 | Competitors include "fintech companies, such as Bill.com and Coupa Software" | F |
| AvidXchange 10-K FY2023 (filed Feb 2024) | "fintech companies, such as BILL and Tiplati [sic]" | F |
| AvidXchange 10-K FY2024 (filed 28 Feb 2025, ≈10 weeks before the TPG/Corpay deal) | **Names dropped.** Generic "fintech companies" only. | F |
| Corpay 10-K FY2024 (filed 27 Feb 2025) | Corporate Payments competes with "American Express, Coupa, **AvidXchange, Bill.com** and Convera" | F |
| Corpay 10-K FY2025 (filed 27 Feb 2026, after the AvidXchange investment and the Dec 2025 NDA with BILL) | **Both names dropped.** Now "banks … American Express and Coupa". | F |
| Corpay website, 2026 | "Corpay vs. Bill.com: Accounts Payable Automation Compared (2026)"; "9 Best Bill.com Alternatives"; "Best AvidXchange Alternatives" | F (web) |
| BILL website | "BILL vs. AvidXchange" head-to-head comparison page | R (page not fetchable from here) |
| Corpay–BILL clean-team agreement, 18 Feb 2026 | Ring-fencing of competitively sensitive information, nine months before signing | F (merger agreement definitions) |

**Correction to the research.** It says AvidXchange's 10-K names BILL. That is true for FY2021–FY2023, but **not** the latest 10-K (FY2024). It says Corpay dropped BILL in FY2025. Corpay dropped **both** BILL and AvidXchange.

**Why it matters.** Removing names from a 10-K does not erase earlier admissions. Agencies give ordinary-course documents (marketing pages, win/loss reports) more weight than 10-K boilerplate. Corpay's own 2026 marketing still targets both companies, which contradicts the narrower FY2025 10-K wording.

## 3. Scale and segment fit

| | Customers | Payment volume | Revenue | Volume per customer | Segment |
|---|---|---|---|---|---|
| BILL (FY to Jun 2026) | 183,300 AP/AR; 249,500 embedded; 46,500 Spend & Expense (F) | AP/AR $310.5bn; embedded $34.4bn; Divvy card $26.4bn (F) | $1,653m; float income $148m (F) | ≈$1.7m | SMB core; moving up-market |
| AvidXchange (2024, last public 10-K) | >8,500 buyers; >1.35m suppliers paid over 5 years (F) | $84bn TPV; $242bn spend under management (F) | $439m (F) | ≈$9.9m | Mid-market ($5m–$1bn revenue, F); real estate, HOA, financial institutions, media |
| Corpay Corporate Payments (2025) | n/d | $258bn spend volume, mostly cross-border and card (F) | $1,635m (F) | n/d | Mid-market and enterprise; verticals via Paymerang (education, healthcare, hospitality, manufacturing) |
| Tipalti | 6,500+ | >$100bn annualised, global (company-stated) | ARR >$200m (Sep 2025) | ≈$15m | Upper mid-market and global |
| Melio (Xero) | ≈80,000 | ≈$30bn (year to Mar 2025) | $153m | ≈$0.4m | Small business |
| Ramp | 85,000+ | $275bn annualised purchase volume incl. cards; Bill Pay "more than tripling" | ≈$1bn+ annualised | — | SMB to mid-market |
| Intuit QuickBooks Bill Pay | n/d | Total incl. Bill Pay >$225bn FY26; Bill Pay alone ≈$50bn (E) | — | — | Small business |

**Where they overlap.** BILL's average customer pays about $1.7m a year through the platform; AvidXchange's averages about $9.9m. The core bases barely overlap. The overlap is where BILL's up-market push meets AvidXchange's lower end, roughly $5m–$100m-revenue buyers, which matches the research's view. Corpay AP (Paymerang, Corpay Complete) sits in the same lower-to-core mid-market.

## 4. Concentration under different market definitions

Volume-share proxy, `scripts/overlap.py`. Shares other than BILL's are estimates (E), so read these as orders of magnitude.

| Market definition | Combined share | HHI pre → post | Δ HHI | 2023 Merger Guidelines |
|---|---|---|---|---|
| **A. Fintech AP platforms (excl. banks)**: BILL + AvidXchange (TPG control) | 56% | 2,400 → 3,492 | +1,092 | Presumed harmful (HHI >1,800, Δ >100) |
| A + Corpay AP (end state once calls are exercised) | 62% | 2,400 → 4,196 | +1,796 | Presumed harmful |
| A, low-overlap sensitivity (AvidXchange and Corpay smaller, Intuit/Ramp/other larger) | 49% | 2,153 → 2,920 | +766 | Presumed harmful |
| **C. Lower mid-market overlap zone** ($5m–$100m revenue), shares by judgement | 45–50% | 1,528 → 2,428–2,878 | +900 to +1,350 | Presumed harmful |
| **D. Small business (<$5m revenue)**: AvidXchange ≈ absent | 42% | 2,306 → 2,468 | +162 | Borderline (driven by BILL's own share) |
| **B. Broad: add bank payables, ACH and commercial card AP** (~$1.5tn across ~10 banks) | 19–22% | 715 → 846–931 | +131 to +215 | Unconcentrated; no presumption |

**The antitrust question is market definition.**
- **Narrow market:** if the agency defines the market as software-led AP automation and payment platforms for SMB and mid-market buyers, every variant triggers the structural presumption.
- **Broad market:** if it accepts the parties' framing (most B2B AP is still checks and bank ACH; banks, ERPs and Intuit compete), concentration is low.
- **Evidence for the narrow market:**
  - the parties' own competitor lists and head-to-head marketing;
  - distinct customers (SMB and mid-market);
  - distinct pricing (subscription plus supplier-paid card and fast-pay fees);
  - industry recognition (Gartner/IDC AP-automation categories).

  These are the "practical indicia" (Brown Shoe) agencies rely on.

**Caveats.**
- Shares are payment-volume proxies.
- BILL's TPV includes AR and embedded volume.
- Tipalti's includes global mass payouts.
- Corpay, Intuit, Ramp and Melio volumes are partly or wholly estimated.
- The bottom-up shares do not change the qualitative result in the narrow market. Only the broad definition changes it.

## 5. Theories of harm an agency could run (strongest first)

1. **Horizontal effects in mid-market AP automation.** TPG controls BILL and AvidXchange, so the two closest independent fintech AP platforms come under one owner. Corpay holds a path to owning both. Fits the 2023 Guidelines on partial ownership and minority interests and on a series of acquisitions (roll-up).
2. **Supplier-network leverage (two-sided platform).** These businesses earn much of their money from suppliers: virtual-card interchange and fast-pay fees. The combined supplier networks would be:
   - BILL's 9m+ member network (F);
   - AvidXchange's 1.35m+ paid suppliers (F);
   - Corpay's virtual-card acceptance network.

   Together that gives power over supplier enrolment and fees, which is harder to remedy than buyer-side overlap.
3. **Information exchange and coordination through common ownership.** Corpay would sit as a minority owner in two competitors while running its own AP business. Hence the clean team. Board seats would raise Clayton Act Section 8 (interlocking directorates) issues; the FTC took a Section 8 consent in Beretta–Ruger on 16 Sep 2026 (per earlier notes).
4. **Removal of a maverick or up-market entrant (potential competition).** BILL's push into the mid-market is the competitive threat to AvidXchange and Corpay AP. Common control removes it.

## 6. The parties' best defences

- **Broad market.** Checks and bank ACH still dominate B2B AP. Banks, ERP-native AP (NetSuite, Sage Intacct, Microsoft) and Intuit compete.
- **Rapid entry and expansion.** Ramp grew 175% year on year to $275bn of purchase volume. Melio scaled to $30bn and sold for $2.5bn. Tipalti passed $100bn.
- **Limited head-to-head overlap.** Average volume per customer is about $1.7m for BILL against $9.9m for AvidXchange, and AvidXchange's strength is in specific verticals.
- **Corpay is a passive investor.** Separate front ends; firewalls already exist (the clean team).
- **Precedent.** The AvidXchange deal itself cleared in 2025 (the EU cleared it, M.12023).

**Fix menu, and who pays for it.** The cheap fixes come mostly from Corpay:
- drop the 2030 BILL call option;
- take no board seat or information rights;
- possibly give up the AvidXchange call.

**Weak point (from the document review).** The merger agreement does not require Corpay or TPG to offer any of these (§5.5(a)(ii), proviso (4)). There is no regulatory reverse termination fee, and the outside date (19 Nov 2027) is hard.

## 7. What this does to the probabilities

- **Update 4 Dec 2026:** revised back to **40%** after the research pack showed the FTC granted early termination to the 2025 TPG/Corpay/AvidXchange deal in 21 days. See `BILL_Update_2026-12-04.md`.
- **P(second request): 42% (v3) → 50% (base), range 40–60%** (superseded).
  - Up: the documentary evidence of competition is strong and the narrow-market concentration is high.
  - Down: the broad-market defence is credible, and the agencies saw the TPG/Corpay/AvidXchange structure in 2025 without a challenge (the US outcome of that review is not public).
- **P(break | second request): 25% (unchanged).** Driven by the contract terms, not the market shares.
- **P(break):** about **15%** (from 13.5%). The sensitivity grid in the document review gives 11–16% for a 42–55% P(second request) at a 25% challenge rate.
- **Plug in the ML second-request model here.** If it does not take common ownership by a competitor holding call options as an input, add a log-odds overlay. That structure is the main reason this deal differs from a standard sponsor take-private.

## 8. Data still needed for conviction

1. **Market-share data:** Gartner or IDC AP-automation market shares for the SMB/mid-market segment (IDC MarketScape 2026 exists; Tipalti cites it).
2. **Win/loss data:** from channel checks with accounting firms (BILL's main channel) and real-estate property-management software partners (AvidXchange's channel).
3. **Corpay's AP volume.** Ask IR or use the Paymerang disclosures.
4. **Agency.** Which one gets the HSR filing (FTC or DOJ), and whether the 2025 AvidXchange HSR got early termination.
5. **Corpay governance rights in BILL** (board seats, information rights): the proxy statement.
6. **Price check.** BILL closed at $57.63 on 16 Nov, up 5.8% from $54.48 on 13 Nov, on 2.6× normal volume, the day *before* the FT report. The truly undisturbed price may be $54.48, a 16% premium rather than 10%. That supports a lower break price.
