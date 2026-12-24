# Club / Ribu18 notes read on X 2026-12-23 evening (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={
"3945274":dict(rb="לפי הלייקרס: חבלה בארבע-ראשי הימני (quad contusion), והוא לא חזר למשחק.",
               rb_en="Per the Lakers: right quad contusion; he did not return to the game.",
               rbd="2026-12-24",rbu="https://x.com/Ribu18/status/2135974520162848863"),
}
for p in d['players']:
    if p['id'] in N and p['inj']: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
