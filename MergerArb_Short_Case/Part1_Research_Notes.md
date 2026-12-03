# Reverse Merger-Arb Case: Research Notes (Part 1)

**As of:** Thursday 3 December 2026, using this morning's opening prints.
**Recommendation:** SHORT **BILL Holdings (BILL)**, the target in the $63.25 cash take-private by TPG with Corpay as a one-third partner. Runner-up: LNTH/Curium. The consensus mega-deal (ZS/CRWD) is ranked 4th and rejected.

**Conventions used throughout**
- **FACT** means the number comes from a filing, a company release or a market print, and the source is cited. **EST** means it is my judgement. **UNVERIFIED** means I found it in a single secondary source, or I am working from background knowledge I could not re-check in this session.
- **Prices.** Opening prints are from Yahoo Finance daily bars (`query1.finance.yahoo.com/v8/finance/chart`) for 3 Dec 2026, pulled at about 11:44 ET. The snapshot is in `data/open_prices_2026-12-03.csv` and the code is in `scripts/`. Opening prints in small caps are noisy (EROK, for example), so where it matters the intraday print is shown as well.
- **Rates.** The 13-week T-bill (^IRX) was **4.21%** this morning. The brief asks for r = 5%, so I show both. For cash-deal shorts I assume a short rebate of T-bill minus a 30bp general-collateral fee, i.e. **3.91%**. The borrow fee is UNVERIFIED (see the data gaps).
- **Primary-document access.** **I could not open full SEC exhibits from this environment.** Direct EDGAR fetches were refused, both by the egress policy and by the session's tool-permission layer. Every merger-agreement term below therefore comes from excerpts of the SEC filings themselves (8-K items 1.01 and 8.01, 10-Q notes, and 425/DEFA14A text), which the search index returned verbatim, or from named secondary sources. Each term is tagged with its source. **Before the meeting I would read Exhibit 2.1 (the merger agreement) of BILL's 8-K dated 20 Nov 2026 end to end.** The terms most at risk of being mis-stated here are the efforts covenant and the 180-day license-consent mechanic.

---

## Stage 1: Triage

### 1a. Priority cohort (announced on or after 1 Nov 2026), analysed in depth

| Target / Acquirer | Type | Announced | Guidance | Flags | Triage view |
|---|---|---|---|---|---|
| **PERI / Affle** (India-listed parent; buyer is its Israeli subsidiary) | Cash $11.70 | 11/01 | Early 2027 | Foreign acquirer; Israeli target; **40-day go-shop to 12/11/26**; Citi committed debt, no financing condition | The spread already prices risk (4.5% gross, about 14–20% annualised), and the go-shop creates topping-bid risk, which is poison for a short. **No edge.** |
| **LITE / MRVL** | Stock, 4.5x | 11/02 (leaked about 10/29) | **H1 2028** | Long-dated (more than 9 months); semis, so SAMR exposure; both shareholder votes | The 17.7% gross spread implies P(close) of only 26–61%. **The market is more bearish than I am**, so this is a long rather than a short. |
| **SHLS / ARRY** | Stock, 1.6931x | 11/04 | Q1 2027 | **Negative-premium deal**: priced at a 7.2% discount to Shoals' prior close; Shoals holders get about 65% of the combined company; both votes | **Wrong sign.** A break moves the SHLS/ARRY relative price back up toward 2.0x versus the 1.69x deal ratio, so short-SHLS/long-ARRY *loses* on a break. Not a reverse-arb candidate. |
| **TRMK / HWC** | Stock, 0.7463x | 11/12 | Late Q1 2027 | Bank deal: Fed, FDIC/OCC and state approvals | Bank approvals in this cycle have been quick, and the deal has neither a horizontal-antitrust problem nor a vote problem. The market implies about 92% on a hedged basis against my 96%. **Negative edge.** |
| **BILL / TPG + Corpay** | Cash $63.25 | 11/19 | H1 2027 | PE lead buyer **plus a strategic co-investor (Corpay, about 1/3, with an option to buy 100% in 2030)**; HSR plus "listed foreign antitrust"; **state money-transmitter and lending-license change-of-control consents**; deal priced *below* the post-leak trading price | **Selected.** See Stages 5–7. |
| **EROK / TPL** | Stock, 0.0831x of New TPL | 11/23 | H1 2027 | HSR only; more than 50% of EROK voting power is locked up; no TPL vote | The spread is −1.6% at the open and +1.0% intraday. A near-certain close (my P = 97%) leaves little to short, and borrow is probably hard because EROK only IPO'd in May 2026 (UNVERIFIED). |
| **ZS / CRWD** | Stock, 1.135x | 11/23 | **H2 of CRWD FY28** (Aug 2027–Jan 2028) | **$43.9bn mega-deal**; adjacent competitors; long-dated; EC/UK likely; **no reverse termination fee, and CRWD can refuse remedies** (per secondary reporting of the agreement); the ratio is reduced if issuance would breach the Nasdaq 20% cap | **The consensus pick.** Ranked 4th; see the rejection in Stage 5. |

### 1b. Full universe sweep: one line per deal

Spreads use this morning's opens (D/C − 1). "Past guidance" counts months from the original guidance to 3 Dec 2026.

| Target / Acquirer | Gross spread | Flags | One-line reasoning |
|---|---|---|---|
| ARX / Thoma Bravo | 1.6% | Insurance (state DOI); PE | 82% of votes locked; **6% p.a. ticking fee if insurance approvals slip**, which directly penalises a delay short. Reject. |
| ADT / Thrive | 0.6% | HSR; go-shop ended 11/28 | Large PE-style LBO ($15.3bn EV). Financing sources not reviewed (gap). No specific risk identified; low priority. |
| AES / GIP-EQT | ≈ −0.2% | Utility: FERC, states, foreign; **past "late 2026" guidance** | Vote done in June. Trades at or above $15, so the market sees closing as imminent (Yahoo shows a single anomalous bar today). Nothing left to short. |
| BWIN / Sequence + DFO | 1.0% | Insurance brokerage (licensing); PE/family office | Generic PE risk only. EDGE ≈ 0. |
| TECH / Merck KGaA | ~0% | Foreign acquirer | No trading since 12/2 (zero volume), so the deal **appears to have closed** (UNVERIFIED). Excluded. |
| BRBS / HTB | −0.5% | Bank | Small bank, DEFM14A filed. No edge. |
| BOW / American Family | — | Insurance | Reported **completed** (single source; trading stopped 11/30). Excluded. |
| **BRZE / CRM** | 2.0% | **Strategic horizontal** (marketing automation); HSR filed 11/12 (secondary); outside date 10/19/27 | Strong alternative: −35% break downside and an HSR expiry around 12/12 as a catalyst. EDGE 10 vs BILL's 11; see Stage 5. |
| BHF / Aquarian | 61% | Insurance (DE/NY/MA); **outside date 12/6/26**; extension unsigned | Risk is fully priced (market P ≈ 40%). A short pays heavy negative accretion. Reject. |
| BMBL / Ithaca | 0.8% | Approved by written consent; no vote | Low risk. Reject. |
| CZR / Fertitta | 6.0% | Multi-state gaming; bank-financed LBO; antitrust suits/TRO reported (UNVERIFIED) | Wide spread, so risk is priced. Reject. |
| CBNK / PEBO | 0.05% | Bank | No edge. |
| CCC / GTCR + Elliott | 0.5% | PE, no financing condition | Low risk. Reject. |
| CSR / IRT | 0.5% | REIT; **Q4 2026 guidance with 4 weeks left** | Status not verified, probably close to completion. Reject. |
| DSGR / LKCM | — | Controller buyout | Trading stopped 12/2, so **probably closed** (UNVERIFIED). Excluded. |
| D / NEE | ≈1.4% (ex the $360m cash) | FERC, NRC, VA/NC/SC PUCs; long-dated | A mega-utility deal. P(close) is high but the timeline is long. The stock-for-stock structure gives about zero carry, and the edge is only timeline. Ranked below the leaders. |
| DV / Nielsen | — | | **Closed 11/30/26**, ahead of its Q1-27 guidance. Useful reminder that early closes happen. |
| EQH / CRBG | 1.0% | Insurance regulators; merger of equals; **YE-2026 guidance with 4 weeks left** | Votes done. Small premium, so small break downside. Reject. |
| WTRG / AWK | 1.0% | PA PUC settlement pending; 4 other states approved; end-Q1 2027 | A PUC-timing trade on an older, already-repriced deal with small downside. Reject. |
| GSAT / AMZN | n/m | FCC **approved Oct 2026**; milestone-dependent consideration | The election/cap mechanics are too complex to compute reliably (gap). Main risk is resolved. Reject. |
| GDOT / Smith + CommerceOne | n/m | Bank holding company approvals; **Q2-26 guidance missed by about 6 months** | Consideration includes unlisted new bank-holding-company stock, so the spread can't be computed. Reject. |
| HUN / OLN | −0.2% | No-premium merger of equals | No premium means no break downside. Reject. |
| IHS / MTN | 0.7% | Multi-country telecom; 2/3 vote; **"2026" guidance nearly missed** | The premium was only about 3%, so a break barely moves the price. Reject. |
| CART / DASH | 14.2% | **Horizontal**; long-dated; Canada and Israel | Market P ≈ 65% equals mine. **Priced.** Reject (a consensus "risky" deal). |
| IMXI / WU | n/a | | **Terminated 11/10/26** (CA DFPI conditions). A precedent I use for BILL. |
| IRDM / RKLB | ≈11% (collar mechanics UNVERIFIED) | FCC; collar; mid-2027 | Wide spread, so priced. Reject. |
| **LNTH / Curium** | 0.7% + CVR | **Horizontal rivals; FTC second request issued 10/21/26**; vote done 10/14 | **Runner-up.** See Stage 5. |
| **LCII / PATK** | 2.1% | **Horizontal; DOJ second request 10/9/26**; Sen. Lee letter | **Monomoy's unsolicited proposal for LCI (10/28) is topping-bid risk**, which is unacceptable for a short. Reject. |
| HZO / Blackstone | — | | Reported **completed** (vote 11/11; trading stopped 11/30). Excluded. |
| MKTX / ICE | 0.9% | Horizontal fixed-income venues; FINRA/FCA | **HSR early-terminated 10/21/26; vote done 10/29.** The risk is resolved. Reject. |
| MFIC / ARCC | ≈6% (NAV-formula ratio; UNVERIFIED) | BDC merger | NAV-based ratio, so the spread is not cleanly computable. Reject. |
| MG / H.I.G. | 0.05% | PE | Vote done 11/24. Reject. |
| NATL / BCO | 0.2% | Horizontal ATM services | **HSR cleared, votes done 6/30, CMA remedy accepted.** Reject. |
| NSC / UNP | 16.0% | **STB**; long-dated (decision H2 2027) | Priced. Reject (consensus). |
| OPCH / CD&R + MCK | 1.6% | MCK strategic minority holder (vertical) | Possible vertical theory of harm. EDGE small. Watch list. |
| OGN / Sun | 0.4% | Foreign acquirer; vote done 7/23; 11-bank financing syndicated | No specific risk identified (my P = 93%). EV is high only because the break downside is −38%. Watch list. |
| PAYO / Nuvei | 2.6% | Foreign buyer of a licensed money transmitter; mid-2027 | Already long-dated and partly priced (about 4.5% annualised). Watch list. |
| PAG / Penske + Mitsui | −0.6% | Controller buyout | Trades above the offer, so the market expects a bump. Never short. |
| PEN / BSX | ≈ −1% (election blend) | **FTC second request since 3/16/26**; **past "2026" guidance** | The cash premium was only 19%, so break downside is small. BSX's price looks anomalous in the feed. Reject. |
| PSNL / TEM | — | | Reported **completed 12/1** (single source). Excluded. |
| PRTH / Priore | 1.6% | Controller (about 58%) | Low risk. Reject. |
| RRC / EQT | 0.3% | Upstream gas | Low antitrust risk. Reject. |
| RXO / CHRW | 1.9% | Horizontal freight brokerage (fragmented market) | Market about 92% on a hedged basis, equal to mine. No edge. |
| SLAB / TXN | 4.0% | Possible SAMR | Priced. Reject. |
| SGRY / BSMH | **−5.6%** | **Rival $28 non-binding proposal** | Trades above the amended $25 price, so a bump is expected. Never short. |
| SYNA / ON | 5.3% | FTC cleared; foreign approvals pending | Priced. Reject. |
| TCBK / FHB | −0.5% | Bank; end-2026 guidance | No edge. |
| TXNM / Blackstone | ≈3.5% ($61.25 from memory, UNVERIFIED) | **NM PRC fined the parties; re-filing; past H2-26 guidance** | Priced. Reject. |
| UNF / CTAS | **55%** | Horizontal uniforms | Risk fully priced. Reject (consensus). |
| VAL / RIG | — | | **Closed 12/1/26.** Excluded. |
| VREX / TDY | 5.6% | "Minimal overlap" (company statement) | Priced. Reject. |
| VRNS / Proofpoint (Thoma Bravo) | 0.8% | Partial data-security overlap | No specific risk evidenced. Watch list. |
| VECO / ACLS | ≈ −3% (ratio 0.3575 from memory, UNVERIFIED) | **SAMR outstanding; H2-26 guidance missed by about 3 months** | Negative spread. Priced or expected. Reject. |

### 1c. Elevated-risk shortlist (14 names)

Priority cohort: PERI, LITE, SHLS, TRMK, **BILL**, EROK, **ZS**.
Others: **LNTH**, **BRZE**, VRNS, RXO, LCII, CART, OGN.

---

## Stage 2: Market data for the shortlist

| Deal | C (open 3 Dec) | Acquirer open | D | Unaffected B (date) | Premium vs B | Target dividend | Source for terms |
|---|---|---|---|---|---|---|---|
| PERI | 11.20 | — | 11.70 | 8.70 (10/30/26) | 34.5% (FACT, company) | none | Perion 6-K / PR Newswire 11/1/26 |
| LITE | 597.29 | MRVL 156.22 | 702.99 | 913.95 (10/28/26); in deal currency 567.36 | 23.9% at announcement (FACT) | none | Form 425 / S-4 (Nov 2026) |
| TRMK | 42.77 | HWC 58.14 | 43.39 | 45.56 (11/11/26); relative 36.60 | 18.6% at announcement | $0.25/qtr (FACT, Yahoo) | HWC 8-K 11/12/26 |
| **BILL** | **61.94** | — | **63.25** | **54.48 (11/13/26)**; alternatives 48.28 (implied by the 31% premium to the 60-day VWAP through 11/16) and 45.69 (10/19, before the Oct run-up) | 16.1% / 31% / 38.4% | **none** | BILL 8-K 11/20/26 (accession 0001193125-26-469396); BILL/Corpay releases |
| EROK | 22.74 (intraday 22.18) | TPL 269.38 | 22.39 | 19.70 (11/20/26); relative 19.84 | about 19.6% | none | TPL 8-K 11/23/26 |
| ZS | 289.30 | CRWD 260.75 | 295.95 | 194.82 (11/20/26); relative 221.41 | about 34% (FACT) | none | ZS 8-K / CRWD 10-Q (Oct-26 quarter) |
| LNTH | 101.80 | — | 102.50 + CVR (≤ $12) | 94.47 (5/21/26), matching "21% premium on total consideration" | 8.5% (cash only) | none | Lantheus/Curium PR 8/3/26; DEFM14A 9/8/26 |
| BRZE | 46.55 | — | 47.50 | 30.04 (10/19/26) | 58% | none | Salesforce PR 10/20/26 |
| VRNS | 49.36 | — | 49.75 | 32.71 (6/22/26) | 52% | none | Proofpoint PR 10/15/26 |
| RXO | 29.02 | CHRW 143.87 | 29.57 | 23.38 (10/2/26) | — | none | RXO 10-Q / 8-K |
| LCII | 102.60 | PATK 84.19 | 104.73 | 100.12 (6/29/26); relative 90.46 | — | $1.15/qtr | PATK S-4/A, LCI DEFM14A |
| CART | 56.90 | — | 65.00 | 51.68 (10/22/26) | 26% | none | DoorDash 8-K 10/29/26 |
| OGN | 13.94 | — | 14.00 | **8.60 (4/23/26)**, *not* the 11.26 that the "24% premium" figure uses | 63% | $0.02/qtr | Sun Pharma PR 4/27/26 |

**Unaffected-price traps I found and corrected:**
- **OGN.** The widely quoted "24% premium" is measured against the post-leak close of 11.26. The true unaffected close (4/23) is 8.60, so the real break downside is −38%, not −19%.
- **BILL.** The premium is quoted against a 60-day VWAP. The stock rallied from about 32 in June to 54 in mid-November on activism and sale speculation (Starboard has held about 8.5%+ since Sept 2025), so "unaffected" is genuinely ambiguous. I show three break prices.
- **LITE.** The deal leaked on about 10/29, before the 11/2 announcement, so unaffected is 10/28.

**Borrow and short interest.** I could not source live borrow cost, utilisation or short interest for any name; Yahoo's quoteSummary was rate-limited and the Nasdaq API returned nothing. **This is the single most important gap for a short.** BILL has convertible notes outstanding (UNVERIFIED in this session), and convertible-arb hedgers are natural borrowers, so borrow could be tighter than general collateral. I would call the prime broker at 8:00 ET before committing.

---

## Stage 3: Spread arithmetic

Formulas are as in the brief.
- `P_implied = [C(1+r)^t − B] / (D − B)`.
- `P_break_even = (D − C)/(D − B)`.
- `t_g` is time to guided close and `t_m` is time to my estimated close, in years from 3 Dec 2026.
- "Alt r" is 4.21% (the T-bill rate) for cash deals and **0.5% for hedged stock deals**. In a stock-for-stock pair the short proceeds fund the long leg, so the arbitrageur's carry is roughly the borrow fee, not 5% on the full target price. Applying 5% to a hedged stock spread overstates the implied probability, and the PM should not let anyone rank ZS on the r = 5% number.
- B_h is the unaffected price haircut by 10% (5% for banks, small caps, and low-information-content breaks).

| Deal | Gross | Ann. at t_g | Ann. at t_m | Downside (B) | Downside (B_h) | P_break_even | P_imp (t_g, r=5%, B) | P_imp (t_g, 5%, B_h) | P_imp (t_m, 5%, B) | P_imp (t_m, 5%, B_h) | **P_imp (t_m, alt r, B)** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **BILL** | 2.11% | 3.9% | 3.0% | −12.0% | −20.8% | 14.9% | 104% | 103% | 110% | 106% | **106%** |
| BILL (B = 48.28) | 2.11% | 3.9% | 3.0% | −22.1% | −29.8% | 8.8% | 103% | 102% | 106% | 104% | 103% |
| LNTH (CVR = 0) | 0.69% | 1.2% | 0.9% | −7.2% | −16.5% | 8.7% | 127% | 112% | 139% | 118% | 131% |
| LNTH (CVR = $2) | 2.65% | 4.7% | 3.6% | −7.2% | −16.5% | 26.9% | 102% | 101% | 111% | 106% | 105% |
| LNTH (CVR = $4) | 4.62% | 8.2% | 6.2% | −7.2% | −16.5% | 39.1% | 85% | 91% | 92% | 96% | 88% |
| BRZE | 2.04% | 4.1% | 3.7% | −35.5% | −38.7% | 5.4% | 101% | 101% | 102% | 102% | 101% |
| ZS (hedged) | 2.30% | 2.4% | 2.1% | −23.5% | −31.1% | 8.9% | 109% | 107% | 112% | 110% | **93%** |
| VRNS | 0.79% | 2.0% | 1.8% | −33.7% | −37.0% | 2.3% | 103% | 103% | 104% | 104% | 103% |
| OGN | 0.43% | 1.7% | 1.2% | −38.3% | −44.5% | 1.1% | 102% | 102% | 103% | 103% | 103% |
| EROK (open) | −1.56% | −3.9% | −3.9% | −12.7% | −17.1% | <0 | 132% | 123% | 132% | 123% | 116% |
| LCII (hedged) | 2.08% | 4.2% | 2.4% | −11.8% | −16.2% | 14.9% | 103% | 102% | 115% | 112% | 88% |
| RXO (hedged) | 1.88% | 4.2% | 3.4% | −19.4% | −23.5% | 8.8% | 102% | 101% | 104% | 103% | 92% |
| TRMK (hedged) | 1.45% | 4.9% | 3.7% | −14.4% | −18.7% | 9.1% | 100% | 100% | 103% | 103% | 92% |
| PERI | 4.46% | 20.0% | 14.2% | −22.3% | −30.1% | 16.7% | 88% | 90% | 89% | 92% | 88% |
| CART | 14.24% | 11.7% | 10.0% | −9.2% | −18.3% | 60.8% | 65% | 75% | 69% | 78% | 65% |
| LITE (hedged) | 17.70% | 12.3% | 9.8% | −5.0% | −14.5% | 77.9% | 53% | 67% | 61% | 73% | 26% |

**Readings**
1. **For cash deals, an implied probability above 100% here mostly means the spread is below the risk-free rate**, which is true of BILL, BRZE, VRNS, OGN and LNTH. The market is paying zero risk premium. For a short this flips the usual problem: the short rebate (about 3.9%) exceeds the spread's accretion, so the **"negative carry" of the reverse arb is approximately nil or positive**.
2. **BILL's implied probability is robust to the break price.** Because C(1+r)^t ≈ D, the result is about 100–106% at every B I tested (45.69–54.48). LNTH's is not: it swings from 88% to 131% on the unobservable value of the CVR. That robustness is a large part of why BILL wins.
3. **Timeline beats termination.** BILL's short breaks even on carry if the deal closes on or after about **18 June 2027**: spread $1.31 ÷ ($61.94 × 3.91%) = 0.54 years. That date is *inside* management's H1-2027 guidance. Any slippage past it makes the short profitable even if the deal closes. At r = 5% the break-even date is about 16 May 2027.

---

## Stage 4: My P(close) and timeline

**Base rate:** 93% (90 failures in 1,260 deals). Adjustments are in percentage points and are my judgement (EST).

### BILL / TPG + Corpay: **89%**; expected close August 2027 (t ≈ 0.70)

| Factor | Adj. | Evidence |
|---|---|---|
| Financial lead buyer, going private with delisting | +2 | BILL/TPG release (FACT) |
| No financing condition; committed equity | +1 | 8-K summary (FACT) |
| Large reverse termination fee: $421.18m ≈ 7.0% of $6.0bn equity | +1 | 8-K summary (FACT) |
| Starboard (about 8.5–10%) and the CEO/founder signed support | +1 | Press; 13D/Form 3 (FACT, exact % UNVERIFIED) |
| **Common control with AvidXchange.** TPG (majority) and Corpay (34%) already own AvidXchange (closed 10/15/25), BILL's closest independent AP-automation competitor. BILL publishes a "BILL vs AvidXchange" comparison page; Needham noted the "overlapping B2B payments operations". The HSR review must look at TPG/Corpay controlling both. | **−5** | Corpay release 10/15/25 (FACT); bill.com/compare (FACT); Needham via press (UNVERIFIED wording) |
| State money-transmitter and lending-license change-of-control consents are a closing condition; CA DFPI conditions killed WU/Intermex on 11/10/26 | −2 | 8-K summary (FACT); WU release (FACT) |
| "Listed foreign antitrust" approvals | −1 | Search summary of 8-K (jurisdictions UNVERIFIED) |
| Deal priced below the post-leak close ($64.08 on 11/19); 8+ analyst downgrades; Susquehanna target $73. Vote risk is small, but **bump risk is not zero** | −1 | Analyst roundups (UNVERIFIED in detail) |
| Offsets already considered: AvidXchange's MTL approvals for the same buyer group cleared in 162 days | (in the −2 above) | Corpay/AvidXchange releases (FACT) |
| **Total** | **89%** | |

Decomposition of the 11% break (EST):
- P(second request) ≈ 35% × P(abandon or block given a second request) ≈ 20% → **7%**.
- State or foreign regulatory failure: **2%**.
- Vote failure: **1%**.
- MAC or other: **1%**.

**Timeline, bottom up (EST):**
- Signing 11/19/26.
- Preliminary proxy within 20 business days (about 12/18), per the agreement summary.
- Definitive proxy in early January; meeting within 35 days of mailing, so about mid-February 2027.
- HSR filing around December/January plus a 30-day wait gives a decision around early February. A second request adds 6–9 months.
- MTL consents take about 5–6 months. AvidXchange's whole deal took 162 days.
- **No second request (65%):** close about June 2027. **Second request (35%):** about November 2027.
- **Expected close: about August 2027, against H1-2027 guidance.**
- A reported mechanic lets certain license consents be treated differently after 180 days (about 18 May 2027). **This caps the MTL-delay leg of the thesis** (secondary source, must verify).

### LNTH / Curium: **80%**; expected close Q3 2027

| Factor | Adj. |
|---|---|
| Named competitor: Lantheus' 10-K says TechneLite (about 1/3 of US Tc-99m generators) "compet[es] primarily with … Curium and NorthStar" (FACT, FY21/22 10-K) | −8 |
| FTC second request issued 10/21/26 (FACT, Lantheus 8-K via MLex) | −5 |
| Foreign PE-owned buyer (Curium/CapVest; possible foreign-investment reviews) | −2 |
| No financing condition; vote done 10/14/26 | +2 |
| Reverse termination fee $385m (general) but **only $100m for regulatory failure** (Panabee, UNVERIFIED), so the buyer's regulatory commitment is weak | 0 (+1 / −1) |
| **Total** | **80%** |

The likely outcome is a divestiture remedy (TechneLite or SPECT isotopes). The outside date is 5/2/27, extendable to 11/30/27 (UNVERIFIED).

### ZS / CRWD: **84%**; expected close January 2028

| Factor | Adj. |
|---|---|
| Adjacent competitor. Overlap in MDR/SOC, endpoint AI security and browser security (SoftwareReviews), though analysts call direct overlap "limited" (Forrester, KuppingerCole) | −4 |
| **No reverse termination fee, and CRWD can refuse remedies under a "Burdensome Condition"** (Runtime Wire, ctol.digital; UNVERIFIED against Exhibit 2.1) | −3 |
| EC/UK and other reviews | −2 |
| 12–14 month exposure (MAC, CRWD stock, politics) | −1 |
| Founder holds 34% under a voting agreement; stock consideration, so no financing | +1 |
| **Total** | **84%** |

HSR must be filed by 1/5/27. The outside date is 11/23/27, extendable to 2/23/28 (UNVERIFIED).

### Others (short form)

- **BRZE 90%.** −4 named competitor (Salesforce Marketing Cloud); +1 balance sheet; +1 Salesforce track record. HSR filed 11/12 (secondary).
- **VRNS 92%.** −2 Proofpoint data-security overlap; +1 committed financing.
- **OGN 93%.** +1 vote done; +1 financing syndicated; −1 foreign buyer; −1 multi-jurisdiction.
- **EROK 97%.** Vote locked; HSR only; New Mexico/Texas geographic separation.
- **TRMK 96%.**
- **RXO 92%.** Horizontal but fragmented market.
- **PERI 90%.** Go-shop, Israeli and Indian approvals.
- **LCII 75%.** DOJ second request plus Senator Lee letter. Excluded anyway because of the Monomoy bid.
- **CART 65%.** Horizontal delivery, FTC.
- **LITE 75%.** SAMR and a long timeline.

---

## Stage 5: EDGE ranking and selection

EDGE = min(market P_implied, 100%) − my P. Market P is taken at my timeline with the alt carry rate (T-bill for cash deals, borrow-only for hedged stock deals), as argued in Stage 3. The cap matters because an implied probability above 100% says "no risk premium", not "a 110% chance of closing".

EV assumes:
- Cash shorts earn the rebate (3.91%).
- Hedged pairs pay 0.5% a year.
- A break is realised halfway to my close date.

"Cost of being wrong" is the annualised loss if the deal closes on my timeline; a negative number means the short earns even if it is wrong.

| Rank | Deal | Market P | My P | **EDGE** | Downside if break | P&L if closes | EV (to my close) | Annualised cost of being wrong |
|---|---|---|---|---|---|---|---|---|
| 1 | **LNTH / Curium** (CVR $2; range across $0–4) | 100% (88–100) | 80% | **+20** (range +8 to +20) | −7.2% / −16.5% | +0.3% (−1.7 to +2.2) | +2.0% (0.4–3.5) | −0.4% |
| 2 | **BILL / TPG + Corpay** | 100% | 89% | **+11** | **−12.0% / −20.8%** (−22% at B = 48.28) | **+0.6%** | **+2.0% (+3.1% at B = 48.28)** | **−0.9% (earns)** |
| 3 | BRZE / CRM | 100% | 90% | +10 | −35.5% | +0.1% | +3.8% | −0.2% |
| 4 | **ZS / CRWD (hedged)** | 93% | 84% | +9 | −23.5% / −31.1% | **−2.9%** | +1.3% | **+2.6%** |
| 5 | VRNS / Proofpoint | 100% | 92% | +8 | −33.7% | +1.0% | +3.7% | −2.2% |
| 6 | OGN / Sun | 100% | 93% | +7 | −38.3% | +0.9% | +3.6% | −2.7% |
| — | LCII / PATK | 88% | 75% | +13 | −11.8% | −2.5% | +1.0% | +3.0% → **excluded: live topping bid (Monomoy)** |
| 7 | EROK / TPL | 100% | 97% | +3 | −12.7% | +1.4% | +1.7% | −3.4% (borrow likely unavailable) |
| 8 | RXO / CHRW | 92% | 92% | 0 | −19.4% | −2.2% | −0.4% | +3.9% |
| 9 | CART / DASH | 65% | 65% | 0 | −9.2% | −8.8% | −1.5% | +6.3% |
| 10 | PERI / Affle | 88% | 90% | −2 | −22.3% | −3.2% | −0.6% | +9.6% |
| 11 | TRMK / HWC | 92% | 96% | −4 | −14.4% | −1.7% | −1.0% | +4.1% |
| 12 | LITE / MRVL | 26–61% | 75% | **−49** | −5.0% | −18.6% | −12.8% | +10.6% |
| — | SHLS / ARRY | n/a | — | wrong sign (a break helps the target) | | | | |

### Why BILL rather than LNTH, despite LNTH's higher headline EDGE

1. **LNTH's EDGE is not robust.** It runs from +8 to +20 depending on a non-transferable CVR (up to $12, milestones out to 2030) that nobody can mark. BILL's market probability sits at about 100% whichever break price I use.
2. **The LNTH payoff is thin.** Curium paid only 8.5% cash over the unaffected price, so a break returns about 7% (16% with a haircut). BILL returns 12–22%.
3. **LNTH's risk has already been tested and digested.** The second request became public on 10/22 and the spread *tightened* afterwards (from 100.10 to 101.80). The market is telling me it expects a divestiture fix, and with a −7% break payoff I would be betting against a remedy the FTC routinely accepts. BILL's structural risk (common control with AvidXchange, plus state MTL consents) **has not been tested yet**: no HSR filing, no proxy, two weeks since signing. That is exactly the recency argument.
4. **Shorting LNTH through the close creates an open CVR obligation to the stock lender**, an operational liability running into 2031. A BILL short has no such tail.
5. LNTH sits outside the priority window, and the brief requires an outside deal to be *clearly* superior. On EV the two are a tie (about 2.0% each), so it isn't.

**BILL over BRZE (#3).** The two are tied on EDGE (11 vs 10), and BRZE's EV is higher only because its break downside is −35%. But my BRZE break probability rests on a generic "named competitor" adjustment. Salesforce has cleared Slack, Tableau and Informatica, and the HSR waiting period expires in about 9 days (around 12/12 if filed 11/12). **BRZE is the best "watch" trade.** If a second request lands around 12/12, it becomes a candidate at a wider spread. Shorting before that is a coin-flip on a single binary date.

**The consensus pick: ZS/CRWD, rejected (#4).** It is the obvious "risky mega-deal", and on a naive r = 5% it shows an implied probability of 109–112%, which looks like a screaming short. On the correct hedged-carry basis the market implies **93%** against my 84%, an EDGE of 9. The hedged pair also bleeds about 2.6% a year if wrong, against BILL earning about 0.9%. On top of that:
- the analyst consensus is that the direct overlap is limited, and mega cybersecurity deals have recently cleared;
- the most damaging term (no reverse fee, plus a burdensome-condition out) only bites if regulators demand remedies;
- no evidence arrives until HSR is filed by 1/5/27 plus 30 days;
- the CRWD leg (+14% today alone) and the Nasdaq-cap ratio-reduction mechanic make the hedge noisy.

The risk is real, but it is close to priced on a correct carry basis, and the carry is against me.

**Other high-profile deals, rejected because priced.** LITE/MRVL (market more bearish than me), CART/DASH (market = me), UNF/CTAS (55% spread), NSC/UNP (16%), BHF/Aquarian (61%).

**Older tight-spread deals, rejected because the risk is resolved.**
- MKTX/ICE: HSR early termination 10/21, vote 10/29.
- NATL/BCO: HSR cleared, votes done, CMA remedy.

These are the textbook version of point 4 of the recency logic: by the time an older deal trades tight, the evidence usually justifies it.

---

## Stage 6: Deep dive, BILL / TPG + Corpay

### Merger-agreement terms (sources: BILL 8-K 11/20/26 items as excerpted, BILL/Corpay releases; **Exhibit 2.1 not read, see the gaps**)

| Term | Finding | Status |
|---|---|---|
| Consideration | $63.25 cash per share; about $6.0bn fully diluted equity | FACT |
| Buyer entities | Blizzard Borrower 2026, Inc. / Blizzard Merger Sub 2026, Inc. (TPG funds); Corpay invests $1.1bn for about 1/3 **with an option to acquire 100% (exercisable 2030)** | FACT |
| Company termination fee | **$180.51m (3.0%)**, payable pro rata to TPG and Corpay; one-year tail | FACT (8-K summary) |
| **Parent (reverse) termination fee** | **$421.18m (7.0%)**: uncured parent breach, or failure to close when required | FACT (8-K summary) |
| Outside date | **19 Nov 2027** (12 months); extensions not seen | FACT / gap |
| Financing condition | **None**; financing availability is not a condition | FACT |
| Closing conditions | (i) stockholder approval; (ii) HSR expiry/termination; (iii) "listed foreign antitrust" clearances; (iv) **consents from US state regulators for the change of control of BILL's subsidiary holding money-transmitter and lending licenses**; (v) no injunction; (vi) customary bring-downs and no MAE | FACT (search excerpt of the 8-K); the jurisdiction list is a gap |
| 180-day license mechanic | After 180 days from signing (about 5/18/27), consents for "certain lending and other financial services licenses" are handled differently, probably so they stop blocking the close | **Secondary source, must verify.** It weakens the delay thesis. |
| Efforts covenant / divestiture cap | **Not found.** This is the key unknown. A PE buyer with a portfolio company (AvidXchange) that overlaps is unlikely to have agreed to hell-or-high-water. | GAP |
| MAE definition | Not reviewed | GAP |
| Go-shop / no-shop | Not found in excerpts. Market reporting implies none. | GAP |
| Support agreements | Starboard and René Lacerte (CEO/founder) | FACT (press); % UNVERIFIED |
| Vote standard | Likely a majority of outstanding shares (Delaware) | EST |
| Specific performance | Not reviewed | GAP |

### Regulatory analysis

- **Relevant market.** Accounts-payable and receivable automation software with integrated B2B payments for SMB and lower-mid-market companies. BILL describes itself as "a leading provider of spend management and accounts payable solutions to small and lower middle market businesses" (Corpay release). AvidXchange describes its focus as the "middle market" (AVDX 10-K FY23).
- **Overlap.** The two are the best-known *independent* AP-automation-plus-payments platforms, and BILL runs a head-to-head comparison page against AvidXchange. Under TPG + Corpay common control (TPG majority in both; Corpay 34% of AvidXchange and about 33% of BILL, each with a path to 100%), the agencies will ask whether the two remain independent competitors. Corpay's *own* AP-automation and cross-border payments businesses add a third layer of overlap.
- **Market share.** I could not find a credible share estimate. The market is fragmented: aggregators list Tipalti, Billtrust, Esker, Coupa and others, and the SMB end also competes with "legacy manual processes", which BILL's 10-K calls its main competitor. **I do not expect a blocking challenge.** I do expect a meaningful chance of a second request or hold-separate commitments (35% EST), which is the *timeline* risk the market is not paying for.
- **Enforcement posture.** Recent agency practice is more receptive to remedies, which argues against a block. PE serial or common-ownership acquisitions have, however, been an articulated agency concern since 2023–24 (general background, not verified this session).
- **State MTL regulators.** California's DFPI forced the termination of WU/Intermex on 11/10/26 via unacceptable conditions. That buyer was a strategic with agent networks, so the precedent is not a perfect analogue. Against my thesis: **the same TPG + Corpay pair obtained MTL approvals for AvidXchange in 2025 within a 162-day total timeline.**
- **Precedent.** TPG/Corpay/AvidXchange: announced 5/6/25, closed 10/15/25, no second request reported.

### Shareholder and governance

- The deal price sits *below* the prior close ($64.08 on 11/19, after the leak). At least 8 brokers downgraded, mostly on valuation. Susquehanna set a $73 target. Needham "doesn't expect a higher bid".
- Starboard, the largest holder, supports the deal.
- My read: low vote-failure risk (about 1%), small bump risk (about 5%). **The bump is the main way the short loses money fast.**

### Market structure

- **Borrow:** UNKNOWN. This must be resolved before trading. If the borrow fee exceeds about 1.2%, the carry turns negative: the rebate falls below the 3.0% annualised spread on my timeline. Above about 3%, the short loses about 1.3% a year while waiting and needs a break or a long slip to pay.
- **Short interest and days to cover:** UNKNOWN. Volume is elevated (10–30m shares a day in the week after the announcement, now about 3m a day).
- **Event-driven ownership:** The 30m-share day on 11/20 is consistent with heavy arbitrage rotation in. **A concentrated arb base is good for a short on a break** (forced unwinds), but it also means the price will be pinned near the deal value while the deal stays on track.
- **Spread history:** −4.2% on 11/18 (trading above the offer on bump hopes), then +2.95% on the announcement day after the price disappointed, and now **2.1–2.4%, drifting tighter**. No regulatory news yet.
- **Options:** I did not pull the chain (gap). I would check the put skew to Jun-27 and Sep-27 for implied break odds.

---

## Stage 7: Risk register (what kills the short)

| Risk | Likelihood (EST) | Impact on short | What I monitor |
|---|---|---|---|
| **Deal closes on time (by June 2027)** | about 55% | **About 0%**: −2.1% spread accretion offset by +2.1% of rebate over 0.54 years. Break-even close date is about 18 June 2027. | HSR expiry with no second request (early February 2027); MTL approval cadence |
| Deal closes **early** (end-Q1 2027) | about 10% | about −0.9% (−2.1% + 1.2% rebate) | Early termination notice; AvidXchange-style 5-month path |
| **Bump or topping bid** | about 5% | −6.6% at $66 (the post-leak high); −17.9% at $73 (Susquehanna target) | Proxy background section (how many bidders; any "Party A"); holder letters; vote tally projections |
| Borrow recall or fee spike | unknown | Forced cover at the worst time | PB locate daily; convertible-hedger demand; utilisation |
| Dividends | none (BILL pays none) | 0 | — |
| Squeeze on positive regulatory news | low (cash deal capped at $63.25) | ≤ −2.1% plus bump risk | — |
| Early regulatory clearance | about 65% (no second request) | Removes about half the thesis; the carry is still ≥ 0 | HSR filing date (watch 8-K/425); 30-day clock |
| Standalone value rises (break price up) | moderate | Shrinks break gain from 12% to perhaps 5% | Fintech/SMB-software multiples; BILL quarterly results (Feb 2027) |
| Thin evidence (recent deal) | — | Conviction rests on structure (common ownership, MTL), not observed behaviour | **Confirm/kill: HSR outcome.** A second request confirms; expiry without one kills the antitrust leg. |
| 180-day license mechanic neutralises the MTL delay | about 50% (UNVERIFIED term) | Caps slippage near 5/18/27 | Read Exhibit 2.1 tonight |
| Carry over the full holding period | — | At my t = 0.70: rebate +2.74% vs accretion −2.11%, **net +0.6%**. At r = 5% instructed: about +1.2%. **Negative only if the borrow fee is above about 1.2%.** | Borrow cost |

**The single most important observable:** the **HSR outcome for TPG/Corpay–BILL**. Filing is expected in December or January, so the decision is due about 30 days later, around late January to February 2027.
- **A second request** (or a pull-and-refile followed by one) confirms the timeline thesis. Expected close slips toward Q4 2027 and break odds roughly double. I would add to the position.
- **Expiry or early termination with no second request** kills the antitrust leg. I would cut to a carry-neutral residual, or close.

---

## Assumptions (explicit)

1. Opening prints from Yahoo are accurate; EROK's open is flagged as possibly noisy.
2. Short rebate = T-bill 4.21% − 30bp general-collateral fee = 3.91% (**borrow UNVERIFIED**).
3. Hedged stock-pair carry = 0.5% a year.
4. Break realised halfway to my close date.
5. CVR present value for LNTH is $2, with a $0–4 range (EST).
6. Haircuts of 10% (5% for banks, low-information breaks and small caps).
7. "Unaffected" dates as tabulated. For BILL, three alternatives are shown.
8. Timelines as in Stage 4. Close times are measured from 3 Dec 2026.
9. P(close) adjustments are judgemental point estimates. The ±5pt uncertainty is larger than several EDGE gaps in the ranking, and I treat the top four as a cluster.
10. Relative break price for stock deals = (T_unaff / A_unaff) × A_now.

## Data gaps and what I would pull

- **Full merger agreements** (BILL Exhibit 2.1; LNTH DEFM14A; ZS Exhibit 2.1). Access to EDGAR was blocked in this environment. Priority items: BILL's efforts covenant, divestiture cap, MAE carve-outs, 180-day license mechanic, foreign jurisdiction list and specific performance.
- **Borrow fee, utilisation and short interest** for BILL, LNTH, BRZE and ZS. Prime-broker call at 8:00 ET.
- **BILL options chain** (implied break odds).
- **13F event-driven ownership** for BILL (Q4 2026 13Fs are not filed until February 2027).
- **HSR filing date** for BILL (not yet disclosed).
- **BILL convertible notes** outstanding and hedge demand.
- **Market-share data** for SMB/mid-market AP automation (Gartner/IDC).
- **Terms I could not verify:** TXNM price ($61.25 from memory); VECO ratio (0.3575 from memory); D/NEE per-share cash; IRDM collar ratio; GSAT election mechanics; MFIC NAV ratio; Lantheus reverse termination fees and outside date (single secondary source); ZS outside date and burdensome-condition language (secondary analysis).
- **Data anomalies:** BSX opened at 43.55, inconsistent with the January-2026 implied price of about $96.6 (possible split or feed error). AES shows a single daily bar. TECH, BOW, DSGR, PSNL, HZO, DV and VAL show stopped trading, consistent with completion; I excluded them.

## Sources (principal)

- Deal terms: company releases and SEC filings as cited inline, including:
  - BILL 8-K (sec.gov …/000119312526469396)
  - Corpay release 11/19/26 (morningstar.com/news/business-wire/20261119318120)
  - Corpay–AvidXchange close (corpay.com/corporate-newsroom/19411)
  - BILL vs AvidXchange page (bill.com/compare/bill-vs-avidxchange)
  - WU termination (westernunion.com blog, 11/10/26)
  - Lantheus 10-K FY2021/FY2022 (sec.gov)
  - Curium second request (mlex.com/mlex/articles/2546925)
  - LCI/Patrick second request (mlex.com/mlex/articles/2537529)
  - MKTX HSR early termination (mlex.com/mlex/articles/2541799)
  - Brink's/NCR Atleos votes and CMA remedy (citybiz, finviz)
  - CRWD 10-Q (Oct-26 quarter); Runtime Wire and ctol.digital on CRWD/ZS terms
  - Forrester, KuppingerCole and SoftwareReviews on CRWD/ZS overlap
  - Analyst actions on BILL (tipranks/The Fly, goldesel.de)
- Prices: Yahoo Finance chart API, 3 Dec 2026; 13-week T-bill from ^IRX.

---

## Addendum (3 Dec 2026, after the PM review): supersedes Stage 4–7 figures for BILL

The revised memo uses the numbers below. Scripts are in `scripts/` (`tree.py`, `tree2.py`, `event.py`, `valuation.py`, `val2.py`, `sr.py`, `cmp.py`). Five-year price history is in `data/prices_5y/`.

### A1. Activists (affects bump risk and break price)
- **Elliott:** ≥5%. BILL closed +10.4% on 5 Sep 2025 (46.69 → 51.54) on the news.
- **Starboard:** 8.5% in late Sep 2025. A cooperation agreement in Oct 2025 gave it 1 board seat and a role in choosing 3 further independent directors.
- **Barington:** Dec 2025, pushing for a sale.
- **Support agreements** for the deal: Starboard and Lacerte (% UNVERIFIED). These lower the risk of a failed vote and of a holdout bump, but usually fall away if a superior proposal arrives.
- **"Clean" pre-activist date:** 4 Sep 2025, close $46.69.

### A2. AP-automation market and antitrust (EST unless cited)

**Segments**
- **Small business:** BILL (~479k businesses; FY26 total payment volume $371bn; revenue $1.65bn), Intuit QuickBooks Bill Pay, Melio, Ramp, Brex.
- **Mid-market:** AvidXchange (~8,500 buyers, 1.35m suppliers, $84bn payment volume in 2024, revenue ~$450m), Tipalti, Stampli, Corpay AP, Bottomline, Medius, Esker.
- **Enterprise:** Coupa, SAP.
- **Review-site mix:** G2 reviewers are 51% mid-market for AvidXchange and 64% small business for BILL, so overlap sits at the seam.

**Ownership**
- AvidXchange: TPG majority. Corpay holds ~34–35% (about $550–578m), and the EU treated it as joint control. Corpay's option to buy the rest is dated 2028.
- BILL: Corpay invests $1.1bn for ~1/3, with an option dated 2030.

**Theories of harm**
1. Common control of AvidXchange and BILL, plus Corpay's own AP product.
2. Supplier-side card-network leverage.
3. Section 8 board interlocks and information flow. Precedent: the FTC's Beretta–Ruger consent order of 16 Sep 2026 (board-nomination limits, not a block).

**Defences**
- Fragmented market.
- BILL lost 3% of its customers in FY26.
- AvidXchange closed in ~5 months; the EU used its simplified procedure.
- The agencies could defer review to Corpay's option exercises.

**Antitrust probabilities (all EST)**

| Path | Probability |
|---|---|
| Clean at the first wait | 55% |
| Pull-and-refile, then clean | 10% |
| **Second request** | **35%** |
| → then cleared | 58% of 35% |
| → consent order | 30% of 35% |
| → challenged or abandoned | 12% of 35% (≈ 3.9% of the total) |

**Reviewing agency:** FTC or DOJ, unknown. HSR filing date: UNVERIFIED.

### A3. Outcome tree (`tree.py`, break price $52.50)
- **Overall:** P(close at $63.25) 87.8%, P(bump) 5% ($66: 4%, $73: 1%), P(break) 7.2%.
- **Break components:**
  - vote 0.9%;
  - MAE/financing/other 1.4%;
  - licence/foreign 0.9%;
  - antitrust 3.9%.
- **Close-date assumptions in the no-second-request branch:**
  - end-Mar 5%;
  - end-Apr 40% (the 162-day AvidXchange licensing precedent gives ~30 Apr);
  - late May 25% (the 180-day mechanic, ~18 May);
  - Jul–Aug 28.5%;
  - licence failure 1.5%.
- **With a second request:** cleared ~0.92 years; consent ~1.10 years (past the 19 Nov 2027 outside date; extension UNVERIFIED).
- **Hold-to-resolution EV:** +1.26% of the position. P(loss) 47%. Expected holding period 0.63 years.
- **Contributions to EV:** breaks +1.26%; late closes +0.58%; bumps −0.39%; early closes −0.19%.
- **Fair value of BILL:** $61.09 (probability-weighted, discounted at 4.21%), −1.4% against $61.94.
- **Borrow-fee sensitivity (hold):**

| Borrow fee | EV | Carry break-even |
|---|---|---|
| 0.3% | +0.94% | 0.54 years |
| 1% | +0.50% | 0.66 years |
| 2% | −0.13% | 0.96 years |
| 3% | −0.76% | — |

  These were computed at the $55.24 break price. They are slightly better at $52.50.
- **After a clean HSR and a passed vote** (BILL ≈ $62.29): the conditional EV of continuing to hold is **−0.22%**, so exit.

### A4. The 10-week trade (`event.py`, `sr.py`)
- **Second-request repricing.** Assumptions: market P(close) falls to 84–92%; arbs demand 5–8%; close ~0.75 years later. This gives a BILL price of $58.08–60.15, so the short makes **+3.7% to +7.1%** including $0.51 of rebate.
- **Clean expiry:** BILL ≈ $62.24–62.34, short ≈ +0.2–0.3%.
- **EV:** **+1.1% to +2.2%** of the position (break price $52.50). On 50% margin that is **+2.3% to +4.5% above T-bills over ~0.21 years**.
- **Re-shorting after a second request is worth it only if BILL stays above ~$59.8–60.6** (spread below ~4.4–5.8%).

### A5. Carry mechanics (for the PM)
- **Cash short.** The proceeds are collateral at the prime broker and earn the rebate: overnight/T-bill rate minus borrow fee minus broker spread, about 3.91% assumed. Margin (50% under Reg T) is our own capital and still earns T-bills.
- **On the capital used:** an on-time close (0.54 years) earns 2.27% against 2.27% of T-bills, so zero excess. Aug-27 close: +1.6% excess. Nov-27: +3.3%. Feb-27: −2.6%. At a 3% fee, on time: −2.9%.
- **Hedged ZS/CRWD pair.** The proceeds fund the CRWD long, so no idle cash earns interest. Net financing is −0.4% to −0.9% a year. Cost if the deal closes: −2.75% to −3.3%.

### A6. ZS/CRWD comparison (`cmp.py`)
- **Spread:** 2.30% at the open; 1.98% intraday (CRWD +14%). It was 3.46% on 23 Nov.
- **Hedge mechanics:** a Nasdaq 20% issuance cap cuts the ratio and pays the difference in cash, so there is no CRWD shareholder vote. That can change the hedge ratio.
- **Payoffs:** −2.85% if the deal closes; +23.2% (relative break) to +30.9% (with haircut) if it breaks. Break-even P(break) 8.5–10.9%.
- **EV:**

| P(break) | EV |
|---|---|
| 10% | −0.3% to +0.5% |
| 13% | +0.5% to +1.5% |
| 16% | +1.3% to +2.5% |
| 20% | +2.3% to +3.9% |

- **EV ÷ volatility, annualised:** about 0.13–0.19, against about 0.40 for BILL.

### A7. Valuation: break price without the deal and without activists (`valuation.py`, `val2.py`)

**BILL inputs**
- FY27 guidance (5 Nov 2026), net of rewards: revenue $1,433.5–1,463.5m; non-GAAP operating income $466–486m; non-GAAP net income $409–425m; EPS $3.99–4.15.
- Stock-based compensation ~$185m.
- Q1 FY27 FCF $82.9m.
- Rolled forward one quarter at 12.5% growth, next-twelve-months: revenue ~$1,492m; EBITDA ~$531m (includes **$40m of D&A, ASSUMED**); EPS ~$4.19.
- Net cash +$82m: $1,936m cash and short-term investments, less the 2027 notes $123.5m, 2030 notes $1.4bn (conversion price $119.45, treated as debt) and $330m revolver.
- 94.9m diluted shares (= $6.0bn / $63.25).
- **Interest on customer funds ≈ $150m a year (ASSUMED).** It is valued at 5.5x because it is rate-sensitive, which takes about $8.60 a share off value.

**BILL multiples at different prices**

| Price | EV/NTM EBITDA |
|---|---|
| $63.25 | 11.1x |
| $61.94 | 10.9x |
| $54.48 | 9.6x |
| $46.69 | 8.2x |

**Peer basket** (2 Dec 2026 closes; EV / CY26 adjusted EBITDA)

| Peer | EV/EBITDA | Data caveat |
|---|---|---|
| Corpay | 12.2x | Net debt ~$8.2bn, a third-party debt calculation; EBITDA = Q3 × 4 |
| Paymentus | 20.8x | Shares as of Feb-26 |
| Remitly | 9.7x | Net cash as of Mar-26 |
| Flywire | 13.7x | Debt UNVERIFIED, set to 0; EBITDA ≈ $772m RLAS × 23.3% |
| BlackLine | 8.2x | D&A ASSUMED $25m |
| Marqeta | 7.3x | Share count approximate after split |
| **Median / growth-regressed (at 12.5%)** | **10.9x / 11.3x** | |

**Exclusions and P/E basis**
- Payoneer is excluded: it is being acquired by Nuvei.
- Intuit is used on P/E only. Its FY27 non-GAAP EPS now **includes** stock comp. The ex-SBC estimate is ~$28.0 (GAAP $20.24 plus the FY26 gap of $7.81), giving 9.9x.
- Corpay is on 16.5x CY26 adjusted EPS of $28.0.

**Methods → weights**

| Method | Value | Weight |
|---|---|---|
| EV/EBITDA, float haircut | $53.48–54.88 | 40% |
| P/E | $55.35 | 25% |
| Relative P/E vs 4 Sep 25 (BILL 21.4x on ~$2.18 EPS, an ASSUMED Aug-25 expectation, vs peers 22.0x) | $53.98 | 15% |
| Roll-forward of $46.69 (peer median −7.0%, equal-weight −0.2%, IGV −6.0%) | $43.42–46.60 | 20% |
| **Weighted standalone value** | **$52.55** | |

- **Ranges:** bear ~$43 (bottom-quartile multiple or clean-date anchor); bull ~$55 (median multiple, no float haircut, offset by broken-deal pressure). A broken deal adds 0–10% of pressure, giving $47–52.50.
- **DCF cross-check** (10 years, growth fading 12% → 3%, terminal 3%):

| Stock-comp treatment | 9% WACC | 10% WACC | 11% WACC |
|---|---|---|---|
| Ignored | $90 | $77 | $67 |
| Half deducted | $66 | $56 | $49 |
| Fully deducted | $42 | $36 | $31 |

**Peer price returns, 4 Sep 25 → 2 Dec 26**

| | Return |
|---|---|
| Intuit | −58.6% |
| Corpay | +44.7% |
| Paymentus | −7.0% |
| Flywire | +80.8% |
| BlackLine | −49.0% |
| Marqeta | −30.7% |
| Remitly | +18.6% |
| IGV | −6.0% |
| BILL | +32.6% |

**Activist and sale premium** in the 13-Nov pre-leak price ($54.48): about **+3.7%** over the $52.55 comps value.

### A8. Additional sources (this addendum)
- **BILL:** Q1 FY27 release (bill.com, 5 Nov 2026); FY26 results and 10-K; Q1 FY26 release; Quartr summary.
- **Activists:** Hedgeweek and Fool (Starboard), Benzinga (Elliott), Baptista Research (Barington).
- **TPG/Corpay–AvidXchange:** Corpay newsroom and 10-K; EU simplified-procedure clearance (ieu-monitoring).
- **Interlock precedent:** FTC Beretta–Ruger complaint; Harvard Law forum; Baker McKenzie.
- **Market positioning:** G2 (AvidXchange vs BILL); Tipalti and Ramp comparison pages; Sacra (Ramp).
- **Peers:**
  - Corpay Q3 2026 (corpay.com, finsee.ai)
  - Intuit Q1 FY27 and FY26 (finviz)
  - Paymentus Q3 2026 (BusinessWire)
  - Remitly Q3 2026 (SEC 8-K) and Trefis
  - Flywire Q3 2026 and FY25 annual report
  - BlackLine Q3 2026 and Q2 10-Q
  - Marqeta Q3 2026 and stockanalysis
  - Payoneer–Nuvei (MarketScale)
- **ZS/CRWD:** CRWD 10-Q (Oct-26), StockTitan, Technology Magazine, The Paypers, mean.ceo.
