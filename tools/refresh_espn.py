"""Refresh data/injuries.json from an ESPN injury feed snapshot.
ROWS file: one line per player, team|name|pos|espnId|status|updated|type|location|detail|side|returnDate
(site.api.espn.com/apis/site/v2/sports/basketball/nba/injuries, read in the browser pane).
Players no longer on ESPN's report get end=END (the day they came back, normally the last game day).
Run: python3 tools/refresh_espn.py ROWS.txt FEED_DATE END"""
import json, sys, pathlib
here = pathlib.Path(__file__).resolve().parent.parent
rows_f, feed_date, end = sys.argv[1], sys.argv[2], sys.argv[3]
f = here/'data'/'injuries.json'
d = json.loads(f.read_text(encoding='utf-8'))
U = str.maketrans({'？': '?', '＆': '&', '＝': '=', '；': ';'})
feed = {}
for l in pathlib.Path(rows_f).read_text(encoding='utf-8').translate(U).splitlines():
    if not l.strip(): continue
    tm, n, pos, pid, status, upd, typ, loc, det, side, ret = (l.split('|') + [''] * 11)[:11]
    feed[pid] = dict(team=tm, n=n, pos=pos, status=status, upd=upd, type=typ, loc=loc, det=det, side=side, ret=ret[:10])
byid = {p['id']: p for p in d['players']}
back, new, changed = [], [], []
for p in d['players']:
    i = next((i for i in p['inj'] if not i.get('end')), None)
    if i and p['id'] not in feed:
        i['end'] = end; back.append(p['n'])
for pid, r in feed.items():
    p = byid.get(pid)
    if not p:
        p = {'id': pid, 'n': r['n'], 'team': r['team'], 'pos': r['pos'], 'he': '', 'inj': []}
        d['players'].append(p); byid[pid] = p
    p['team'] = r['team']
    i = next((i for i in p['inj'] if not i.get('end')), None)
    if i and r['type'] and i['type'] != r['type'] and i['ret'] and r['upd'] > i['upd'] and i['ret'] < r['upd']:
        i['end'] = end; i = None  # a new injury after the old one's expected return: close the old one
    if not i and p['inj'] and p['inj'][0].get('end') and p['inj'][0]['upd'] == r['upd'] and p['inj'][0]['type'] == r['type']:
        continue  # same ESPN entry as an injury already closed (he played since): don't reopen it
    if not i:
        i = {'status': '', 'from': '', 'upd': '', 'type': '', 'loc': '', 'det': '', 'side': '', 'ret': '', 'end': '', 'club': '',
             'note': '', 'rb': '', 'src': 'ESPN', 'ret0': r['ret'], 'club_en': '', 'note_en': '', 'rb_en': ''}
        p['inj'].insert(0, i); new.append(r['n'])
    elif (i['status'], i['ret']) != (r['status'], r['ret']):
        changed.append(f"{r['n']}: {i['status']} {i['ret']} -> {r['status']} {r['ret']}")
    for k in ('status', 'upd', 'type', 'loc', 'det', 'side', 'ret'):
        i[k] = r[k]
d['updated'] = feed_date
f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps({'returned': back, 'new': new, 'changed': changed}, ensure_ascii=False, indent=1))
