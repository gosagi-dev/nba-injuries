# Club notes read on X 2026-12-08 (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={"4592829":dict(club="עבר ניתוח לתיקון שבר ג'ונס בעצם המסרק החמישית בכף רגל שמאל (אינדיאנה, 8.12).",
                  club_en="Had surgery to repair a Jones fracture of the fifth metatarsal in his left foot (Pacers, Dec 8).")}
for p in d['players']:
    if p['id'] in N: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
