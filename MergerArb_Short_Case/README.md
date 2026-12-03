# Merger-Arb Reverse (Short) Case: 3 Dec 2026 (revised after the PM review)

**Recommendation:** short BILL against the TPG/Corpay $63.25 cash deal.
- Size: 1–3% NAV, run as a ~10-week trade into the HSR decision.
- Break price $52.50 from peer comps; fair value $61.09.

**Files**
- `Part2_Memo.md`: the 4-page memo for the PM (revised).
- `Part1_Research_Notes.md`: full research notes.
  - Stages 1–7: 60-deal triage, data, spread arithmetic, P(close), EDGE ranking, BILL deep dive, risk register.
  - **Addendum A1–A8 supersedes the BILL figures in Stages 4–7.** It covers activists, the AP market and antitrust, the outcome tree, the 10-week trade, carry mechanics, the ZS comparison and the comps valuation.
- `data/open_prices_2026-12-03.csv`: opening-price snapshot (Yahoo Finance).
- `data/prices_5y/`: 5-year daily history for BILL and peers (Yahoo chart API).
- `scripts/`:
  - `calc.py`, `ev.py`, `hist.py`, `summ.py`: Stage 3–5 arithmetic.
  - `tree.py`, `tree2.py`: outcome tree and fair value.
  - `event.py`, `sr.py`: second-request repricing and the 10-week trade.
  - `cmp.py`: BILL vs ZS.
  - `valuation.py`, `val2.py`: comps, DCF and the break price.
  - Run from `scripts/`.
