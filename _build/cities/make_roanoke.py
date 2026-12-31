"""Roanoke, Virginia public courts -> _build/cities/va-roanoke.json, which build_city_pages.py reads.
Which parks: every park whose own page on playroanoke.com lists tennis courts.
Counts and the state of the courts: aerial photos from November 4, 2025. Lights: the city's court map and its 2016 news story, plus the light poles on those photos.
All read Dec 30, 2026. School, college and club courts are left out.
Run: python3 -I _build/cities/make_roanoke.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SITE = "https://www.playroanoke.com/"
PARK = SITE + "parks-facilities/"
NEWS = SITE + "rivers-edge-sports-complex-opens-new-tournament-ready-tennis-courts/"
SUN = "https://www.suntenniscenter.com/"
SW, NW, SE = "Southwest", "Northwest", "Southeast"

# name, lat, lon, address, zip, courts, lit, pickleball lines on, note, page
ROWS = {
 SW: [
  ("River's Edge Sports Complex", 37.25379, -79.94945, "302 Wiley Dr SW", "24014", 12, 12, 0, "Six courts on Wiley Drive at River's Edge South, and six across the river at River's Edge North. There's a small practice court next to the south courts. No pickleball lines", "rivers-edge-park"),
  ("Highland Park", 37.26342, -79.95392, "502 Washington Ave SW", "24016", 3, 3, 3, "In the Old Southwest neighborhood. Regular pickleballs are fine here", "highland-park"),
  ("Shrine Hill Park", 37.25487, -79.98771, "2102 Grandin Rd SW", "24015", 3, 3, 3, "Just down the hill from Patrick Henry High School. Pickleball players have to use quiet balls", "shrine-hill-park"),
  ("Fishburn Park", 37.24728, -79.98092, "2304 Brambleton Ave SW", "24015", 2, 2, 2, "The surface looked worn on a photo from November 2025, one court more than the other", "fishburn-park"),
  ("Raleigh Court Park", 37.26321, -79.98841, "2330 Windsor Ave SW", "24015", 2, 2, 2, "Behind Woodrow Wilson Middle School. Pickleball players have to use quiet balls", "raleigh-court-park"),
 ],
 NW: [
  ("Eureka Park", 37.28731, -79.96200, "1529 Carroll Ave NW", "24017", 4, 4, 4, "Two pairs of courts. The park's new recreation center opened in June 2026. Pickleball players have to use quiet balls", "eureka-park"),
  ("Preston Park", 37.31043, -79.94676, "3142 Preston Ave NW", "24012", 2, 2, 2, "Next to a futsal court. Regular pickleballs are fine here", "preston-park"),
  ("Strauss Park", 37.28246, -80.00813, "644 Westside Blvd NW", "24017", 2, 0, 0, "No lights. The lines were hard to see on a photo from November 2025, so try another park first", "strauss-park"),
  ("Huff Lane Park", 37.30320, -79.95742, "4412 Huff Ln NW", "24012", 1, 1, 1, "A single court beside the basketball court and the skating rink. Regular pickleballs are fine here", "huff-lane-park"),
 ],
 SE: [
  ("Belmont Park", 37.26362, -79.92487, "923 Montrose Ave SE", "24013", 2, 2, 2, "At the bottom of the park, by the baseball diamond. Pickleball players have to use quiet balls", "belmont-park"),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, z, c, lit, pb, note, page in rows:
        p = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "zip": z, "courts": c, "lit": lit, "reserve": 0, "walkon": 0,
             "note": note, "url": PARK + page + "/"}
        if lit: p["lights"] = True
        if pb: p["pickleball"] = pb
        parks.append(p)

city = {
  "city": "Roanoke", "state": "VA", "gov": "the City of Roanoke", "checked": "2026-12-30",
  "parks_word": "parks",
  "groups": list(ROWS), "locality": {g: "Roanoke" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Roanoke, Virginia: map, lights and indoor tennis",
    "desc": "{courts} public tennis courts at {parks} city parks in Roanoke, Virginia: where they are, which have lights or pickleball lines, and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Roanoke, Virginia. River's Edge has the most, with 12, and every park except Strauss has lights.",
    "sub": "We found no court fee on the city's pages. For rain and winter, two indoor clubs nearby let people who aren't members rent a court.",
    "indoor_head": "Indoor tennis clubs near Roanoke",
    "indoor": "Both take people who aren't members. Sun Tennis Center charges by the player and Ridgewood Sports by the court, so compare the total for your group.",
  },
  "book": {"url": SITE + "parks-facilities/", "text": "Roanoke city parks", "phone": "540-853-2236",
           "more": [["Prices at Sun Tennis Center", SUN + "rates.html"]]},
  "rules": [
    ["Hours", "City parks are open every day from 6 a.m. to 11 p.m."],
    ["Lights", "There are lights at nine of the ten parks, but the city doesn't say how late they stay on or how to switch them on. At Shrine Hill, Raleigh Court, Eureka and Belmont we go by the light poles on a photo from November 2025, so check before you count on an evening game at those four."],
    ["Cost and booking", "We didn't find a court fee, or a rule about reserving a tennis court. To hold a court for a group, call Parks and Recreation at 540-853-2236."],
    ["Pickleball lines", "Eight of these parks have tennis courts with pickleball lines too. If you'd rather have a court without them, go to River's Edge."],
    ["Quiet pickleballs", "Since September 15, 2026, pickleball players have to use quiet balls at Shrine Hill, Raleigh Court, Eureka and Belmont. The city keeps some in bins at the courts. This doesn't change anything for tennis."],
    ["Pickleball only", "Fallon Park has six pickleball courts, where the tennis courts used to be."],
    ["Playing at Sun Tennis Center", "Call 540-725-4200 for a court. Singles is $25 a player for an hour, and doubles is $25 a player for 90 minutes. Balls are included."],
    ["Playing at Ridgewood Sports", "It's in Salem, just west of the city. The last prices we have are from 2024: $38 an hour for a court, after a $35 yearly sign-up. Ask for this season's price."],
    ["Questions", "Roanoke Parks and Recreation is at 540-853-2236."],
  ],
  "sources": [
    ["Roanoke Parks and Recreation: parks", SITE + "parks-facilities/"],
    ["Roanoke Parks and Recreation: park rules and hours", SITE + "park-rules/"],
    ["Roanoke Parks and Recreation: pickleball and quiet balls", SITE + "pickleball/"],
    ["Roanoke Parks and Recreation: new courts at River's Edge, 2016", NEWS],
    ["Roanoke Parks and Recreation: court repairs", SITE + "deferred-maintenance-priorities/"],
    ["Sun Tennis Center: prices", SUN + "rates.html"],
    ["Ridgewood Sports", "https://ridgewoodsports.com/"],
  ],
  "source_from": "the city and the clubs",
  "source_note": "Most park pages don't say how many courts there are, so we counted them on aerial photos from November 2025. The city's page for River's Edge says 16 tennis courts. The photos show 12, and so does the city's own story about the new courts.",
  "sources_differ": ["River's Edge: 16 on the park page, 12 in the city's 2016 story and on the photos"],
  "labels": [
    ["Downtown", 37.2735, -79.9390],
    ["Airport", 37.3235, -79.9740],
    ["Mill Mountain", 37.2440, -79.9300],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Virginia Western Community College": "One tennis court, nothing found about public play",
    "William Fleming High School, Lucy Addison Middle School": "Nothing official found about public play",
    "Roanoke Country Club": "Members only",
    "Golden, Melrose, Sunrise and Washington parks": "The old courts are now basketball or a pool",
    "Wasena, Morningside, Thrasher and Fallon parks": "Now skating, futsal or pickleball",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r.get("pickleball")))
assert tot == (33, 10, 31, 8), tot
(HERE / "va-roanoke.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("va-roanoke.json", tot)
