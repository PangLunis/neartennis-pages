"""Sandy Springs, Georgia public courts -> _build/cities/ga-sandy-springs.json, which build_city_pages.py reads.
Counts: the Racquet Center's own site (16 hard and 4 clay), the city's park pages for Hammond and Abernathy (2 each) and aerial
photos from October 2025 for all four places (Ridgeview's page gives no number). Pins are ours. All read Dec 30, 2026.
School, HOA, apartment and club courts are left out.
Run: python3 -I _build/cities/make_sandy_springs.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://www.sandyspringsga.gov/"
RENT = G + "renting-racquet-courts-and-sport-fields/"
HOLIDAY = G + "ridgeview-tennis-and-pickleball-holiday-hours/"
IGA = G + "news/iga-approved-use-schools-racket-courts/"
CITY_RC = G + "places/sandy-springs-racquet-center/"
S = "http://www.sandyspringstennis.com/"
FEES = S + "court-fees.html"
BOOK = "https://spr.gs/registration"
RC, PARKS = "City racquet center", "City parks"

# name, lat, lon, address, courts, lit, note, page
ROWS = {
 RC: [
  ("Sandy Springs Racquet Center", 33.9381741, -84.3715411, "500 Abernathy Rd NE", 20, 20, "16 hard courts and 4 clay, plus 16 pickleball courts. It has restrooms, locker rooms and a pro shop, and you can rent a ball machine", FEES),
 ],
 PARKS: [
  ("Hammond Park", 33.9171664, -84.3621937, "6005 Glenridge Dr", 2, 2, "Free. Next to six pickleball courts. Use the Glenridge Drive lot for the courts, the playgrounds and the restrooms", G + "places/hammond-park/"),
  ("Ridgeview Park", 33.8971632, -84.358234, "5200 S Trimble Rd", 2, 0, "Free. The courts are shared with Ridgeview Charter Middle School, so you can play when school is out. Six pickleball courts are next to them", G + "places/ridgeview-park/"),
  ("Abernathy Park", 33.9348768, -84.3920895, "254 Johnson Ferry Rd", 2, 0, "A small park with a playground and picnic tables. We found no fee and no booking for these courts", G + "places/abernathy-park/"),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, c, lit, note, url in rows:
        p = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0,
             "note": note, "url": url}
        if lit: p["lights"] = True
        parks.append(p)

city = {
  "city": "Sandy Springs", "state": "GA", "gov": "the City of Sandy Springs", "checked": "2026-12-30",
  "parks_word": "places",
  "groups": list(ROWS), "locality": {g: "Sandy Springs" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Sandy Springs, Georgia: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} places in Sandy Springs, Georgia: where they are, which have lights, what an hour costs and which are free. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Sandy Springs, Georgia, and 22 of them have lights. The Sandy Springs Racquet Center has 20, for about $5 an hour per person. The courts at Hammond Park and Ridgeview Park are free.",
    "sub": "Racquet center: 404-303-6182. City: 770-730-5600.",
    "indoor_head": "Nearest indoor tennis",
    "indoor": "We don't know of any indoor tennis in Sandy Springs itself. These two are the closest that let in people who aren't members: one with a day or guest pass, the other only as a member's guest.",
  },
  "book": {"url": BOOK, "text": "Reserve a free court on the city's site", "phone": "404-303-6182",
           "more": [["Racquet center prices and booking", FEES], ["How the free courts work", RENT]]},
  "rules": [
    ["What it costs", "At the racquet center, an hour is $4.50 a person on weekdays from 9 am to 6 pm, and $5 in the evening and all weekend. Hammond Park and Ridgeview Park are free."],
    ["Seniors", "On weekdays before 6 pm, players 75 and up are free at the racquet center. Ages 65 to 74 are free from 1 to 4 pm and pay half the rest of the day until 6. Ask at the front desk and bring a photo ID, because the discount isn't given online."],
    ["Reserving at the racquet center", "Call 404-303-6182 up to three days ahead, or book online up to 30 days ahead from the center's court fees page."],
    ["The free courts", "Hammond Park and Ridgeview Park are first come, first served. You can also reserve one online for up to two hours. Team play, organized matches, drills and private lessons aren't allowed on a free reservation."],
    ["Racquet center hours", "In winter, Monday to Friday 9 am to 9 pm, Saturday and Sunday 9 am to 6 pm. In summer, Monday to Thursday 9 am to 10 pm, Friday 9 am to 9 pm, Saturday and Sunday 9 am to 6:30 pm. Closed on New Year's Day, Thanksgiving and Christmas."],
    ["Ridgeview and the school year", "The city opens these courts when school isn't in session. On school holidays they're open from 8 am to dusk. Summer hours start May 28, 2027."],
    ["Park hours", "Hammond Park is open 7 am to 11 pm. Most other city parks are open 7 am to dusk."],
  ],
  "sources": [
    ["Sandy Springs Racquet Center: court fees", FEES],
    ["Sandy Springs Racquet Center: hours", S + "about.html"],
    ["City of Sandy Springs: racquet center", CITY_RC],
    ["City of Sandy Springs: renting courts and fields", RENT],
    ["Hammond Park", G + "places/hammond-park/"],
    ["Ridgeview Park", G + "places/ridgeview-park/"],
    ["Ridgeview holiday hours", HOLIDAY],
    ["The city's agreement on the school courts, 2021", IGA],
    ["Abernathy Park", G + "places/abernathy-park/"],
    ["City parks and hours", G + "city-parks/"],
  ],
  "source_from": "the city and its racquet center",
  "source_note": "The city's page still says the racquet center has 24 tennis courts. The center's own home page says 20, plus 16 for pickleball, and aerial photos from October 2025 show the same. Ridgeview's page doesn't give a number, so we counted two on the same photos. We saw no lights there or at Abernathy Park.",
  "sources_differ": ["Racquet center: the city's page says 24 lighted courts (20 hard, 4 clay); the center's site says 20 tennis courts (16 hard, 4 clay) and 16 pickleball courts, as the photos show"],
  "labels": [
    ["City Springs", 33.9243, -84.3790],
    ["North Springs", 33.9650, -84.3660],
    ["Riverside", 33.9180, -84.4120],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Riverwood, North Springs and other school courts": "Nothing official about public play; North Springs High's courts were gone on the October 2025 photo",
    "Life Time Perimeter, The Riverside Club, Dunwoody Country Club": "For members and their guests",
    "HOA, apartment and swim club courts": "Private or for members",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (26, 4, 22), tot
(HERE / "ga-sandy-springs.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ga-sandy-springs.json", tot)
