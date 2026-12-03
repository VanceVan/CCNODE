import json,glob,datetime,sys
def load(t):
    d=json.load(open(f'../data/{t}.json'))['chart']['result']
    if not d: return None
    d=d[0]; ts=d['timestamp']; q=d['indicators']['quote'][0]
    rows=[(datetime.datetime.fromtimestamp(x,datetime.UTC).date(),q['open'][i],q['close'][i],q['volume'][i]) for i,x in enumerate(ts)]
    divs=d.get('events',{}).get('dividends',{})
    dv=sorted((datetime.datetime.fromtimestamp(int(k),datetime.UTC).date(),v['amount']) for k,v in divs.items())
    return rows,dv,d['meta']
if __name__=='__main__':
    for f in sorted(glob.glob('../data/*.json')):
        t=f[5:-5]
        try:
            r=load(t)
        except Exception as e:
            print(t,'ERR',e); continue
        if not r: print(t,'none');continue
        rows,dv,m=r
        last=rows[-1]
        print(f"{t:6} last={last[0]} open={last[1]} cur={m.get('regularMarketPrice')} n={len(rows)} first={rows[0][0]} divs_last4={[ (str(a),round(b,3)) for a,b in dv[-4:]]}")
