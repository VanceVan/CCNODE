# Market overlap: BILL + AvidXchange (+ Corpay AP) under TPG/Corpay control.
# Share proxy = annual AP payment volume, $bn. F = filing/company-stated; E = my estimate (see notes).
# Run variants of market definition and control assumption; report HHI and delta-HHI (2023 Merger Guidelines:
# HHI > 1,800 and delta > 100 => presumed to substantially lessen competition).
base = {
  # name: (volume $bn, source tag, note)
  "BILL":        (345, "F", "FY26 AP/AR TPV $310.5bn + Embedded $34.4bn (10-K FY26)"),
  "AvidXchange": (100, "E", "$84bn TPV 2024 (10-K FY24), grown ~9%/yr to 2026"),
  "Corpay AP":   (50,  "E", "Corpay Complete + Paymerang domestic payables; not disclosed (range 30-80)"),
  "Tipalti":     (100, "F*","company-stated >$100bn annualized TPV, global, incl. mass payouts"),
  "Intuit QB Bill Pay": (50, "E", "derived from FY26 growth mix incl/excl Bill Pay; total incl. Bill Pay >$225bn"),
  "Melio (Xero)":(45,  "E", "$30bn yr to Mar-25 (Xero/press), grown"),
  "Ramp Bill Pay":(45, "E", "Bill Pay 'more than tripling'; total purchase volume $275bn incl. cards"),
  "Other fintech (Stampli, Coupa SMB, Routable, etc.)":(60,"E","residual"),
}
def hhi(shares): return sum((100*s)**2 for s in shares)
def run(vols, groups, label):
    tot=sum(vols.values()); sh={k:v/tot for k,v in vols.items()}
    pre=hhi(sh.values())
    post_sh=dict(sh)
    merged=sum(post_sh.pop(k) for k in groups); post_sh["COMBINED"]=merged
    post=hhi(post_sh.values())
    flag = "PRESUMPTION" if post>1800 and post-pre>100 else ("concern" if post>1000 and post-pre>100 else "ok")
    print(f"{label:62s} comb.share {merged:5.1%}  HHI {pre:5.0f} -> {post:5.0f} (Δ {post-pre:+5.0f})  {flag}")
vols={k:v[0] for k,v in base.items()}
print("Shares (fintech AP-platform market, payment volume):")
tot=sum(vols.values())
for k,(v,t,n) in base.items(): print(f"  {k:52s} ${v:4.0f}bn {v/tot:5.1%} [{t}] {n}")
print()
print("A. Narrow: fintech AP platforms (excl. banks)")
run(vols,["BILL","AvidXchange"],"  A1 TPG control: BILL + AvidXchange")
run(vols,["BILL","AvidXchange","Corpay AP"],"  A2 Corpay end-state (calls exercised): + Corpay AP")
run(vols,["BILL","Corpay AP"],"  A3 Corpay only (if TPG treated as passive)")
# Sensitivity: AvidXchange and Corpay smaller, others bigger
v2=dict(vols); v2.update({"AvidXchange":85,"Corpay AP":30,"Intuit QB Bill Pay":80,"Ramp Bill Pay":70,"Other fintech (Stampli, Coupa SMB, Routable, etc.)":120})
run(v2,["BILL","AvidXchange"],"  A1' low-overlap case: BILL + AvidXchange")
run(v2,["BILL","AvidXchange","Corpay AP"],"  A2' low-overlap case: + Corpay AP")
print()
print("B. Broad: add bank AP/commercial payables products (JPM, BofA, Wells, US Bank, etc.) ~$1,500bn split across ~10 banks (E)")
v3=dict(vols)
for i in range(10): v3[f"Bank {i+1}"]=150   # ~10 large banks, ~$150bn each (E)
run(v3,["BILL","AvidXchange"],"  B1 BILL + AvidXchange")
run(v3,["BILL","AvidXchange","Corpay AP"],"  B2 + Corpay AP")
print()
print("C. Lower mid-market overlap zone (~$5m-$100m revenue buyers), shares by judgement (E)")
c={"BILL":30,"AvidXchange":15,"Corpay AP":5,"Tipalti":10,"Intuit QB Bill Pay":5,"Melio (Xero)":3,"Ramp Bill Pay":12,"Stampli":8,"Bank/ERP A":3,"Bank/ERP B":3,"Bank/ERP C":3,"Bank/ERP D":3}
run(c,["BILL","AvidXchange"],"  C1 BILL + AvidXchange")
run(c,["BILL","AvidXchange","Corpay AP"],"  C2 + Corpay AP")
print()
print("D. Small business (<$5m revenue): AvidXchange ~absent; overlap is Corpay/BILL only (E)")
d={"BILL":40,"Intuit QB Bill Pay":20,"Melio (Xero)":15,"Ramp Bill Pay":5,"Corpay AP":1,"AvidXchange":1,**{f"Other {i}":3 for i in range(6)}}
run(d,["BILL","AvidXchange","Corpay AP"],"  D1 BILL + AvidXchange + Corpay AP")
