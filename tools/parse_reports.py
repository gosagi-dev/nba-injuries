import pdfplumber, glob, json, re, sys, os
from concurrent.futures import ProcessPoolExecutor
COLS=['Game Date','Game Time','Matchup','Team','Player Name','Current Status','Reason']
def parse(f):
    out=[]; date=os.path.basename(f)[:-4]; team=None
    try:
        pdf=pdfplumber.open(f)
    except Exception as e: return date,[]
    bounds=None
    for pg in pdf.pages:
        ws=pg.extract_words(x_tolerance=1.2)
        # header positions
        hdr={}
        for w in ws:
            k=w['text'].replace('Name','').replace('Status','')
            if k in ('Team','Player','Current','Reason','Matchup') and k not in hdr and w['top']<130: hdr[k]=(w['x0'],w['top'])
        if 'Player' in hdr and 'Reason' in hdr:
            bounds=(hdr['Team'][0]-2,hdr['Player'][0]-2,hdr['Current'][0]-2,hdr['Reason'][0]-2); htop=hdr['Player'][1]+8
        else: htop=0
        if not bounds: continue
        tx,px,cx,rx=bounds
        body=[w for w in ws if w['top']>htop and not w['text'].startswith('Page')]
        def lines(sel):
            L={}
            for w in sel:
                k=round(w['top']/2)
                L.setdefault(k,[]).append(w)
            return [(sum(x['top'] for x in v)/len(v),' '.join(x['text'] for x in sorted(v,key=lambda x:x['x0']))) for k,v in sorted(L.items())]
        teams=[t for t in lines([w for w in body if tx<=w['x0']<px]) if not t[1].startswith('Injury Report') and 'NOT YET' not in t[1] and not re.match(r'^\d+$',t[1])]
        players=lines([w for w in body if px<=w['x0']<cx])
        stats=lines([w for w in body if cx<=w['x0']<rx])
        reasons=lines([w for w in body if w['x0']>=rx])
        if not players: continue
        for y,p in players:
            # team: last team line with y <= y+3
            tl=[t for ty,t in teams if ty<=y+3]
            if tl: team=tl[-1]
            st=min(stats,key=lambda s:abs(s[0]-y))[1] if stats else ''
            # reason lines closest to this player (between neighbours)
            out.append({'d':date,'team':team,'p':p,'st':st,'y':y,'pg':pg.page_number})
        # attach reasons: each reason line to nearest player on page
        pl=[o for o in out if o['pg']==pg.page_number and o['d']==date and 'r' not in o]
        for ry,rt in reasons:
            o=min(pl,key=lambda o:abs(o['y']-ry))
            o.setdefault('rl',[]).append((ry,rt))
        for o in pl:
            o['r']=' '.join(t for _,t in sorted(o.pop('rl',[])))
    for o in out: o.pop('y',None); o.pop('pg',None)
    return date,out
if __name__=='__main__':
    fs=sorted(glob.glob('/tmp/rep/reports/*.pdf'))
    if len(sys.argv)>1: fs=[f for f in fs if sys.argv[1] in f]
    res={}
    with ProcessPoolExecutor(8) as ex:
        for d,o in ex.map(parse,fs): res[d]=o
    json.dump(res,open('/tmp/rep/parsed.json','w'))
    print(len(res), sum(len(v) for v in res.values()))
