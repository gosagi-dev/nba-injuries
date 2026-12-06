# Packs the figures into one sprite sheet per team (fewer files to publish):
# dolls/<TEAM>-<k>.webp, plus data/sheets.json {playerId: [file, index, count]}.
# Run after make_dolls.py: python3 tools/make_sheets.py
import json, pathlib
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent.parent
inj = json.loads((HERE / 'data' / 'injuries.json').read_text())
hist = json.loads((HERE / 'data' / 'history.json').read_text())
JN = json.loads((HERE / 'data' / 'jersey.json').read_text())
team = {pid: v[1] for pid, v in hist['players'].items()}
team.update({pid: v[1] for pid, v in JN.items() if v[1]})
team.update({p['id']: p['team'] for p in inj['players']})
groups = {}
for pid, tm in sorted(team.items()):
    if (HERE / 'dolls' / f'{pid}.webp').exists(): groups.setdefault(tm, []).append(pid)
W, H, MAX = 330, 645, 45
out = {}
(HERE / 'dolls' / 'sheets').mkdir(exist_ok=True)
for tm, ids in groups.items():
    for k in range(0, len(ids), MAX):
        part = ids[k:k + MAX]; name = f'sheets/{tm}-{k // MAX}.webp'
        sh = Image.new('RGBA', (W * len(part), H), (0, 0, 0, 0))
        for i, pid in enumerate(part):
            sh.paste(Image.open(HERE / 'dolls' / f'{pid}.webp').convert('RGBA'), (W * i, 0))
            out[pid] = [name, i, len(part)]
        sh.save(HERE / 'dolls' / name, 'WEBP', quality=80, method=6)
(HERE / 'data' / 'sheets.json').write_text(json.dumps(out, separators=(',', ':')))
print(len(out), 'figures in', len({v[0] for v in out.values()}), 'sheets')
