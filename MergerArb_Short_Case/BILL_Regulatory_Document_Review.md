# BILL / TPG + Corpay: regulatory weak points from the primary documents

**As of:** 3 Dec 2026. **Purpose:** revisit the break probability using the merger agreement itself. The earlier notes could not open EDGAR exhibits and relied on secondary excerpts. EDGAR (`www.sec.gov`) is now reachable from this environment, so the terms below are read from the filed documents.

## What I read

| Document | Filed | Where |
|---|---|---|
| Agreement and Plan of Merger (EX-2.1), BILL 8-K | 20 Nov 2026 | `data/filings/BILL_merger_agreement_EX2.1_2026-11-19.txt` |
| BILL press release (EX-99.1), Voting and Support Agreement (EX-10.1) | 20 Nov 2026 | `data/filings/` |
| BILL DEFA14A soliciting materials (8-K re-file; employee email and FAQ) | 20 Nov 2026 | EDGAR 0001193125-26-469398 / -469402 |
| BILL DEFA14A supplement to the 2026 annual-meeting proxy | 23 Nov 2026 | EDGAR 0001628280-26-075502 |
| Starboard Schedule 13D/A (Amendment 4) | 23 Nov 2026 | EDGAR 0001193805-26-001521 |
| BILL 10-Q for the quarter to 30 Sep 2026 | 6 Nov 2026 | EDGAR 0001628280-26-071196 |
| Corpay 8-K and press release (EX-99.1) | 20 Nov 2026 | `data/filings/CPAY_press_release_EX99.1_2026-11-19.txt` |
| Corpay 10-Q for the quarter to 30 Sep 2026 (AvidXchange LP; FTC matter) | 5 Nov 2026 | `data/filings/CPAY_10Q_Q3-2026_excerpts.txt` |

**Not available:**
- **Disclosure schedules.** These were omitted under Item 601(a)(5), so I could not see:
  - Schedule 6.1(b), the foreign antitrust jurisdictions;
  - Schedule 1.1(a)-4, the list of Required Financial Services Consents.
- **Merger proxy (PREM14A).** Not filed yet. It will contain the "Background of the Merger" and the regulatory section.

## Bottom line

**The documents point to more break risk than the memo assumes, not less.** None of the provisions below is unusual on its own. Taken together, they mean:
- the buyer group is not obliged to offer the remedy that the most likely antitrust theory calls for;
- the buyer pays nothing if regulators block the deal;
- the hard outside date runs out before an FTC lawsuit could be resolved.

A second request is therefore a real walk-away risk, not just a delay.

| | Memo (v1) | After document review (v3) |
|---|---|---|
| P(second request) | 35% | 42% |
| P(challenged, walk or outside date \| second request) | 12% | 25% |
| P(licence failure \| HSR clean) | 1.5% | 3% |
| **P(break)** | **7.2%** | **13.5%** (range 8–21%; see sensitivity) |
| Market-implied P(close) | about 103% (no risk premium) | unchanged |
| My P(complete), close + bump | 92.8% | **86.5%** |
| EDGE (market, capped at 100%, minus mine) | about +7 | **about +13.5** (range +8 to +21) |
| Hold-to-resolution EV, short, break at $52.50 | +1.2% of notional | **+2.5%** |
| Probability-weighted fair value | $61.11 | **$60.35** (vs $61.94 price) |

Source: `scripts/tree3.py`.

---

## Weak point 1: no regulatory reverse termination fee. The buyer walks for free.

- **§7.3(b).** The $421.18m Parent Termination Fee is payable **"if, but only if"** the agreement is terminated under §7.1(d)(ii) (Parent breach) or §7.1(d)(iii) (Parent fails to close when all conditions are met), or by Parent at the outside date when the Company already had one of those rights.
- **No regulatory trigger.** There is no fee for termination under:
  - §7.1(b)(ii), a final non-appealable injunction;
  - §7.1(b)(i), the outside date, while the Antitrust Condition or the Licences Condition is unsatisfied.
- **Comparison.** Strategic deals with real antitrust risk usually carry a regulatory reverse termination fee of 3–8% of equity value. Without one, the buyer's only cost of failing to clear is reputational.
- **Why it matters.** Once a second request arrives, TPG and Corpay can choose not to litigate, or not to offer the remedy, and pay nothing.

## Weak point 2: the efforts covenant is "reasonable best efforts", with two carve-outs that hit the likely theory of harm

§5.5(a)(ii) looks strong at first glance. It lists:
- divestitures;
- terminating relationships;
- behavioural undertakings;
- contesting and appealing.

It is then cut back:
- **Proviso (4):** *"Parent shall not be obligated to take … any of the foregoing actions with respect to any Person, or the assets, properties or businesses of any Person, other than Parent and its Subsidiaries (including the Company …)"*.
- **Proviso (5):** no obligation to take remedies that *"would reasonably be expected to have a material adverse effect on the Company, Parent and their respective Subsidiaries … measured on a scale relative to the size of Parent and the Company Group"*.

**Why this matters here.** The likely theory of harm is not BILL's own assets. It is **common ownership and control of rival AP-automation platforms by the same buyers**:
- AvidXchange is owned by a TPG (≈56%) / Corpay (≈35%) partnership (Corpay 10-Q).
- Corpay sells its own AP product.
- Corpay gets ≈34% of BILL.
- Corpay holds **call options on both**: AvidXchange ≈33 months after the Oct-2025 close (≈Jul 2028) at ≈2.5× invested capital (Corpay 10-Q); BILL 100% in 2030 (Corpay press release).

The remedies a regulator would ask for are outside "Parent and its Subsidiaries", so the buyers are not obliged to offer any of them:
- Corpay dropping its BILL call option or governance rights;
- Corpay or TPG separating from AvidXchange;
- firewalls inside Corpay.

**§5.5(c) for licences.** The same pattern applies: *"nothing in this Agreement shall require any Guarantor or any of its Affiliates … to accept or agree to any condition … on … any Money Transmitter License … held by, or the business or operations of, such Guarantor"*. Corpay can refuse any state condition aimed at Corpay itself.

**Who directs strategy.** §5.5(a)(i): Parent *"shall … direct the strategy for obtaining all clearances under the Antitrust Laws … [and] have the right to make the final determination"*.

## Weak point 3: hard outside date of 19 Nov 2027, with no regulatory extension

**§7.1(b)(i).** The outside date is 11:59 pm on 19 Nov 2027. Unlike most deals with antitrust risk, there is no automatic extension for pending regulatory approvals.

**Timeline arithmetic** (HSR filing due within 20 business days, §5.5(b), so by about 18 Dec 2026):

| Step | Approximate date |
|---|---|
| Initial 30-day waiting period ends | about 19 Jan 2027 |
| If a second request is issued: substantial compliance (typically 4–6 months) | about May–Jul 2027 |
| Agency decision (+30 days) | about Jun–Aug 2027 |
| If the FTC sues: preliminary-injunction (PI) or Part 3 litigation (typically 4–6 months) | **past 19 Nov 2027** |

**Consequence.** An FTC complaint is effectively a break. Either side can terminate at the outside date, and under Weak point 1 there is no fee. "Fight and win in court" is close to unavailable inside this contract.

**Caveat.** Parties can amend the outside date by mutual agreement. That needs TPG and Corpay to want to keep going, which is exactly the uncertainty.

## Weak point 4: Corpay is a "control person" for state money-transmitter approvals, with a fresh FTC record

- **Licences BILL holds.** BILL holds money transmitter licences *"in all required U.S. jurisdictions and in Canada"* (10-Q). DivvyPay and other subsidiaries also hold lending, servicing and brokering licences.
- **Licences condition, §6.1(c).** Every Required Financial Services Consent must be obtained. Non-objection or forbearance letters count.
- **Fallback for lending licences only.** After the Licensee Consent Deadline (180 days, about 18 May 2027), the condition can be met with "Alternative Arrangements" (§5.5(d), starting 23 Apr 2027). **Money-transmitter consents have no fallback.**
- **Corpay's position.** At ≈34%, Corpay is above the control threshold in essentially every state, so its officers and directors file biographical affidavits and fingerprints (§5.5(c)(D)).
- **Corpay's FTC record** (Corpay 10-Q, Q3 2026):
  - District court summary judgment on liability under the FTC Act against Corpay **and CEO Ron Clarke personally** (2022);
  - permanent injunction (Jun 2023);
  - **affirmed by the Eleventh Circuit on 6 Jan 2026**; en banc review denied 5 May 2026;
  - a $100m proposed consent order. The FTC accepted it for public comment (comment period ended 22 Oct 2026; Commission vote 1-0-1, Chairman Ferguson recused). It was **not yet final** as of the 10-Q and still needs District Court approval. ([FTC press release](https://ftc.gov/news-events/news/press-releases/2026/09/fleetcor-agrees-pay-100-million-resolve-administrative-action-after-federal-court-finds-it-violated))
- **Why it matters.** State regulators assess the "character and fitness" of control persons. A CEO with an affirmed personal FTC Act liability judgment for deceptive fees to small-business customers is a reason for NYDFS or California DFPI to slow down or impose conditions, and BILL's customers are also small businesses. Corpay is not obliged to accept conditions on itself (Weak point 2).
- **Assessment.** This is mostly a delay risk, but it is real. It also argues against the "early close by April" path that hurts the short.

## Weak point 5: the reviewing agency already has an adversarial relationship with Corpay

- **Which agency.** Clearance (FTC or DOJ) is not yet known. FinTech and payments have gone both ways (DOJ took Visa/Plaid).
- **If it is the FTC,** the staff have litigated against Corpay and Clarke for seven years, and the agency won.
- **What this does and does not prove.** It is not evidence of a block. It does raise the odds of a document-heavy second request and a sceptical view of Corpay's governance and information-access rights in BILL.
- **Clean-team agreement.** The agreement discloses a Corpay/BILL clean-team agreement dated 18 Feb 2026 (definition of "Corpay Confidentiality Agreement"), signed nine months before signing. Competitively sensitive information was being ring-fenced, which confirms the parties themselves treated each other as competitors.

## Weak point 6: Corpay's acquisition standstill does not cover TPG's existing portfolio

- **§5.5(a)(iii)** stops the Fund X Guarantor and Corpay from buying competing businesses if doing so would delay or jeopardise clearance.
- **Carve-out:** *"the restrictions … shall not apply to any existing portfolio company … of the Fund X Guarantor"*.
- **The gap.** If AvidXchange sits in a TPG fund (Fund X or another; **UNVERIFIED** which fund), it can make AP acquisitions during the review and complicate the market definition. This is minor, but it is a gap.

## Weak point 7: commercial friction that a second request would surface

- **WEX Bank.** BILL's cards are issued by Cross River Bank, **WEX Bank** and WebBank (10-Q). WEX is Corpay's closest competitor in fuel and fleet cards.
- **Contract terms unknown.** The change-of-control and termination terms of the WEX issuing agreement are not public (**UNVERIFIED**).
- **Why it matters.** WEX loses a card programme or must deal with a Corpay affiliate. That is the kind of third-party complaint that feeds a second request.
- **Not in my numbers.** I have not quantified this.

---

## What reduces break risk (the other side)

- **Committed financing.** No financing condition. TPG and Corpay provide several equity guarantees. Specific performance of closing and of the equity funding is available once all conditions are met (§8.5(d)).
- **Vote locked.**
  - Starboard holds **10.0%** (8.64m shares, including 1.61m via forwards; 13D/A, 23 Nov 2026) and is bound by the voting agreement.
  - Lacerte is also bound.
  - Vote risk is low; I trimmed it to 0.7%.
- **No pull-and-refile or timing agreements without BILL's consent** (§5.5(a)(iv)). The buyers cannot quietly slow-walk.
- **Partial-ownership theory is aggressive.** Ownership-plus-options in a fragmented SMB AP market is a less obvious case for an agency to win than a horizontal merger. Competitors include Intuit (QuickBooks bill pay), Melio, Ramp, Tipalti, Stampli and the banks.
- **AvidXchange was cleared in 2025.** The EU cleared it (case M.12023, 30 Jun 2025) and it closed in Oct 2025. The agencies have already seen the TPG/Corpay/AvidXchange structure once.
- **No regulatory reverse fee cuts both ways.** TPG has strong reasons to restructure Corpay's rights (drop the BILL call option, cap governance) to save a $6bn deal. Corpay's investment is only $1.1bn, so it can be made passive. This is the main reason I do not go above about 15%.

## Revised break probability

`scripts/tree3.py`, break price $52.50 (comps-based standalone value):

| P(second request) | P(challenged \| SR) 15% | 25% | 35% |
|---|---|---|---|
| 30% | 8.2% | 11.0% | 13.8% |
| **42% (base)** | 9.6% | **13.5%** | 17.4% |
| 55% | 11.0% | 16.1% | 21.2% |

- **Base: P(break) ≈ 13.5%.** Antitrust contributes about 10 points, licences about 1.6, MAE/other 1.4 and the vote 0.7.
- **The market prices ≈0%.** Implied P(close) is about 103% at any reasonable break price, because the spread is below the T-bill rate.
- **Assumptions behind the 25% challenged-given-second-request:**
  - no regulatory reverse fee;
  - Parent is not obliged to offer the relevant remedies;
  - an outside date that turns any lawsuit into a termination.
- **Bounds:**
  - Only a P(second request) of 30% with buyers that readily restructure gets back to the old ~7–8%.
  - The ~20% scenarios assume an FTC review plus a demand that Corpay drop its AvidXchange interest.

## What to check next, in order

1. **HSR filing date and agency.** Look for early-termination notices in the FTC database, and listen for any comment on the BILL Q2 call or at Corpay's December conferences. The initial waiting period ends around 19 Jan 2027, which is the key binary.
2. **PREM14A, when filed:**
   - the "Regulatory Approvals" section, which should list the state MTL count and the foreign jurisdictions in Schedule 6.1(b);
   - the "Background of the Merger": did the board weigh antitrust risk, did anyone ask for a regulatory reverse fee, were Corpay's call-option or governance rights negotiated?
3. **Corpay's governance rights in BILL.** Board seats or information rights would raise both §7 and Section 8 (interlocking directorates) issues.
4. **Which TPG fund holds AvidXchange,** to test the reach of the §5.5(a)(iii) carve-out.
5. **Final approval of the Corpay FTC consent order.** Its timing and any conduct terms that reach Corpay's AP products.
6. **The WEX Bank issuing agreement:** change-of-control and termination rights.
