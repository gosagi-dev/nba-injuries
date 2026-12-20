# Ribu18 notes read on X 2026-12-19 (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={
"4900671":dict(rb="קרע ב-ACL וב-MCL בברך שמאל (לפי הת'אנדר). נוטה לחזרה בעונת 2027-28, כשנה אחרי הניתוח.",
               rb_en="Torn ACL and MCL in the left knee (per the Thunder). Leans he is back in the 2027-28 season, about a year after surgery.",
               rbd="2026-12-19",rbu="https://x.com/Ribu18/status/2134390299598135700"),
}
for p in d['players']:
    if p['id'] in N and p['inj']: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
