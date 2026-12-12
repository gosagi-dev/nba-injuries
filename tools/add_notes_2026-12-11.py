# Club notes read on X 2026-12-11 (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={
"4712863":dict(club="ממשיך להתקדם בפעילות על המגרש אחרי שבר בכף רגל שמאל. צפוי להחמיץ לפחות 3–4 שבועות נוספים (אטלנטה, 11.12).",
               club_en="Continuing to progress in on-court activity after the left foot fracture. Expected to miss at least 3–4 more weeks (Hawks, Dec 11)."),
"4433621":dict(club="קיבל אישור לחזור לפעילות כדורסל על המגרש. מעקב יומיומי (דטרויט, 11.12).",
               club_en="Cleared to resume on-court basketball activity. Day-to-day (Pistons, Dec 11)."),
"4432816":dict(club="אושר לפעילות מלאה במגע, 5 על 5. בחוץ מול פיניקס ב-12.12 (מינסוטה, 11.12).",
               club_en="Cleared for full-contact 5-on-5 work. Out vs Phoenix on Dec 12 (Timberwolves, Dec 11)."),
}
for p in d['players']:
    if p['id'] in N: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
