import sys, json
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.blocks=[]; s.fmt=[]; s.cur=None; s.lists=[]; s.table=None; s.row=None; s.cell=None
        s.inbody=False; s.divcls=[]
    def runs(s):
        return s.cell['runs'] if s.cell is not None else (s.cur['runs'] if s.cur is not None else None)
    def newblock(s,kind,**kw):
        s.cur=dict(kind=kind,runs=[],**kw); s.blocks.append(s.cur)
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='body': s.inbody=True; return
        if not s.inbody: return
        if t in('b','strong'): s.fmt.append('b')
        elif t in('i','em'): s.fmt.append('i')
        elif t=='h1': s.newblock('title')
        elif t=='h2': s.newblock('h2')
        elif t=='h3': s.newblock('h3')
        elif t=='div':
            c=a.get('class',''); s.divcls.append(c)
            if c in('sub','src'): s.newblock(c)
        elif t=='p':
            box='box' in s.divcls
            s.newblock('box' if box else ('tag' if a.get('class')=='tag' else 'p'))
        elif t in('ul','ol'):
            if s.lists and s.cur is not None and s.cur['kind']=='li': pass
            s.lists.append(t)
        elif t=='li':
            s.newblock('li',level=len(s.lists)-1,ordered=(s.lists[-1]=='ol'),first_ol=False)
        elif t=='table': s.table=dict(kind='table',rows=[]); s.blocks.append(s.table); s.cur=None
        elif t=='tr': s.row=dict(hl=a.get('class')=='hl',cells=[]); s.table['rows'].append(s.row)
        elif t in('td','th'): s.cell=dict(th=t=='th',right='n' in (a.get('class') or ''),runs=[],colspan=int(a.get('colspan',1)),rowspan=int(a.get('rowspan',1))); s.row['cells'].append(s.cell)
        elif t=='br':
            r=s.runs()
            if r is not None: r.append(dict(t='\n',b=False,i=False))
    def handle_endtag(s,t):
        if not s.inbody: return
        if t in('b','strong','i','em') and s.fmt: s.fmt.pop()
        elif t in('ul','ol'): s.lists.pop(); s.cur=None
        elif t in('td','th'): s.cell=None
        elif t=='table': s.table=None
        elif t=='div' and s.divcls: s.divcls.pop(); s.cur=None
        elif t in('p','h1','h2','h3','li'): s.cur=None
    def handle_data(s,d):
        if not s.inbody: return
        r=s.runs()
        if r is None:
            if d.strip()=='' : return
            # text directly after nested list inside li: continue in new paragraph
            s.newblock('p'); r=s.cur['runs']
        import re
        d=re.sub(r'\s+',' ',d)
        if not r: d=d.lstrip()
        if d: r.append(dict(t=d,b='b' in s.fmt,i='i' in s.fmt))
p=P(); p.feed(open(sys.argv[1]).read())
# trim whitespace
for b in p.blocks:
    if 'runs' in b and b['runs']:
        b['runs'][0]['t']=b['runs'][0]['t'].lstrip(); b['runs'][-1]['t']=b['runs'][-1]['t'].rstrip()
json.dump([b for b in p.blocks if b.get('kind')=='table' or b['runs']],open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(len(p.blocks))
