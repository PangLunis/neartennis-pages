"""Columbus (Georgia) public courts -> _build/cities/ga-columbus.json, which build_city_pages.py reads.
Places and addresses: the city's own park map, which marks tennis at five parks. Cooper Creek's hours and prices: the city's
tennis page; its court count: the Columbus Sports Council and CORTA, the local tennis association. Lakebottom's lights: CORTA.
Courts were checked by eye on aerial photos from January 21, 2024 and August 27, 2025, and on satellite pictures through
December 29, 2026. Pins are ours. All read Dec 30, 2026. School, college, private club and apartment courts are left out.
Run: python3 -I _build/cities/make_columbus.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://parks.columbusga.gov/"
TENNIS = P + "Programs/Sports/tennis"
CHESTER = P + "Facilities-Centers/Recreation-Centers/Id/37008"
MAP = "https://experience.arcgis.com/experience/8e36e96ca5a5479d8df2bb72b69679bf"
COUNCIL = "https://sportscouncil.columbusga.gov/Facilities/Cooper-Creek-Tennis-Center"
CORTA = "https://www.corta.org/facilities/"
BIDS = "https://columbusga.gov/finance/bid-opportunities"
BID = "https://columbusga.gov/Portals/finance/adam/Content/bEQnG2na7E6Xl8BJPXI5wg/SolicitationDocument/RFB27-0011.pdf"
FARRAR = "https://phenixcityal.gov/portfolio-items/cliff-farrar-tennis-center/"
CITY = "706-225-4658"

# name, lat, lon, address, courts, courts with lights, note, page, phone
ROWS = [
  ("Cooper Creek Tennis Center", 32.5147, -84.9109, "5089 Cooper Creek Pkwy", 51, 51, "39 clay courts, 12 hard courts, four small courts for kids and a free hitting wall. Residents pay $3.50 an hour by day, and visitors pay $4", TENNIS, "706-225-4186"),
  ("Lakebottom Park", 32.48177, -84.96565, "1505 Cherokee Ave", 4, 4, "Hard courts, first come, first served. The city plans to resurface them. Its park map says Lakebottom & Weracoba Park", None, CITY),
  ("Benning Park", 32.42722, -84.94628, "1441 Benning Dr", 4, 0, "By the Frank Chester Recreation Center. We count the four courts in two fenced pairs. The older slab next to them was repaved in late 2025, and we can't tell if it's for tennis or pickleball", CHESTER, "706-225-3723"),
  ("Double Churches Park", 32.55331, -84.95767, "2300 Double Churches Rd", 3, 0, "Hard courts with worn lines, partly under trees. The city plans to make them two tennis courts and two pickleball courts", None, CITY),
]
parks = []
for name, lat, lon, address, courts, lit, note, page, phone in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "phone": phone, "note": note}
    if page: r["url"] = page
    parks.append(r)

city = {
  "city": "Columbus", "state": "GA", "gov": "Columbus Consolidated Government", "checked": "2026-12-30", "parks_word": "places", "indoor_miles": 40,
  "indoor_pages": [["Alabama", "/indoor-tennis/alabama/"]],
  "words": {
    "title": "Public tennis courts in Columbus, Georgia: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} places in Columbus, Georgia: where they are, which have lights, and hours and prices at Cooper Creek Tennis Center. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Columbus, Georgia. Cooper Creek Tennis Center has 51 of them, all with lights.",
    "sub": "At Cooper Creek an adult who lives in Muscogee County pays $3.50 an hour by day or $4 at night. Visitors pay $4 or $4.50. We didn't find a posted price for the park courts.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights",
    "indoor_head": "Nearest indoor tennis",
    "indoor": "The closest indoor courts we know of that anyone can use are in Auburn, Alabama, about 35 miles west.",
  },
  "book": {
    "url": TENNIS, "text": "Cooper Creek's hours and prices", "phone": "706-225-4186",
    "more": [["The city's park map", MAP]],
  },
  "rules": [
    ["Prices at Cooper Creek", "Day prices run from 8 a.m. to 6 p.m.: $3.50 an hour for residents and $4 for visitors. After 6 p.m. it's $4 and $4.50. People 18 and under or 55 and older pay $1 less. Sign in and pay at the clubhouse before you play."],
    ["Hours at Cooper Creek", "October to early April: Monday to Thursday 9 a.m. to 9 p.m., Friday 9 a.m. to 8 p.m., Saturday 8 a.m. to 5 p.m. and Sunday noon to 7 p.m. In summer it opens at 8:30 a.m. from Monday to Friday. Courts may close to the public during tournaments."],
    ["Memberships", "Members don't pay by the hour. For one adult it's $97 for three months or $242 for a year, and $120 or $300 if you live outside Muscogee County. There are family, junior and senior memberships too."],
    ["Reserving at Cooper Creek", "The center's rules from 2020 let you reserve one court by phone up to seven days ahead, and they drop the reservation if you're 10 minutes late. Call to check that this still holds."],
    ["Busy times", "The city says courts are hard to get on Tuesday and Thursday nights, when leagues play. The 2020 rules also hold the hard courts for Columbus State University's teams for part of most days from August to May."],
    ["After you play on clay", "Drag the court and sweep the lines for the next players."],
    ["Work the city is planning", "The city is taking bids to resurface Lakebottom's four courts and to turn Double Churches' three into two tennis and two pickleball courts. On December 30, 2026 no builder had been picked, so call the parks office at 706-225-4658 before a long drive."],
    ["Across the river", "Phenix City, Alabama has eight lighted hard courts at the Cliff Farrar Tennis Center, 1004 Airport Road. Adults pay $2 an hour, and players 18 and under pay $1. The city posts two different sets of hours, so call first: 334-291-4733."],
    ["Where the lists differ", "The city's park map also marks tennis at Primus King Park. Photos from 2024 and 2025 show a fenced slab there with no lines painted on it, so we left it out."],
  ],
  "sources": [
    ["City of Columbus: tennis", TENNIS],
    ["City of Columbus: park map", MAP],
    ["City of Columbus: Frank Chester Recreation Center", CHESTER],
    ["City of Columbus: bids", BIDS],
    ["City of Columbus: tennis court resurfacing bid (PDF)", BID],
    ["Columbus Sports Council: Cooper Creek", COUNCIL],
    ["CORTA: tennis facilities", CORTA],
    ["Phenix City: Cliff Farrar Tennis Center", FARRAR],
  ],
  "source_from": "these public pages",
  "source_note": "We checked the courts on aerial photos from January 2024 and August 2025, and looked again on satellite pictures through December 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Cooper Creek: the city's page says thirty lighted courts; the Columbus Sports Council and CORTA say 39 clay and 12 hard, and the photos agree",
    "Benning Park: the city's page says eight tennis courts; we count the four we're sure of",
    "Primus King Park: tennis on the city's park map, a bare fenced slab on the photos",
  ],
  "labels": [
    ["Downtown", 32.4655, -84.9760],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Primus King Park": "A fenced slab with no painted lines on the 2024 and 2025 photos",
    "Mary V. Blackmon Tennis Center": "Columbus State University's team courts; no page of the university's says the public may play",
    "Odis Spencer Stadium": "School district courts",
    "Country Club of Columbus, Green Island Country Club": "Private",
    "Apartment and neighborhood courts": "For residents",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (62, 4, 55), tot
(HERE / "ga-columbus.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ga-columbus.json", tot)
