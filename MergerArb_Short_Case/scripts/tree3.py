# BILL outcome tree v3: inputs revised after reading the merger agreement (EX-2.1, 8-K 20 Nov 2026),
# Corpay 10-Q (5 Nov 2026) and Corpay 8-K (20 Nov 2026). Compare with tree.py (v1 inputs).
E=61.94; D=63.25; RF=0.0421; FEE=0.003
def reb(fee=FEE): return RF-fee

def leaves(Bk, v):
    L=[]
    L.append(("Bump to $66",v['bump66'],0.25,66.00))
    L.append(("Topping bid $73",v['bump73'],0.25,73.00))
    rest=1-v['bump66']-v['bump73']
    L.append(("Vote fails",rest*v['vote'],0.21,Bk)); rest*=1-v['vote']
    L.append(("MAE / financing / other",rest*v['mae'],0.50,Bk)); rest*=1-v['mae']
    clean=rest*(1-v['sr']); sr=rest*v['sr']
    c=v['clean_split']  # (Mar, Apr, lateMay, JulAug, licence fail)
    for (n,t,px),p in zip([("HSR clean; licences by end-Mar",0.32,D),("HSR clean; licences by end-Apr",0.41,D),
                          ("HSR clean; 180-day fix, late May",0.47,D),("HSR clean; licence stragglers Jul-Aug",0.67,D),
                          ("HSR clean; licence failure (MTL, no fallback)",0.60,Bk)],c):
        L.append((n,clean*p,t,px))
    s=v['sr_split']  # (cleared, consent, challenged/abandoned)
    L.append(("2nd request -> cleared ~Oct-Nov 27",sr*s[0],0.92,D))
    L.append(("2nd request -> consent before outside date",sr*s[1],0.95,D))
    L.append(("2nd request -> challenged / outside date / walk",sr*s[2],0.85,Bk))
    return L

V1=dict(bump66=0.04,bump73=0.01,vote=0.01,mae=0.015,sr=0.35,
        clean_split=(0.05,0.40,0.25,0.285,0.015),sr_split=(0.58,0.30,0.12))
V3=dict(bump66=0.04,bump73=0.01,vote=0.007,mae=0.015,sr=0.42,
        clean_split=(0.03,0.30,0.25,0.39,0.03),sr_split=(0.50,0.25,0.25))

def run(v,Bk,label,show=False):
    L=leaves(Bk,v); assert abs(sum(p for _,p,_,_ in L)-1)<1e-9
    pb=sum(p for _,p,_,px in L if px==Bk); pc=sum(p for _,p,_,px in L if px==D)
    ev=sum(p*((E-px)+E*reb()*t) for _,p,t,px in L)
    fair=sum(p*px/(1+RF)**t for _,p,t,px in L)
    if show:
        for n,p,t,px in L: print(f"   {n:48s} {p:6.1%}  t={t:.2f}  ${px:.2f}")
    print(f"{label:34s} P(close) {pc:5.1%}  P(break) {pb:5.1%}  EV/sh {ev:+.2f} ({ev/E:+.2%})  fair ${fair:.2f}")
    return pb

for Bk in (55.24,52.50):
    print(f"--- break price ${Bk}")
    run(V1,Bk,"v1 (memo inputs)")
    run(V3,Bk,"v3 (after document review)",show=(Bk==52.50))
# sensitivity of v3 to the two judgement calls that matter most
print("--- v3 sensitivity, break $52.50: P(2nd request) x P(challenged|SR)")
for sr in (0.30,0.42,0.55):
    row=[]
    for ch in (0.15,0.25,0.35):
        v=dict(V3); v['sr']=sr; rem=1-ch; v['sr_split']=(rem*2/3,rem/3,ch)
        L=leaves(52.50,v); row.append(sum(p for _,p,_,px in L if px==52.50))
    print(f"  SR {sr:.0%}: " + "  ".join(f"ch {c:.0%} -> {b:5.1%}" for c,b in zip((0.15,0.25,0.35),row)))
# market-implied P(close), cash deal: C(1+r)^t = P*D + (1-P)*B, t = expected time
for Bk in (55.24,52.50):
    t=0.62; P=(E*(1+RF)**t-Bk)/(D-Bk); print(f"market-implied P(close) at B=${Bk}, t={t}y: {P:.1%}")
