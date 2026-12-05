# Builds data.js from data/injuries.json. Run: python3 build.py
import json, pathlib
here = pathlib.Path(__file__).parent
d = json.loads((here/'data'/'injuries.json').read_text(encoding='utf-8'))
sk = here/'data'/'skin.json'
if sk.exists(): d['skin'] = json.loads(sk.read_text())
(here/'data.js').write_text('window.NBA_DATA=' + json.dumps(d, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
print('data.js', len(d['players']), 'players, updated', d['updated'])
