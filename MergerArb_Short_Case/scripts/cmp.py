import math
REB=0.0391; FEE=0.005
# ---- ZS/CRWD hedged pair (per $ of ZS short) ----
R=1.135
for lbl,zs,crwd in (("open",289.30,260.75),("intraday",303.99,273.14),("prev close",264.94,239.25)):
    D=R*crwd; print(f"ZS {lbl}: deal value {D:.2f} vs ZS {zs:.2f} -> spread {D-zs:.2f} = {(D-zs)/zs:.2%}")
zs,crwd=289.30,260.75; D=R*crwd
Brel=194.82/229.44*crwd; Bh=Brel*0.9
print(f"ZS relative break {Brel:.2f} ({Brel/zs-1:.1%}); haircut {Bh:.2f} ({Bh/zs-1:.1%})")
gs=(D-zs)/zs
def zs_ev(pb,B,t=1.10,pbump=0.01):
    close=-gs-FEE*t; brk=(zs-B)/zs-FEE*t/2; bump=-0.05-FEE*t/2
    pc=1-pb-pbump
    return pc*close+pb*brk+pbump*bump, close, brk
# ---- BILL (per $ short) ----
E=61.94; DB=63.25; gB=(DB-E)/E
def bill_ev(pb,B,p_on=0.565,p_late=0.30,pbump=0.05):
    on=-gB+REB*0.54; late=-gB+REB*0.96; brk=(E-B)/E+REB*0.80; bump=(E-66)/E+REB*0.3
    # renormalise late so probs sum to 1
    p_late=1-pb-pbump-p_on
    return p_on*on+p_late*late+pb*brk+pbump*bump, on, late, brk, bump
print()
print("BILL legs: on-time %+.1f%%, late %+.1f%%, break@54.48 %+.1f%%, break@56 %+.1f%%, bump %+.1f%%"%tuple(100*x for x in (bill_ev(0.085,54.48)[1],bill_ev(0.085,54.48)[2],bill_ev(0.085,54.48)[3],bill_ev(0.085,56)[3],bill_ev(0.085,56)[4])))
for pb in (0.085,0.11):
    for B in (54.48,56.0):
        ev=bill_ev(pb,B)[0]; print(f"BILL P(break)={pb:.1%} B={B}: EV {ev:+.2%}  ann. {ev/0.75:+.2%}")
print()
e,c,b=zs_ev(0.16,Brel); print(f"ZS legs: close {c:+.2%}, break(rel) {b:+.2%}, break(haircut) {zs_ev(0.16,Bh)[2]:+.2%}")
for pb in (0.10,0.13,0.16,0.20):
    for B,lab in ((Brel,'rel'),(Bh,'hc')):
        ev=zs_ev(pb,B)[0]; print(f"ZS P(break)={pb:.0%} B={lab}: EV {ev:+.2%}  ann. {ev/1.10:+.2%}")
# break-even P(break)
for B,lab in ((Brel,'rel'),(Bh,'hc')):
    c=-gs-FEE*1.1; b=(zs-B)/zs-FEE*0.55
    print(f"ZS break-even P(break) [{lab}] = {-c/(b-c):.1%}")
