"""Builds index.html from FACTS and DAYS below. Edit the words here, then run: python3 build.py"""
import json, html
C = json.load(open("credits.json"))
E = html.escape
URL = "https://bylerent-bot.github.io/kitzbuhel-2027/"
D = "?check_in=2027-02-20&check_out=2027-02-27&adults=8&children=2"
AIR = "https://www.airbnb.com/rooms/"
FLY = "https://www.google.com/travel/flights?q=Flights%20from%20{}%20to%20MUC%20on%202027-02-19%20through%202027-02-27&curr=USD"
SKI = "https://www.kitzski.at/en/"
TIX = "https://www.kitzski.at/media/preise-26-27-hp-en.pdf"
SCHOOL = "https://www.skischule-kirchberg.at/en/prices"
CARE = "https://www.skischule-reith.at/preise/"
CARD = "https://www.kitzbueheler-alpen.com/de/bri/gaestekarte.html"
TOWN = "https://www.kitzbuehel.com/en/"
SEE = "https://www.kitzbuehel.com/en/lifestyle/culture-and-attractions/"
SLED = "https://www.kitzski.at/en/ski-area-tirol/sportberg-gaisberg.html"
SLEIGH = "https://kitzbueheler-alpen.com/en/hosa/news/events/horse-drawn-sleigh-ride.html"
PARK = "https://www.wildpark-tirol.at/"
POOL = "https://www.kitzbuehel.com/en/holiday/kitz-a-z/infrastructure/aquarena-swimming-centre-kitzbuehel/"
SKATE = "https://www.kitzbuehel.com/en/activities/ice-sports/"
FORT = "https://www.festung-hohensalzburg.at/en/your-visit/tickets"
MOZ = "https://mozarteum.at/mozart-museen/mozarts-geburtshaus"
CARS = "https://www.expedia.com/carsearch?locn=Munich%20Airport%20(MUC)&date1=2/20/2027&date2=2/27/2027&time1=0930AM&time2=0900AM"
def a(t, u): return f'<a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a>'
FACTS = [
 ("House", a("Restored Tyrolean farmhouse", AIR + "1269350537309202646" + D) + "<br>6 bedrooms, each with its own bath, sauna, mountain views, $8,499. On a hillside above Kirchberg, 17 minutes by car from Kitzbühel."),
 ("In town", a("Chalet in Kitzbühel", AIR + "15337891" + D) + "<br>5 bedrooms, one of them a bunk room, 4.5 baths, about a mile from the old town, $8,550. One bedroom short for ten."),
 ("Flights", a("Norfolk", FLY.format("ORF")) + " $939, one stop<br>" + a("Richmond", FLY.format("RIC")) + " $939, one stop<br>" + a("Austin", FLY.format("AUS")) + " $964, one stop<br>All three connect to the same overnight flight from Washington Dulles."),
 ("Airport", "Munich, then about 2 hours by car. Saturday ski traffic can add to that."),
 ("Driving", a("Three midsize SUVs", CARS) + ", about $1,100 for the week. Winter tires may be extra. The local " + a("guest card", CARD) + " covers trains and buses between the towns."),
 ("Lift ticket", a("$88 a day", TIX) + " for adults, $44 for kids, free for ages 5 and under"),
 ("Kids", a("Ski school", SCHOOL) + ", age 4 and up, 4 hours with a supervised lunch break, $106<br>" + a("Ski class", SCHOOL) + " for age 3, 2 hours, $85<br>" + a("Child care without skiing", CARE) + ", ages 2 to 4, 10 to 3:30, $90, by reservation"),
 ("Weather", "Highs around 46°, lows around 27° in the valley, colder on the mountain. Town may not have snow on the ground."),
]
# day, date, title, line (may hold links), [(photo, label, link)]
DAYS = [
 ("Fri", "Feb 19", "Fly overnight", "Afternoon flights to Dulles, then on to Munich, landing at 7:40 am Saturday.", []),
 ("Sat", "Feb 20", "Arrive in Kirchberg", "Drive to the mountains, lunch in the village, and groceries before the stores close for Sunday. The house opens at 3.", [("square", "Kirchberg village square", "https://www.kitzbueheler-alpen.com/de/kirchberg/")]),
 ("Sun", "Feb 21", "Kitzbühel old town", "A medieval town center, painted houses, cafés and shop windows, all on foot. Then the " + a("wildlife park", PARK) + " in Aurach for the 2:30 feeding, $15, ages 6 and up $8, under 6 free.", [("church", "Kitzbühel", SEE), ("farm", "The restaurant at the wildlife park", PARK)]),
 ("Mon", "Feb 22", "Ski day", "145 miles of runs, with ski school for the kids. Everyone else can ride the cable car up the Hahnenkamm, where the famous downhill race starts, and have lunch at the top.", [("ski", "The Hahnenkamm", SKI)]),
 ("Tue", "Feb 23", "Sledding and a sleigh ride", a("Sled run on the Gaisberg", SLED) + ", 2 miles down from a chairlift, $23, kids $11, with sleds to rent at the bottom. It is rated difficult, so little ones can skip it. Late that afternoon, a " + a("horse-drawn sleigh", SLEIGH) + " in Hopfgarten, 30 minutes, $16 or less, up to ten people. Book by the day before.", [("sled", "Sledding", SLED), ("sleigh", "Horse-drawn sleigh", SLEIGH)]),
 ("Wed", "Feb 24", "Salzburg, all together", "1 hour 40 minutes by car. The " + a("fortress", FORT) + " above the old town, $15, kids $6, on foot because its railway is closed for repairs until mid-March. Then " + a("the house where Mozart was born", MOZ) + ", $19, kids $6, under 6 free.", [("salzburg", "Salzburg", FORT)]),
 ("Thu", "Feb 25", "Ski day", "Skiing again, or the " + a("indoor pool and spa", POOL) + " in Kitzbühel, $25, kids $13, half price with a lift ticket.", [("kaiser", "The Wilder Kaiser mountains", TOWN)]),
 ("Fri", "Feb 26", "Open day", "One more ski morning, " + a("ice skating", SKATE) + " in Kitzbühel with skates to rent there, or the sauna at the house.", []),
 ("Sat", "Feb 27", "Fly home", "Check out by 9 and drive back to Munich.", []),
]
def shot(p, label, link):
    return f'<a class="shot" href="{E(link)}" target="_blank" rel="noopener"><img src="img/{p}.jpg" alt="{E(label)}" width="960" height="640" loading="lazy"><span>{E(label)}</span></a>'
days = "".join(
 f'<section class="day"><p class="date"><b>{d}</b> {dt}</p><div><h2>{E(t)}</h2>' + (f"<p>{l}</p>" if l else "")
 + (f'<div class="shots n{len(ph)}">' + "".join(shot(*x) for x in ph) + "</div>" if ph else "") + "</div></section>"
 for d, dt, t, l, ph in DAYS)
facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in FACTS)
used = ["hero"] + [x[0] for d in DAYS for x in d[4]]
cred = "".join(f'<li>{a(C[k]["by"], C[k]["page"])}, {E(C[k]["lic"])}</li>' for k in used)
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Kitzbühel, February 2027</title>
<meta property="og:title" content="Kitzbühel, February 19 to 27"><meta property="og:description" content="A ski week in the Austrian Alps"><meta property="og:image" content="{URL}img/share.jpg"><meta property="og:url" content="{URL}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">
<style>
:root{{--ink:#1d2a30;--soft:#586870;--line:#d5dcdf;--red:#94402f;--bg:#f5f7f7}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;-webkit-text-size-adjust:100%}}
a{{color:var(--red)}}img{{display:block;width:100%;height:auto}}p{{margin:0}}
main,.head{{max-width:760px;margin:0 auto;padding:0 20px}}
.hero{{height:min(42vh,440px);object-fit:cover;object-position:50% 40%}}
.head{{padding-top:22px;padding-bottom:6px}}h1{{font-size:clamp(30px,8vw,44px);line-height:1.08;letter-spacing:-.02em;margin:0 0 6px}}
.head p,.day p{{color:var(--soft)}}
dl{{margin:20px 0 8px;border-top:1px solid var(--line)}}dl div{{display:grid;grid-template-columns:92px 1fr;padding:12px 0;border-bottom:1px solid var(--line)}}
dt{{color:var(--soft)}}dd{{margin:0}}dd a{{font-weight:600}}
.day{{display:grid;grid-template-columns:64px 1fr;gap:12px;padding:24px 0;border-bottom:1px solid var(--line)}}
.day .date{{font-size:15px;line-height:1.3;padding-top:3px}}.date b{{display:block;color:var(--red);font-size:17px}}
h2{{font-size:21px;line-height:1.2;margin:0 0 3px}}
.shots{{display:grid;gap:10px;margin-top:12px}}.n2,.n4{{grid-template-columns:1fr 1fr}}.n3{{grid-template-columns:1fr 1fr}}.n3 .shot:first-child{{grid-column:1/-1}}
.shot{{display:block;text-decoration:none;font-weight:600;font-size:15px;line-height:1.25}}.shot img{{border-radius:8px;aspect-ratio:3/2;object-fit:cover}}.shot span{{display:block;padding:7px 0 2px;text-decoration:underline;text-underline-offset:3px}}
a:focus-visible{{outline:3px solid var(--red);outline-offset:3px}}
details{{padding:22px 0 40px;color:var(--soft);font-size:14px}}summary{{cursor:pointer;padding:6px 0}}ul{{padding-left:18px}}
</style></head><body>
<img class="hero" src="img/hero.jpg" alt="Kirchberg in the snow, with the Kitzbühel Alps behind" width="960" height="640">
<div class="head"><h1>Kitzbühel, Austria</h1><p>February 19 to 27, 2027. Nothing is booked yet.</p><dl>{facts}</dl></div>
<main>{days}<details><summary>Photo credits</summary><p>Prices checked December 30, 2026, converted to US dollars from euros. Photos are cropped to fit. The sledding photo was taken in Switzerland, the sleigh photo in Obertauern, Austria, and the wildlife park and Salzburg photos in warmer weather.</p><ul>{cred}</ul></details></main></body></html>'''
open("index.html", "w").write(page)
