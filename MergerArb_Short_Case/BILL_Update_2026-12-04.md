# BILL short: update after the research pack (4 Dec 2026)

Inputs: `data/BILL_case_research_pack_2026-12-03.md` (compiled 3 Dec 2026), merged with the merger-agreement review (`BILL_Regulatory_Document_Review.md`) and the overlap work (`BILL_Market_Overlap.md`). Model: `scripts/tree4.py`.

## Headline

| | Memo (v1) | Doc review (v3) | **Now (v4)** |
|---|---|---|---|
| P(second request) | 35% | 42% (50% after overlap work) | **40%** |
| P(challenged / walk \| second request) | 12% | 25% | **22%** |
| P(bump) | 5% | 5% | **4%** (smaller size) |
| **P(break)** | 7.2% | 13.5–15% | **12.5%** (range 9–18%) |
| Market-implied P(break), Corpay's Q2 timeline, T-bill return | — | — | **≈0–3%** |
| Short EV, hold to resolution | +1.2% | +2.5% | **+2.4%** |
| Fair value (T-bill / T-bill + 2% required return) | $61.11 | $60.35 | **$60.38 / $59.63** vs $62.03 |

**The disagreement with the market is about break risk, not timing.** At Corpay's own guidance (close late Q2 2027, ≈0.52 years) and a pure T-bill return, $62.03 implies a P(break) of about 0.4%. Any break risk above roughly 3% makes the stock rich.

## What the research pack changed, and in which direction

| Finding | Source | Effect |
|---|---|---|
| FTC gave **early termination in 21 days** to the 2025 TPG/Corpay/AvidXchange deal (HSR filed 11 Jun 2025, ET 2 Jul 2025; acquiring person TPG Partners IX) | AVDX DEFM14A; FTC ET notice 20251346 | **Lowers** P(second request). The same FTC has seen this buyer group and Corpay's minority-plus-call structure once already. |
| Corpay CEO on the deal call: "three of the largest guys in this space", "getting the game board set up", one back office ("massive cost synergies in the back"), "$5 billion segment" | Third-party transcript (SECONDARY) | **Raises** P(second request). Ordinary-course statements that read as a planned strategic combination. Not available to the agency in 2025. |
| The call had no antitrust or regulatory comment; Corpay 8-K says "second quarter of 2027" | Corpay 8-K Item 7.01 | Management is not signalling regulatory concern. Q2 is the market's anchor. |
| BILL FAQ: TPG representatives join the board; no Corpay board seat stated | BILL DEFA14A | Lowers the Clayton §8 interlock risk. Makes a consent fix (Corpay governance limits) more plausible: more consent, fewer challenges. |
| FTC finalised Beretta/Ruger §8 minority-stake order on 25 Nov 2026 (2-0 vote); FTC has two commissioners | FTC | Agency is active on minority stakes and board overlaps, and tends to resolve them by consent order. |
| CA DFPI imposed "unacceptable" conditions on WU/Intermex (10 Nov 2026); WU terminated with no fee | WU 8-K | **Raises** licence-failure risk. Corpay need not accept conditions on itself (§5.5(c)); licence failure on the clean path goes from 3% to 4%. |
| FTC consent order against Corpay/Clarke still "Pending", not final | FTC case page | Unresolved; a character-and-fitness issue for state MTL reviews. |
| AvidXchange took 162 days: MTL approvals were the long pole (≈3.5 months after HSR) | AVDX filings | Supports a clean-path close around late Apr–Jun 2027. |
| IBKR borrow fee 0.25%, rebate 3.63%; lendable shares 7.0m → 2.9m | iborrowdesk (SECONDARY) | Carry slightly lower than the 3.91% I assumed. Still positive. Borrow is easy but supply is tighter. |
| $65 calls bid 0.00–0.05 / ask 0.15–0.55; no rival bidder reported; analyst targets cluster at ~$63 (TD Cowen's $74 was its *prior* take-private view; new target $63) | Cboe; analyst roundups | **Lowers** bump probability. Options can only support a few % chance of a small bump. |
| Clarke: "There are obviously other spend management companies that we are looking at" | Transcript | Watch item: Corpay acquisitions are restricted during the review only if they jeopardise clearance (§5.5(a)(iii)). Another AP deal would add to the overlap. |
| Debt: leverage ≈5–6x (Clarke: "ballpark"); Corpay funds its $1.1bn from a ≈$2bn undrawn revolver | Transcript | Financing-walk risk stays small (inside the 1.5% MAE/other branch). |

## Screening additions (gap closed)

| Deal | Spread (4 Dec) | Status | Verdict |
|---|---|---|---|
| SMTI / MiMedx | ≈5.2% ($33 + 0.4735 × MDXG $2.92 = $34.38 vs $32.68) | FTC second request issued 15 Oct 2026 | Risk known and priced. Reject. |
| PEN / Boston Scientific | ≈16% if the $374 value is fixed (cash/stock mix not verified) | FTC second request since 16 Mar 2026; BSX guided 2H 2026, not closed | Priced (wide spread). Reject, flag the timeline slip. |
| AXTA / AkzoNobel | Can't compute: the 0.6539 ratio from the pack implies a 23% gap, which is implausible (likely a special dividend or a different ratio) | EC cleared with remedies; votes passed; Q1 2027 | Risk largely resolved. Reject pending verified terms. |
| BRZE / Salesforce | 1.9% | HSR filed 12 Nov; waiting period ends ≈14 Dec; vote 12 Jan 2027 | Watch. If a second request lands ≈14 Dec, re-rank against BILL. |

## Still open

1. **My HSR/break ML model outputs.** Not found by Cowork. The only model found (`bill_downside/downside.py`) takes market prices as inputs, so its implied probabilities restate the market's view and can't be used for EDGE.
2. **The merger proxy (PREM14A):** Background of the Merger, Schedule 6.1(b), MTL list, Corpay governance rights, fairness-opinion ranges.
3. **HSR filing:** due ≈18 Dec 2026. The waiting period then ends ≈mid/late Jan 2027.
4. **Market shares:** no IDC/Gartner data accessible. The HHI work stays on estimates.
5. **Corpay's AP volume:** check the Aug 2026 investor presentation (manual download).
