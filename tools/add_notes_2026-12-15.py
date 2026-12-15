# Ribu18 notes read on X 2026-12-15 (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={
"4278585":dict(rb="נקע בקרסול ימין (לפי ג'ורדן אוט). דווין בוקר צופה כמה משחקים בחוץ. נוטה לחזרה עד 23.12, בביטחון בינוני.",
               rb_en="Right ankle sprain (per Jordan Ott). Devin Booker expects a few missed games. Leans he is back by Dec 23, moderate confidence.",
               rbd="2026-12-15",rbu="https://x.com/Ribu18/status/2132832262634807712"),
}
for p in d['players']:
    if p['id'] in N and p['inj']: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
