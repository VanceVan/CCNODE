# Stage 3-5 arithmetic. Prices = Yahoo daily OPEN, 3 Dec 2026.
import json
R=0.05          # instructed carry rate
TBILL=0.0421    # 13w T-bill (^IRX) 3 Dec 2026
HEDGE_R=0.005   # hedged stock pair: net carry ~ borrow fee only (assumption)
# name, type, C, cash, ratio, A(open), Bunaff (deal-currency), haircut, t_guided, t_mine, myP, note
deals=[
 ('PERI/Affle','cash',11.20,11.70,0,0, 8.70,0.10,0.24,0.33,0.90,'unaff 10/30/26'),
 ('LITE/MRVL','stock',597.29,0,4.5,156.22, 913.95/251.65*156.22,0.10,1.40,1.75,0.75,'rel. unaff 10/28/26'),
 ('TRMK/HWC','stock',42.77,0,0.7463,58.14, 45.56/72.38*58.14,0.05,0.30,0.40,0.96,'rel. unaff 11/11/26'),
 ('BILL/TPG+Corpay','cash',61.94,63.25,0,0, 54.48,0.10,0.55,0.70,0.89,'unaff 11/13/26 (alt 48.28 VWAP-implied, 45.69 10/19)'),
 ('BILL alt B=48.28','cash',61.94,63.25,0,0, 48.28,0.10,0.55,0.70,0.89,'VWAP-implied unaff'),
 ('EROK/TPL','stock',22.74,0,0.0831,269.38, 19.70/267.44*269.38,0.05,0.40,0.40,0.97,'rel. unaff 11/20/26'),
 ('ZS/CRWD','stock',289.30,0,1.135,260.75, 194.82/229.44*260.75,0.10,0.95,1.10,0.84,'rel. unaff 11/20/26'),
 ('LNTH/Curium (CVR=0)','cash',101.80,102.50,0,0, 94.47,0.10,0.57,0.75,0.80,'unaff 5/21/26'),
 ('LNTH/Curium (CVR=$2)','cash',101.80,104.50,0,0, 94.47,0.10,0.57,0.75,0.80,'CVR PV assumption'),
 ('LNTH/Curium (CVR=$4)','cash',101.80,106.50,0,0, 94.47,0.10,0.57,0.75,0.80,'CVR PV high case'),
 ('BRZE/CRM','cash',46.55,47.50,0,0, 30.04,0.05,0.50,0.55,0.90,'unaff 10/19/26'),
 ('VRNS/Proofpoint','cash',49.36,49.75,0,0, 32.71,0.05,0.40,0.45,0.92,'unaff 6/22/26'),
 ('RXO/CHRW','stock',29.02,17.25,0.0856,143.87, 23.38,0.05,0.45,0.55,0.92,'unaff 10/2/26 (cash+stock)'),
 ('LCII/PATK','stock',102.60,0,1.2440,84.19, 100.12/93.18*84.19,0.05,0.50,0.85,0.75,'rel. unaff 6/29/26; Monomoy bid'),
 ('CART/DASH','cash',56.90,65.00,0,0, 51.68,0.10,1.20,1.40,0.65,'unaff 10/22/26'),
 ('OGN/Sun','cash',13.94,14.00,0,0, 8.60,0.10,0.25,0.35,0.93,'unaff 4/23/26 (pre-leak)'),
]
def pimp(C,D,B,t,r): return (C*(1+r)**t - B)/(D-B)
rows=[]
for n,ty,C,cash,ratio,A,Bu,h,tg,tm,myP,note in deals:
    D=cash+ratio*A; Bh=Bu*(1-h)
    gs=D/C-1; ann_g=(D/C)**(1/tg)-1; ann_m=(D/C)**(1/tm)-1
    dn=Bu/C-1; dnh=Bh/C-1
    pe=(D-C)/(D-Bu); peh=(D-C)/(D-Bh)
    ralt = TBILL if ty=='cash' else HEDGE_R
    P={}
    for lab,t in (('g',tg),('m',tm)):
        for bl,B in (('u',Bu),('h',Bh)):
            P[(lab,bl,'5')]=pimp(C,D,B,t,R); P[(lab,bl,'alt')]=pimp(C,D,B,t,ralt)
    pmid=P[('m','u','alt')]
    edge=pmid-myP
    rows.append(dict(n=n,ty=ty,C=C,D=D,Bu=Bu,Bh=Bh,gs=gs,ann_g=ann_g,ann_m=ann_m,dn=dn,dnh=dnh,pe=pe,peh=peh,P=P,myP=myP,edge=edge,tg=tg,tm=tm,note=note))
print(f"{'deal':24}{'C':>8}{'D':>8}{'B':>8}{'gross':>7}{'ann_g':>7}{'ann_m':>7}{'dn':>7}{'dn_h':>7}{'BEbrk':>7}"
      f"{'Pg5u':>7}{'Pg5h':>7}{'Pm5u':>7}{'Pm5h':>7}{'Pmalt':>7}{'myP':>6}{'EDGE':>7}")
for x in sorted(rows,key=lambda z:-z['edge']):
    P=x['P']
    print(f"{x['n']:24}{x['C']:8.2f}{x['D']:8.2f}{x['Bu']:8.2f}{x['gs']*100:6.2f}%{x['ann_g']*100:6.1f}%{x['ann_m']*100:6.1f}%{x['dn']*100:6.1f}%{x['dnh']*100:6.1f}%{x['pe']*100:6.1f}%"
          f"{P[('g','u','5')]*100:6.0f}%{P[('g','h','5')]*100:6.0f}%{P[('m','u','5')]*100:6.0f}%{P[('m','h','5')]*100:6.0f}%{P[('m','u','alt')]*100:6.0f}%{x['myP']*100:5.0f}%{x['edge']*100:6.0f}")
json.dump([{k:(v if k!='P' else {'|'.join(kk):vv for kk,vv in v.items()}) for k,v in r.items()} for r in rows],open('calc_out.json','w'),indent=1)
