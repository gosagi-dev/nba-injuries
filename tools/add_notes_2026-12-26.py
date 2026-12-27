# Club notes read on X 2026-12-26 evening (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={
"4432166":dict(club="לפי העדכון הרפואי של הפיסטונס (כפי שדיווחה RotoWire): קייד התקדם לפעילות כדורסל על המגרש וייבדק מחדש בעוד שבועיים.",
               club_en="Per the Pistons' medical update (as reported by RotoWire): Cade has progressed to on-court basketball activities and will be re-evaluated in two weeks."),
"5041955":dict(club="לפי הג'אז: בחוץ עם מתיחה במקרב הימני; לפי RotoWire ייבדק מחדש בעוד שבוע.",
               club_en="Per the Jazz: out with a right adductor strain; per RotoWire he will be re-evaluated in one week."),
}
for p in d['players']:
    if p['id'] in N and p['inj']: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
