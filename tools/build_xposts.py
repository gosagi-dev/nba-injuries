"""Builds data/xposts.json: posts on X about each current injury.
Input: a JSON file {"xc": {espnId: [[date, text, path], ...]}, "ia": {team: [[date, text, path], ...]}}
collected in Chrome from Shams, RotoWire, Underdog, Ribu18, the team's account (per player)
and NBA Injury Alert (per team; its bold Unicode letters are NFKC-normalised).
Run: python3 tools/build_xposts.py RAW.json"""
import json, re, sys, pathlib, unicodedata
here = pathlib.Path(__file__).resolve().parent.parent
raw = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
d = json.loads((here/'data'/'injuries.json').read_text(encoding='utf-8'))
INJ = re.compile(r"injur|\bout\b|questionable|doubtful|probable|available|return|status|sprain|strain|surg|mri|week|day-to-day|miss|ruled|soreness|sore|knee|ankle|foot|hamstring|calf|groin|back|hip|wrist|hand|finger|shoulder|thumb|concussion|illness|rest|re-evaluat|reevaluat|tear|torn|fracture|bone|contusion|achilles|acl|meniscus|toe|elbow|quad|oblique|rib|neck|knock|limp|exit|left the game|won't|will not|game-time|gtd|listed|upgrade|downgrade|cleared|rehab|recover|timeline|sidelined|shut down|season", re.I)
SUF = re.compile(r" (Jr\.|Sr\.|III|II|IV)$")
cur = [p for p in d['players'] if any(not i.get('end') for i in p['inj'])]
def norm(s): return unicodedata.normalize('NFKC', s or '')
out = {}
UNESC = str.maketrans({'？': '?', '＆': '&', '＝': '=', '；': ';'})
NAME = {p['id']: SUF.sub('', p['n']) for p in cur}
def compact(pid, text):
    """A team-wide list (daily injury report): keep its heading and this player's line only."""
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    sur = NAME.get(pid, '').split(' ', 1)[-1].lower()
    mine = [l for l in lines if sur and sur in l.lower()]
    if len(lines) >= 5 and mine and len(mine) < len(lines) / 2:
        k = next((j for j, l in enumerate(lines[:4]) if l.endswith(':') and len(l) > 8), 0)
        head = ' '.join(lines[:k + 1])
        return head.rstrip(':') + ': ' + ' | '.join(mine[:2]), True
    return ' '.join(lines), False
def add(pid, x):
    date, text, path = x[0], norm(x[1]).translate(UNESC).strip(), x[2]
    m = re.match(r'^/([^/]+)/status/(\d+)', path or '')
    if not m or not INJ.search(text) or text.startswith('More Details'): return
    t, lst = compact(pid, text)
    t = re.sub(r'\s*\n?@(\w+)\s*', r' @\1 ', t); t = re.sub(r'\s+', ' ', t).strip()
    out.setdefault(pid, {})[m.group(2)] = [date, m.group(1), t, f'/{m.group(1)}/status/{m.group(2)}', lst]
for pid, L in raw.get('xc', {}).items():
    for x in L: add(pid, x)
for team, L in raw.get('ia', {}).items():
    ps = [p for p in cur if p['team'] == team]
    for x in L:
        t = norm(x[1]).lower()
        for p in ps:
            full = SUF.sub('', p['n']).lower(); sur = full.split(' ', 1)[-1]
            same = [q for q in ps if SUF.sub('', q['n']).lower().split(' ', 1)[-1] == sur]
            if full in t or (len(same) == 1 and re.search(r'\b' + re.escape(sur) + r'\b', t)):
                add(p['id'], x)
res = {}
for pid, v in out.items():
    L = sorted(v.values(), key=lambda r: (r[0], r[3]), reverse=True)
    keep, seen = [], {}
    for r in L:  # daily lists repeat: keep the newest 2 lists per account, every post about the player
        if r[4]:
            seen[r[1]] = seen.get(r[1], 0) + 1
            if seen[r[1]] > 2: continue
        keep.append(r[:4])
    res[pid] = keep[:12]
(here/'data'/'xposts.json').write_text(json.dumps(res, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
from collections import Counter
print(len(res), 'players with posts,', sum(map(len, res.values())), 'posts', Counter(r[1] for v in res.values() for r in v).most_common())
