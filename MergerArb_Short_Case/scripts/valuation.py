import statistics as st
# ---------------- BILL inputs (FY = Jul-Jun; FY27 guidance from Q1 FY27 release, 5 Nov 2026) ----------------
SH=94.9          # fully diluted shares, m (= $6.0bn / $63.25 deal value)
CASH=1936.0      # cash + ST investments, 30 Jun 2026 ($m), excl. customer funds
DEBT=123.5+1400+330   # 2027 + 2030 converts (OTM, treated as debt) + revolver
NETCASH=CASH-DEBT
REV27=1448.5; OPI27=476.0; EPS27=4.07; SBC27=185.0
DA=40.0          # ASSUMPTION: depreciation + cap. software amortisation in non-GAAP op income
G=0.125          # NTM growth assumption (Q1 FY27 +13%)
ROLL=(1+G)**0.25 # FY27 midpoint (Dec-26/Jan-27) -> NTM midpoint (~Jun-27)
EBITDA=(OPI27+DA)*ROLL; EPS=EPS27*ROLL; REV=REV27*ROLL
FLOAT=150.0      # ASSUMPTION: annual interest on customer funds inside revenue/EBITDA ($m)
print(f"BILL NTM: revenue ${REV:,.0f}m  adj EBITDA ${EBITDA:,.0f}m  EPS ${EPS:.2f}  net cash ${NETCASH:,.0f}m  shares {SH}m")
def px_from_ev(ev): return (ev+NETCASH)/SH
for p in (61.94,63.25,54.48,46.69):
    ev=p*SH-NETCASH; print(f"  at ${p}: EV ${ev:,.0f}m  EV/EBITDA {ev/EBITDA:4.1f}x  EV/Rev {ev/REV:3.1f}x  P/E {p/EPS:4.1f}x")
# ---------------- Peer basket (prices 2 Dec 2026 close) ----------------
# name: (price, shares m, net debt $m, CY26 adj EBITDA $m, growth, flag)
peers={
 'CPAY':(462.97,66.0, 8160, 3175, 0.11,'net debt = ~$11.2bn debt (3rd-party calc, incl. securitisation) - $3.07bn cash; EBITDA = Q3 x4'),
 'PAY': (34.44,125.7, -410,  188.5,0.18,'shares Feb-26; FY26 EBITDA guide'),
 'RELY':(23.34,210.6, -646,  442, 0.20,'shares May-26; net cash Mar-26'),
 'FLYW':(23.59,121.7, -410,  180, 0.22,'debt unknown (set 0); EBITDA = ~$772m RLAS x 23.3% margin'),
 'BL':  (27.08, 58.4,  139,  210, 0.08,'EBITDA = non-GAAP op inc $185m + assumed $25m D&A'),
 'MQ':  (16.94,104.1, -701,  145, 0.06,'shares/EBITDA approximate; 2027 Cash App headwind'),
}
mults={}
print("\nPeer EV/EBITDA (CY26, adj, SBC excluded):")
for k,(p,sh,nd,e,g,f) in peers.items():
    ev=p*sh+nd; mults[k]=ev/e; print(f"  {k:5s} EV ${ev:7,.0f}m  {ev/e:5.1f}x  growth {g:.0%}   [{f}]")
med=st.median(mults.values()); mean=st.mean(mults.values())
# simple growth regression: mult = a + b*growth
xs=[peers[k][4] for k in peers]; ys=[mults[k] for k in peers]
xb,yb=st.mean(xs),st.mean(ys); b=sum((x-xb)*(y-yb) for x,y in zip(xs,ys))/sum((x-xb)**2 for x in xs); a=yb-b*xb
greg=a+b*G
print(f"  median {med:.1f}x  mean {mean:.1f}x  growth-regression at BILL's {G:.1%} growth: {greg:.1f}x (slope {b:.0f}x per 100% growth)")
# ---------------- Method 1: EV/EBITDA ----------------
print("\nMethod 1 - EV/EBITDA comps:")
res={}
for lab,m in (('median',med),('growth-adj',greg),('25th pct',sorted(ys)[1]),('75th pct',sorted(ys)[4])):
    full=px_from_ev(m*EBITDA)
    hair=px_from_ev(m*(EBITDA-FLOAT)+5.5*FLOAT)   # float income valued at 5.5x (rate-sensitive)
    res[lab]=(full,hair); print(f"  {lab:10s} {m:4.1f}x -> ${full:5.2f}   with float at 5.5x -> ${hair:5.2f}")
# ---------------- Method 2: P/E comps ----------------
# INTU: FY27 non-GAAP EPS $23.0 now INCLUDES SBC; ex-SBC est = GAAP $20.24 + FY26 GAAP->non-GAAP gap $7.81 = ~$28.0 (ASSUMPTION)
pe={'CPAY':462.97/28.0,'INTU (ex-SBC est.)':276.53/28.0}
print("\nMethod 2 - P/E comps (adj. EPS, SBC excluded):")
for k,v in pe.items(): print(f"  {k:20s} {v:4.1f}x -> BILL ${v*EPS:5.2f}")
pe_avg=st.mean(pe.values()); print(f"  average {pe_avg:.1f}x -> ${pe_avg*EPS:.2f}")
# ---------------- Method 3: relative P/E vs clean date (4 Sep 2025, before Elliott/Starboard) ----------------
# BILL then: $46.69 on FY26 EPS expectation ~$2.18 (Nov-25 guide midpoint; Aug-25 guide not found -> ASSUMPTION)
# INTU then: $668.29 on FY26 non-GAAP (ex-SBC) guide ~$23.08 ; CPAY then: $319.94 on CY25 adj EPS ~$21.37
b0=46.69/2.18; i0=668.29/23.08; c0=319.94/21.37
rel=b0/st.mean([i0,c0]); now=st.mean([276.53/28.0,462.97/28.0])
print(f"\nMethod 3 - relative P/E: BILL {b0:.1f}x vs peers avg {st.mean([i0,c0]):.1f}x on 4 Sep 25 -> relative {rel:.2f}; peers now {now:.1f}x -> BILL {rel*now:.1f}x -> ${rel*now*EPS:.2f}")
print(f"  (INTU-only ${b0/i0*276.53/28.0*EPS:.2f}; CPAY-only ${b0/c0*462.97/28.0*EPS:.2f})")
# ---------------- Method 4: market roll-forward from clean date ----------------
print("\nMethod 4 - roll forward $46.69 (4 Sep 25) by peer returns to 2 Dec 26 (ignores BILL's own EPS gains):")
for lab,r in (('peer median',-0.070),('peer equal-weight',-0.002),('IGV',-0.060)):
    print(f"  {lab:18s} {r:+.1%} -> ${46.69*(1+r):.2f}")
