# BILL outcome tree v6 (memo numbers). Changes vs tree5:
#  - One overbid case: 3% at $72 (pre-deal anchors: TD Cowen PT $76 and "$74 reasonable take-private"; Susquehanna $73;
#    May-27 $65 calls ~0.05/0.50 cap P(>$65) near 0.275/(72-65) = 4%).
#  - Break price $53 (scripts/break_value.py: weighted comps $53.27 with activists engaged).
#  - Second-request repricing decomposed into time, break probability and risk premium.
E=62.06; D=63.25; RF=0.0421; REB=0.0363; B=53.00; OB=72.0; T_OB=0.25
P=dict(ob=0.03, vote=0.005, mae=0.010, sr=0.30, clean=(0.03,0.22,0.40,0.31,0.04), srs=(0.45,0.33,0.22))
def leaves(v):
    L=[("Overbid at $72",v['ob'],T_OB,OB)]; rest=1-v['ob']
    L.append(("Vote fails",rest*v['vote'],0.21,B)); rest*=1-v['vote']
    L.append(("Financing walk / MAE",rest*v['mae'],0.50,B)); rest*=1-v['mae']
    clean=rest*(1-v['sr']); sr=rest*v['sr']; c=v['clean']
    for (n,t),p in zip([("Clean; by end-Mar",0.32),("Clean; Apr",0.40),("Clean; May-Jun",0.52),("Clean; Jul-Sep",0.72)],c[:4]):
        L.append((n,clean*p,t,D))
    L.append(("Clean HSR; licence failure",clean*c[4],0.60,B))
    s=v['srs']
    L+= [("SR -> cleared",sr*s[0],0.85,D),("SR -> consent",sr*s[1],0.92,D),("SR -> challenged / walk",sr*s[2],0.85,B)]
    return L
def stats(v,h=RF,show=False):
    L=leaves(v); pb=sum(p for _,p,_,x in L if x==B); ev=sum(p*((E-x)+E*REB*t) for _,p,t,x in L)
    fair=sum(p*x/(1+h)**t for _,p,t,x in L)
    if show:
        for n,p,t,x in L: print(f"  {n:30s} {p:6.1%} t={t:.2f} ${x:6.2f} short P&L {(E-x)+E*REB*t:+6.2f}")
    return pb,ev,fair,L
pb,ev,fair,L=stats(P,show=True)
print(f"P(break) {pb:.1%}  hold EV {ev:+.2f} ({ev/E:+.2%})  fair ${fair:.2f} (rf)  ${stats(P,h=RF+0.02)[2]:.2f} (rf+2%)")
grp=lambda f:sum(p for n,p,_,_ in L if f(n))
print(f"  groups: clean Mar-Jun {grp(lambda n:n.startswith('Clean;') and 'Jul' not in n):.1%}, clean Jul-Sep {grp(lambda n:'Jul' in n):.1%}, "
      f"SR survives {grp(lambda n:n in('SR -> cleared','SR -> consent')):.1%}, breaks: SR {grp(lambda n:'challenged' in n):.1%}, licence {grp(lambda n:'licence' in n):.1%}, other {grp(lambda n:n in('Vote fails','Financing walk / MAE')):.1%}")
for lab,kw in (("Low (SR 20%, brk|SR 15%, lic 2%)",dict(sr=0.20,srs=(0.49,0.36,0.15),clean=(0.03,0.23,0.41,0.31,0.02))),
               ("High (SR 40%, brk|SR 30%, lic 5%)",dict(sr=0.40,srs=(0.41,0.29,0.30),clean=(0.03,0.22,0.40,0.30,0.05))),
               ("SR at HSR model 19.6%",dict(sr=0.196))):
    v=dict(P); v.update(kw); a,b_,c,_=stats(v); print(f"  {lab:36s} P(break) {a:5.1%} EV {b_/E:+.2%} fair ${c:.2f}")
for ch in (0.10,0.15,0.22):
    v=dict(P); v.update(sr=0.196,srs=((1-ch)*0.58,(1-ch)*0.42,ch)); print(f"  SR 19.6%, brk|SR {ch:.0%}: P(break) {stats(v)[0]:.1%}")

# Market-implied break probability (overbid valued at 3% x $72, as above)
df=lambda t,h=RF:(1+h)**-t
for tc in (0.45,0.52):
    a=D*df(tc); ob=P['ob']*OB*df(T_OB); p=(ob+(1-P['ob'])*a-E)/((1-P['ob'])*(a-B*df(tc))); print(f"  market-implied P(break), close {tc}y: {max(p,0):.1%}")

# Second request: repricing decomposition and payoff (event ~21 Jan, 0.13y)
T_EV=0.13; carry=E*REB*T_EV; T_SR=0.85
p_time=D*df(T_SR)                                      # time only: close moves to ~Oct 2027
p_brk=((1-0.08)*D+0.08*B)*df(T_SR)                     # + market prices 8% break
p_prem=((1-0.08)*D+0.08*B)*df(T_SR,RF+0.03)            # + arbs demand rf+3% on a second-request deal
print(f"\nSR repricing: time only ${p_time:.2f} | +8% break ${p_brk:.2f} | +risk premium ${p_prem:.2f}")
for lab,px in (("study target avg -2.6%",E*(1-0.0257)),("study near-certain -5.3%",E*(1-0.0533)),("SMTI -5.4%",E*(1-0.054)),("model 8%+prem",p_prem),
               ("model 12%+prem",((1-0.12)*D+0.12*B)*df(T_SR,RF+0.03)),("model 20%+prem",((1-0.20)*D+0.20*B)*df(T_SR,RF+0.03))):
    g=E-px+carry; print(f"  {lab:18s} ${px:6.2f} spread {D/px-1:5.1%} gain {g:+.2f} ({g/E:+.1%}; Reg T {g/(E/2):+.1%})")
px_clean=D*df(0.40)+P['ob']*(OB-D)*df(T_OB); dn=E-px_clean+carry
up=E-E*(1-0.054)+carry
for ps in (0.196,0.30): print(f"  event EV at P(SR) {ps:.1%}: {ps*up+(1-ps)*dn:+.2f}/sh  (clean cover ${px_clean:.2f}: {dn:+.2f})")
print(f"  P(SR) x SR gain at 30%: {0.30*up:.2f}")
# hold after SR
c=0.22; ef=(1-c)*D+c*B; be=ef/(1+REB*0.73)
print(f"  hold-after-SR break-even price ${be:.2f} (spread {D/be-1:.1%}); from SMTI-like ${E*(1-0.054):.2f}: {E*(1-0.054)-ef+E*(1-0.054)*REB*0.73:+.2f}")
print(f"  hold from today through resolution given SR: {E-ef+E*REB*0.86:+.2f}")
# payoff lines
print(f"\nBreak P&L at ${B}: {E-B+E*REB*0.85:+.2f} (t .85), {E-B+E*REB*0.6:+.2f} (t .6); overbid {E-OB+E*REB*T_OB:+.2f}")
print(f"Carry: deal annualised to 0.52y {((D/E)**(1/0.52)-1):.2%}; rebate {REB:.2%}; T-bill {RF:.2%}; benchmark {REB+0.0025:.2%}")
