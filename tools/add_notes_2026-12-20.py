# Club / Ribu18 notes read on X 2026-12-20 (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={
"4348700":dict(club="לפי המג'יק: MRI הראה קרע בגיד החזה השמאלי, והוא יחמיץ את שארית עונת 2026-27.",
               club_en="Per the Magic: an MRI showed a ruptured left pectoral tendon; he will miss the rest of the 2026-27 season."),
"3059318":dict(rb="נקע בקרסול שמאל וחבלה בעצם (bone bruise), אחרי שסובב את הקרסול מול דאלאס וסיים עם 30 נקודות.",
               rb_en="Left ankle sprain and bone bruise, after rolling the ankle against Dallas and still finishing with 30 points.",
               rbd="2026-12-20",rbu="https://x.com/Ribu18/status/2134797546153238771"),
}
for p in d['players']:
    if p['id'] in N and p['inj']: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
