# Reconcile a probability-weighted value of BILL with the market price.
# Price = [Pb*B*df(tb) + Pbump*Bump*df(0.25) + (1-Pb-Pbump)*D*df(tc)], df at required return h.
P0=61.94; D=63.25; RF=0.0421
def df(h,t): return (1+h)**-t
def implied_pbreak(tc,B,h,pbump=0.05,bump=66.6,tb=None):
    tb=tc if tb is None else tb
    # solve P0 = pb*B*df(tb) + pbump*bump*df(.25) + (1-pb-pbump)*D*df(tc)
    a=D*df(h,tc); return (pbump*bump*df(h,.25)+(1-pbump)*a-P0)/(a-B*df(h,tb))
print("Market-implied P(break), bump 5% at ~$66.60 (blended $66/$73), break price $52.50")
print(f"{'close in':>9s} " + " ".join(f"h={h:.2%}" for h in (RF,RF+0.02,RF+0.04)))
for tc in (0.35,0.45,0.60,0.80,1.00):
    print(f"{tc:7.2f}y  " + " ".join(f"{implied_pbreak(tc,52.50,h):8.1%}" for h in (RF,RF+0.02,RF+0.04)))
print("\nSame, no bump probability:")
for tc in (0.35,0.45,0.60,0.80,1.00):
    print(f"{tc:7.2f}y  " + " ".join(f"{implied_pbreak(tc,52.50,h,pbump=0):8.1%}" for h in (RF,RF+0.02,RF+0.04)))
# Price of a delay: value today of closing at tc vs tc+dt, holding P(break) fixed
print("\nPrice impact of a timeline extension (P(break)=13.5%, bump 5%, h = rf+2%):")
def price(tc,pb,h=RF+0.02,B=52.50,pbump=0.05,bump=66.6):
    return pb*B*df(h,tc)+pbump*bump*df(h,.25)+(1-pb-pbump)*D*df(h,tc)
base=price(0.45,0.135)
for dt,lab in ((0.25,"+3m (licence stragglers)"),(0.5,"+6m (second request, cleared)"),(0.75,"+9m (SR + consent)")):
    print(f"  {lab:32s} ${price(0.45+dt,0.135):.2f}  ({price(0.45+dt,0.135)-base:+.2f} vs ${base:.2f})")
print("  2nd request: delay +0.5y AND P(break) 13.5%->25%, h -> rf+4%:",
      f"${price(0.95,0.25,h=RF+0.04):.2f}")
