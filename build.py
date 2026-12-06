# Builds data.js from data/injuries.json. Run: python3 build.py
import json, pathlib
here = pathlib.Path(__file__).parent
d = json.loads((here/'data'/'injuries.json').read_text(encoding='utf-8'))
sk = here/'data'/'skin.json'
if sk.exists(): d['skin'] = json.loads(sk.read_text())
sh = here/'data'/'sheets.json'
if sh.exists(): d['sheets'] = json.loads(sh.read_text())
hi = here/'data'/'history.json'
if hi.exists():
    d['hist'] = h = json.loads(hi.read_text(encoding='utf-8'))
    # a spell still open in the NBA reports closes when ESPN / the box scores show the player back
    back = {p['id']: max(i['end'] for i in p['inj']) for p in d['players'] if p['inj'] and all(i['end'] for i in p['inj'])}
    for sp in h['sp']:
        if sp[6] == '' and sp[0] in back and back[sp[0]] >= sp[5]: sp[6] = back[sp[0]]
xp = here/'data'/'xposts.json'
if xp.exists(): d['xp'] = json.loads(xp.read_text(encoding='utf-8'))
(here/'data.js').write_text('window.NBA_DATA=' + json.dumps(d, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
print('data.js', len(d['players']), 'players, updated', d['updated'])
