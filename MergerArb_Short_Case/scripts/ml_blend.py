# Reconcile the user's ML model (strategic-buyer setting) with the bottom-up tree (tree4.py).
# ML outputs: P(termination) 1.9%, P(HSR second request) 19.6%, expected close 20 May 2027.
import datetime as dt
exec(open('scripts/tree4.py').read().split('pb,pc,ev,fair,et=stats(V4,show=True)')[0])
TODAY=dt.date(2026,12,4); t_ml=(dt.date(2027,5,20)-TODAY).days/365
print(f"ML close 20 May 2027 = {t_ml:.2f}y from today; {(dt.date(2027,5,20)-dt.date(2026,11,19)).days} days from signing (AvidXchange took 162)")

def scen(label, sr, ch, clean_fail, mae=0.015, vote=0.005, b1=0.03, b2=0.01, ml_timing=False):
    v=dict(V4); v.update(sr=sr, mae=mae, vote=vote, b1=b1, b2=b2)
    rem=1-ch; v['srs']=(rem*0.615, rem*0.385, ch)
    c=list(V4['clean']); scale=(1-clean_fail)/sum(c[:4]); v['clean']=tuple([x*scale for x in c[:4]]+[clean_fail])
    if ml_timing: v['clean']=(0,0,1-clean_fail,0,clean_fail)  # all clean closes in the 0.52y bucket ~ 20 May-Jun
    pb,pc,ev,fair,et=stats(v)
    print(f"{label:46s} P(SR) {sr:4.0%}  P(brk|SR) {ch:4.0%}  -> P(break) {pb:5.1%}  hold EV {ev/E:+.2%}  fair ${fair:.2f}")
    return v
print("\nHold-to-resolution (break price $52.50, rebate 3.63%, price $62.03):")
# ML as given: 1.9% total break with 19.6% SR. Allocate: ~1.0% via SR (=> P(break|SR) ~5%), rest vote/MAE/licence.
scen("A. ML model as given (no bump, closes ~20 May)", 0.196, 0.05, 0.002, mae=0.006, vote=0.002, b1=0.0, b2=0.0, ml_timing=True)
scen("A'. ML model + 4% bump (options-consistent)", 0.196, 0.05, 0.002, mae=0.006, vote=0.002, ml_timing=True)
scen("B. ML prior + deal-specific overlays (blend)", 0.28, 0.20, 0.03)
scen("C. Bottom-up (tree4)", 0.40, 0.22, 0.04)

# 10-week HSR event trade: short now, cover after the HSR outcome (~mid/late Jan 2027, ~0.19y).
h_ev=0.19; carry=E*REB*h_ev
def px_after_sr(pbreak=0.12, t=0.85, h=RF+0.03):   # market reprices: wider break risk, longer timeline, higher hurdle
    return ((1-pbreak)*D + pbreak*B)/(1+h)**t
def px_after_clean(t=0.27, haircut=0.0):  # market today charges no risk premium          # clean HSR: licences + vote remain; small residual discount
    return D/(1+RF)**t - haircut
up=E-px_after_sr()+carry; dn=E-px_after_clean()+carry
print(f"\nEvent trade (exit ~mid/late Jan): if 2nd request, cover ~${px_after_sr():.2f} -> {up:+.2f}/sh; "
      f"if clean, cover ~${px_after_clean():.2f} -> {dn:+.2f}/sh (incl. ${carry:.2f} rebate)")
for lab,p in (("ML model",0.196),("Blend",0.28),("Bottom-up",0.40)):
    ev=p*up+(1-p)*dn; print(f"  {lab:10s} P(SR) {p:4.0%}: EV {ev:+.2f}/sh = {ev/E:+.2%} of notional over ~10 weeks")
be=-dn/(up-dn); print(f"  Break-even P(second request): {be:.1%}" if be>0 else "  Short is carry-positive even if HSR is clean: no break-even needed")
for hc in (0.0,0.25):
    d2=E-px_after_clean(haircut=hc)+carry; print(f"  clean-case cover ${px_after_clean(haircut=hc):.2f} (haircut {hc}): {d2:+.2f}/sh")
