# Club and Ribu18 notes read on X 2026-12-12 (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={
"6442":dict(rb="נוטה שישחק ביום שני מול מילווקי עם סד, 4 ימים אחרי השבר באגודל שמאל.",
            rb_en="Leans he plays Monday vs Milwaukee in the splint, 4 days after the left thumb fracture.",
            rbd="2026-12-12",rbu="https://x.com/Ribu18/status/2131830684243169610"),
"4566434":dict(club="נקע בקרסול שמאל ברבע השלישי בפילדלפיה. ייבדק שוב כשהקבוצה תחזור לאורלנדו (אורלנדו, 12.12).",
               club_en="Left ankle sprain in the third quarter at Philadelphia. Will be re-evaluated when the team returns to Orlando (Magic, Dec 12)."),
}
for p in d['players']:
    if p['id'] in N: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
