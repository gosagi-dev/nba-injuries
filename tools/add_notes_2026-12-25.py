# Club / Ribu18 notes read on X 2026-12-25 evening (only what the posts say).
import json,sys
P=sys.argv[1];d=json.load(open(P,encoding='utf-8'))
N={
"3945274":dict(rb="לפי Ribu18: לוקה נבדק חיובי לשפעת ונשאר בבית היום, אחרי שהיה חולה מאז יום שני. להערכתו לוקה ישחק ביום ראשון מול ממפיס.",
               rb_en="Per Ribu18: Luka tested positive for the flu and stayed home today after being sick since Monday; he leans Luka plays Sunday against Memphis.",
               rbd="2026-12-25",rbu="https://x.com/Ribu18/status/2136541678303408398"),
}
for p in d['players']:
    if p['id'] in N and p['inj']: p['inj'][0].update(N[p['id']])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
