# Club / Ribu18 notes read on X 2026-12-28 evening (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={
"4433247":dict(rb="לפי Ribu18: נקע במפרק AC בכתף ימין. לפי דיווח יחמיץ כשלושה שבועות, והוא מעריך שקומינגה יכוון לחזור ב-18.1 מול ניו יורק.",
               rb_en="Per Ribu18: right AC joint sprain; a report says three weeks out, and he leans Kuminga targets Jan 18 at New York.",
               rbd="2026-12-28",rbu="https://x.com/Ribu18/status/2137670645974523958"),
}
for p in d['players']:
    if p['id'] in N and p['inj']: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
