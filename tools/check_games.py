"""Compare open injuries with real box scores, so a player who played is marked as back.
PLAYED file: lines 'YYYYMMDD|espnId' for every player with minutes in a finished game
(ESPN scoreboard?dates=... then summary?event=... boxscore, read in the browser pane).
Rule: an open injury is closed on the first game the player played on or after ESPN's last update of it,
except when he is still on ESPN's report and the game is on that same day (he was likely hurt in it).
Also fixes the end date of injuries closed by refresh_espn.py to the game he came back in.
Run: python3 tools/check_games.py PLAYED.txt ESPN_ROWS.txt"""
import json, sys, pathlib
here = pathlib.Path(__file__).resolve().parent.parent
played = {}
for l in pathlib.Path(sys.argv[1]).read_text().split():
    dt, pid = l.split('|'); dt = f'{dt[:4]}-{dt[4:6]}-{dt[6:8]}'
    played.setdefault(pid, []).append(dt)
W0 = min(d2 for v in played.values() for d2 in v) if played else '9999'  # first day the PLAYED file covers
onrep = {l.split('|')[3] for l in pathlib.Path(sys.argv[2]).read_text(encoding='utf-8').splitlines() if l.count('|') >= 3}
f = here/'data'/'injuries.json'
d = json.loads(f.read_text(encoding='utf-8'))
out = []
for p in d['players']:
    G = sorted(played.get(p['id'], []))
    for i in p['inj']:
        if i['end'] and i['end'] < (i['upd'] or '0'): continue
        if i['end'] and p['id'] in onrep: continue
        if i['end'] and i['end'] < W0: continue  # closed before this file's window: its return game is not in it
        cand = [g for g in G if g >= i['upd'] and (g > i['upd'] or p['id'] not in onrep)]
        if cand and (not i['end'] or cand[0] != i['end']) and (not i['end'] or p['id'] not in onrep):
            out.append(f"{p['n']} ({p['team']}): played {cand[0]}, injury {i['type']} updated {i['upd']}, was end={i['end'] or 'open'}")
            i['end'] = cand[0]
            if p['id'] in onrep: i['status'] = 'Played'
        break  # only the latest injury
f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
print('\n'.join(out) or 'no changes')
