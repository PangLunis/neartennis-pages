"""Augusta (Georgia) public courts -> _build/cities/ga-augusta.json, which build_city_pages.py reads.
Places, addresses, phones: the City of Augusta's "Find a location" page, which marks 13 parks with tennis courts but gives no
court counts and no lights. Newman Tennis Center's courts, lights, hours and prices: the city's own page for it.
Court counts and light poles at the other parks: aerial photos from January 27, 2026. Pins are ours. All read Dec 29, 2026.
School and college courts, private clubs and apartments are left out.
Run: python3 -I _build/cities/make_augusta.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.augustaga.gov/"
FIND, NEWMAN, PLAN = C + "3092/Find-a-location", C + "3472/Newman-Tennis-Center", C + "3475/Newman-Tennis-Center"
WRDW25, WRDW26 = "https://www.wrdw.com/2025/06/10/after-pleas-augusta-leaders-decide-let-diamond-lakes-sparkle/", "https://www.wrdw.com/2026/06/19/augusta-moves-forward-newman-tennis-center-upgrades/"
MAY = "https://www.wrdw.com/2026/09/22/beyond-fleming-park-other-city-recreation-projects-years-making/"
HICKMAN = "https://mccmeetingspublic.blob.core.usgovcloudapi.net/augustaga-meet-47d4e3518de148b3b2a08d93a192af2d/ITEM-Attachment-002-8a52d0f4283a432a8a28e0dee7128a94.pdf"
CITY = "706-796-5025"

CENTERS, LIT, DAY = "Tennis centers", "Parks with light poles", "Neighborhood courts: call before you go"
# name, lat, lon, address, courts, courts with lights, note, page, phone
ROWS = {
  CENTERS: [
    ("Newman Tennis Center", 33.47111, -82.04758, "3103 Wrightsboro Rd", 18, 14, "$4.50 a person, or $5.25 on a lighted court. Open Monday to Thursday 8:30 a.m. to 9 p.m., Friday 8:30 a.m. to 7 p.m., Saturday 8:30 a.m. to 5 p.m. and Sunday 12:30 to 8 p.m. A renovation is planned", NEWMAN, "706-821-1600"),
    ("Fleming Tennis Center", 33.42307, -82.01015, "1850 Chester Ave", 13, 13, "A city center run by MACH Academy, which teaches tennis to children here on weekday evenings. Call to ask when the public can play", FIND, "706-796-5046"),
  ],
  LIT: [
    ("Diamond Lakes Regional Park", 33.35521, -82.08486, "4335 Windsor Spring Rd", 8, 8, None, FIND, CITY),
    ("Dyess Park", 33.4664, -81.97208, "902 James Brown Blvd", 3, 3, "The courts look worn and the nets sag", FIND, CITY),
    ("Warren Road Park", 33.50494, -82.05824, "300 Warren Rd", 3, 3, None, FIND, "706-860-0588"),
    ("Henry H. Brigham Park", 33.43045, -82.05118, "2463 Golden Camp Rd", 2, 2, None, FIND, "706-771-2645"),
    ("May Park", 33.46563, -81.95722, "622 4th St", 2, 2, "The city plans to rebuild this park, so call before you go", FIND, "706-724-0504"),
    ("Hickman Park", 33.47363, -82.01117, "965 Hickman Rd", 1, 1, "In 2024 the city planned to turn the tennis area into pickleball courts. It was still a tennis court in January 2026", FIND, CITY),
  ],
  DAY: [
    ("Vernon Forrest Park", 33.48525, -82.00493, "2101 Telfair St", 2, 2, "Worn courts, and we saw no nets on the January 2026 photo. Some maps call it Hillside Park", FIND, CITY),
    ("Doughty Park", 33.44463, -82.00288, "1200 Nellieville Rd", 1, 1, "Beside two basketball courts. We saw no net on the January 2026 photo", FIND, CITY),
    ("M. M. Scott Park", 33.45249, -82.12696, "1601 Flagler Rd", 1, 0, "Shares its slab with a basketball court. We couldn't make out a net on the January 2026 photo", FIND, CITY),
    ("McDuffie Woods Park", 33.42953, -82.08822, "3431 Old McDuffie Rd", 1, 0, "A worn court with a sagging net", FIND, "706-771-2656"),
  ],
}
parks = []
for area, rows in ROWS.items():
  for name, lat, lon, address, courts, lit, note, page, phone in rows:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "area": area, "url": page, "phone": phone}
    if note: r["note"] = note
    if lit: r["lights"] = True
    if name.startswith("Diamond Lakes"): r["town"] = "Hephzibah"
    parks.append(r)

city = {
  "city": "Augusta", "state": "GA", "gov": "City of Augusta", "checked": "2026-12-29", "parks_word": "places",
  "groups": list(ROWS), "locality": {g: "Augusta" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Augusta, Georgia: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} places in Augusta, Georgia: where they are, which have lights, and hours and prices at Newman Tennis Center. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Augusta, Georgia. Ten of those places have lights or light poles.",
    "sub": "Newman Tennis Center posts its prices: $4.50 a person, or $5.25 on a lighted court. We didn't find a posted price for the other courts.",
  },
  "book": {
    "url": NEWMAN, "text": "Newman Tennis Center's page", "phone": "706-821-1600",
    "more": [["The city's park finder", FIND]],
  },
  "rules": [
    ["Prices at Newman", "$4.50 a person, $5.25 on a lighted court and $2.25 for students. A membership costs $90 for three months or $330 for a year, and $60 or $220 for people 62 and older."],
    ["Reserving at Newman", "Courts are reserved for an hour and a half at a time. Members can reserve up to 24 hours ahead. Call the center to ask how far ahead everyone else can."],
    ["Wednesday evenings at Newman", "Newman runs a round robin on Wednesdays from 6:30 to 9 p.m. for players rated 3.0 and up. It costs $5 if you aren't a member."],
    ["Newman's renovation", "The city plans to resurface all 18 courts and put in new lights. In June 2026 it was looking for a contractor and expected five to six months of work. We found no start date, and satellite pictures from December 2026 show no change to the courts."],
    ["Other courts the city plans to redo", "In June 2025 the city's plans included resurfacing Fleming's 13 courts and rebuilding Dyess Park with one tennis court. Bids for May Park's rebuild went out in August 2026. Call before a long drive."],
    ["About the lights", "The city's page says 14 of Newman's 18 courts have lights. At the other places we saw light poles by the courts on photos from January 2026. We don't know if they all work, so call the city's parks office at 706-796-5025 before you count on them."],
    ["Where the lists differ", "The city also lists tennis at Wood Park, 1898 Highland Avenue. The photo shows only a basketball court there, so we left it out."],
  ],
  "sources": [
    ["City of Augusta: find a location", FIND],
    ["City of Augusta: Newman Tennis Center", NEWMAN],
    ["City of Augusta: Newman Tennis Center project", PLAN],
    ["City of Augusta: 2024 commission paper on Hickman Park (PDF)", HICKMAN],
    ["WRDW: Newman upgrades, June 2026", WRDW26],
    ["WRDW: May Park, September 2026", MAY],
    ["WRDW: park plans, June 2025", WRDW25],
    ["MACH Academy: Fleming Tennis Center", "https://machacademy.com/fleming-tennis-center/"],
  ],
  "source_from": "these public pages",
  "source_note": "We counted the courts on aerial photos from January 2026 and looked again on satellite pictures through December 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Wood Park: on the city's tennis list, only a basketball court on the January 2026 photo",
    "Hickman Park: a 2024 commission paper says four tennis courts, the photo shows one",
    "Newman Tennis Center: 18 courts by the city; a nineteenth small court has a practice wall in place of a net",
  ],
  "labels": [
    ["West Augusta", 33.4780, -82.0960],
    ["South Augusta", 33.3950, -82.0450],
    ["Airport", 33.3700, -81.9650],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Wood Park": "Only a basketball court on the January 2026 photo",
    "McBean Community Park": "A tennis court is planned; none on the photo",
    "School and college courts": "Not on the city's list of public courts",
    "Club and apartment courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (55, 12, 49), tot
assert sum(1 for r in parks if r["lit"]) == 10
(HERE / "ga-augusta.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ga-augusta.json", tot)
