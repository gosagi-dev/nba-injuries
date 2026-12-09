# Ribu18 note read on X 2026-12-09 (his own estimate).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={"5037871":dict(rb="בדיקות נוספות היום. נוטה שלא ישחק בגמר הגביע ביום שישי מול בוסטון, ומכוון לחזרה ב-16.12 בטורונטו.",
   rb_en="More testing today. Leans he sits Friday's Cup final vs Boston, targeting Wed Dec 16 at Toronto.",
   rbd="2026-12-09",rbu="https://x.com/Ribu18/status/2130662657875116258")}
for p in d['players']:
    if p['id'] in N: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
