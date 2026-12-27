"""St. Paul, MN: writes mn-st-paul.json for build_city_pages.py.

Courts were counted on aerial photos dated April 16, 2026, and match the city's own tennis map except where
sources_differ says so. Phones, prices and rules come from the city's pages, read December 27, 2026.
"""
import json, pathlib
HERE = pathlib.Path(__file__).parent
CITY = "https://www.stpaul.gov"
FAC = CITY + "/facilities/"
RENT = CITY + "/departments/parks-and-recreation/permits-rentals/renting-recreation-center-fields-indoor-spaces"
CALL = CITY + "/departments/parks-and-recreation/permits-rentals/field-athletic-facility-rentals"
WORK = CITY + "/departments/parks-and-recreation/design-construction/current-projects/athletic-court-projects"
MAP = "https://www.google.com/maps/d/viewer?mid=1Oj-S2OPward3wpK4ZvYKYcoQpmNGMg0"
SPUT = "https://www.stpaulurbantennis.org/eastview-rec-center"
EAST, MIDDLE, WEST, SOUTH = "East Side", "Central and North End", "Midway and St. Anthony Park", "South and the West Side"
P = "Also lined for pickleball"
# name, lat, lon, address, courts, page, phone, pickleball courts (0 = none counted), note
ROWS = {EAST: [
  ("Arlington Arkwright Park", 44.98277, -93.08336, "400 Arlington Ave E", 2, "arlington-arkwright-park", "651-558-2255", 2, None),
  ("Battle Creek Recreation Center", 44.94062, -93.01284, "75 Winthrop St S", 2, "battle-creek-recreation-center", "651-501-6347", 0, None),
  ("Burns Avenue Park", 44.94916, -93.03816, "1463 Burns Ave", 1, "burns-avenue-park", None, 0, None),
  ("Conway Park", 44.95552, -93.01113, "2090 Conway Ave", 2, "conway-park", "651-690-4855", 0, "Run by the Sanneh Foundation. The courts looked cracked on the April 2026 photo"),
  ("Duluth and Case Recreation Center", 44.97183, -93.05047, "1020 Duluth St", 2, "duluth-and-case-recreation-center", "651-298-5709", 2, None),
  ("Eastview Park", 44.96055, -93.02986, "1675 5th St E", 7, "eastview-park", "651-222-2879", 1, "Home of Saint Paul Urban Tennis. Open to the public between lessons"),
  ("Hayden Heights Recreation Center", 44.98972, -93.01693, "1965 Hoyt Ave E", 2, "hayden-heights-recreation-center", "651-298-5716", 0, None),
  ("Hazel Park Recreation Center", 44.96891, -93.02051, "945 Hazel St N", 2, "hazel-park-recreation-center", "651-501-6350", 2, None),
  ("Phalen Regional Park", 44.97598, -93.04617, None, 4, "phalen-regional-park", None, 0, "At the south end of the park, near Johnson Pkwy and Maryland Ave E. Also has lines for 10 and under"),
  ("Prosperity Park", 44.98157, -93.03062, "1371 Kennard St", 2, "prosperity-park", None, 1, None),
  ("Wic\u0323a\u1e23api", 44.94693, -93.05716, "10 Mounds Blvd", 2, "wicahapi", None, 0, "The city renamed Indian Mounds Regional Park in 2025"),
 ], MIDDLE: [
  ("Carty Park", 44.94987, -93.13085, "705 Iglehart Ave", 2, "carty-park", None, 1, None),
  ("Central Village Park", 44.95337, -93.12012, "457 Central Ave W", 2, "central-village-park", None, 0, None),
  ("Martin Luther King Recreation Center", 44.94971, -93.12204, "271 Mackubin St", 2, "martin-luther-king-recreation-center", "651-290-8695", 1, None),
  ("McQuillan Park", 44.9458, -93.1219, "515 Laurel Ave", 1, "mcquillan-park", None, 0, None),
  ("North Dale Recreation Center", 44.98432, -93.12811, "1414 St Albans St N", 2, "north-dale-recreation-center", "651-558-2329", 0, P),
  ("North End Community Center", 44.97285, -93.10903, "145 Lawson Ave W", 2, "north-end-community-center", "651-558-2391", 0, P),
  ("Orchard Park", 44.97269, -93.13819, "875 Orchard Ave", 1, "orchard-park", None, 1, "2 separate pickleball courts beside it"),
  ("West Minnehaha Recreation Center", 44.96326, -93.12833, "685 Minnehaha Ave W", 2, "west-minnehaha-recreation-center", "651-298-5823", 0, P),
 ], WEST: [
  ("Clayland Park", 44.96684, -93.17754, "901 Fairview Ave N", 2, "clayland-park", None, 2, None),
  ("College Park", 44.98239, -93.18931, "2223 Carter Ave", 2, "college-park", None, 0, None),
  ("Desnoyer Park", 44.95647, -93.2012, "525 Pelham Blvd", 1, "desnoyer-park", None, 0, None),
  ("Dunning Park", 44.94886, -93.15002, "1221 Marshall Ave", 6, "dunning-park", "651-558-2255", 0, "The Bucky Olson Tennis Courts, in the Dunning Sports Complex. Rebuilt in 2024, with lines for 10 and under too"),
  ("Langford Park Recreation Center", 44.97672, -93.19527, "30 Langford Park", 2, "langford-park-recreation-center", "651-298-5765", 0, P),
  ("Merriam Park Recreation Center", 44.95196, -93.18466, "2000 St Anthony Ave", 2, "merriam-park-recreation-center", "651-298-5766", 0, "Court work is part of a park project planned for 2026 and 2027, so call first"),
  ("South Saint Anthony Park", 44.96717, -93.20061, "890 Cromwell Ave", 1, "south-saint-anthony-park", "651-298-5770", 1, None),
 ], SOUTH: [
  ("Baker Park", 44.92506, -93.09298, "209 Page St W", 2, "baker-park", None, 1, None),
  ("Cherokee Regional Park", 44.92709, -93.10513, "700 Cherokee Heights Blvd", 2, "cherokee-regional-park", None, 0, None),
  ("Edgcumbe Recreation Center", 44.932, -93.15005, "320 Griggs St S", 4, "edgcumbe-recreation-center", "651-695-3711", 2, "Lines for 10 and under on the other 2"),
  ("Groveland Recreation Center", 44.93493, -93.18466, "2021 St Clair Ave", 2, "groveland-recreation-center", "651-695-3714", 0, "The city plans to start rebuilding the courts in spring 2027, so call first"),
  ("Homecroft Park", 44.90112, -93.17781, "1850 Sheridan Ave", 2, "homecroft-park", None, 2, None),
  ("Linwood Recreation Center", 44.93379, -93.13237, "860 St Clair Ave", 2, "linwood-recreation-center", "651-298-5660", 0, P),
  ("Mattocks Park", 44.92829, -93.17175, "441 Macalester St", 2, "mattocks-park", None, 0, P),
  ("St. Clair Park", 44.93381, -93.12365, "265 Oneida St", 2, "st-clair-park", None, 0, None),
 ]}
WALL = {"Eastview Park", "Homecroft Park", "Langford Park Recreation Center", "Linwood Recreation Center"}   # on the park's page or the city's tennis map
LIT = {"Phalen Regional Park"}     # the only park with light poles at the courts on the April 2026 and 2024 photos
OFF = {"Mounds Park (by the maintenance yard)": "2 courts, not on the city's tennis map", "Grove Park": "not a city park",
  "Dayton's Bluff, Highland Park Community Center, Hamline Park, Barack and Michelle Obama Park": "no tennis court there now",
  "Como Park Senior High": "the city calls 4 courts publicly accessible, no hours found", "St. Paul Academy, Macalester, St. Catherine, other schools": "school courts, no public hours found",
  "Town and Country Club, apartments": "private"}
DIFFER = ["Baker Park's page doesn't list tennis; the city's tennis map does, and the photo shows 2 courts with nets",
  "North End Community Center's page lists kato and badminton, not tennis; the city's tennis map and the photo show 2 tennis courts"]
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, where, n, page, phone, pickle, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": where, "courts": n, "lit": n if name in LIT else 0, "reserve": 0, "walkon": 0, "url": FAC + page}
        if name in LIT: r["lights"] = True
        if name in WALL: r["backboard"] = True
        if phone: r["phone"] = phone
        if pickle: r["pickleball"] = pickle
        if note: r["note"] = note
        parks.append(r)
city = {"city": "St. Paul", "state": "MN", "gov": "the City of Saint Paul", "checked": "2026-12-27", "parks_word": "city parks", "indoor_miles": 13.5,
  "groups": list(ROWS), "locality": {a: "Saint Paul" for a in ROWS},
  "words": {"title": "Public tennis courts in St. Paul, MN: map, prices, who to call",
    "desc": "{courts} public tennis courts at {parks} city parks in St. Paul, Minnesota: where they are, what it costs to reserve one, who to call and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks.", "sub": "Reserving a city court costs $25 an hour plus tax. New prices start January 4, 2027.",
    "indoor": "Outdoor courts can be under snow for months, so here are the closest indoor courts we know of that non-members can play on.", "indoor_head": "Indoor tennis centers nearby"},
  "book": {"url": RENT, "text": "Rental prices and form", "phone": "651-266-6400", "more": [["Who to call for each park", CALL], ["The city's tennis map", MAP], ["Eastview courts", SPUT]]},
  "rules": [
    ["Reserving", "Call the number beside the park. If there isn't one, call the Parks Permit Office at 651-266-6400. The city asks for the form 21 days ahead."],
    ["Price", "$25 an hour plus tax. There is also a $15 application fee, which counts toward your total."],
    ["New prices", "From January 4, 2027 there are separate prices for residents and nonresidents. Bookings made before that day keep the current price, even for later dates."],
    ["Eastview", "Saint Paul Urban Tennis runs these 7 courts. They are open to the public between its lessons, and you can reserve one for $5 an hour."],
    ["Walking on", "The city's pages don't spell out rules for playing without a reservation. A group with a permit has the court to itself, so look for a sign or call first."],
    ["Lights", "The city doesn't say which courts have lights. On aerial photos we saw light poles at the courts only at Phalen."],
    ["Hours", "20 of these parks list sunrise to 11 pm on their city page. Most recreation center pages don't give park hours."]],
  "sources": [["The city's park pages", CITY + "/departments/parks-and-recreation/parks/find-park-or-amenity"], ["its rental prices", RENT], ["its list of who to call", CALL], ["its court projects", WORK], ["its tennis map", MAP], ["Saint Paul Urban Tennis", SPUT]],
  "source_from": "the city and Saint Paul Urban Tennis",
  "source_note": "We counted the courts on aerial photos from April 2026. The nets were up at every park.",
  "sources_differ": DIFFER,
  "labels": [["Downtown", 44.94975, -93.09310], ["Highland", 44.91253, -93.17720], ["Dayton's Bluff", 44.95676, -93.05581], ["Hamline-Midway", 44.96288, -93.16707], ["Como", 44.98440, -93.16156]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); names = {r["name"] for r in parks}
assert (courts, len(names), len(parks)) == (76, 34, 34), (courts, len(names), len(parks))
(HERE / "mn-st-paul.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(names), "parks", len(parks), "rows", courts, "courts", {a: sum(x[4] for x in v) for a, v in ROWS.items()})
