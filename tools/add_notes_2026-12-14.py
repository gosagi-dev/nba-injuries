# Club notes read on X 2026-12-14 (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={
"4701230":dict(club="נקע בקרסול שמאל במשחק בפורטלנד בשבת. ייבדק שוב (אטלנטה, 14.12).",
               club_en="Left ankle sprain on Saturday at Portland. Will be re-evaluated (Hawks, Dec 14)."),
}
for p in d['players']:
    if p['id'] in N and p['inj']: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
