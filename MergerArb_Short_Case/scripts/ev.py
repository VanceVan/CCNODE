import json
rows=json.load(open('calc_out.json'))
REB=0.0421-0.003   # short rebate = T-bill less assumed 30bp GC borrow fee (UNVERIFIED borrow)
FEE=0.005          # hedged pair net carry cost p.a. (assumption)
print(f"{'deal':24}{'Pcap':>6}{'myP':>6}{'EDGEc':>7}{'close_PnL':>10}{'brk_PnL':>9}{'EV':>7}{'EV_ann':>8}{'cost_wrong_ann':>15}")
for x in rows:
    pm=min(x['P']['m|u|alt'],1.0); my=x['myP']; t=x['tm']
    if x['ty']=='cash':
        close=-x['gs']+REB*t; brk=-x['dn']+REB*t/2
    else:
        close=-x['gs']-FEE*t; brk=-x['dn']-FEE*t/2
    ev=my*close+(1-my)*brk
    cost_wrong=-close/t
    print(f"{x['n']:24}{pm*100:5.0f}%{my*100:5.0f}%{(pm-my)*100:7.0f}{close*100:9.2f}%{brk*100:8.1f}%{ev*100:6.2f}%{ev/t*100:7.2f}%{cost_wrong*100:13.2f}%")
