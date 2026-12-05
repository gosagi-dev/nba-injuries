{
const D = window.NBA_DATA;
const $ = s => document.querySelector(s);
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

/* ---------- UI text, Hebrew and English (edit here) ---------- */
const STR = {
he:{skip:'דלג לתוכן הראשי',title:'פציעות NBA',intro:'כל השחקנים שבדוח הפציעות, מתי הם צפויים לחזור, ומה אמרו הקבוצה, ESPN ו-Dr. Ribu Thomas.',asof:d=>`נתונים נכון ל-${d}.`,
 k1:'פצועים בדוח',k2:'בחוץ',k3:'מעקב יומיומי',k4:'בחוץ מעל חודש',where:'איפה הם נפצעו',bodysub:n=>`${n} פצועים. לחיצה על איבר מסננת את הרשימה.`,bodyaria:'מפת גוף עם מספר הפצועים לפי איבר',hurt:n=>`${n} פצועים`,
 team:'קבוצה',allteams:'כל הקבוצות',search:'חיפוש',ph:'שם שחקן, קבוצה או פציעה',sort:'מיון',soon:'חזרה קרובה קודם',far:'חזרה רחוקה קודם',byt:'לפי קבוצה',upd:'עדכון אחרון',
 all:'הכל',out:'בחוץ',dtd:'מעקב יומיומי',susp:'הרחקה',players:n=>`${n} שחקנים`,remove:l=>`הסר סינון ${l}`,open:n=>`${n}, פתח פרטים`,
 player:'שחקן',injury:'פציעה',status:'סטטוס',ret:'חזרה צפויה',has:'יש הערכה',none:'אין שחקנים שמתאימים לסינון.',unknown:'לא ידוע',past:'הצפי עבר',today:'היום',inN:n=>`עוד ${n} ימים`,
 byteam:'פצועים לפי קבוצה',byteamsub:'לחיצה על קבוצה מסננת את הרשימה למעלה. אדום: בחוץ. צהוב: מעקב יומיומי.',tAria:(t,o,d)=>`${t}: ${o} בחוץ, ${d} מעקב יומיומי`,
 reth:n=>`${n} שחקנים צפויים לחזור ב-60 הימים הקרובים`,retsub:'לפי הצפי של ESPN. כל פס מתחיל היום ונגמר בתאריך החזרה הצפוי.',noret:'אין שחקנים עם צפי חזרה בטווח הזה.',days:n=>`${n} ימים`,calAria:(n,d)=>`${n}, חזרה צפויה ${d}`,
 dash:'מה נאמר ומה קרה בפועל',dashsub:'כששחקן חוזר, האתר משווה את הצפי הראשון שנרשם לתאריך החזרה בפועל. סבילות של 10%.',dashEmpty:d=>`המעקב התחיל ב-${d}. עדיין אין שחקן שחזר מאז. השורות יופיעו כאן אוטומטית כשהעדכון היומי ירשום חזרה.`,
 measured:'חזרות שנמדדו',inr:'בטווח הצפי',late:'מאוחר מהצפי',early:'מוקדם מהצפי',estAct:(e,a)=>`צפי ${e} ימים · בפועל ${a}`,
 pos:{G:'גארד',F:'פורוורד',C:'סנטר'},since:n=>`(לפני ${n} ימים)`,notpub:'לא פורסם',club:'הקבוצה',official:'רשמי',noclub:'לא נמצאה הודעה רשמית עם צפי',nopost:'לא נמצא פוסט',topost:d=>`לפוסט (${d})`,
 details:'פרטים',lastupd:'עדכון אחרון',links:'קישורים',espncard:'כרטיס שחקן ב-ESPN',hist:'היסטוריית פציעות',nohist:'עדיין אין פציעות קודמות שמורות לשחקן הזה.',hFrom:'נפצע',hEnd:'חזר',hDays:'ימים',hurtAt:'נפצע',close:'סגור',loc:l=>`מיקום הפציעה: ${l}`,
 src:'<b>מקורות:</b> דוח הפציעות של ESPN (סטטוס, סוג הפציעה וצפי חזרה), הודעות הקבוצות כפי שדווחו, והפוסטים של Dr. Ribu Thomas PT, DPT (<a href="https://x.com/Ribu18">Ribu18 ב-X</a>), עם קישור לכל פוסט, ודיווחי הפציעות של <a href="https://x.com/ShamsCharania">Shams Charania</a>, <a href="https://x.com/Rotowirenba">RotoWire NBA</a>, <a href="https://x.com/UnderdogNBA">Underdog NBA</a> ו-<a href="https://x.com/NBAInjuryAlert">NBA Injury Alert</a> ב-X. "חזרה צפויה" היא הערכה של ESPN ולא הודעה רשמית. ההערות של Ribu18 הן הערכות שלו.',
 back:'חזרה לכל הקבוצות',regsel:r=>`מוצגים רק פצועים ב${r}.`,regall:'הצג את כל הגוף',clearall:'נקה הכל',pick:'בחר קבוצה',picksub:'לחיצה על סמל פותחת את דף הפציעות של הקבוצה. המספר האדום: כמה שחקנים בדוח הפציעות עכשיו.',squad:'השחקנים הפצועים',squadsub:'לחיצה על שחקן פותחת את כל הפרטים ומראה על הדמות איפה הפציעה.',injN:n=>n?`${n} פצועים`:'אין פצועים',teamTitle:n=>`פציעות ${n}`,
 a11y:'<b>נגישות:</b> האתר שואף לעמוד בתקן WCAG 2.1 ברמה AA. אפשר לנווט במקלדת (Tab, Enter, Esc).'},
en:{skip:'Skip to main content',title:'NBA Injuries',intro:'Every player on the injury report, when they are expected back, and what the team, ESPN and Dr. Ribu Thomas said.',asof:d=>`Data as of ${d}.`,
 k1:'On the report',k2:'Out',k3:'Day-to-day',k4:'Out over a month',where:'Where they got hurt',bodysub:n=>`${n} injured. Tap a body part to filter the list.`,bodyaria:'Body map with the number of injured players per body part',hurt:n=>`${n} injured`,
 team:'Team',allteams:'All teams',search:'Search',ph:'Player, team or injury',sort:'Sort',soon:'Soonest return',far:'Latest return',byt:'By team',upd:'Latest update',
 all:'All',out:'Out',dtd:'Day-to-day',susp:'Suspension',players:n=>`${n} players`,remove:l=>`Remove filter ${l}`,open:n=>`${n}, open details`,
 player:'Player',injury:'Injury',status:'Status',ret:'Expected return',has:'Has estimate',none:'No players match the filters.',unknown:'Unknown',past:'Past due',today:'Today',inN:n=>`in ${n} days`,
 byteam:'Injured by team',byteamsub:'Click a team to filter the list above. Red: out. Yellow: day-to-day.',tAria:(t,o,d)=>`${t}: ${o} out, ${d} day-to-day`,
 reth:n=>`${n} players expected back in the next 60 days`,retsub:'Based on the ESPN estimate. Each bar starts today and ends on the expected return date.',noret:'No players with an expected return in this range.',days:n=>`${n} days`,calAria:(n,d)=>`${n}, expected back ${d}`,
 dash:'What was said vs. what happened',dashsub:'When a player returns, the site compares the first recorded estimate with the actual return date. 10% tolerance.',dashEmpty:d=>`Tracking started on ${d}. No player has returned since. Rows appear here automatically when the daily update records a return.`,
 measured:'Returns measured',inr:'Within estimate',late:'Later than estimate',early:'Earlier than estimate',estAct:(e,a)=>`estimate ${e} days · actual ${a}`,
 pos:{G:'Guard',F:'Forward',C:'Center'},since:n=>`(${n} days ago)`,notpub:'Not published',club:'Team',official:'Official',noclub:'No official statement with a timeline found',nopost:'No post found',topost:d=>`to the post (${d})`,
 details:'Details',lastupd:'Last update',links:'Links',espncard:'ESPN player card',hist:'Injury history',nohist:'No earlier injuries saved for this player yet.',hFrom:'Injured',hEnd:'Returned',hDays:'Days',hurtAt:'Injured',close:'Close',loc:l=>`Injury location: ${l}`,
 src:'<b>Sources:</b> the ESPN injury report (status, injury type and expected return), team statements as reported, and posts by Dr. Ribu Thomas PT, DPT (<a href="https://x.com/Ribu18">Ribu18 on X</a>), with a link to each post, and injury news from <a href="https://x.com/ShamsCharania">Shams Charania</a>, <a href="https://x.com/Rotowirenba">RotoWire NBA</a>, <a href="https://x.com/UnderdogNBA">Underdog NBA</a> and <a href="https://x.com/NBAInjuryAlert">NBA Injury Alert</a> on X. "Expected return" is an ESPN estimate, not an official statement. Ribu18 notes are his own estimates.',
 back:'Back to all teams',regsel:r=>`Showing only ${r} injuries.`,regall:'Show whole body',clearall:'Clear all',pick:'Pick a team',picksub:'Click a logo to open that team\'s injury page. The red number: players on the injury report now.',squad:'Injured players',squadsub:'Click a player for full details and to see the injury on the figure.',injN:n=>n?`${n} injured`:'No injuries',teamTitle:n=>`${n} injuries`,
 a11y:'<b>Accessibility:</b> the site aims to meet WCAG 2.1 level AA. Keyboard navigation works (Tab, Enter, Esc).'}};
let LANG = 'he';
try { LANG = localStorage.getItem('nba-lang') === 'en' ? 'en' : 'he'; } catch (e) {}
const t = (k, ...a) => { const v = STR[LANG][k]; return typeof v === 'function' ? v(...a) : v; };

/* ---------- injury words ---------- */
const TYPE_HE = {Knee:'ברך',Ankle:'קרסול',Hamstring:'ירך אחורית',Foot:'כף רגל',Shoulder:'כתף',Calf:'שוק',Achilles:'גיד אכילס',Toe:'בוהן',Back:'גב',Illness:'מחלה',Hand:'כף יד',Leg:'רגל',Heel:'עקב',Thumb:'אגודל',Abdomen:'בטן',Groin:'מפשעה',Ribs:'צלעות',"Coach's Decision":'החלטת מאמן',Concussion:'זעזוע מוח',Undisclosed:'לא נמסר',Hip:'אגן',Suspension:'הרחקה',Wrist:'שורש כף היד',Elbow:'מרפק',Neck:'צוואר',Quadriceps:'ירך קדמית',Thigh:'ירך',Eye:'עין',Face:'פנים',Finger:'אצבע',Chest:'חזה',Rest:'מנוחה',Personal:'סיבה אישית'};
const DET_HE = {Bruise:'חבלה',Strain:'מתיחה',Fracture:'שבר',Soreness:'כאבים',Surgery:'ניתוח',Sprain:'נקע',Inflammation:'דלקת',Tendinitis:'דלקת בגיד',Spasms:'עוויתות',Tear:'קרע','Pinched Nerve':'עצב לחוץ','Stress reaction':'תגובת עומס','Herniated disc':'פריצת דיסק','Plantar fasciitis':'דלקת בפסיה הפלנטרית',Contusion:'חבלה',Dislocation:'פריקה',Tightness:'תפיסה','Not Specified':''};
const SIDE = {he:{Left:'שמאל',Right:'ימין'},en:{Left:'left',Right:'right'}};
const STATUS = {'Out':['out','out'],'Day-To-Day':['dtd','dtd'],'Suspension':['susp','oth']};
/* region: [Hebrew, English, x, y] on the 220x430 figure (viewer's view; player's left is x>110) */
const REGION = {
  head:['ראש','Head',110,30], shoulder:['כתף','Shoulder',64,84], hand:['כף יד ואגודל','Hand and thumb',34,232], back:['גב','Back',84,128], ribs:['צלעות','Ribs',138,128],
  abdomen:['בטן','Abdomen',110,162], hip:['אגן','Hip',76,200], groin:['מפשעה','Groin',110,222], hamstring:['ירך אחורית','Hamstring',90,246],
  knee:['ברך','Knee',92,302], calf:['שוק','Calf',129,345], leg:['רגל (לא פורט)','Leg (unspecified)',129,318], ankle:['קרסול','Ankle',92,392],
  achilles:['גיד אכילס ועקב','Achilles and heel',129,386], foot:['כף רגל ובוהן','Foot and toe',130,414], other:['לא פציעה גופנית','Not a body injury',0,0]
};
const TYPE_REG = {Concussion:'head',Head:'head',Eye:'head',Face:'head',Neck:'head',Shoulder:'shoulder',Elbow:'shoulder',Hand:'hand',Thumb:'hand',Wrist:'hand',Finger:'hand',Back:'back',Ribs:'ribs',Chest:'ribs',Abdomen:'abdomen',Hip:'hip',Groin:'groin',Hamstring:'hamstring',Quadriceps:'hamstring',Thigh:'hamstring',Knee:'knee',Calf:'calf',Leg:'leg',Ankle:'ankle',Achilles:'achilles',Heel:'achilles',Foot:'foot',Toe:'foot'};
const reg = ty => TYPE_REG[ty] || 'other';
const rName = k => REGION[k][LANG === 'he' ? 0 : 1];

/* ---------- dates: local, never UTC ---------- */
const pad = n => String(n).padStart(2,'0');
const now = new Date();
const TODAY = `${now.getFullYear()}-${pad(now.getMonth()+1)}-${pad(now.getDate())}`;
const dnum = s => { const [y,m,d] = s.split('-').map(Number); return Date.UTC(y,m-1,d)/864e5; };
const days = (a,b) => Math.round(dnum(b) - dnum(a));
const MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const fmt = s => !s ? '' : LANG === 'he' ? s.split('-').reverse().join('.') : `${MON[+s.slice(5,7)-1]} ${+s.slice(8)}, ${s.slice(0,4)}`;
const fmtS = s => !s ? '' : LANG === 'he' ? `${+s.slice(8)}.${+s.slice(5,7)}` : `${MON[+s.slice(5,7)-1]} ${+s.slice(8)}`;

/* ---------- data ---------- */
const TEAMS = Object.fromEntries(D.teams.map(x => [x[0], {ab:x[0], n:x[1], c:'#'+x[2], a:'#'+x[3]}]));
const cur = p => p.inj.find(i => !i.end);
const P = D.players.filter(cur).map(p => ({...p, c: cur(p)}));
const tName = ab => TEAMS[ab]?.n || ab;
const typeTxt = i => LANG === 'he'
  ? [TYPE_HE[i.type] || i.type, DET_HE[i.det] ?? i.det, SIDE.he[i.side]].filter(Boolean).join(', ')
  : [i.type, i.det && i.det !== 'Not Specified' ? i.det.toLowerCase() : '', SIDE.en[i.side]].filter(Boolean).join(', ');
const loc = (i, k) => LANG === 'he' ? i[k] : (i[k + '_en'] || '');

/* ---------- state ---------- */
const st = {team:'', status:'all', region:'', q:'', sort:'soon'};
const fromHash = () => { const h = location.hash.slice(1).toUpperCase(); st.team = TEAMS[h] ? h : ''; };

/* ---------- body figure ---------- */
const figure = () => `
<g class="lim">
 <circle cx="110" cy="32" r="22"/><rect x="102" y="50" width="16" height="16" rx="4"/>
 <path d="M66 72 Q40 120 44 150 L36 226" fill="none" stroke="var(--fig)" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>
 <path d="M154 72 Q180 120 176 150 L184 226" fill="none" stroke="var(--fig)" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>
 <path d="M90 258 L92 330 L92 402" fill="none" stroke="var(--fig)" stroke-width="21" stroke-linecap="round"/>
 <path d="M130 258 L128 330 L128 402" fill="none" stroke="var(--fig)" stroke-width="21" stroke-linecap="round"/>
 <ellipse cx="88" cy="414" rx="17" ry="8"/><ellipse cx="132" cy="414" rx="17" ry="8"/>
</g>
<path class="jer" d="M72 62 L148 62 Q160 70 162 84 L152 192 L68 192 L58 84 Q60 70 72 62Z"/>
<path class="jer" d="M66 186 L154 186 L158 266 L116 266 L110 236 L104 266 L62 266Z"/>
<path d="M92 62 Q110 84 128 62" fill="none" stroke="var(--bg)" stroke-width="3"/>`;

/* team roundel: team colours and abbreviation (no official logo files) */
const lum = h => { const n = parseInt(h.slice(1),16), c = [n>>16,(n>>8)&255,n&255].map(v => { v/=255; return v<=.03928 ? v/12.92 : ((v+.055)/1.055)**2.4; }); return .2126*c[0]+.7152*c[1]+.0722*c[2]; };
const onC = h => lum(h) > .4 ? '#111' : '#fff';
function badge(ab, cls=''){
  const x = TEAMS[ab]; if (!x) return '';
  return `<span class="badge logo ${cls}" style="--tc:${x.c}"><img src="logos/${esc(ab)}.webp" alt="" loading="lazy" decoding="async"></span>`;
}
/* player figure: a bobblehead toy in team colours, initials on the chest, injury spot on the body */
const initials = n => n.replace(/\b(Jr|Sr|II|III|IV)\.?$/,'').split(/[\s-]+/).filter(Boolean).map(w => w[0]).slice(0,2).join('').toUpperCase();
const DREG = {head:[110,90],shoulder:[67,170],hand:[56,269],back:[96,202],ribs:[128,211],abdomen:[110,224],hip:[85,251],groin:[110,269],hamstring:[92,287],knee:[85,323],calf:[84,340],leg:[84,340],ankle:[84,361],achilles:[85,356],foot:[74,385]};
function doll(p, i, big){
  if ((window.NBA_DATA.skin||{})[p.id]){
    const k = i ? reg(i.type) : 'other'; let spot = '';
    if (i && DREG[k]){
      let [sx,sy] = DREG[k];
      if (sx !== 110 && i.side === 'Left') sx = Math.max(sx, 220-sx);
      if (sx !== 110 && i.side === 'Right') sx = Math.min(sx, 220-sx);
      spot = `<g class="spot ${i.status==='Out'?'':'dtd'}"><circle class="ring" cx="${sx}" cy="${sy}" r="13"/><circle cx="${sx}" cy="${sy}" r="9"/></g>` + (big ? `<text class="spotl" x="${sx > 110 ? sx - 18 : sx + 18}" y="${sy}" text-anchor="${sx > 110 ? 'end' : 'start'}">${esc(rName(k))}</text>` : '');
    }
    return `<svg class="doll photo ${big?'big':''}" viewBox="0 0 220 430" role="img" aria-label="${esc(p.n)}${i ? ', ' + esc(t('loc', rName(k))) : ''}"><ellipse cx="110" cy="424" rx="64" ry="6" class="shadow"/><image href="dolls/${p.id}.webp" x="0" y="0" width="220" height="430"/>${spot}</svg>`;
  }
  const sk = (window.NBA_DATA.skin||{})[p.id];
  const x = TEAMS[p.team] || {c:'#444', a:'#ccc'}, c = x.c, a = (x.a.toLowerCase() === c.toLowerCase()) ? '#fff' : x.a, ink = onC(c);
  const hurtNow = i && !i.end && i.status === 'Out';
  let spot = '';
  const k = i ? reg(i.type) : 'other';
  if (i && k !== 'other'){
    let [,,sx,sy] = REGION[k];
    if (k === 'head') sy = 46;
    if (sx !== 110 && i.side === 'Left') sx = Math.max(sx, 220-sx);
    if (sx !== 110 && i.side === 'Right') sx = Math.min(sx, 220-sx);
    spot = `<g class="spot ${i.status==='Out'?'':'dtd'}"><circle class="ring" cx="${sx}" cy="${sy}" r="13"/><circle cx="${sx}" cy="${sy}" r="9"/></g>` + (big ? `<text class="spotl" x="${sx > 110 ? sx - 18 : sx + 18}" y="${sy}" text-anchor="${sx > 110 ? 'end' : 'start'}">${esc(rName(k))}</text>` : '');
  }
  return `<svg class="doll ${big?'big':''}" viewBox="0 0 220 430"${sk ? ` style="--skin:${sk}"` : ''} role="img" aria-label="${esc(p.n)}${i ? ', ' + esc(t('loc', rName(k))) : ''}">
 <ellipse cx="110" cy="420" rx="70" ry="9" class="shadow"/>
 <g class="limbs">
  <path d="M68 104 Q42 150 46 178 L40 248"/><path d="M152 104 Q178 150 174 178 L180 248"/>
  <path d="M92 290 L94 350 L94 400"/><path d="M128 290 L126 350 L126 400"/>
 </g>
 <rect x="80" y="372" width="28" height="26" rx="6" fill="#fff"/><rect x="112" y="372" width="28" height="26" rx="6" fill="#fff"/>
 <rect x="80" y="378" width="28" height="4" fill="${c}"/><rect x="112" y="378" width="28" height="4" fill="${c}"/>
 <path d="M76 398 h34 q4 14 -6 16 h-30 q-6 -6 2 -16z" fill="#222"/><path d="M110 398 h34 q8 10 2 16 h-30 q-10 -2 -6 -16z" fill="#222"/>
 <path d="M74 92 L146 92 Q160 100 162 114 L154 222 L66 222 L58 114 Q60 100 74 92Z" fill="${c}"/>
 <path d="M90 92 Q110 120 130 92" fill="none" stroke="${a}" stroke-width="5"/>
 <path d="M74 92 Q66 104 66 118 M146 92 Q154 104 154 118" fill="none" stroke="${a}" stroke-width="4"/>
 <text x="110" y="150" text-anchor="middle" font-family="Rubik,sans-serif" font-weight="800" font-size="15" fill="${ink}">${esc(p.team)}</text>
 <text x="110" y="190" text-anchor="middle" font-family="Rubik,sans-serif" font-weight="800" font-size="34" fill="${ink}">${esc(initials(p.n))}</text>
 <path d="M64 216 L156 216 L160 296 L118 296 L110 262 L102 296 L60 296Z" fill="${c}"/>
 <path d="M64 222 L156 222" stroke="${a}" stroke-width="5"/>
 <path d="M60 290 L102 290 M118 290 L160 290" stroke="${a}" stroke-width="4"/>
 <rect x="100" y="70" width="20" height="26" rx="6" class="skin"/>
 ${sk ? `<g class="head"><image href="heads/${p.id}.webp" x="46" y="-6" width="128" height="154"/></g>` : `<g class="head"><circle cx="110" cy="46" r="44" class="skin"/>
  <ellipse cx="94" cy="44" rx="5" ry="6" fill="#222"/><ellipse cx="126" cy="44" rx="5" ry="6" fill="#222"/>
  <path d="M96 64 Q110 ${hurtNow ? 58 : 74} 124 64" fill="none" stroke="#222" stroke-width="3.5" stroke-linecap="round"/>
  <path d="M68 34 Q110 -8 152 34 Q140 18 110 16 Q80 18 68 34Z" fill="${c}"/><path d="M68 34 Q110 22 152 34" fill="none" stroke="${a}" stroke-width="4"/>
 </g>`}
 ${spot}
</svg>`;
}

const base = () => P.filter(p => !st.team || p.team === st.team);
function drawBody(){
  const cnt = {};
  base().forEach(p => { const r = reg(p.c.type); cnt[r] = (cnt[r]||0) + 1; });
  const body = Object.entries(cnt).filter(([k]) => k !== 'other').sort((a,b) => b[1]-a[1]);
  const max = Math.max(1, ...body.map(([,v]) => v));
  $('#body').setAttribute('aria-label', t('bodyaria'));
  $('#body').innerHTML = figure() + body.map(([k,v]) => {
    const [,,x,y] = REGION[k], r = 9 + 15*Math.sqrt(v/max);
    return `<g class="bub ${st.region===k?'sel':''}" data-r="${k}" tabindex="0" role="button" aria-label="${esc(rName(k))}: ${esc(t('hurt',v))}"><circle cx="${x}" cy="${y}" r="${r.toFixed(1)}"/><text x="${x}" y="${y}">${v}</text></g>`;
  }).join('');
  const tot = Object.values(cnt).reduce((a,b)=>a+b,0);
  $('#bodysub').textContent = (st.team ? tName(st.team) + ': ' : '') + t('bodysub', tot);
  $('#regions').innerHTML = Object.entries(cnt).sort((a,b)=>b[1]-a[1]).map(([k,v]) =>
    `<li><button type="button" data-r="${k}" aria-pressed="${st.region===k}">${esc(rName(k))} ${v}${st.region===k?' ✕':''}</button></li>`).join('');
  const rc = $('#regclear'); rc.hidden = !st.region;
  rc.innerHTML = st.region ? `<span>${esc(t('regsel', rName(st.region)))}</span><button type="button" id="regx">✕ ${esc(t('regall'))}</button>` : '';
}

/* ---------- list ---------- */
function filtered(){
  const q = st.q.trim().toLowerCase();
  const L = base().filter(p =>
    (st.status === 'all' || p.c.status === st.status) &&
    (!st.region || reg(p.c.type) === st.region) &&
    (!q || [p.n, tName(p.team), p.team, typeTxt(p.c), p.c.type, TYPE_HE[p.c.type] || ''].some(s => s.toLowerCase().includes(q))));
  const S = {soon:(a,b)=>(a.c.ret||'9').localeCompare(b.c.ret||'9'), far:(a,b)=>(b.c.ret||'').localeCompare(a.c.ret||''),
             team:(a,b)=>tName(a.team).localeCompare(tName(b.team)) || a.n.localeCompare(b.n), upd:(a,b)=>b.c.upd.localeCompare(a.c.upd)};
  return L.sort(S[st.sort]);
}
const retCell = i => {
  if (!i.ret) return `<span class="mut">${t('unknown')}</span>`;
  const d = days(TODAY, i.ret), w = Math.max(3, Math.min(100, d/120*100));
  const lbl = d < 0 ? t('past') : d === 0 ? t('today') : t('inN', d);
  return `<div class="rt"><span>${fmt(i.ret)} · ${lbl}</span><div class="bar"><i style="width:${w}%"></i></div></div>`;
};
const stChip = s => { const v = STATUS[s] || [null,'oth']; return `<span class="st ${v[1]}">${esc(v[0] ? t(v[0]) : s)}</span>`; };
const teamTag = ab => `<span class="tm"><i style="background:${TEAMS[ab]?.c||'#888'}"></i>${esc(tName(ab))}</span>`;

function renderList(){
  const L = filtered();
  $('#list tbody').innerHTML = L.map(p => `<tr data-id="${esc(p.id)}" tabindex="0" role="button" aria-label="${esc(t('open', p.n))}">
    <td data-l="${t('player')}"><div><div class="pn">${esc(p.n)}</div>${teamTag(p.team)}</div></td>
    <td data-l="${t('injury')}">${esc(typeTxt(p.c))}</td>
    <td data-l="${t('status')}">${stChip(p.c.status)}</td>
    <td data-l="${t('ret')}">${retCell(p.c)}</td>
    <td data-l="Ribu18">${p.c.rb ? `<span class="rb">${t('has')}</span>` : '<span class="mut">—</span>'}</td></tr>`).join('');
  $('#empty').hidden = L.length > 0;
  const act = [];
  if (st.region) act.push(['region', rName(st.region)]);
  if (st.q) act.push(['q', `"${st.q}"`]);
  if (st.status !== 'all') act.push(['status', t(STATUS[st.status][0])]);
  if (act.length > 1) act.push(['all', t('clearall')]);
  $('#active').innerHTML = `<span class="mut">${t('players', L.length)}${act.length ? ' ·' : ''}</span>` + act.map(([k,l]) => `<button type="button" data-clear="${k}" aria-label="${esc(t('remove', l))}">${esc(l)} ✕</button>`).join('');
}


function renderCal(){
  const H = 60, L = base().filter(p => p.c.ret && days(TODAY,p.c.ret) >= 0 && days(TODAY,p.c.ret) <= H).sort((a,b)=>a.c.ret.localeCompare(b.c.ret));
  $('#reth').textContent = (st.team ? tName(st.team) + ': ' : '') + t('reth', L.length);
  const tick = [0,15,30,45,60].map(d => { const x = new Date(now.getFullYear(), now.getMonth(), now.getDate()+d); const s = `${x.getFullYear()}-${pad(x.getMonth()+1)}-${pad(x.getDate())}`; return `<span style="inset-inline-start:${d/H*100}%">${fmtS(s)}</span>`; }).join('');
  $('#cal').innerHTML = L.length ? `<div class="axis" aria-hidden="true"><span></span><div>${tick}</div><span></span></div>` + L.map(p => {
    const d = days(TODAY, p.c.ret);
    return `<div class="crow" data-id="${esc(p.id)}" role="button" tabindex="0" aria-label="${esc(t('calAria', p.n, fmt(p.c.ret)))}">
      <span class="who">${esc(p.n)} <small>${esc(p.team)}</small></span>
      <span class="ctrack"><i class="${p.c.status==='Out'?'':'d'}" style="width:${Math.max(1.5,d/H*100)}%"></i></span>
      <span class="dt">${fmtS(p.c.ret)} · ${t('days', d)}</span></div>`;
  }).join('') : `<p class="mut">${t('noret')}</p>`;
}

function renderDash(){
  const R = [];
  D.players.filter(p => !st.team || p.team === st.team).forEach(p => p.inj.forEach(i => { if (i.end && i.ret0){ const s = i.from || i.upd; R.push({p, i, est:days(s,i.ret0), act:days(s,i.end)}); } }));
  if (!R.length){ $('#dash').innerHTML = `<div class="box"><p class="mut" style="margin:0">${esc(t('dashEmpty', fmt(D.updated)))}</p></div>`; return; }
  const cls = r => r.act > r.est*1.1 ? ['late','var(--out)'] : r.act < r.est*.9 ? ['early','var(--early)'] : ['inr','var(--ok)'];
  const n = k => R.filter(r => cls(r)[0] === k).length;
  $('#dash').innerHTML = `<div class="box"><div class="tiles"><div class="tile"><b>${R.length}</b><span>${t('measured')}</span></div><div class="tile"><b>${n('inr')}</b><span>${t('inr')}</span></div><div class="tile"><b>${n('late')}</b><span>${t('late')}</span></div><div class="tile"><b>${n('early')}</b><span>${t('early')}</span></div></div>` +
    R.sort((a,b)=>b.i.end.localeCompare(a.i.end)).map(r => { const c = cls(r), mx = Math.max(r.est, r.act, 1);
      return `<div class="drow"><span><b>${esc(r.p.n)}</b> <small class="mut">${esc(typeTxt(r.i))}</small></span>
      <span class="ctrack"><i style="width:${r.est/mx*100}%;background:#90caf9"></i><i style="width:${r.act/mx*100}%;background:${c[1]};height:4px;top:6px"></i></span>
      <span style="color:${c[1]};font-weight:700">${t(c[0])}<br><small class="mut">${t('estAct', r.est, r.act)}</small></span></div>`; }).join('') + '</div>';
}

/* ---------- player dialog ---------- */
const dlg = $('#dlg');
let openId = '';
function show(id){
  const p = D.players.find(x => x.id === id); if (!p) return;
  openId = id;
  const i = cur(p) || p.inj[0], tm = TEAMS[p.team] || {c:'#333'};
  $('#dhead').style.background = tm.c;
  $('#dname').textContent = p.n;
  $('#dsub').textContent = `${tName(p.team)} · ${t('pos')[p.pos] || p.pos}`;
  const row = (k,v) => v ? `<dt>${k}</dt><dd>${v}</dd>` : '';
  const he = s => `<span lang="he" dir="rtl">${esc(s)}</span>`;
  const txt = k => esc(loc(i, k));
  const past = p.inj.filter(x => x.end);
  $('#dbody').innerHTML = `<div class="dgrid"><div class="mini">${doll(p, i, true)}</div><dl class="facts">
    ${row(t('injury'), esc(typeTxt(i)))}
    ${row(t('status'), stChip(i.status))}
    ${row(t('hurtAt'), i.from ? fmt(i.from) + ` <span class="mut">${t('since', days(i.from,TODAY))}</span>` : `<span class="mut">${t('notpub')}</span>`)}
    ${row(t('ret'), i.ret ? `<span class="src s-espn">ESPN</span>${fmt(i.ret)}` : '')}
    ${row(t('club'), loc(i,'club') ? `<span class="src s-club">${t('official')}</span>${txt('club')}` : (i.club && LANG==='en' ? `<span class="src s-club">${t('official')}</span>${he(i.club)}` : `<span class="mut">${t('noclub')}</span>`))}
    ${row('Ribu18', i.rb ? `<span class="src s-rb">Ribu18</span>${loc(i,'rb') ? txt('rb') : he(i.rb)} <a href="${esc(i.rbu)}">${t('topost', fmt(i.rbd))}</a>` : `<span class="mut">${t('nopost')}</span>`)}
    ${row(t('details'), loc(i,'note') ? txt('note') : (i.note && LANG==='en' ? he(i.note) : ''))}
    ${row(t('lastupd'), fmt(i.upd))}
    ${row(t('links'), `<a href="https://www.espn.com/nba/player/_/id/${esc(p.id)}">${t('espncard')}</a>`)}
  </dl></div>
  <div class="hist"><h3>${t('hist')}</h3>${past.length ? `<div class="scroll"><table><thead><tr><th>${t('injury')}</th><th>${t('hFrom')}</th><th>${t('hEnd')}</th><th>${t('hDays')}</th></tr></thead><tbody>${past.map(x=>`<tr><td>${esc(typeTxt(x))}</td><td>${fmt(x.from||x.upd)}</td><td>${fmt(x.end)}</td><td>${days(x.from||x.upd,x.end)}</td></tr>`).join('')}</tbody></table></div>` : `<p class="mut">${t('nohist')}</p>`}</div>`;
  if (!dlg.open) dlg.showModal();
}
$('#dx').onclick = () => dlg.close();
dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
dlg.addEventListener('close', () => { openId = ''; });

/* ---------- language ---------- */
function applyLang(){
  const he = LANG === 'he';
  document.documentElement.lang = LANG; document.documentElement.dir = he ? 'rtl' : 'ltr';
  document.title = st.team ? t('teamTitle', tName(st.team)) : t('title');
  document.querySelectorAll('[data-t]').forEach(el => { const v = t(el.dataset.t); if (v != null) el.innerHTML = v; });
  document.querySelectorAll('.flag').forEach(b => b.setAttribute('aria-pressed', b.dataset.lang === LANG));
  $('#upd').textContent = t('asof', fmt(D.updated));
  $('#q').placeholder = t('ph');
  $('#dx').setAttribute('aria-label', t('close'));
  $('#status').setAttribute('aria-label', t('status'));
  $('#sort').innerHTML = [['soon','soon'],['far','far'],['team','byt'],['upd','upd']].map(([v,k]) => `<option value="${v}">${t(k)}</option>`).join('');
  $('#status').innerHTML = [['all','all'],['Out','out'],['Day-To-Day','dtd']].map(([v,k]) => `<button type="button" class="chip" data-s="${v}" aria-pressed="${st.status===v}">${t(k)}</button>`).join('');
  render();
  if (openId) show(openId);
}
document.querySelector('.langs').onclick = e => { const b = e.target.closest('[data-lang]'); if (!b || b.dataset.lang === LANG) return; LANG = b.dataset.lang; try { localStorage.setItem('nba-lang', LANG); } catch (er) {} applyLang(); };

/* ---------- render + events ---------- */
function renderBadges(){
  $('#badges').innerHTML = Object.values(TEAMS).sort((a,b)=>a.n.localeCompare(b.n)).map(x => { const n = P.filter(p => p.team === x.ab).length;
    return `<a class="bdg" href="#${x.ab.toLowerCase()}" aria-label="${esc(x.n)}, ${esc(t('injN', n))}">${badge(x.ab)}${n ? `<span class="cnt">${n}</span>` : ''}<b>${esc(x.n)}</b><small>${esc(t('injN', n))}</small></a>`; }).join('');
}
function renderCards(){
  const L = base().sort((a,b) => (a.c.status==='Out'?0:1)-(b.c.status==='Out'?0:1) || (b.c.ret||'').localeCompare(a.c.ret||''));
  $('#cards').innerHTML = L.map(p => `<div class="card" data-id="${esc(p.id)}" role="button" tabindex="0" aria-label="${esc(t('open', p.n))}">
    ${stChip(p.c.status)}${doll(p, p.c, false)}<b>${esc(p.n)}</b><small>${esc(typeTxt(p.c))}</small><small class="mut">${p.c.ret ? t('ret') + ': ' + fmtS(p.c.ret) : ''}</small></div>`).join('');
}
function renderHead(){
  const L = base(), x = TEAMS[st.team];
  const nOut = L.filter(p => p.c.status === 'Out').length, nD = L.filter(p => p.c.status === 'Day-To-Day').length;
  const nLong = L.filter(p => p.c.ret && days(TODAY, p.c.ret) > 30).length;
  $('#kpis').innerHTML = [[L.length,'k1',''],[nOut,'k2','o'],[nD,'k3','d'],[nLong,'k4','']].map(([v,k,c]) => `<div class="kpi ${c}"><b>${v}</b><span>${t(k)}</span></div>`).join('');
  const top = $('.top');
  top.style.background = x ? x.c : ''; top.style.color = x ? onC(x.c) : '';
  $('#h1').textContent = x ? t('teamTitle', x.n) : t('title');
  $('#hbadge').innerHTML = x ? badge(x.ab, 'hb') : '';
  $('#back').hidden = !x; $('#fab').hidden = !x;
  $('#home').hidden = !!x; $('#dollsec').hidden = !x;
  document.title = x ? t('teamTitle', x.n) : t('title');
}
function render(){ $('#sort').value = st.sort; renderHead(); renderBadges(); drawBody(); renderList(); renderCal(); renderCards(); renderDash(); }
const setTeam = ab => { st.team = ab; st.region = ''; history.replaceState(null, '', ab ? '#' + ab.toLowerCase() : location.pathname + location.search); render(); window.scrollTo(0, 0); };
$('#sort').onchange = e => { st.sort = e.target.value; renderList(); };
$('#q').oninput = e => { st.q = e.target.value; renderList(); };
$('#status').onclick = e => { const b = e.target.closest('[data-s]'); if (!b) return; st.status = b.dataset.s; document.querySelectorAll('#status .chip').forEach(x => x.setAttribute('aria-pressed', x === b)); renderList(); };
const pickRegion = k => { st.region = st.region === k ? '' : k; drawBody(); renderList(); };
$('#body').addEventListener('click', e => { const g = e.target.closest('[data-r]'); if (g) pickRegion(g.dataset.r); });
$('#regclear').onclick = e => { if (e.target.closest('#regx')) { st.region = ''; drawBody(); renderList(); } };
$('#regions').onclick = e => { const b = e.target.closest('[data-r]'); if (b) pickRegion(b.dataset.r); };
$('#active').onclick = e => { const b = e.target.closest('[data-clear]'); if (!b) return; const k = b.dataset.clear;
  if (k === 'q' || k === 'all') { st.q = ''; $('#q').value = ''; }
  if (k === 'region' || k === 'all') st.region = '';
  if (k === 'status' || k === 'all') { st.status = 'all'; document.querySelectorAll('#status .chip').forEach(x => x.setAttribute('aria-pressed', x.dataset.s === 'all')); }
  render(); };
document.addEventListener('click', e => { const r = e.target.closest('[data-id]'); if (r && !e.target.closest('a')) show(r.dataset.id); });
document.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && e.target.matches?.('[role=button]:not(button)')) { e.preventDefault(); e.target.dispatchEvent(new MouseEvent('click', {bubbles:true})); } });
window.addEventListener('hashchange', () => { fromHash(); st.region = ''; render(); window.scrollTo(0, 0); });
$('#back').onclick = $('#fab').onclick = e => { e.preventDefault(); setTeam(''); scrollTo(0,0); };
fromHash(); applyLang();
}
