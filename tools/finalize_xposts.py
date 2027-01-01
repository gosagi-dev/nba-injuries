"""Clean the per-player X list exported from Chrome ({id: [[MM-DD, handle, text, statusId], ...]})
into data/xposts.json. Keeps a post only if it names this player (full name, or his surname after his first
name or a non-name word) and talks about the injury. Run: python3 tools/finalize_xposts.py RAW.json YEAR (YEAR is only a fallback)"""
import json, re, sys, pathlib
here = pathlib.Path(__file__).resolve().parent.parent
raw = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')); year = sys.argv[2]
d = json.loads((here/'data'/'injuries.json').read_text(encoding='utf-8'))
NAME = {p['id']: re.sub(r' (Jr\.|Sr\.|III|II|IV)$', '', p['n']) for p in d['players']}
U = str.maketrans({'？': '?', '＆': '&', '＝': '=', '；': ';'})
INJ = re.compile(r"injur|\bout\b|questionable|doubtful|probable|available|return|sprain|strain|surg|mri|week|miss|ruled|sore|knee|ankle|foot|hamstring|calf|groin|\bback\b|\bhip\b|wrist|\bhand\b|finger|shoulder|thumb|concussion|illness|re-evaluat|\btear\b|torn|fracture|contusion|achilles|\bacl\b|\bmcl\b|\btoe\b|oblique|\bribs?\b|locker room|won't|listed|cleared|rehab|recover|timetable|sidelined|practice|ramp|debut|injury report|reconditioning|tendin", re.I)
SKIP = re.compile(r"Games leading|Key news to watch|trade talks|traded|edition of|podcast|spin move|HOOPIN|in win vs", re.I)
def names_him(pid, t):
    full = NAME[pid]; first, sur = full.split(' ', 1) if ' ' in full else ('', full)
    if full.lower() in t.lower(): return True
    for m in re.finditer(r'(\S+)\s+' + re.escape(sur) + r'\b', t, re.I):
        prev = m.group(1)
        if prev.lower() == first.lower() or not prev[:1].isupper(): return True
    return bool(re.match(re.escape(sur) + r'\b', t))
import datetime
def yr(md, sid):  # the year comes from the post's own id (X snowflake), so posts across New Year get the right one
    try: ts = datetime.datetime.utcfromtimestamp(((int(sid) >> 22) + 1288834974657) / 1000)
    except ValueError: return year
    y = ts.year
    if md[:2] == '12' and ts.month == 1: y -= 1
    if md[:2] == '01' and ts.month == 12: y += 1
    return y
out = {}
for pid, L in raw.items():
    if pid not in NAME: continue
    keep = []
    for md, h, t, sid in L:
        t = t.translate(U)
        if '•' in t:  # a digest: keep this player's item only
            seg = [s.strip() for s in t.split('•') if names_him(pid, s)]
            if not seg: continue
            t = seg[0]
        if SKIP.search(t) or not INJ.search(t) or not names_him(pid, t): continue
        keep.append([f'{yr(md, sid)}-{md}', h, t, f'/{h}/status/{sid}'])
    if keep: out[pid] = keep
(here/'data'/'xposts.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
from collections import Counter
print(len(out), 'players,', sum(map(len, out.values())), 'posts', Counter(r[1] for v in out.values() for r in v).most_common())
