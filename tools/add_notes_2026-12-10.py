# Ribu18 note read on X 2026-12-10 (his own estimate).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={"4395723":dict(rb="נוטה שיחזור ביום רביעי 6.1 מול אינדיאנה, כארבעה שבועות אחרי מתיחת הירך האחורית בממפיס.",
   rb_en="Leans he is back Wed Jan 6 vs Indiana, about four weeks after the hamstring strain in Memphis.",
   rbd="2026-12-10",rbu="https://x.com/Ribu18/status/2131072588726333801")}
for p in d['players']:
    if p['id'] in N: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
