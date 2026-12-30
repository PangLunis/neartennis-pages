"""Chandler, Arizona public courts -> _build/cities/az-chandler.json, which build_city_pages.py reads.
Counts: the city's own pages for the Chandler Tennis Center (18) and Arrowhead Meadows (2); the city's 2021 parks plan and
aerial photos for Apache (4) and Desert Breeze (4), whose pages list tennis without a number. Pins are ours. All read Dec 30, 2026.
School, HOA, condo and club courts are left out.
Run: python3 -I _build/cities/make_chandler.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://www.chandleraz.gov/explore/"
GUIDE = G + "chandler-parks/guide/"
CTC = G + "chandler-recreation/centers-and-facilities/chandler-tennis-center"
RULES = CTC + "/court-rental-rules-and-regulations"
PLAN = "https://www.chandleraz.gov/sites/default/files/departments/parks-and-recreation/Chandler-Parks-Strategic-Master-Plan-Appendix-B-Facility-Inventory-and-Assessment-Chapter-2-Amberwood-thru-Desert-Breeze.pdf"
BOOK = "https://anc.apm.activecommunities.com/chandleraz/reservation/landing?locale=en-US"
TC, PARKS = "City tennis center", "City parks"

# name, lat, lon, address, courts, lit, note, page
ROWS = {
 TC: [
  ("Chandler Tennis Center", 33.2715427, -111.8250111, "2250 S McQueen Rd", 18, 18, "In Tumbleweed Park. Drop in, or reserve up to two days ahead at 480-782-2650 or online. You pay a daily rate per person, and there's a ball machine and a hitting wall to rent", CTC),
 ],
 PARKS: [
  ("Apache Park", 33.3267412, -111.8538648, "1300 N Hartford St", 4, 4, "The city says pickleball players use the tennis nets here, so you may share. Basketball, racquetball and sand volleyball are in the same park", GUIDE + "apache-park"),
  ("Arrowhead Meadows Park", 33.3081835, -111.8670711, "1475 W Erie St", 2, 2, "Next to six separate pickleball courts. The park also has a pool and a playground", GUIDE + "arrowhead-meadows-park"),
  ("Desert Breeze Park", 33.3131671, -111.9212302, "660 N Desert Breeze Blvd E", 4, 4, "In the park with the lake and the small railroad. It also has restrooms and a playground", GUIDE + "desert-breeze-park"),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, c, lit, note, url in rows:
        parks.append({"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0,
                      "note": note, "url": url, "lights": True})

city = {
  "city": "Chandler", "state": "AZ", "gov": "the City of Chandler", "checked": "2026-12-30",
  "parks_word": "places",
  "groups": list(ROWS), "locality": {g: "Chandler" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Chandler, Arizona: map, lights and what they cost",
    "desc": "{courts} public tennis courts at {parks} places in Chandler, Arizona, all with lights: where they are, what the city's tennis center costs, and how to reserve a court. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Chandler, Arizona, and every one has lights. The Chandler Tennis Center has 18 of them, for a few dollars a person. The other ten are in three city parks, where we found no fee.",
    "sub": "Chandler Tennis Center: 480-782-2650. City parks: 480-782-2727.",
  },
  "book": {"url": BOOK, "text": "Chandler's online reservations", "phone": "480-782-2650",
           "more": [["Prices and hours", CTC], ["Court rental rules", RULES]]},
  "rules": [
    ["What it costs", "At the Chandler Tennis Center, residents pay $3 a person before 5 pm and $4 after. Everyone else pays $4.50 before 5 pm and $5.50 after. We found no fee for tennis at the three parks."],
    ["Reserving a court", "The tennis center takes reservations up to two days ahead, by phone or online, for up to an hour and a half. Online reservations open at 8 am each day. You can also just drop in."],
    ["Tennis center hours, October to April", "Monday to Thursday 7:30 am to 10 pm, Friday 7:30 am to noon and 4 to 9 pm, Saturday and Sunday 7:30 am to 3 pm."],
    ["Tennis center hours, May to September", "It closes in the heat of the day. Monday to Thursday 6:30 to 10:30 am and 5 to 10 pm, Friday 6:30 to 10:30 am and 6 to 9 pm, Saturday and Sunday 6:30 to 10:30 am and 7 to 10 pm."],
    ["Days it's closed", "The tennis center closes for New Year's Eve and New Year's Day, Ostrich Festival weekend, July 4, Thanksgiving, Christmas Eve and Christmas."],
    ["Park hours", "Apache, Arrowhead Meadows and Desert Breeze are open 6 am to 10:30 pm."],
    ["New to the center?", "It offers free rating clinics, so you can find players at your level. Call 480-782-2650 to set one up. It also runs lessons, leagues and seasonal camps."],
  ],
  "sources": [
    ["Chandler Tennis Center", CTC],
    ["Court rental rules", RULES],
    ["Apache Park", GUIDE + "apache-park"],
    ["Arrowhead Meadows Park", GUIDE + "arrowhead-meadows-park"],
    ["Desert Breeze Park", GUIDE + "desert-breeze-park"],
    ["Tumbleweed Park", GUIDE + "tumbleweed-park"],
    ["Parks plan, park by park, 2021", PLAN],
  ],
  "source_note": "The city's park pages don't give a number of courts for Apache or Desert Breeze. Its 2021 parks plan lists four lighted courts at each, and aerial photos show the same. The lights at Arrowhead Meadows are from that plan too.",
  "sources_differ": ["The city's 2021 parks plan counts 25 courts, with 15 at the tennis center; the center's own page now says 18."],
  "labels": [
    ["Downtown", 33.3030, -111.8413],
    ["Ocotillo", 33.2480, -111.8700],
    ["West Chandler", 33.3030, -111.9450],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "School courts": "Nothing official about public play",
    "HOA, apartment and club courts": "Private or for members",
    "Mesquite Groves Park": "The first phase opens in 2028 and its page lists no tennis",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (28, 4, 28), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [18, 10]
(HERE / "az-chandler.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("az-chandler.json", tot)
