E=61.94; D=63.25; RF=0.0421; REB=0.0391; t=0.21; carry=E*REB*t
B=55.24
def ev(sr_px):
    P=[("bump $66",0.04,66.0),("bump $73",0.01,73.0),("vote fails",0.95*0.01,B)]
    rest=0.95*0.99
    P+= [("2nd request reprice",rest*0.35,sr_px),("clean HSR, spread->time value",rest*0.65,62.29)]
    out=sum(p*((E-px)+carry) for _,p,px in P)
    return out,P
for lab,px in (("muted",60.36),("typical",59.86),("fearful",58.71)):
    e,P=ev(px); print(f"10-week event trade, SR reprice {lab} ({px}): EV {e:+.2f}/sh = {e/E:+.2%} notional; Reg T capital excess {e/(0.5*E):+.2%} in 10 wks")
e,P=ev(59.86)
for n,p,px in P: print(f"   {n:32s} {p:5.1%}  P&L {(E-px+carry)/E:+6.1%}")
# Holding on after a clean HSR + vote (Feb 2027): remaining value
print("\nIf HSR is clean and vote passes (~Feb 27), value of continuing to hold from 62.29:")
E2=62.29; t0=0.21
L=[("licences by end-Mar",0.05,0.32),("by end-Apr",0.40,0.41),("late-May 180-day",0.25,0.47),("Jul-Aug stragglers",0.285,0.67)]
ev2=0
for n,p,tt in L:
    x=(E2-D)+E2*REB*(tt-t0); ev2+=p*x; print(f"   {n:22s} {p:5.1%}  {x/E2:+6.2%}")
x=(E2-B)+E2*REB*(0.60-t0); ev2+=0.015*x; print(f"   {'licence failure':22s}  1.5%  {x/E2:+6.2%}")
print(f"   conditional EV of holding on: {ev2/E2:+.2%}  -> nothing left; exit")
