# BILL outcome tree v4: inputs updated with the Cowork research pack (3 Dec 2026).
# Changes vs v3 (tree3.py), each with its evidence:
#  - Price $62.03 (3 Dec close, Cboe); rebate 3.63% (IBKR, fee 0.25%) instead of assumed 3.91%.
#  - Bump 5% -> 4%, smaller size: no rival bidder reported; analyst PTs cluster at $63; Starboard locked;
#    May-27 $65 calls 0.05/0.50 (a 3% chance of $65.50 + 1% of $70 is worth ~$0.07, inside the market).
#  - P(second request) 42% -> 40%: FTC gave the 2025 TPG/Corpay/AvidXchange deal early termination in 21 days
#    (down), but Corpay's call language ("three of the largest guys", one back office, "game board") is
#    ordinary-course evidence agencies weigh (up).
#  - Given a second request: challenged/walk 25% -> 22%, consent 25% -> 30%: FTC prefers governance consents
#    for minority stakes/interlocks (Beretta/Ruger final 25 Nov 2026); TPG-only board seats per BILL FAQ.
#    Contract terms (no regulatory RTF, remedy carve-outs, hard outside date) keep the challenge share high.
#  - Licence failure on the clean path 3% -> 4%: CA DFPI imposed unacceptable conditions on WU/Intermex
#    (10 Nov 2026; deal terminated, no fee); Corpay need not accept conditions on itself (§5.5(c)).
#  - Clean-path timing re-weighted to the AvidXchange precedent (162 days, HSR ET in 21 days, MTL long pole)
#    and Corpay's "Q2 2027" guidance.
E=62.03; D=63.25; RF=0.0421; REB=0.0363; B=52.50
def leaves(v):
    L=[("Bump ~$65.50 (TPG, vote pressure)",v['b1'],0.25,65.50),("Topping bid ~$70",v['b2'],0.25,70.00)]
    rest=1-v['b1']-v['b2']
    L.append(("Vote fails",rest*v['vote'],0.21,B)); rest*=1-v['vote']
    L.append(("MAE / financing walk / other",rest*v['mae'],0.50,B)); rest*=1-v['mae']
    clean=rest*(1-v['sr']); sr=rest*v['sr']
    for (n,t),p in zip([("Clean HSR; licences by end-Mar",0.32),("Clean; by end-Apr (AvidXchange-like 162d)",0.40),
                        ("Clean; late May-Jun (Corpay 'late Q2')",0.52),("Clean; licence stragglers Jul-Sep",0.72)],v['clean'][:4]):
        L.append((n,clean*p,t,D))
    L.append(("Clean; licence failure / unacceptable conditions",clean*v['clean'][4],0.60,B))
    s=v['srs']
    L.append(("2nd request -> cleared ~Sep-Oct 27",sr*s[0],0.85,D))
    L.append(("2nd request -> consent (Corpay governance limits)",sr*s[1],0.92,D))
    L.append(("2nd request -> challenged / outside date / walk",sr*s[2],0.85,B))
    return L
V4=dict(b1=0.03,b2=0.01,vote=0.005,mae=0.015,sr=0.40,clean=(0.02,0.27,0.30,0.37,0.04),srs=(0.48,0.30,0.22))
def stats(v,show=False,h=RF):
    L=leaves(v); assert abs(sum(x[1] for x in L)-1)<1e-9
    pb=sum(p for _,p,_,px in L if px==B); pc=sum(p for _,p,_,px in L if px>=D)
    ev=sum(p*((E-px)+E*REB*t) for _,p,t,px in L); fair=sum(p*px/(1+h)**t for _,p,t,px in L)
    et=sum(p*t for _,p,t,px in L if px==D)/sum(p for _,p,t,px in L if px==D)
    if show:
        for n,p,t,px in L: print(f"  {n:52s} {p:6.1%} t={t:.2f} ${px:6.2f}  P&L/sh {(E-px)+E*REB*t:+6.2f}")
    return pb,pc,ev,fair,et
pb,pc,ev,fair,et=stats(V4,show=True)
print(f"\nv4: P(break) {pb:.1%}  P(complete incl. bump) {pc:.1%}  E[close time | close at $63.25] {et:.2f}y")
print(f"    short EV {ev:+.2f}/sh ({ev/E:+.2%} of notional, hold to resolution); fair value ${fair:.2f} vs ${E}")
print(f"    fair value at required return rf+2%: ${stats(V4,h=RF+0.02)[3]:.2f}")
print("\nSensitivity of P(break): P(SR) x P(challenged | SR)")
for sr in (0.30,0.40,0.50):
    row=[]
    for ch in (0.15,0.22,0.30):
        v=dict(V4); v['sr']=sr; rem=1-ch; v['srs']=(rem*0.615,rem*0.385,ch); row.append(stats(v)[0])
    print(f"  SR {sr:.0%}: "+"  ".join(f"ch {c:.0%}: {b:5.1%}" for c,b in zip((0.15,0.22,0.30),row)))
# Market-implied: with bump capped by options (4%), what break prob does $62.03 imply?
df=lambda h,t:(1+h)**-t
for tc in (0.40,0.45,0.52,0.60):
    for h in (RF,RF+0.02):
        a=D*df(h,tc); bumpv=0.03*65.5*df(h,.25)+0.01*70*df(h,.25)
        p=(bumpv+(1-0.04)*a-E)/(a-B*df(h,tc))
        print(f"  market-implied P(break): close {tc:.2f}y, required {h:.2%}: {p:6.1%}")
