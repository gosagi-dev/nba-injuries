# Club and Ribu18 notes read on X 2026-12-13 (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={
"4066259":dict(rb="מתיחה בהמסטרינג ימין, יחמיץ כמה שבועות (לפי שאמס). נוטה שיחזור ביום שישי 8.1 מול ממפיס, בביטחון בינוני.",
               rb_en="Right hamstring strain, will miss several weeks (per Shams). Leans he returns Fri Jan 8 vs Memphis, moderate confidence.",
               rbd="2026-12-13",rbu="https://x.com/Ribu18/status/2132240050817573186"),
"4566434":dict(club="בדיקת MRI אישרה נקע בקרסול שמאל. נפצע ברבע השלישי בפילדלפיה (אורלנדו, 13.12).",
               club_en="An MRI confirmed a left ankle sprain, suffered in the third quarter at Philadelphia (Magic, Dec 13)."),
}
for p in d['players']:
    if p['id'] in N and p['inj']: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
