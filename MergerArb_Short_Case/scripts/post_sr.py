# Return to the BILL short conditional on an HSR second request (SR).
# Two pieces: (1) the repricing when the SR is announced (~19-21 Jan 2027); (2) the forward EV of holding from the
# post-SR price to resolution (~Oct 2027). The unconditional P(break) already includes the SR path; this isolates the
# P&L the SR itself creates before anything breaks.
E=62.06; D=63.25; B=52.50; RF=0.0421; REB=0.0363
REGT=0.5*E                      # Reg T: 150% of short value, i.e. 50% own equity
T_EV=0.13                       # today -> ~21 Jan 2027
T_FWD=0.73                      # ~21 Jan -> ~15 Oct 2027 (DAMITT 9.2-12.3 months from announcement)
carry_ev=E*REB*T_EV

def post_sr_price_model(pb, h=RF+0.03, t=0.85):   # market's own repricing: break prob pb, required return h
    return ((1-pb)*D+pb*B)/(1+h)**t

# Calibration of the post-SR price, three independent ways
cal=[
 ("Fidrmuc et al. 2018, Table 2: target CAR(-10,+1) -2.57% (n=61)", E*(1-0.0257)),
 ("Fidrmuc et al. 2018: target, high expected completion -5.33% (n=21)", E*(1-0.0533)),
 ("SMTI precedent: spread $0.13 -> $1.98 on a ~$34.4 deal (-5.4%)", E*(1-0.054)),
 ("Model: market prices 8% break, rf+3% hurdle", post_sr_price_model(0.08)),
 ("Model: market prices 12% break, rf+3% hurdle", post_sr_price_model(0.12)),
 ("Model: market prices 20% break (PEN-like wide spread)", post_sr_price_model(0.20)),
]
print(f"Short at ${E}; Reg T capital ${REGT:.2f}/sh; rebate to SR news ${carry_ev:.2f}/sh\n")
print(f"{'Post-SR repricing case':62s} {'Price':>7s} {'Spread':>7s} {'Gain/sh':>8s} {'%notl':>6s} {'%RegT':>6s} {'ann.RegT':>8s}")
for lab,p in cal:
    g=E-p+carry_ev
    print(f"{lab:62s} ${p:6.2f} {D/p-1:6.1%} {g:+8.2f} {g/E:+6.1%} {g/REGT:+6.1%} {(1+g/REGT)**(1/T_EV)-1:+8.0%}")

print("\nForward EV of HOLDING after the SR (from post-SR price to resolution, ~0.73y), per share:")
print(f"{'Post-SR price':>14s} | " + " | ".join(f"P(brk|SR) {c:.0%}" for c in (0.15,0.22,0.30)))
for lab,p in cal:
    row=[]
    for c in (0.15,0.22,0.30):
        ef=(1-c)*D+c*B; row.append(p-ef+p*REB*T_FWD)
    print(f"  ${p:6.2f} ({D/p-1:4.1%}) | " + " | ".join(f"{x:+15.2f}" for x in row))
print("Break-even post-SR price (hold only if the stock trades ABOVE this, i.e. spread narrower):")
for c in (0.15,0.22,0.30):
    ef=(1-c)*D+c*B; be=ef/(1+REB*T_FWD); print(f"  P(brk|SR) {c:.0%}: ${be:.2f} (spread {D/be-1:.1%})")

print("\nConditional on SR, total from today if held to resolution (no interim exit):")
for c in (0.15,0.22,0.30):
    ef=(1-c)*D+c*B; g=E-ef+E*REB*(T_EV+T_FWD); print(f"  P(brk|SR) {c:.0%}: {g:+.2f}/sh ({g/E:+.1%} notional, {g/REGT:+.1%} Reg T) over ~{T_EV+T_FWD:.2f}y")

print("\nHow much of the unconditional event-trade EV comes from the SR channel:")
gain_mid=E-E*(1-0.054)+carry_ev; clean=-0.02+0.03
for lab,ps in (("ML 19.6%",0.196),("Mechanics 30%",0.30)):
    print(f"  {lab}: P(SR) x gain = {ps:.1%} x ${gain_mid:.2f} = ${ps*gain_mid:.2f}/sh;  clean path ~${clean:.2f}")
