# BILL standalone ("break") value from comps, assuming the activists (Starboard ~11.8%, Elliott) stay engaged.
# Peer prices 3 Dec 2026 (research pack item 12; data/prices_5y). BILL inputs: FY27 guidance rolled to NTM (Part 1, A7).
import json, datetime as dt, statistics as st
SH=94.9; NETCASH=82.0                      # m shares (= $6.0bn / $63.25); $m net cash (2030 converts treated as debt)
REV=1492.0; EBITDA=531.0; EPS=4.19         # NTM revenue, adj. EBITDA, non-GAAP EPS
FLOAT=150.0; FLOAT_MULT=5.5; TAX=0.23      # interest on customer funds ($m/yr, ASSUMED), its multiple, tax rate
CORE_EBITDA=EBITDA-FLOAT; FLOAT_VAL=FLOAT*FLOAT_MULT
float_ps=FLOAT_VAL/SH; nc_ps=NETCASH/SH

# 1. EV/NTM EBITDA (peer multiples computed 2 Dec 2026: median 10.9x, growth-regressed 11.3x at BILL's 12.5% growth)
evm={m:(CORE_EBITDA*m+FLOAT_VAL+NETCASH)/SH for m in (10.9,11.3)}
# 2. P/E, NTM, 3 Dec prices (pack item 12); NTM = calendarised FY blend. Marqeta (0.50 EPS) and Paymentus (30.8x) excluded as outliers.
pe={'CPAY':463.55/31.84,'RELY':23.31/1.65,'FLYW':23.29/1.34,'BL':26.39/2.73,'INTU (ex-SBC basis)':9.9}
pe_med=st.median(pe.values())
core_eps=EPS-FLOAT*(1-TAX)/SH                 # strip float income, value it separately at 5.5x pre-tax
pe_val=core_eps*pe_med+float_ps
# 3. Undisturbed price (13 Nov, already reflects activist engagement and sale talk) rolled forward with peers to 3 Dec
def series(t):
    r=json.load(open(f'data/prices_5y/{t}.json'))['chart']['result'][0]
    return {dt.datetime.fromtimestamp(a,dt.timezone.utc).date():b for a,b in zip(r['timestamp'],r['indicators']['quote'][0]['close']) if b}
def ret(t,a=dt.date(2026,11,13),b=dt.date(2026,12,3)):
    s=series(t); k=sorted(s); pa=s[[x for x in k if x<=a][-1]]; pb=s[[x for x in k if x<=b][-1]]; return pb/pa-1
peers=['CPAY','PAY','FLYW','BL','MQ','RELY','INTU']; r={t:ret(t) for t in peers}; r_igv=ret('IGV')
med=st.median(r.values()); ew=sum(r.values())/len(r)
roll=[54.48*(1+x) for x in (med,ew,r_igv)]
print("Peer moves 13 Nov -> 3 Dec:", ", ".join(f"{t} {x:+.1%}" for t,x in r.items()), f"| median {med:+.1%}, equal-wt {ew:+.1%}, IGV {r_igv:+.1%}")

methods=[("EV/NTM EBITDA: core at 10.9-11.3x, float at 5.5x",(evm[10.9],evm[11.3]),0.50),
         (f"NTM P/E: peer median {pe_med:.1f}x on core EPS ${core_eps:.2f}, float at 5.5x",(pe_val,pe_val),0.20),
         ("Undisturbed $54.48 rolled forward with peers / IGV",(min(roll),max(roll)),0.30)]
for n,(lo,hi),w in methods: print(f"  {w:4.0%}  ${lo:5.2f}-{hi:5.2f}  {n}")
mid=sum((lo+hi)/2*w for _,(lo,hi),w in methods)
print(f"Weighted comps value (activists engaged): ${mid:.2f}")
print(f"P/E peers: "+", ".join(f"{k} {v:.1f}x" for k,v in pe.items()))

# Valuation drivers
print("\nDrivers (per share):")
print(f"  Float income ${FLOAT:.0f}m at 5.5x = ${float_ps:.2f}; at the core multiple it would be ${FLOAT*10.9/SH:.2f}  -> rate-sensitivity haircut ${FLOAT*(10.9-5.5)/SH:.2f}")
bal=FLOAT/0.04; print(f"  Each 100 bp of rate cuts: ~${bal*0.01:.0f}m less float income -> -${bal*0.01*FLOAT_MULT/SH:.2f}/sh")
print(f"  Each 1.0x turn of core EBITDA multiple: ${CORE_EBITDA/SH:.2f}/sh")
print(f"  SBC ~$185m = {185/REV:.0%} of NTM revenue: deducting it from EBITDA at 10.9x = -${185*10.9/SH:.2f}/sh")
print(f"  EBITDA margin {EBITDA/REV:.1%}; NTM EV/revenue at $54.48 = {(54.48*SH-NETCASH)/REV:.2f}x")
print("  Net cash only $82m after the $1.4bn 2030 converts: little room for a debt-free buyback; activist levers are cost/SBC cuts and a re-run sale")
print(f"\nBreak price used: $53.00 (weighted ${mid:.2f}, rounded; activists engaged). Range $50.7-55.1. Without activists: ~$50 (P/E method, no catalyst).")
