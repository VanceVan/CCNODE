E=61.94; D=63.25; REB=0.0391
t_ann=0.21          # 3 Dec 2026 -> ~20 Feb 2027 (second-request news)
carry_ann=E*REB*t_ann
print(f"carry to announcement ${carry_ann:.2f}")
# Market repricing on the announcement: Price = [P*D+(1-P)*B]/(1+h)^t
t_rem=0.75          # ~20 Feb -> ~Nov 2027 close
print("\nA) Mark-to-market on the second-request announcement")
print("mktP  B      hurdle  price   spread   short P&L/sh  %")
for B in (54.48,56.0):
  for P in (0.92,0.88,0.84,0.80):
    for h in (0.05,0.08):
      px=(P*D+(1-P)*B)/(1+h)**t_rem
      pnl=E-px+carry_ann
      print(f"{P:.0%}  {B:6.2f}  {h:.0%}   {px:6.2f}  {(D-px)/px:5.1%}   {pnl:+6.2f}   {pnl/E:+5.1%}")
# No second request: clean HSR, close ~Jun 2027 (0.33y), arbs price at 4.5-5%
print("\nB) No second request: clean expiry")
for h in (0.045,0.05):
  px=D/(1+h)**0.33; pnl=E-px+carry_ann
  print(f"hurdle {h:.1%} price {px:.2f} P&L {pnl:+.2f} {pnl/E:+.1%}")
# Hold to resolution, conditional on second request
print("\nC) Hold to resolution, given a second request")
tc=0.96   # 3 Dec 2026 -> ~Nov 2027
close=E-D+E*REB*tc
print(f"close Nov-27: {close:+.2f} {close/E:+.1%}")
tb=0.80   # break decided ~Sep/Oct 2027
for B in (54.48,56.0,48.28):
  b=E-B+E*REB*tb; print(f"break at {B}: {b:+.2f} {b/E:+.1%}")
bump=E-66+E*REB*0.5; print(f"bump to 66: {bump:+.2f} {bump/E:+.1%}")
for pb in (0.15,0.22):
  pbump=0.03; pc=1-pb-pbump
  for B in (54.48,56.0):
    ev=pc*close+pb*(E-B+E*REB*tb)+pbump*bump
    print(f"P(break|SR)={pb:.0%} B={B}: EV {ev:+.2f}/sh {ev/E:+.1%}")
