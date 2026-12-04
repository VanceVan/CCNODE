# BILL outcome tree v5: every input derived from deal mechanics and precedent (BILL_Deal_Mechanics.md).
# The ML model (termination 6%, second request 19.6%, close 20 May 2027) is a cross-check only, not an input.
import datetime as dt
E=62.06; D=63.25; RF=0.0421; REB=0.0363; B=52.50; TODAY=dt.date(2026,12,4); SIGN=dt.date(2026,11,19)
yr=lambda d:(d-TODAY).days/365

# ---- 1. HSR calendar (16 CFR 803.10; §5.5(b) filing within 20 business days) ----
HOL={dt.date(2026,11,26),dt.date(2026,12,25),dt.date(2027,1,1),dt.date(2027,1,18),dt.date(2027,2,15)}
def bday(d): return d.weekday()<5 and d not in HOL
def add_bdays(d,n):
    while n: d+=dt.timedelta(1); n-=bday(d)
    return d
def wait_end(filed,days=30):
    e=filed+dt.timedelta(days)
    while not bday(e): e+=dt.timedelta(1)
    return e
file_by=add_bdays(SIGN,20); exp=wait_end(file_by); refile=wait_end(add_bdays(exp,2))
print(f"HSR filing deadline {file_by}  ->  initial wait ends {exp} ({yr(exp):.2f}y)  ->  if pull-and-refile, ends {refile} ({yr(refile):.2f}y)")
sr_issue=exp; sr_close_lo=SIGN+dt.timedelta(days=int(9.2*30.4)); sr_close_hi=SIGN+dt.timedelta(days=int(12.3*30.4))
print(f"Second request: DAMITT duration 9.2-12.3 months from announcement -> conclusion {sr_close_lo} to {sr_close_hi}; outside date 2027-11-19")

# ---- 2. Inputs, each with its mechanic ----
V5=dict(
 b1=0.03, b2=0.01,   # bump/topping: ~9% base rate for friendly cash deals, cut for no go-shop, Starboard + Lacerte voting
                     # agreements, $180.51m (~$1.90/sh) company fee, no rival reported, May-27 $65 calls ~0.05/0.50
 vote=0.005,         # locked-up holders, 31% premium to 60-day VWAP, spread shows no vote concern
 mae=0.010,          # Parent can walk for $421.18m (~$4.4/sh) only via financing failure; needs a large BILL deterioration
 sr=0.30,            # reference classes bracket it: sponsor take-private <5%, FY24 deals >$10bn 47%; overlap + new HSR
                     # form push up; 2025 AvidXchange ET + FY25 SR rate 2.1% + ET reinstated push down
 clean=(0.03,0.22,0.40,0.31,0.04),  # by Mar / Apr / May-Jun / Jul-Sep / licence failure: precedent median ~7 months
                     # (AvidXchange 162d, Nuvei ~7.5m, MoneyGram US states ~7-8m, EVO 235d); WU/IMXI 1 failure
 srs=(0.45,0.33,0.22),  # cleared / consent / challenged-or-walked: FY25 41 SRs vs 16 significant investigations (so ~half end
                     # with no action); 2025 mix tilted to consents; hard outside date + no regulatory RTF turn
                     # a complaint or a slow consent into a walk
)
def leaves(v):
    L=[("Bump ~$65.50",v['b1'],0.25,65.50),("Topping bid ~$70",v['b2'],0.25,70.00)]
    rest=1-v['b1']-v['b2']
    L.append(("Vote fails",rest*v['vote'],0.21,B)); rest*=1-v['vote']
    L.append(("Financing walk / MAE",rest*v['mae'],0.50,B)); rest*=1-v['mae']
    clean=rest*(1-v['sr']); sr=rest*v['sr']; c=v['clean']
    for (n,t),p in zip([("Clean; closes by end-Mar 27",0.32),("Clean; Apr 27 (AvidXchange 162d)",0.40),
                        ("Clean; May-Jun 27 (Corpay 'late Q2')",0.52),("Clean; licence stragglers Jul-Sep",0.72)],c[:4]):
        L.append((n,clean*p,t,D))
    L.append(("Clean HSR; licence failure / conditions",clean*c[4],0.60,B))
    s=v['srs']
    L.append(("SR -> cleared, no action (~Sep-Oct 27)",sr*s[0],0.85,D))
    L.append(("SR -> consent (Corpay governance limits)",sr*s[1],0.92,D))
    L.append(("SR -> challenged / outside date / walk",sr*s[2],0.85,B))
    return L
def stats(v,show=False,h=RF):
    L=leaves(v); assert abs(sum(x[1] for x in L)-1)<1e-9
    pb=sum(p for _,p,_,px in L if px==B); ev=sum(p*((E-px)+E*REB*t) for _,p,t,px in L)
    fair=sum(p*px/(1+h)**t for _,p,t,px in L)
    if show:
        for n,p,t,px in L: print(f"  {n:44s} {p:6.1%} t={t:.2f} ${px:6.2f}  short P&L {(E-px)+E*REB*t:+6.2f}")
    return pb,ev,fair
print("\nv5 tree (mechanics-based):"); pb,ev,fair=stats(V5,True)
print(f"  P(break) {pb:.1%} | hold-to-resolution short EV {ev:+.2f}/sh ({ev/E:+.2%}) | fair value ${fair:.2f} (rf), ${stats(V5,h=RF+0.02)[2]:.2f} (rf+2%) vs ${E}")

# ---- 3. Scenarios ----
def scen(label,**kw):
    v=dict(V5); v.update({k:x for k,x in kw.items() if k!='ch'})
    if 'ch' in kw: r=1-kw['ch']; v['srs']=(r*0.58,r*0.42,kw['ch'])
    pb,ev,fair=stats(v); print(f"  {label:48s} P(break) {pb:5.1%}  hold EV {ev/E:+.2%}  fair ${fair:.2f}")
print("\nScenarios:")
scen("Low: SR 20%, P(brk|SR) 15%, licence fail 2%",sr=0.20,ch=0.15,clean=(0.03,0.23,0.41,0.31,0.02))
scen("Base (mechanics)")
scen("High: SR 40%, P(brk|SR) 30%, licence fail 5%",sr=0.40,ch=0.30,clean=(0.03,0.22,0.40,0.30,0.05))
scen("ML cross-check: SR 19.6%, everything else base",sr=0.196)
# What P(break|SR) makes the tree hit the ML's 6% termination at the ML's 19.6% SR?
for ch in (0.10,0.15,0.20,0.22,0.25):
    v=dict(V5); v['sr']=0.196; r=1-ch; v['srs']=(r*0.58,r*0.42,ch); print(f"    SR 19.6%, P(brk|SR) {ch:.0%}: P(break) {stats(v)[0]:.1%}")

# ---- 4. Market-implied break probability (timing from precedent, bump capped by options) ----
df=lambda h,t:(1+h)**-t
print("\nMarket-implied P(break) at $62.03:")
for tc in (0.45,0.52,0.60):
    a=D*df(RF,tc); bumpv=(0.03*65.5+0.01*70)*df(RF,.25); p=(bumpv+0.96*a-E)/(a-B*df(RF,tc))
    print(f"  close {tc:.2f}y at T-bill discounting: {max(p,0):.1%}")

# ---- 5. HSR event trade: short now, cover after the HSR outcome ----
t_ev=yr(exp)+2/365; carry=E*REB*t_ev
def px_sr(pb,t=yr(dt.date(2027,10,15)),h=RF+0.03): return ((1-pb)*D+pb*B)/(1+h)**t
bump_opt=(0.03*(65.50-D)+0.01*(70-D))/(1+RF)**0.25   # bump option survives a clean HSR
px_clean=D/(1+RF)**yr(dt.date(2027,4,30))+bump_opt  # conservative: AvidXchange-speed close, plus bump value
print(f"\nEvent trade, exit ~{exp+dt.timedelta(2)} ({t_ev:.2f}y), rebate ${carry:.2f}/sh:")
print(f"  clean HSR -> ${px_clean:.2f} (T-bill to 30 Apr 27 + bump option; conservative): {E-px_clean+carry:+.2f}/sh")
for pbm in (0.08,0.12,0.20):
    p=px_sr(pbm); print(f"  second request, market prices P(break) {pbm:.0%} -> ${p:.2f} (spread {D/p-1:.1%}): {E-p+carry:+.2f}/sh")
print("  Observed post-SR spreads for scale: SMTI ~5.2% (SR 15 Oct 26), PEN ~16% (SR Mar 26, unverified mix)")
up=E-px_sr(0.12)+carry; dn=E-px_clean+carry
for lab,p in (("ML 19.6%",0.196),("Low 20%",0.20),("Base 30%",0.30),("High 40%",0.40)):
    e=p*up+(1-p)*dn; print(f"  {lab:9s}: EV {e:+.2f}/sh = {e/E:+.2%} of notional")
print(f"  Break-even P(SR): {max(-dn/(up-dn),0):.1%}")
# pull-and-refile: no information until ~late Feb, extra carry, small widening
t2=yr(refile)+2/365; print(f"  Pull-and-refile: decision moves to {refile}; carry to then ${E*REB*t2:.2f}/sh; it signals staff concern (widening)")
