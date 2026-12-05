import json,collections,datetime as dt,re
d=json.load(open('/tmp/rep/parsed.json'))
ST={'Out','Questionable','Doubtful','Probable','Available'}
rows=[x for v in d.values() for x in v if ',' in x['p'] and x['st'] in ST]
for x in rows: x['r']=re.sub(r'\s*NOT YET SUBMITTED','',x['r']).strip()
games=collections.defaultdict(set)
for x in rows: games[x['team']].add(x['d'])
games={k:sorted(v) for k,v in games.items()}
inj=[x for x in rows if x['r'].startswith('Injury/Illness')]
by=collections.defaultdict(list)
for x in inj: by[(x['p'],x['team'])].append(x)
D=lambda s:dt.date.fromisoformat(s)
spells=[]
for (p,team),L in by.items():
    L.sort(key=lambda x:x['d']); cur=None
    for x in L:
        part=x['r'].split(' - ',1)[1].split(';')[0].strip() if ' - ' in x['r'] else ''
        if cur and part==cur['part'] and (D(x['d'])-D(cur['last'])).days<=12:
            cur['last']=x['d']; cur['n']+=1; cur['out']+=x['st']=='Out'; cur['sts'].append(x['st']); cur['rs'].add(x['r'])
        else:
            if cur: spells.append(cur)
            cur={'p':p,'team':team,'part':part,'from':x['d'],'last':x['d'],'n':1,'out':int(x['st']=='Out'),'sts':[x['st']],'rs':{x['r']}}
    spells.append(cur)
for s in spells:
    g=games[s['team']]; after=[x for x in g if x>s['last']]
    s['ret']=after[0] if after else ''
    s['rs']=sorted(s['rs'])
print(len(spells), len(by))
big=[s for s in spells if s['out']>=10]; print('>=10 out',len(big), 'players',len({s['p'] for s in spells if s['out']>=3}))
json.dump(spells,open('/tmp/rep/spells.json','w'))
for s in sorted(big,key=lambda s:-s['out'])[:8]: print(s['p'],s['team'],s['part'],s['from'],s['last'],s['out'],s['ret'],s['rs'][:2])
