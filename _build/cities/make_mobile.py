"""Mobile public courts -> _build/cities/al-mobile.json, which build_city_pages.py reads.
Places, addresses, hours and prices: Mobile Parks and Recreation's tennis page, park pages and 2026 activity guides, and the Mobile Tennis Center's own site.
Courts were counted, and light poles looked for, by eye on aerial photos from January 31 and February 2, 2026. The 60 at the Mobile Tennis Center is the city's number. Pins are ours. All read Dec 28, 2026.
School courts, private clubs and apartment courts are left out.
Run: python3 -I _build/cities/make_mobile.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://www.cityofmobile.gov/parks-rec/"
CITY, MTC = P + "tennis/", "https://www.mobiletenniscenter.net/"
GUIDE = P + "uploads/MPRDActivityGuide-FallWinter2026.pdf"

# name, lat, lon, address, courts, courts with lights, note, page, phone
ROWS = [
  ("Mobile Tennis Center", 30.70826, -88.16426, "851 Gaillard Dr", 60, 60, "In Langan Park, also called the Copeland-Cox Tennis Center. Open 8 a.m. to 9 p.m. Monday to Thursday, 8 a.m. to 5 p.m. Friday and Saturday, 9 a.m. to 5 p.m. Sunday. Courts may be closed to the public during big tournaments", "mobile-tennis-center", "251-208-5181"),
  ("Cottage Hill Tennis Center", 30.65531, -88.18444, "1711 Hillcrest Rd", 10, 10, "In Medal of Honor Park. The city and the tennis center post different hours for it, so call first", "medal-of-honor-park", "251-666-9539"),
  ("Lyons Park Tennis Center", 30.69430, -88.07363, "180 Lyons Park Ave", 5, 5, "Open 3 to 9 p.m. Monday to Thursday and 8 a.m. to 1 p.m. Saturday. On Sunday the building is closed but the courts are open until dark", "lyons-park", "251-208-1142"),
  ("Crawford-Murphy Park", 30.67674, -88.06566, "351 S Ann St", 2, 2, "Pickleball has its own 4 courts next door", "crawford-murphy-park", None),
  ("Joe Bailey Park", 30.66523, -88.11186, "712 Magnolia Rd", 2, 2, None, "bailey-joe-a-park", None),
  ("James Seals Park", 30.67922, -88.04620, "540 Texas St", 2, 2, "Pickleball has its own 4 courts in the same fence", "james-seals-community-center-park", None),
  ("Crestview Park", 30.62645, -88.14204, "1600 Roland Dr", 2, 0, None, "crestview-park", None),
  ("Hillsdale Park", 30.70201, -88.20030, "558 E Felhorn Rd", 2, 0, "Very worn, with faint lines, on a January 2026 photo, and we couldn't make out nets. Pickleball has its own 3 courts nearby", "hillsdale-community-center-park", None),
  ("Michael A. Figures Park", 30.71369, -88.08613, "658 Donald St", 4, 0, "The paint looked worn on a February 2026 photo", "michael-a-figures-community-center-park", None),
]
parks = []
for name, lat, lon, address, courts, lit, note, page, phone in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
         "reserve": 0, "walkon": 0, "url": P + page + "/"}
    if note:
        r["note"] = note
    if phone:
        r["phone"] = phone
    parks.append(r)

city = {
  "city": "Mobile", "state": "AL", "gov": "City of Mobile", "checked": "2026-12-28",
  "parks_word": "city parks and tennis centers",
  "words": {
    "title": "Public tennis courts in Mobile, Alabama: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks and tennis centers in Mobile, Alabama: where they are, which have lights, and what it costs to play. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and tennis centers.",
    "sub": "Three city tennis centers have 75 of the courts. The city lists $4 a day and $5 at night to play at them.",
    "lit_head": "Courts with lights or light poles",
    "day_head": "Courts without confirmed lights",
  },
  "book": {
    "url": MTC + "court-reserve/", "text": "How to book at the tennis centers", "phone": "251-208-5181",
    "more": [["Hours and prices at the three centers", MTC + "sites/"]],
  },
  "rules": [
    ["Prices", "The city's 2026 activity guides list $4 a day and $5 at night at all three tennis centers. The Mobile Tennis Center's own site lists $5, or $3 for seniors and students. Ask which applies when you go. Pay before you walk onto the court."],
    ["Punch cards", "The Mobile Tennis Center sells 10 visits for $35, or $25 if you are 55 or older, good at all three centers. Cards can't be refunded."],
    ["Getting a court at the centers", "The Mobile Tennis Center asks players to sign up for a free membership, which lets you book courts online. Its 2021 rules, still on its site, say play is first come, first served, and when others are waiting, singles is limited to an hour and a half and doubles to two hours."],
    ["Big tournaments", "The Mobile Tennis Center hosts large tournaments, and its courts may not be open to the public then. Call before a long drive."],
    ["Neighborhood parks", "For the courts outside the three centers, the city's pages list no price and no way to book."],
    ["Lights", "The city says the Mobile Tennis Center is lighted, and it lists a night price at all three centers. At Crawford-Murphy, Joe Bailey and James Seals we saw light poles on aerial photos, but the city's pages don't say if the lights work."],
    ["Stotts Park", "The city lists tennis at Stotts Park, but we saw only pickleball courts there on a February 2026 photo, so it isn't counted."],
  ],
  "sources": [
    ["Mobile Parks and Recreation: tennis", CITY],
    ["Mobile Parks and Recreation: parks", P + "parks/"],
    ["Fall and winter 2026 activity guide", GUIDE],
    ["Mobile Tennis Center", MTC],
    ["Mobile Tennis Center: hours and prices", MTC + "sites/"],
    ["Mobile Tennis Center: punch cards", MTC + "recreational-play/"],
    ["Mobile Tennis Center: rules (PDF)", MTC + "uploads/2021MTCRulesandRegulations.pdf"],
  ],
  "source_from": "the city and the Mobile Tennis Center",
  "source_note": "We counted courts and looked for light poles on aerial photos from January 31 and February 2, 2026.",
  "sources_differ": [
    "Prices: city guides $4 day / $5 night; mobiletenniscenter.net $5 regular, $3 senior, $3 student.",
    "Cottage Hill hours: the center's site and the 2026 guides differ, so none are printed.",
    "Lyons Park phone: both 2026 guides give 251-208-1142; the center's site shows an older number.",
    "James Seals Park: 2 tennis courts and 4 pickleball courts on the February 2, 2026 photo.",
  ],
  "labels": [["Midtown", 30.6844, -88.0892], ["Spring Hill", 30.6985, -88.1389], ["Dog River", 30.6138, -88.1000]],
  "parks": parks, "schools": [],
  "left_off": {"Stotts Park": "Three pickleball courts and a basketball court on the February 2, 2026 photo, no tennis court"},
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (89, 9, 81), tot
(HERE / "al-mobile.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("al-mobile.json", tot)
