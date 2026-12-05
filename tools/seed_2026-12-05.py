# Seed snapshot: ESPN NBA injury report, read 2026-12-05 (site.api.espn.com/apis/site/v2/sports/basketball/nba/injuries)
# Row: team, name, pos, espn_id, status, updated, type, location, detail, side, espn_return_estimate
import json, sys
TEAMS = [["ATL","Atlanta Hawks","c8102e","fdb927"],["BOS","Boston Celtics","008348","ffffff"],["BKN","Brooklyn Nets","000000","ffffff"],["CHA","Charlotte Hornets","008ca8","1d1060"],["CHI","Chicago Bulls","ce1141","000000"],["CLE","Cleveland Cavaliers","860038","bc945c"],["DAL","Dallas Mavericks","0064b1","bbc4ca"],["DEN","Denver Nuggets","0e2240","fec524"],["DET","Detroit Pistons","1d428a","c8102e"],["GS","Golden State Warriors","fdb927","1d428a"],["HOU","Houston Rockets","ce0e2d","000000"],["IND","Indiana Pacers","0c2340","ffd520"],["LAC","LA Clippers","12173f","c8102e"],["LAL","Los Angeles Lakers","552583","fdb927"],["MEM","Memphis Grizzlies","5d76a9","12173f"],["MIA","Miami Heat","98002e","000000"],["MIL","Milwaukee Bucks","00471b","eee1c6"],["MIN","Minnesota Timberwolves","266092","79bc43"],["NO","New Orleans Pelicans","0a2240","b4975a"],["NY","New York Knicks","1d428a","f58426"],["OKC","Oklahoma City Thunder","007ac1","ef3b24"],["ORL","Orlando Magic","0150b5","9ca0a3"],["PHI","Philadelphia 76ers","1d428a","e01234"],["PHX","Phoenix Suns","29127a","e56020"],["POR","Portland Trail Blazers","e03a3e","000000"],["SAC","Sacramento Kings","5a2d81","6a7a82"],["SA","San Antonio Spurs","000000","c4ced4"],["TOR","Toronto Raptors","d91244","000000"],["UTAH","Utah Jazz","4e008e","79a3dc"],["WSH","Washington Wizards","e31837","002b5c"]]
R = """ATL|Luguentz Dort|G|4397020|Day-To-Day|2026-12-05|Shoulder|Arm|Bruise|Left|2026-12-08
ATL|Asa Newell|F|4873201|Out|2026-11-17|Toe|Leg||Left|2027-03-17
ATL|CJ McCollum|G|2490149|Out|2026-11-17|Calf|Leg|Strain|Left|2026-12-19
ATL|Mouhamed Gueye|F|4712863|Out|2026-11-13|Foot|Leg|Fracture|Left|2026-12-19
ATL|Henri Veesaar|C|5105571|Out|2026-09-21|Knee|Leg||Right|2027-07-01
BKN|Moritz Wagner|C|3150844|Out|2026-11-30|Knee|Leg|Soreness|Left|2026-12-07
BKN|Nolan Traore|G|5279130|Out|2026-11-23|Hamstring|Leg|Strain|Right|2027-01-27
CHA|Dennis Schroder|G|3032979|Out|2026-11-24|Hamstring|Leg|Strain|Left|2026-12-12
CHA|Kon Knueppel|G|5061575|Out|2026-11-08|Hamstring|Leg|Strain|Left|2026-12-12
CHI|Norman Powell|G|2595516|Out|2026-12-05|Hamstring|Leg|Strain|Right|2026-12-10
CHI|Caleb Wilson|F|5095151|Out|2026-11-12|Hand|Arm|Fracture|Right|2026-12-13
CLE|Norchad Omier|C|4702134|Out|2026-12-01|Foot|Leg|Surgery||2027-01-13
CLE|Nae'Qwan Tomlin|F|5106268|Out|2026-11-30|Back|Torso|Stress reaction||2026-12-15
CLE|Evan Mobley|C|4432158|Out|2026-11-30|Toe|Leg|Sprain|Left|2026-12-10
DAL|Marcus Sasser|G|4432107|Out|2026-12-05|Leg|Leg||Left|2026-12-14
DAL|Caleb Martin|F|3138160|Out|2026-12-05|Ankle|Leg|Sprain|Left|2026-12-14
DAL|Tarik Biberovic|F|5148538|Out|2026-12-01|Heel|Leg|Inflammation|Right|2026-12-19
DAL|Dereck Lively II|C|4683688|Out|2026-11-29|Foot|Leg|Surgery|Right|2026-12-14
DAL|Sergio de Larrea|F|5279129|Out|2026-11-26|Knee|Leg|Strain|Right|2026-12-14
DEN|Spencer Jones|F|4592427|Out|2026-12-02|Thumb|Arm|Sprain|Left|2026-12-17
DET|Cade Cunningham|G|4432166|Out|2026-12-04|Knee|Leg||Right|2026-12-13
DET|Jalen Duren|C|4433621|Out|2026-12-02|Ankle|Leg|Sprain|Left|2026-12-13
DET|Taurean Prince|F|2990962|Out|2026-11-24|Knee|Leg|Surgery|Right|2026-12-26
GS|Stephen Curry|G|3975|Out|2026-11-30|Abdomen|Torso|Tear|Right|2026-12-07
GS|Kristaps Porzingis|C|3102531|Out|2026-11-06|Illness|Other|||2027-01-02
GS|Moses Moody|G|4432171|Out|2026-10-16|Knee|Leg|Surgery|Left|2026-12-30
GS|Jimmy Butler III|F|6430|Out|2026-10-16|Knee|Leg|Surgery|Right|2027-01-02
IND|Quenton Jackson|G|4592829|Out|2026-12-04|Foot|Leg|Fracture|Left|2027-02-26
IND|T.J. McConnell|G|2530530|Day-To-Day|2026-12-03|Hamstring|Leg|||2026-12-07
IND|Tyrese Haliburton|G|4396993|Out|2026-12-02|Hamstring|Leg||Left|2026-12-07
IND|Ben Sheppard|G|4433076|Out|2026-10-28|Knee|Leg|Surgery|Left|2027-01-02
LAC|Yanic Konan Niederhauser|C|5108024|Out|2026-12-04|Toe|Leg|Soreness|Right|2026-12-10
LAC|Darius Garland|G|4396907|Day-To-Day|2026-12-03|Groin|Groin|Soreness|Right|2026-12-06
LAC|Brandon Ingram|F|3913176|Day-To-Day|2026-12-03|Achilles|Leg|||2026-12-06
LAC|Rui Hachimura|F|4066648|Day-To-Day|2026-12-03|Hamstring|Leg|Soreness||2026-12-06
LAC|Bradley Beal|G|6580|Out|2026-10-15|Knee|Leg|Inflammation|Right|2026-12-06
LAC|Jordan Miller|G|4396818|Out|2026-08-26|Shoulder|Arm|Surgery|Left|2027-03-02
LAL|Matisse Thybulle|G|3907498|Day-To-Day|2026-12-03|Ribs|Torso||Right|2026-12-06
MEM|Scotty Pippen Jr.|G|4431785|Out|2026-11-24|Back|Torso|Herniated disc||2026-12-12
MEM|Cameron Boozer|F|5041935|Out|2026-11-23|Ankle|Leg|Sprain|Right|2026-12-21
MEM|Jerami Grant|F|2991070|Out|2026-11-23|Calf|Leg|Strain|Left|2026-12-12
MEM|GG Jackson|F|5105550|Out|2026-11-17|Foot|Leg|Surgery|Left|2027-01-18
MEM|Richie Saunders|G|5105462|Out|2026-11-07|Knee|Leg|Surgery|Right|2027-01-18
MIA|Pelle Larsson|G|4601025|Day-To-Day|2026-12-05|Ankle|Leg|Sprain|Right|2026-12-07
MIL|Kasparas Jakucionis|G|5214640|Out|2026-12-03|Coach's Decision|Other|||2026-12-06
MIL|Cormac Ryan|G|4397114|Day-To-Day|2026-12-02|Ankle|Leg|Soreness|Left|2026-12-05
MIL|Myles Turner|C|3133628|Out|2026-11-30|Knee|Leg|Sprain|Right|2027-01-12
MIN|Rudy Gobert|C|3032976|Day-To-Day|2026-12-03|Foot|Leg|||2026-12-06
MIN|LaMelo Ball|G|4432816|Out|2026-12-02|Ankle|Leg|Sprain|Left|2026-12-06
MIN|Jaylen Clark|G|4432247|Out|2026-11-29|Hamstring|Leg|Strain|Right|2026-12-10
MIN|Donte DiVincenzo|G|3934673|Out|2026-11-24|Achilles|Leg|Surgery|Right|2027-01-03
MIN|Anthony Edwards|G|4594268|Out|2026-10-29|Knee|Leg|Surgery|Right|2026-12-21
NO|Jalen Green|G|4437244|Day-To-Day|2026-12-05|Illness|Other|||2026-12-07
NO|Herbert Jones|F|4277813|Day-To-Day|2026-12-03|Knee|Leg|Tendinitis|Right|2026-12-07
NO|Bennedict Mathurin|G|4683634|Day-To-Day|2026-12-03|Foot|Leg|Plantar fasciitis||2026-12-07
NO|Julian Reese|F|4683742|Day-To-Day|2026-11-25|Knee|Leg||Right|2026-12-06
NY|Jordan Clarkson|G|2528426|Day-To-Day|2026-12-05|Foot|Leg|Plantar fasciitis|Right|2026-12-06
NY|Karl-Anthony Towns|C|3136195|Day-To-Day|2026-12-05|Achilles|Leg|Soreness|Right|2026-12-06
NY|Andre Drummond|C|6585|Out|2026-12-05|Concussion|Head|||2026-12-06
NY|Jaden Akins|G|4683730|Day-To-Day|2026-12-05|Ankle|Leg||Right|2026-12-06
OKC|Ajay Mitchell|G|4900671|Day-To-Day|2026-12-03|Undisclosed|Other|||2026-12-06
OKC|Jaylin Williams|F|4432823|Out|2026-12-01|Back|Torso|Spasms||2026-12-10
OKC|Jalen Williams|G|4593803|Out|2026-11-23|Ankle|Leg|Surgery|Left|2027-03-02
OKC|Thomas Sorber|C|5061603|Out|2026-11-18|Knee|Leg|Surgery|Right|2027-01-31
OKC|Cason Wallace|G|4683692|Out|2026-10-31|Shoulder|Arm|Surgery|Left|2027-03-02
OKC|Chet Holmgren|C|4433255|Out|2026-10-31|Knee|Leg|Tear|Right|2027-01-02
ORL|Izaiyah Nelson|F|5107251|Out|2026-12-05|Ankle|Leg|Surgery|Left|2026-12-14
ORL|Noah Penda|F|5214637|Out|2026-12-05|Hamstring|Leg|Strain|Right|2026-12-14
ORL|Jonathan Isaac|F|4065654|Out|2026-12-05|Knee|Leg||Left|2026-12-14
ORL|Paolo Banchero|F|4432573|Out|2026-12-04|Ankle|Leg|Sprain|Right|2026-12-14
PHI|Dean Wade|F|3912848|Out|2026-12-03|Hamstring|Leg||Left|2026-12-12
PHI|Jaylen Brown|G|3917376|Out|2026-12-03|Hamstring|Leg||Left|2026-12-12
PHI|Ariel Hukporti|C|4871141|Out|2026-10-06|Achilles|Leg|Surgery|Right|2027-10-01
PHX|Dejounte Murray|G|3907497|Out|2026-12-03|Ankle|Leg|||2026-12-06
PHX|Mark Williams|C|4701232|Out|2026-09-11|Shoulder|Arm|Surgery|Left|2027-02-03
POR|Yang Hansen|C|5217746|Out|2026-12-05|Ankle|Leg|Sprain|Left|2026-12-12
POR|Robert Williams III|C|4066211|Out|2026-12-05|Illness|Other|||2026-12-05
POR|Jrue Holiday|G|3995|Day-To-Day|2026-12-05|Shoulder|Arm|Soreness|Left|2026-12-05
POR|Damian Lillard|G|6606|Out|2026-12-05|Calf|Leg|Soreness|Right|2026-12-12
POR|Vit Krejci|G|4578893|Out|2026-11-11|Ankle|Leg|Surgery|Left|2027-01-12
POR|Shaedon Sharpe|G|4914336|Out|2026-08-24|Knee|Leg|Surgery|Right|2027-03-02
SAC|Zach LaVine|G|3064440|Out|2026-12-02|Knee|Leg|Soreness|Right|2026-12-16
SAC|Ben Simmons|G|3907387|Out|2026-10-21|Achilles|Leg|Surgery|Right|2027-10-01
SA|Tobias Harris|F|6440|Out|2026-12-04|Calf|Leg|Strain|Left|2026-12-08
SA|Jayden Quaintance|F|5101845|Out|2026-12-03|Knee|Leg|Surgery|Right|2026-12-13
TOR|RJ Barrett|F|4395625|Out|2026-12-05|Hamstring|Leg|Strain|Right|2026-12-13
TOR|Kawhi Leonard|F|6450|Out|2026-12-04|Knee|Leg|Inflammation|Left|2026-12-13
TOR|Trayce Jackson-Davis|F|4431684|Day-To-Day|2026-12-03|Ankle|Leg|Sprain|Left|2026-12-07
UTAH|Josh Green|G|4432811|Day-To-Day|2026-12-04|Ankle|Leg|Sprain|Right|2026-12-06
UTAH|Svi Mykhailiuk|G|3133602|Out|2026-12-03|Calf|Leg|Strain|Left|2026-12-06
UTAH|Lauri Markkanen|F|4066336|Out|2026-11-11|Hand|Arm|Fracture|Right|2027-01-04
UTAH|Jaren Jackson Jr.|F|4277961|Out|2026-10-27|Knee|Leg|Tear|Right|2026-12-14
WSH|Tristan Vukcevic|F|4997537|Out|2026-12-02|Hip|Torso|Pinched Nerve|Left|2026-12-14
WSH|Felix Okpara|F|5105841|Suspension|2026-11-29|Suspension|Other|||2026-12-12
WSH|Justin Champagnie|F|4432907|Out|2026-10-28|Foot|Leg|Fracture|Right|2027-02-25
WSH|Jamir Watkins|G|4606840|Out|2026-07-30|Knee|Leg|Surgery|Left|2027-04-02"""

# Known injury start dates and team-stated timelines (from the ESPN/RotoWire report text, 2026-12-05).
# key: name -> dict(from=start date if stated, club=team statement in Hebrew, note=Hebrew summary)
EXTRA = {
 "Asa Newell": {"from":"2026-11-04","note":"קרע בצלחת הפלנטרית בבוהן הגדולה. עבר ניתוח, בדיקה חוזרת בעוד כ-4 חודשים."},
 "CJ McCollum": {"note":"מתיחה בשריר התאומים. יחמיץ לפחות 4 שבועות."},
 "Mouhamed Gueye": {"note":"שבר בכף הרגל, נותח ביולי. התחיל פעילות על המגרש, בדיקה חוזרת בעוד 4 שבועות."},
 "Henri Veesaar": {"from":"2026-09-15","club":"הקבוצה: קרע ברצועה הצולבת, יחמיץ את כל העונה","note":"קרע ברצועה הצולבת הקדמית בברך ימין."},
 "Nolan Traore": {"note":"מתיחה בירך האחורית. בדיקה חוזרת בעוד 8–10 שבועות."},
 "Kon Knueppel": {"from":"2026-11-04","club":"הקבוצה: בדיקה חוזרת בעוד 4 שבועות","note":"מתיחה בירך האחורית השמאלית."},
 "Caleb Wilson": {"from":"2026-11-11","note":"שבר בכף יד ימין, ניתוח. צפי 4–6 שבועות."},
 "Nae'Qwan Tomlin": {"note":"תגובת עומס בגב התחתון. בדיקה אחרונה לא הראתה שיפור."},
 "Evan Mobley": {"from":"2026-11-11","club":"הקבוצה: אושר לפעילות מלאה, חזרה בעוד 1–2 שבועות","note":"נקע בבוהן הגדולה."},
 "Taurean Prince": {"from":"2026-11-14","club":"הקבוצה: ניתוח ארתרוסקופי בברך, בדיקה חוזרת בעוד 4 שבועות"},
 "Stephen Curry": {"from":"2026-11-11","note":"קרע בשריר האלכסוני בבטן. צפוי להתאמן מלא בסוף השבוע ואולי לחזור ב-7.12."},
 "Kristaps Porzingis": {"note":"הודיע על הפסקה מכדורסל כדי לטפל בבריאות."},
 "Moses Moody": {"from":"2026-03-15","note":"קרע בגיד הפטלה. חזרה אפשרית בדצמבר–ינואר."},
 "Jimmy Butler III": {"from":"2026-01-19","note":"קרע ברצועה הצולבת. חזרה אפשרית בינואר–פברואר."},
 "Quenton Jackson": {"from":"2026-12-02","note":"שבר ג'ונס בכף רגל שמאל. צפי 10–12 שבועות."},
 "Tyrese Haliburton": {"note":"חזר אחרי 16 משחקים, נח במשחק השני של צמד משחקים רצופים."},
 "Ben Sheppard": {"club":"המאמן: יחמיץ חודשים אחרי תפירת מניסקוס","note":"קרע במניסקוס, נותח."},
 "Bradley Beal": {"note":"דלקת בברך ימין. לא שיחק מתחילת העונה."},
 "Jordan Miller": {"note":"ניתוח בשרוול המסובב בכתף שמאל. בדיקה חוזרת בעוד 6 חודשים."},
 "Scotty Pippen Jr.": {"from":"2026-10-29","note":"פריצת דיסק בגב התחתון. אין צפי."},
 "Cameron Boozer": {"note":"נקע בינוני בקרסול. בדיקה חוזרת בעוד 4 שבועות."},
 "Jerami Grant": {"from":"2026-11-19","club":"הקבוצה: מתיחה דרגה 1 בשוק, בדיקה חוזרת בעוד שבועיים"},
 "GG Jackson": {"from":"2026-11-14","club":"הקבוצה: ניתוח בעצם המסרק החמישית, בדיקה חוזרת בעוד כ-3 חודשים"},
 "Richie Saunders": {"note":"מחלים מקרע ברצועה הצולבת מהקולג'. אושר לפעילות על המגרש."},
 "Myles Turner": {"from":"2026-11-28","club":"הקבוצה: נקע ברצועה הפנימית (MCL) בברך ימין, בדיקה חוזרת בעוד 6 שבועות"},
 "LaMelo Ball": {"from":"2026-11-25","note":"נקע בקרסול שמאל. נחשב יום-יום."},
 "Jaylen Clark": {"from":"2026-11-14","club":"הקבוצה: התחיל אימונים אישיים, בדיקה חוזרת בעוד 10 ימים"},
 "Donte DiVincenzo": {"from":"2026-04-25","note":"קרע בגיד אכילס. אושר לאימוני קבוצה, יעד חזרה בינואר."},
 "Anthony Edwards": {"from":"2026-10-27","club":"הקבוצה: ניתוח ארתרוסקופי מוצלח בברך ימין, בלי צפי"},
 "Jalen Williams": {"from":"2026-10-25","note":"ניתוח בקרסול שמאל. בדיקה חוזרת לפני סוף העונה."},
 "Thomas Sorber": {"club":"הקבוצה: ניתוח ארתרוסקופי בברך, חזרה לפעילות על המגרש בעוד 6–8 שבועות"},
 "Cason Wallace": {"from":"2026-10-25","club":"הקבוצה: ניתוח בלברום בכתף, בדיקה חוזרת לפני סוף העונה"},
 "Chet Holmgren": {"club":"הקבוצה: קרע קטן בגיד הפטלה, טיפול ביולוגי, לפחות 8–10 שבועות"},
 "Paolo Banchero": {"note":"נקע גבוה בקרסול. המאמן: מתקדם יפה, בלי צפי."},
 "Jaylen Brown": {"from":"2026-11-25","note":"ירך אחורית שמאל. חזר לשני משחקים ונפצע שוב."},
 "Ariel Hukporti": {"from":"2026-10-05","note":"קרע בגיד אכילס. סיים את העונה."},
 "Mark Williams": {"from":"2026-09-10","note":"קרע בלברום בכתף שמאל, נותח."},
 "Vit Krejci": {"from":"2026-11-04","note":"שבר בקרסול, נותח. בדיקה חוזרת בעוד 8 שבועות."},
 "Shaedon Sharpe": {"note":"קרע במניסקוס. צפוי להחמיץ כ-6 חודשים."},
 "Zach LaVine": {"note":"כאבים במפרק הברך. בדיקה חוזרת בעוד שבועיים."},
 "Ben Simmons": {"from":"2026-10-20","note":"קרע בגיד אכילס, נותח."},
 "RJ Barrett": {"from":"2026-11-17","note":"מתיחה בירך האחורית. המאמן: מתקדם יפה."},
 "Kawhi Leonard": {"note":"נפיחות בברך. צפוי לחזור בשבועות הקרובים."},
 "Lauri Markkanen": {"from":"2026-11-07","note":"שבר ללא תזוזה בכף יד ימין. לפחות חודש."},
 "Jaren Jackson Jr.": {"from":"2026-10-26","note":"קרע ברצועה הפנימית (MCL). צפי 6–8 שבועות."},
 "Justin Champagnie": {"from":"2026-10-26","note":"שבר בכף הרגל, נותח. חזרה אולי סביב פגרת האולסטאר."},
 "Jamir Watkins": {"club":"הקבוצה: עבר ניתוח לקרע ברצועה הצולבת","note":"נפצע בליגת הקיץ."},
 "Jalen Duren": {"note":"נקע בקרסול שמאל באימון שיקום של הירך האחורית. לפחות עוד שבוע."},
 "Cade Cunningham": {"note":"ברך ימין. יחמיץ משחק שישי ברציפות."},
}

players = {}
for line in R.strip().splitlines():
    t,n,pos,pid,st,upd,typ,loc,det,side,ret = line.split('|')
    e = EXTRA.get(n, {})
    inj = {"status":st,"from":e.get("from",""),"upd":upd,"type":typ,"loc":loc,"det":det,"side":side,
           "ret":ret,"end":"","club":e.get("club",""),"note":e.get("note",""),"rb":"","src":"ESPN"}
    players.setdefault(pid, {"id":pid,"n":n,"team":t,"pos":pos,"he":"","inj":[]})["inj"].append(inj)
out = {"updated":"2026-12-05","teams":TEAMS,"players":list(players.values())}
json.dump(out, open(sys.argv[1],"w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(players))
