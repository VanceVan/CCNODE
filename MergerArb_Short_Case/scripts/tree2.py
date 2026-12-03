exec(open('tree.py').read().split("ev,evt,plos,fair,rows=summary(show=True)")[0])
E=61.94
print("Fair value of BILL incl. the deal (prob-weighted, PV at T-bill) and short EV, by break price:")
for Bk in (55.24,54.0,52.5,50.0,47.0,43.0):
    ev,evt,plos,fair,rows=summary(Bk)
    print(f"  break ${Bk:5.2f}: fair value ${fair:5.2f} ({(fair-E)/E:+.2%} vs price)  short EV hold-to-resolution {ev/E:+.2%}")
# event trade with SR repricing using the new break price
D=63.25;REB=0.0391;carry=E*REB*0.21
print("\n10-week event trade EV by break price (SR reprice: mkt P 84-92%, arb hurdle 5-8%, 0.75y):")
for Bk in (55.24,52.5,47.0):
    out=[]
    for P,h in ((0.92,0.05),(0.88,0.06),(0.84,0.08)):
        sr=(P*D+(1-P)*Bk)/(1+h)**0.75
        Ps=[(0.04,66.0),(0.01,73.0),(0.95*0.01,Bk),(0.95*0.99*0.35,sr),(0.95*0.99*0.65,62.29)]
        out.append(sum(p*((E-px)+carry) for p,px in Ps)/E)
    print(f"  break ${Bk:5.2f}: EV {min(out):+.2%} to {max(out):+.2%}  (SR reprice price range ${(0.92*D+0.08*Bk)/1.05**0.75:.2f}-${(0.84*D+0.16*Bk)/1.08**0.75:.2f})")
