# BILL short: full outcome tree, hold-to-resolution and 10-week event version
E=61.94; D=63.25; RF=0.0421; FEE=0.003
import itertools
def reb(fee=FEE): return RF-fee

def leaves(Bk=55.24):
    L=[]  # (name, prob, t_years, exit_price, kind)
    # 1) Bump / topping bid before the vote (~0.25y)
    L.append(("Bump to $66 (vote pressure)",0.04,0.25,66.00,"bump"))
    L.append(("Topping bid / bump to $73",  0.01,0.25,73.00,"bump"))
    rest=0.95
    # 2) Vote fails (~mid-Feb)
    L.append(("Vote fails",rest*0.01,0.21,Bk,"break")); rest*=0.99
    # 3) MAE / financing / litigation / other (spread over the life)
    L.append(("MAE / financing / other",rest*0.015,0.50,Bk,"break")); rest*=0.985
    # 4) Antitrust
    clean=rest*0.65; sr=rest*0.35
    #   4a) no second request -> licensing (MTL) sets the close date
    L.append(("HSR clean; licences by end-Mar",    clean*0.05,0.32,D,"close"))
    L.append(("HSR clean; licences by end-Apr",    clean*0.40,0.41,D,"close"))
    L.append(("HSR clean; 180-day fix, late May",  clean*0.25,0.47,D,"close"))
    L.append(("HSR clean; licence stragglers Jul-Aug",clean*0.285,0.67,D,"close"))
    L.append(("HSR clean; licence/foreign failure",clean*0.015,0.60,Bk,"break"))
    #   4b) second request
    L.append(("2nd request -> cleared, Oct-Nov 27",sr*0.58,0.92,D,"close"))
    L.append(("2nd request -> consent order, ~Jan 28",sr*0.30,1.10,D,"close"))
    L.append(("2nd request -> challenged / abandoned",sr*0.12,0.75,Bk,"break"))
    return L

def pnl(t,px,fee=FEE):  # per share, short, hold to resolution
    return (E-px)+E*reb(fee)*t

def summary(Bk=55.24,fee=FEE,show=False):
    L=leaves(Bk); tot=sum(p for _,p,*_ in L); assert abs(tot-1)<1e-9,tot
    ev=0; evt=0; plos=0; fair=0
    rows=[]
    for n,p,t,px,k in L:
        x=pnl(t,px,fee); ev+=p*x; evt+=p*t
        if x<0: plos+=p
        fair+=p*px/(1+RF)**t
        cap=0.5*E; onc=(x+cap*RF*t)/cap; exc=onc-RF*t
        rows.append((n,p,t,px,x,x/E,exc))
    if show:
        print(f"{'outcome':42s} {'prob':>6s} {'yrs':>5s} {'exit$':>6s} {'P&L/sh':>7s} {'%notl':>7s} {'excess on RegT cap':>8s}")
        for n,p,t,px,x,pc,exc in rows:
            print(f"{n:42s} {p:6.1%} {t:5.2f} {px:6.2f} {x:+7.2f} {pc:+7.1%} {exc:+8.1%}")
    return ev, evt, plos, fair, rows

ev,evt,plos,fair,rows=summary(show=True)
print(f"\nP(close) {sum(r[1] for r in rows if r[3]==D):.1%}  P(break) {sum(r[1] for r in rows if r[3]==55.24):.1%}  P(bump) 5.0%")
print(f"EV per share {ev:+.2f} = {ev/E:+.2%} of notional; expected holding {evt:.2f}y; P(loss) {plos:.1%}")
print(f"Fair value of BILL (prob-weighted, PV at T-bill): ${fair:.2f} vs price ${E} -> overpriced by {(E-fair)/E:.2%}")
cap=0.5*E; print(f"On Reg T capital: EV excess over T-bills {ev/cap:+.2%} over ~{evt:.2f}y")
for Bk in (54.48,56.0,48.28):
    ev2,_,_,f2,_=summary(Bk); print(f"  break price {Bk}: EV {ev2/E:+.2%}, fair value ${f2:.2f}")
print("\nBorrow-fee sensitivity (hold to resolution):")
for fee in (0.003,0.01,0.02,0.03):
    ev2,*_=summary(fee=fee); be=(D-E)/(E*reb(fee)) if reb(fee)>0 else float('nan')
    print(f"  fee {fee:.1%}: rebate {reb(fee):.2%}, EV {ev2/E:+.2%}, carry break-even close after {be:.2f}y")
# Contribution: value creators vs killers
cr=sum(r[1]*r[4] for r in rows if r[4]>0); kl=sum(r[1]*r[4] for r in rows if r[4]<0)
print(f"\nValue creators {cr/E:+.2%}  value killers {kl/E:+.2%}")
for lab,cond in (("early closes (<=0.47y)",lambda r:r[3]==D and r[2]<=0.47),("bumps",lambda r:r[3]>D),("breaks",lambda r:r[3]==55.24),("late closes",lambda r:r[3]==D and r[2]>0.47)):
    s=[r for r in rows if cond(r)]; print(f"  {lab:24s} prob {sum(r[1] for r in s):5.1%}  EV contribution {sum(r[1]*r[4] for r in s)/E:+.2%}")
