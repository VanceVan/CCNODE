import importlib.util,sys
sys.argv=['x']
spec=importlib.util.spec_from_file_location('tree','tree.py')
# --- triangulated standalone (no-deal, no-activist) value ---
M={'EV/EBITDA comps, float at 5.5x (median..growth-adj)':(54.2,0.40),
   'P/E comps (CPAY, INTU avg)':(55.4,0.25),
   'Relative P/E vs 4-Sep-25 clean date':(54.0,0.15),
   'Market roll-forward of $46.69 (peer median / EW / IGV)':(44.6,0.20)}
v=sum(a*w for a,w in M.values()); print(f"Weighted standalone value: ${v:.2f}")
for k,(a,w) in M.items(): print(f"   {w:4.0%}  ${a:5.2f}  {k}")
# --- DCF cross-check ---
SH=94.9; NET=82.0
def dcf(fcf0,wacc=0.10,g0=0.12,gT=0.03,yrs=10):
    pv=0; f=fcf0
    for y in range(1,yrs+1):
        g=g0+(gT-g0)*(y-1)/(yrs-1); f*=1+g; pv+=f/(1+wacc)**y
    tv=f*(1+gT)/(wacc-gT)/(1+wacc)**yrs
    return (pv+tv+NET)/SH
for lab,f in (('FCF ~$340m (SBC ignored)',340),('FCF less half of SBC',340-92.5),('FCF less full SBC $185m',340-185)):
    print(f"DCF {lab:28s}: WACC 9% ${dcf(f,0.09):5.1f}  10% ${dcf(f,0.10):5.1f}  11% ${dcf(f,0.11):5.1f}")
