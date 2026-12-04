# BILL / TPG + Corpay: the numbers from deal mechanics, not the model

**As of:** 4 Dec 2026. Code: `scripts/tree5.py` (prints every number below).

**Purpose.** Each input to the outcome tree comes from one of three sources:
- a clause in the merger agreement;
- a statutory or regulatory clock;
- a precedent deal or published base rate.

The ML model is shown alongside each number as a cross-check only. Its outputs (termination 6%, second request 19.6%, close 20 May 2027) feed no input.

**Tags.**
- **F**: filing, statute or published statistic.
- **P**: precedent deal.
- **E**: my judgement, with the reasoning shown.

## 1. Summary of inputs

| Input | Number | Main mechanic | ML cross-check |
|---|---|---|---|
| P(second request) | **30%** (20–40%) | The new HSR form makes TPG describe its AvidXchange–BILL overlap. Against that: the 2025 AvidXchange deal got early termination in 21 days, and second-request rates are at a low. | 19.6%: the low end of my range |
| P(break \| second request) | **22%** (15–30%) | A hard outside date, no regulatory reverse termination fee, remedy carve-outs. Investigations last 9–12 months, which ends at the outside date. | Implied ≈10% |
| Clean-path close | median **May–Jun 2027** | The money-transmitter licences are the long pole. Precedents run 5½ to 8 months. | 20 May: inside my central bucket |
| Licence failure, clean path | **4%** | No fallback for money-transmitter consents; Corpay need not accept conditions on itself (§5.5(c)); the WU/Intermex break | — |
| Bump / topping bid | **3% / 1%** | ~9% base rate, cut for no go-shop, lock-ups, the $1.90/sh fee and options pricing | — |
| Financing walk / MAE | **1.0%** | The walk option costs Parent ~$4.4/sh | — |
| Vote fails | **0.5%** | Lock-ups; 31% premium to the 60-day VWAP | — |
| Break price | **$52.50** ($50–57) | Undisturbed $54.48, less the sponsor floor | — |
| **→ P(break)** | **10.3%** (5.8–15.6%) | | **6%** (my tree gives 8.6% at the ML's 19.6% SR) |
| Market-implied P(break) | **0–2%** | $62.03 is about $63.25 discounted at T-bills | |

**Result.** Both independent routes put break risk above what the market prices: mechanics say 10%, the ML says 6%, and the market says 0–2%. The trade does not depend on which of my numbers is right. It depends on the market pricing break risk near zero.

## 2. The calendar that drives everything

| Date | Event | Mechanic |
|---|---|---|
| 19 Nov 2026 | Signing | — |
| **18 Dec 2026** | HSR filing deadline | §5.5(b): within 20 business days. The new HSR form (effective 10 Feb 2025) takes 3–5× longer to prepare, so expect filing near the deadline. |
| **19 Jan 2027** | Initial 30-day waiting period ends | 16 CFR 803.10. Day 30 is Sun 17 Jan and 18 Jan is MLK Day, so it rolls to Tuesday. |
| ~22 Feb 2027 | End of the second waiting period if the parties pull and refile | Refiling within 2 business days restarts the 30 days. Staff often ask for this to avoid issuing a second request. |
| ~Feb–Mar 2027 | Stockholder vote | Preliminary proxy, SEC review, 20 business days of mailing |
| ~Apr–Sep 2027 | State money-transmitter approvals and lending consents | §6.1 Licences Condition; lending consents can use Alternative Arrangements after 180 days, money-transmitter consents cannot |
| Aug–Nov 2027 | Second-request investigation concludes, if one is issued | DAMITT: 9.2 months (H1 2026) to 12.3 months (2025 average) from announcement |
| **19 Nov 2027** | Outside date, **no extension** | §7.1(b)(i) |

**The key arithmetic.** A second request lands the expected conclusion between 25 Aug and 27 Nov 2027. The outside date is 19 Nov 2027. At the 2025 average duration, the investigation ends *after* the contract does. Litigation would add another 5–7 months (E). So a second request is not just a delay here: it puts the deal on the edge of its own termination right.

## 3. P(second request): 30%

**Reference classes bracket the number; they do not set it.**

| Reference class | Rate | Source | Fit to BILL |
|---|---|---|---|
| All HSR filings, FY2024 | 3.0% (59 of 2,031) | HSR Annual Report FY2024 (F) | Too broad. Most filings have no overlap. |
| All HSR filings, FY2025 | 2.1% (41; FTC 20, DOJ 21) | HSR Annual Report FY2025 (F) | Shows the current climate: lower |
| Deals > $10bn, FY2024 | 47.1% | HSR Annual Report FY2024 (F) | BILL is ~$6.0bn equity, and those are mostly strategic deals with overlap |
| Sponsor take-privates with no portfolio overlap | low single digits | (E) | BILL is not one: TPG already controls AvidXchange |
| The same buyers' 2025 AvidXchange deal | early termination in 21 days | (P) | The strongest evidence against |

**Mechanics that push it up.**
1. **The overlap sits inside TPG's own filing.** TPG controls about 56% of AvidXchange. Under the new HSR form, TPG's notification must include:
   - an overlap narrative describing AvidXchange's competition with BILL;
   - prior acquisitions in overlapping products over five years, which includes AvidXchange itself;
   - ordinary-course strategic documents given to the CEO or board.

   In 2025 TPG had no BILL-sized AP platform, so the AvidXchange filing had no comparable sibling overlap. **The 2025 early termination is therefore weaker evidence than it looks:** the agency was reviewing a different overlap.
2. **The documents are bad.**
   - AvidXchange's FY2021–23 10-Ks named BILL as a competitor.
   - Corpay's FY2024 10-K named both BILL and AvidXchange.
   - Corpay's 2026 marketing still runs "Corpay vs. Bill.com" pages.
   - Corpay's deal call: "three of the largest guys", with one back office.

   The agencies read these as what the parties believe the market is (see `BILL_Market_Overlap.md` §2).
3. **The 2023 Merger Guidelines** cover partial ownership and a series of acquisitions (a roll-up). Corpay holds call options on 100% of both AvidXchange (~Jul 2028) and BILL (2030).
4. **Concentration.** In a narrow fintech-AP market, every variant clears the structural presumption (HHI +766 to +1,796).

**Mechanics that push it down.**
1. **The climate.**
   - The FY2025 second-request rate (2.1%) is the lowest in years.
   - Early termination was reinstated in Feb 2025, with a 29% grant rate.
   - DAMITT 2025: 16 significant US investigations, the second-lowest count in 15 years. Pre-complaint settlements doubled compared with 2023–24 combined ([Dechert DAMITT 2025](https://www.dechert.com/knowledge/publication/2026/1/damitt-2025-annual-report.html); [MLex](https://www.mlex.com/mlex/articles/2435968/pre-complaint-settlements-surge-under-new-administration-damitt-2025-review-says)).
2. **A broad-market defence is available.** B2B payables are still mostly checks and bank ACH; banks, ERPs and Intuit compete. On that definition, concentration is unconcentrated.
3. **A pull-and-refile is the agencies' cheaper option.** Staff can resolve narrow concerns in an extra 30 days without a second request.

**Number.** I start from the midpoint of a sponsor-with-overlap case, roughly halfway between the low single digits and the 47% large-deal rate (about 25%). I then add a few points for the documents and the in-filing overlap, which gives **30%**. The range is 20% (the climate dominates) to 40% (documents dominate). The ML's 19.6% is at the low end. That is consistent with a model that, by your setup, sees a strategic buyer but not one with a sibling portfolio company competing with the target.

## 4. P(break | second request): 22%

**What happens after a second request.**
- In FY2025 there were 41 second requests but only 16 "significant" investigations concluded (those ending in a consent, complaint, abandonment or closing statement). Roughly half of second requests therefore end without action. (F; the cohorts are not perfectly matched.)
- The 2025 outcomes tilted towards consents:
  - Q1 2025: all three concluded investigations led to complaints.
  - Q2 2025: all six were consents.
  - Abandonments collapsed.

  ([Dechert Q2 2025](https://www.dechert.com/knowledge/publication/2025/7/damitt-q2-2025.html/1754664326173))

**Generic mix:** about 45% cleared, 33% consent, 22% challenged or abandoned. This is my v4 split, which the 2025 data supports.

**BILL-specific mechanics that move consents and slow clearances into breaks.**
1. **No regulatory reverse termination fee.** Parent pays nothing if antitrust or licensing blocks the deal (§7.3(b)). The cost of walking is zero.
2. **Remedy carve-outs** (§5.5(a)(ii), provisos (4) and (5); §5.5(c)):
   - TPG and Corpay need not accept remedies affecting their own businesses or other portfolio companies, which includes AvidXchange.
   - The obvious governance fixes (dropping the 2030 call, no board seat, giving up the AvidXchange call) cost Corpay value it bought the deal for.
3. **A hard outside date.** At DAMITT durations, a consent negotiated late in the year can still run past 19 Nov 2027. The date can be extended only by mutual agreement. That works as a free option to walk for whichever side has cooled on the deal.
4. **Litigation is not a path to closing.** An FTC complaint plus trial takes another 5–7 months, which lands past the outside date. A complaint is effectively a break.

**Number: 22%.** The generic challenge or abandonment share is ~20%. I add a little for the outside-date squeeze, then take a little off because the governance consent is cheap if Corpay accepts it (Beretta/Ruger, final 25 Nov 2026, shows the FTC will take a Section 8 consent). The range is 15–30%.

**ML cross-check.** To reproduce the ML's 6% termination at its 19.6% second-request rate, my tree needs P(break | second request) of about 10%, and every other branch has to stay at my base. That is the main place to probe the model: does it know about the missing reverse termination fee and the hard outside date? Those are what turn a second request into a break here.

## 5. Clean-path timing: median May–Jun 2027

**Mechanic.** After HSR, closing needs three things:
- the stockholder vote (~Feb–Mar);
- every state money-transmitter approval, with no fallback;
- lending consents (a fallback after 180 days).

The licences set the date. BILL holds money-transmitter licences in every state plus DC and PR. NY's change-of-control review (Banking Law §652-a) runs on a statutory clock the regulator can extend, and California DFPI has no deemed-approval.

| Precedent (fintech, US licences) | Signing → closing | Long pole |
|---|---|---|
| AvidXchange / TPG + Corpay (2025) | **162 days** (6 May → 15 Oct 2025) | Licences. HSR early termination in 21 days. The same buyers and same control-person filings. (P) |
| Nuvei / Advent (2024) | ~7.5 months (1 Apr → ~15 Nov 2024); guidance slipped to "late 2024 or Q1 2025" | State and foreign licences (P) |
| MoneyGram / MDP (2022–23) | US states in ~7–8 months; closed ~16 months | All 50 states by Q3 2022; India RBI was the tail (P) |
| EVO / Global Payments (2022–23) | 235 days (1 Aug 2022 → 24 Mar 2023); HSR cleared by 31 Oct 2022 | Non-US approvals ([EVO 8-K](https://www.sec.gov/Archives/edgar/data/1704596/000119312523078631/d400810d8k.htm); [GPN Q1 2023](https://investors.globalpayments.com/news-events/press-releases/detail/434/global-payments-reports-first-quarter-2023-results)) (P) |
| Bottomline / Thoma Bravo (2021–22) | ~5 months (17 Dec 2021 → May 2022) | ([S&P](https://www.spglobal.com/market-intelligence/en/news-insights/articles/2022/5/thoma-bravo-completes-2-6b-acquisition-of-bottomline-70346061)); licence footprint not checked (P) |
| Billtrust / EQT (2022) | ~2.5 months (28 Sep → mid-Dec 2022) | ([PYMNTS](https://www.pymnts.com/news/b2b-payments/2022/eqt-private-equity-completes-go-private-acquisition-of-billtrust)); a smaller licence footprint, so a fast outlier (P) |

**A point for speed that is specific to this deal.** Corpay was already approved as a control person for AvidXchange in 2025, so its NMLS biographical and financial filings are on file with the same state regulators. That argues for AvidXchange-like speed: ~162 days, so late April 2027.

**Points for slower closing.**
- BILL is ~3× AvidXchange by revenue and holds lending licences (Divvy).
- Corpay's own guidance is "late Q2".
- California DFPI's handling of WU/Intermex shows conditions are possible.

**Distribution** (clean path):

| Close by | Share | Basis |
|---|---|---|
| end-Mar 2027 | 3% | Billtrust-like outlier |
| Apr 2027 | 22% | AvidXchange 162 days |
| May–Jun 2027 | 40% | Corpay guidance; the ML's 20 May |
| Jul–Sep 2027 | 31% | Nuvei, MoneyGram and EVO durations |
| Licence failure or unacceptable conditions | 4% | See below |

**Licence failure: 4%.** In the precedent set, one deal failed on licensing: WU/Intermex, terminated after 459 days with no fee when CA DFPI imposed conditions. That was a horizontal merger of two remittance companies, so it is a harsher case than this one. BILL's agreement makes it relevant anyway, for two reasons:
- money-transmitter consents have no fallback;
- §5.5(c) lets Corpay refuse conditions on itself.

**ML cross-check.** The ML's 20 May sits inside my central bucket. We agree on timing, so the disagreement with the market is break risk, not time.

## 6. Bump and topping bid: 3% and 1%

- **Base rate.** About 9% of friendly US cash deals were topped, 2005–2016 (Analysis Group). Go-shops succeed in ~12–13% of cases, but this agreement has a no-solicitation clause, not a go-shop.
- **Mechanics that cut it.**
  - Starboard and Lacerte signed voting agreements.
  - A rival must fund the $180.51m Company Termination Fee (≈$1.90/sh).
  - No rival bidder has been reported.
  - Analyst price targets have converged on $63.
- **Market check.** The May-27 $65 calls trade at 0.05/0.50. A 3% chance of $65.50 plus a 1% chance of $70 is worth about $0.13 present value, inside that market. A higher bump probability would show up in the calls.

## 7. Financing walk, MAE, vote

- **Financing walk / MAE: 1.0%.**
  - Parent's liability is capped at the $421.18m Parent Termination Fee (≈$4.4/sh).
  - Specific performance is available only if the debt is funded.
  - TPG's implicit option is to pay $4.4/sh to walk. That is worth exercising only if BILL's value to TPG falls more than ~7% below the deal price, which needs a real business deterioration or a credit-market seizure.
  - The base rate for sponsor financing failures in an open credit market is low.
- **Vote: 0.5%.**
  - The lock-ups and a 31% premium to the 60-day VWAP make a failed vote unlikely.
  - A 2% gross spread shows no market concern about the vote.

## 8. Break price: $52.50 (range $50–57)

| Anchor | Price | Mechanic |
|---|---|---|
| Last close before the leak (13 Nov) | **$54.48** | The 16 Nov +5.8% move on 2.6× volume came the day *before* the FT report, so $57.63 is already disturbed |
| Less the lost sponsor floor and deal fatigue | ≈ −$2 | Failed deals usually trade at or below undisturbed, adjusted for the market. Regulatory breaks also confirm BILL's competitive constraints. |
| **Base** | **$52.50** | |
| With activists | up to ~$57 | Starboard pushes for a re-sale or buyback. The strategic interest that exists has already been revealed. |
| Without activists, weak tape | ~$50 | |

## 9. What the market prices, and why the gap is break risk

At $62.03, using precedent timing and T-bill discounting:

| Assumed close | Implied P(break) |
|---|---|
| 0.45 years | 2.0% |
| 0.52 years (late Q2) | 0.4% |
| 0.60 years | 0.0% |

**The market charges no risk premium.** It prices this as a sponsor take-private with a licensing tail.

| | P(break) | Fair value |
|---|---|---|
| Mechanics (tree5) | 10.3% | $60.69 |
| ML (6%) | 6% | ≈$61.30 |
| Market | 0–2% | $62.03 |

## 10. The event trade: mechanics of the HSR binary

**Trade.** Short now, cover after the HSR outcome: around 21 Jan 2027, about 0.13 years. The market will learn the outcome in one of three ways:
- **Early termination:** published on the FTC's early-termination list.
- **Second request:** almost always disclosed by press release or 8-K, because it is material to a $6bn deal.
- **Expiry:** companies usually announce it.

| Outcome | Cover price | Short P&L per share (incl. $0.30 rebate) |
|---|---|---|
| Clean HSR | $62.34: T-bill to 30 Apr plus the bump option (conservative) | −$0.02 |
| Second request; market prices P(break) at 8% | $58.75 (spread 7.7%) | +$3.57 |
| Second request; market prices 12% | $58.35 (spread 8.4%) | +$3.98 |
| Second request; market prices 20% | $57.54 (spread 9.9%) | +$4.79 |

**Scale check against live deals with second requests.**
- SMTI trades at ~5.2% after its 15 Oct 2026 second request. That deal has a shorter remaining timeline.
- PEN trades at ~16% (cash/stock mix unverified).

A BILL spread of 7.7–9.9% after a second request sits between the two.

| P(second request) | Event-trade EV |
|---|---|
| ML 19.6% | +$0.77/sh (+1.24%) |
| Base 30% | +$1.18/sh (+1.91%) |
| High 40% | +$1.58/sh (+2.55%) |

**Break-even P(second request): 0.4%.** The short costs almost nothing if the HSR outcome is clean, because the rebate offsets the spread tightening. That is why this is the lead structure. It needs only *some* chance of a second request, not my 30%.

**Pull-and-refile.** This moves the decision to ~22 Feb 2027 and adds $0.21/sh of carry. The disclosure itself signals staff concern and should widen the spread, so hold through it.

## 11. Where the ML model and the mechanics disagree, and what to ask of it

1. **P(break | second request).** The ML implies ~10%; the mechanics give 22%. Does the model have features for:
   - a regulatory reverse termination fee (present or absent)?
   - an outside-date extension (present or absent)?
   - remedy carve-outs?

   If not, it is averaging over deals where a second request is survivable.
2. **Sibling portfolio overlap.** A "strategic buyer" flag captures Corpay. It may not capture TPG already controlling BILL's closest fintech competitor. That is the feature that makes this deal unusual.
3. **The climate.** If the model is trained mostly on 2015–2024 data, its 19.6% may overstate the 2025–26 second-request rate. That would make its number *generous* to the short, not harsh.

## 12. What would move each number (tripwires)

| Event | Date | Move |
|---|---|---|
| Early termination granted | before 19 Jan | P(SR) → ~0. Cover the event trade; hold-to-resolution EV ~0 |
| Pull-and-refile | ~mid-Jan | P(SR) → 50%+ |
| Second request issued | ~19 Jan | P(break) → ~20%; take profits in part (the market reprices to 8–10% spread) |
| Proxy: Schedule 6.1(b) and the money-transmitter list; Corpay governance rights; Background of the Merger (other bidders) | ~Dec–Jan | Licence timing; size of the consent remedy; bump probability |
| CA DFPI / NY DFS acting on BILL's licence change-of-control filings | Feb–Jun | Licence-failure branch |
| A competitor complaint becomes public (e.g. Tipalti, Ramp) | any time | P(SR) up |
| BRZE HSR result (expires ~14 Dec) | 14 Dec | Calibrates the current early-termination climate for software take-privates |
