# Builds data/history.json from the NBA official injury reports (spells.json)
# and, if present, the X posts found for each spell (xres.json).
# Run: python3 tools/build_history.py /tmp/rep
import json, re, sys, pathlib
from datetime import date, timedelta

rep = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/rep')
here = pathlib.Path(__file__).resolve().parent.parent
S = json.loads((rep / 'spells.json').read_text())
N2ID = json.loads((rep / 'name2id.json').read_text())
XR = json.loads((rep / 'xres.json').read_text()) if (rep / 'xres.json').exists() else {}
D = json.loads((here / 'data' / 'injuries.json').read_text())
AB = {t[1]: t[0] for t in D['teams']}
LATEST = max(s['last'] for s in S)

SUF = re.compile(r'\b(Jr\.?|Sr\.?|II|III|IV)$')
def name(p):
    last, _, first = p.partition(', ')
    return f'{first} {last}'.strip()
def pid_of(nm):
    return N2ID.get(nm) or N2ID.get(SUF.sub('', nm).strip()) or 'n:' + nm

TYPES = [  # (keywords, type) checked in order
    (('concussion',), 'Concussion'), (('achilles',), 'Achilles'), (('hamstring',), 'Hamstring'),
    (('quad',), 'Quadriceps'), (('adductor', 'groin', 'hernia'), 'Groin'), (('hip', 'glute', 'pelvi'), 'Hip'),
    (('knee', 'acl', 'mcl', 'patell', 'menisc'), 'Knee'), (('ankle',), 'Ankle'),
    (('calf', 'lower leg', 'tibia', 'fibula', 'shin', 'soleus'), 'Calf'), (('toe',), 'Toe'), (('heel',), 'Heel'),
    (('foot', 'plantar', 'metatarsal'), 'Foot'), (('back', 'lumbar', 'spine', 'thoracic', 'sacr'), 'Back'),
    (('shoulder', 'clavicle', 'rotator', 'labrum'), 'Shoulder'), (('elbow',), 'Elbow'), (('wrist',), 'Wrist'),
    (('thumb',), 'Thumb'), (('finger', 'pinky'), 'Finger'), (('hand',), 'Hand'), (('rib',), 'Ribs'),
    (('chest', 'pectoral', 'sternum'), 'Chest'), (('abdom', 'oblique', 'core', 'appendec'), 'Abdomen'),
    (('neck', 'cervical'), 'Neck'), (('nasal', 'nose', 'face', 'jaw', 'orbital', 'facial', 'mouth', 'tooth', 'lip'), 'Face'),
    (('eye',), 'Eye'), (('head',), 'Head'), (('thigh',), 'Thigh'), (('leg',), 'Leg'), (('forearm', 'arm', 'bicep', 'tricep'), 'Elbow'),
    (('illness', 'covid', 'stomach', 'flu', 'virus', 'gastro', 'migraine'), 'Illness'),
]
DETS = [(('tear', 'torn', 'rupture'), 'Tear'), (('fracture',), 'Fracture'), (('surgery', 'repair', 'ectomy'), 'Surgery'),
        (('dislocat',), 'Dislocation'), (('stress reaction',), 'Stress reaction'), (('sprain',), 'Sprain'), (('strain',), 'Strain'),
        (('tendin',), 'Tendinitis'), (('contusion', 'bruise'), 'Contusion'), (('inflam', 'bursitis', 'effusion'), 'Inflammation'),
        (('spasm',), 'Spasms'), (('tight',), 'Tightness'), (('sore', 'pain', 'discomfort'), 'Soreness')]
def find(txt, table):
    t = txt.lower()
    return next((v for keys, v in table if any(k in t for k in keys)), '')

# ---- what was said: the clearest timeline in the posts found ----
WORD = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10, 'a': 1, 'a few': 3, 'several': 3, 'couple': 2, 'a couple': 2, 'a couple of': 2}
NUM = r'(\d+|one|two|three|four|five|six|seven|eight|nine|ten|a couple of|a couple|a few|several|a)'
UNIT = {'day': 1, 'week': 7, 'month': 30}
num = lambda s: int(s) if s.isdigit() else WORD[s]
def estimate(x):
    """-> (lo_days, hi_days or None, kind) from one post, or None"""
    t = x.lower().replace('–', '-')
    if re.search(r'season[- ]ending|rest of the (regular )?season|remainder of the (regular )?season|(out|lost) for the (\d{4}(-\d{2,4})? )?season|lost (for )?(the|this) season|miss the (entire )?(\d{4}(-\d{2,4})? )?season|season is over', t):
        return (None, None, 'season')
    m = re.search(NUM + r'\s*(?:-|to)\s*' + NUM + r'\s+(day|week|month)s?', t)
    if m:
        u = UNIT[m[3]]; return (num(m[1]) * u, num(m[2]) * u, 'range')
    m = re.search(r're-?evaluat\w*\s+(?:in|after)\s+(?:about\s+|approximately\s+|roughly\s+)?' + NUM + r'\s+(day|week|month)s?', t)
    if m: return (num(m[1]) * UNIT[m[2]], None, 'reeval')
    m = re.search(r'(?:at least|minimum of|a minimum)\s+' + NUM + r'\s+(day|week|month)s?', t)
    if m: return (num(m[1]) * UNIT[m[2]], None, 'min')
    m = re.search(r'(?:out|miss|sidelined|expected to miss|for)\s+(?:about\s+|approximately\s+|roughly\s+|around\s+|another\s+|an additional\s+)?' + NUM + r'\s+(day|week|month)s?', t)
    if m:
        v = num(m[1]) * UNIT[m[2]]; return (v, v, 'about')
    if 'indefinitely' in t: return (None, None, 'indef')
    return None
SRC = {'underdognba': 'Underdog NBA', 'rotowirenba': 'RotoWire', 'shamscharania': 'Shams Charania', 'nbainjuryalert': 'NBA Injury Alert'}
RANK = {'range': 0, 'about': 0, 'min': 1, 'reeval': 1, 'season': 1, 'indef': 3}
def said(i):
    best = None
    for d, x, u in XR.get(str(i), []):
        if d == 'err': continue
        e = estimate(x)
        if not e: continue
        key = (RANK[e[2]], d)
        if best is None or key < best[0]:
            src = SRC.get(u.split('/')[1].lower(), '') if u.startswith('/') else ''
            best = (key, [d, x[:200], ('https://x.com' + u) if u else '', src, e[0], e[1], e[2]])
    return best[1] if best else None

def season_end(d):  # last regular-season day of the season that date belongs to
    y = int(d[:4]) + (1 if d[5:7] >= '08' else 0)
    return {2024: '2024-04-14', 2025: '2025-04-13', 2026: '2026-04-12', 2027: '2027-04-11'}[y]

# a trade splits one injury into two spells (old team, new team): join them back
S.sort(key=lambda s: (s['p'], s['from']))
J = []
for s in S:
    p = J[-1] if J else None
    if p and p['p'] == s['p'] and p['team'] != s['team'] and p['part'].lower() == s['part'].lower() \
       and (date.fromisoformat(s['from']) - date.fromisoformat(p['last'])).days <= 14:
        p.update(last=s['last'], n=p['n'] + s['n'], out=p['out'] + s['out'], ret=s['ret'], rs=p['rs'] + s['rs'], team2=s['team'])
        continue
    J.append(dict(s))
S = J
players, sp = {}, []
for s in S:
    if s['out'] < 1: continue
    nm = name(s['p']); pid = pid_of(nm)
    rs = ' '.join(r.split(' - ', 1)[-1] for r in s['rs'])
    typ = find(s['part'], TYPES) or find(rs, TYPES) or 'Undisclosed'
    if 'concussion' in rs.lower(): typ = 'Concussion'
    det = find(rs, DETS)
    side = 'Left' if s['part'].lower().startswith('left') else 'Right' if s['part'].lower().startswith('right') else ''
    open_ = s['last'] >= (date.fromisoformat(LATEST) - timedelta(days=2)).isoformat()
    ret = '' if open_ else s['ret']
    rec = [pid, AB[s['team']], typ, side, det, s['from'], ret, s['out'], s['i']]
    w = said(s['i'])
    if w:
        if w[6] == 'season': w[4] = (date.fromisoformat(season_end(w[0])) - date.fromisoformat(w[0])).days
        rec.append(w)
    sp.append(rec)
    if pid not in players or s['from'] >= players[pid][2]:
        players[pid] = [nm, AB[s['team']], s['from']]
sp.sort(key=lambda r: r[5], reverse=True)
out = {'from': min(s['from'] for s in S), 'to': LATEST, 'players': {k: v[:2] for k, v in players.items()}, 'sp': sp}
(here / 'data' / 'history.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')))
print(len(players), 'players', len(sp), 'spells', sum(1 for r in sp if len(r) > 9), 'with a statement')
