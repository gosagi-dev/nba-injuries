# Club and Ribu18 notes read on X 2026-12-07 (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={
"4397020":dict(club="נקע במפרק AC בכתף שמאל. בדיקה חוזרת בעוד כ-7–10 ימים (אטלנטה, 7.12).",
               club_en="Left shoulder AC joint sprain. Re-evaluated in about 7–10 days (Hawks, Dec 7)."),
"4683688":dict(club="עבר לחלקים ללא מגע באימוני הקבוצה. בדיקה חוזרת בעוד כשבועיים (דאלאס, 7.12).",
               club_en="Moved to non-contact work in team practice. Re-evaluated in about two weeks (Mavericks, Dec 7).",
               rb="נוטה שישחק לראשונה ב-18.1 מול אוקלהומה סיטי. 7.1 מול פורטלנד אפשרי רק אם יקדים.",
               rb_en="Leans first game Jan 18 vs Oklahoma City, with Jan 7 vs Portland as the rare push.",
               rbd="2026-12-07",rbu="https://x.com/Ribu18/status/2129970644620071108"),
}
for p in d['players']:
    if p['id'] in N: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
