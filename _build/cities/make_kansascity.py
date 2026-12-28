"""Kansas City, Missouri, park courts -> _build/cities/mo-kansas-city.json, which build_city_pages.py reads.
Parks and addresses: each park's page on kcparks.org. Six of those pages don't mention tennis: the city's 2024 parks plan lists the courts at five, and Gorman's two are only on the photos, inside the park's outline in the USGS protected areas map (PAD-US). Lights: the park pages, and for Clark-Ketterman the plan's sports lights plus poles on the photos.
Courts were counted by eye on aerial photos from February and March 2024; where a park page is out of date, the photo decides. Pins are ours. All read Dec 27, 2026.
School courts, homeowners' courts, private clubs and courts outside the city limits are left out.
Run: python3 -I _build/cities/make_kansascity.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
KC = "https://kcparks.org"
RULES, PLAZA, BOOK = KC + "/field-court-reservations/", "https://sites.google.com/movalley.usta.com/plazatenniscenter", "https://secure.rec1.com/MO/kansas-city-mo/catalog/index"
PLAN = "https://mail.kcparks.org/wp-content/uploads/2024/06/KCMO-Parks-Master-Plan_240423_Report-and-Appendix-compressed.pdf"

# name, lat, lon, address, courts, courts with lights, courts with pickleball lines, note, park page
ROWS = [
  ("Anita B. Gorman Park", 39.17933, -94.56455, "555 NE Vivion Rd", 2, 0, 0, "East of the pool, behind the church. The city's page doesn't mention these courts", "anita-b-gorman-park"),
  ("Arbor Villa Park", 39.00743, -94.58847, "1 E 66th Ter", 1, 0, 1, None, "arbor-villa-park"),
  ("Ashland Square Park", 39.08397, -94.53098, "E 23rd St and Kensington Ave", 1, 0, 0, "The city's page says two, but one is now a soccer mini-pitch. We saw no net up in February 2024", "ashland-square-park-tennis-courts"),
  ("Barry Road Park", 39.24402, -94.66727, "8299 N Congress Ave", 8, 8, 0, None, "barry-road-tennis-courts"),
  ("Blue Hills Park", 39.03058, -94.55824, "E 53rd St and Brooklyn Ave", 2, 0, 0, "We see light poles around the courts, but the city doesn't list lights here", "blue-hill-park-tennis-courts"),
  ("Brookside Court", 39.01311, -94.59168, "W 63rd St and Brookside Blvd", 3, 0, 0, "Pickleball lines on at least 2", "brookside-court"),
  ("Brookside Park", 39.02496, -94.58406, "200 E 57th St", 1, 0, 1, "2 pickleball courts beside it", "brookside-park"),
  ("Budd Park", 39.11130, -94.51969, "Anderson Ave and Hardesty Ave", 1, 0, 0, "The city's page says two, but one is now a mini-pitch. The court looked worn, with no net up, in February 2024", "budd-park-tennis-courts-2"),
  ("Chelsea Park", 39.07778, -94.52600, "2601 Chelsea Ave", 1, 0, 0, "Beside a basketball court. We couldn't see a net in February 2024", "chelsea-park"),
  ("Clark-Ketterman Athletic Field", 38.93161, -94.49564, "8100 E 107th St", 2, 2, 0, None, "clark-ketterman-athletic-field"),
  ("Gillham Park", 39.05609, -94.58044, "3900 Gillham Rd", 2, 0, 0, "Pickleball courts too", "gillham-park-tennis-courts"),
  ("Hyde Park", 39.06128, -94.58185, "E 36th St", 2, 0, 0, "Pickleball courts too", "hyde-park-tennis-courts"),
  ("Kansas City North Community Center", 39.16530, -94.54910, "3930 NE Antioch Rd", 1, 0, 0, None, "kansas-city-north-community-center"),
  ("Loose Park", 39.03208, -94.59622, "Summit St and W 52nd Ter", 4, 0, 0, "Backboard for one player", "loose-park-tennis-courts"),
  ("Martin Luther King, Jr. Park", 39.04141, -94.56217, "4653 Woodland Ave", 4, 4, 0, "Handball court too", "martin-luther-king-jr-tennis-courts"),
  ("Minor Park Tennis Complex", 38.91879, -94.57126, "11420 Blue River Rd", 12, 6, 0, "Practice boards. Pickleball courts too", "minor-park-tennis-complex"),
  ("Nelson C. Crews Square", 39.07889, -94.56123, "E 27th St and Woodland Ave", 1, 0, 0, None, "nelson-c-crews-square-tennis-courts"),
  ("Penn Valley Park", 39.07461, -94.59221, "W 31st St and Penn Ave", 2, 0, 0, "4 pickleball courts too, the city says", "penn-valley-park-tennis-courts"),
  ("Plaza Tennis Center", 39.04142, -94.58727, "4747 Mill Creek Pkwy", 14, 14, 0, "Closed for the winter. It hopes to reopen March 1. 2 practice boards", "plaza-tennis-center"),
  ("Roanoke Park", 39.05954, -94.60231, "3759 E Roanoke Dr", 2, 0, 0, "The city lists pickleball open play here", "roanoke-park-tennis-courts"),
  ("Seven Oaks Park", 39.05636, -94.53469, "3747 Jackson Ave", 2, 0, 0, None, "seven-oaks-park-tennis-courts"),
  ("Sheila Kemper Dietrich Park", 39.07899, -94.57821, "E 27th St and Gillham Rd", 2, 0, 2, None, "sheila-kemper-dietrich-park-tennis-courts"),
  ("Sunnyside Park", 38.97869, -94.59900, "8201 Summit St", 3, 0, 0, None, "sunnyside-park-tennis-courts"),
  ("Swope Park", 39.01071, -94.53481, "6301 Walnut Ridge Dr", 2, 0, 0, "Pickleball beside the courts", "swope-park-tennis-courts"),
  ("Wilbur H. Dunn Park", 39.00614, -94.56247, "6699 The Paseo", 1, 0, 0, None, "wilbur-h-dunn-park-tennis-courts"),
  ("Winnwood Park", 39.17261, -94.52749, "4400 N Cypress Ave", 2, 0, 0, "The courts looked worn in February 2024", "winnwood-park-tennis-courts"),
]
OFF = {"Central Park": "the city's page says four; the 2024 photo shows two mini-pitches and a blank slab with no lines or nets",
  "Prospect Plaza Park": "the city's page says two; the 2024 photo shows basketball courts there",
  "Sheffield Park": "the city's page says two; the 2024 photo shows a bare slab with no lines or nets, and the 2024 parks plan says to resurface it",
  "The Parade": "the city's page says four lighted courts; none seen inside the park. Four courts stand just west of it on E Truman Rd, owner not confirmed",
  "Town Fork Creek Greenway": "the city's page says four; none seen anywhere along it, and the 2024 parks plan lists none"}

parks = []
for name, lat, lon, address, courts, lit, pickle, note, page in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": f"{KC}/places/{page}/"}
    if pickle: r["pickleball"] = pickle
    if note: r["note"] = note
    if name == "Plaza Tennis Center": r["book"] = PLAZA + "/book-a-court"; r["phone"] = "816-531-2235"
    parks.append(r)

city = {"city": "Kansas City", "state": "MO", "gov": "City of Kansas City, Missouri", "checked": "2026-12-27", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Kansas City, MO: map, lights, how to reserve",
    "desc": "{courts} public tennis courts at {parks} city parks in Kansas City, Missouri: where they are, which have lights and how to reserve. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks, and 5 of the parks have lights.", "sub": "Most are first come, first served. The biggest two are the Plaza Tennis Center, with 14, and Minor Park, with 12.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights",
    "indoor": "Clubs near Kansas City where non-members can play, at one of them only in some classes and leagues and at another only as a member's guest. Overland Park and Westwood are on the Kansas side.", "indoor_head": "Indoor clubs nearby"},
  "book": {"url": BOOK, "text": "City booking site", "phone": "816-513-7500", "more": [["Court rules", RULES], ["Book at the Plaza", PLAZA + "/book-a-court"]]},
  "rules": [
    ["Walk-on play", "First come, first served, with no reservation needed. People who hold a court rental or a permit go first."],
    ["Reserving", "The city rents tennis courts for short-term use and charges a fee. We didn't find the price on its site, so ask before you book: 816-513-7500."],
    ["Plaza Tennis Center", "14 lighted courts run by USTA Missouri Valley. Closed for the season, and it hopes to reopen March 1 if the weather allows. To book online you first make a CourtReserve account, or stop in and the front desk helps you."],
    ["Hours", "The city's park pages say 5 a.m. to midnight every day. The Plaza Tennis Center keeps its own hours."],
    ["Not on this page", "The city's site still lists courts at Central Park, Prospect Plaza Park, Sheffield Park, The Parade and Town Fork Creek Greenway. On our aerial photos from 2024 we found no court ready for tennis in those parks."]],
  "sources": [["The city's park pages", KC + "/place_types/athletic-courts-fields/"], ["its court rules", RULES], ["its 2024 parks plan", PLAN], ["the Plaza Tennis Center's own site", PLAZA]],
  "source_note": "We counted the courts on aerial photos from February and March 2024, so a court changed since then may differ.",
  "indoor_miles": 16,
  "indoor_links": [["Kansas", "/indoor-tennis/kansas/"]],
  "sources_differ": ["Anita B. Gorman Park: neither the city's page nor the 2024 plan mentions tennis courts; the photo shows two, inside the park in PAD-US (https://doi.org/10.5066/P96WBCHS)", "Ashland Square and Budd Park: the city's pages say two courts; the February 2024 photo shows one and a mini-pitch", "Penn Valley Park: the February 2024 photo shows four tennis courts; the city's page now says two tennis and four pickleball",
    "Barry Road: the city's page says 8299 N Congress Ave, the 2024 plan 8290", "Kansas City North Community Center: the city's page says tennis courts; the photo shows one"],
  "labels": [["Downtown", 39.0978, -94.5859], ["Westport", 39.0537, -94.5906], ["Waldo", 38.9939, -94.5919], ["Hickman Mills", 38.9196, -94.5182], ["Martin City", 38.8853, -94.5963], ["Gashland", 39.2464, -94.5756], ["Nashua", 39.3014, -94.5776], ["KCI Airport", 39.3023, -94.7210]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (78, 26, 5), (courts, len(parks), lit)
(HERE / "mo-kansas-city.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
