import sys,datetime
from summ import load
def ser(t):
    rows,dv,m=load(t); return {r[0]:r for r in rows}
pairs=[('PERI',None,0,11.70,'2026-10-20'),('LITE','MRVL',4.5,0,'2026-10-20'),('SHLS','ARRY',1.6931,0,'2026-10-25'),
('TRMK','HWC',0.7463,0,'2026-11-01'),('BILL',None,0,63.25,'2026-11-05'),('EROK','TPL',0.0831,0,'2026-11-12'),('ZS','CRWD',1.135,0,'2026-11-10')]
for tgt,acq,r,cash,start in pairs:
    T=ser(tgt); A=ser(acq) if acq else None
    print('=====',tgt,acq)
    for d in sorted(T):
        if str(d)<start: continue
        c=T[d][2]; o=T[d][1]
        if acq:
            a=A.get(d); 
            if not a or a[2] is None: continue
            D=cash+r*a[2]; print(d, f"T={c:.2f} A={a[2]:.2f} D={D:.2f} spread={(D/c-1)*100:+.2f}%")
        else:
            D=cash; print(d, f"T={c:.2f} spread={(D/c-1)*100:+.2f}% vol={T[d][3]}")
