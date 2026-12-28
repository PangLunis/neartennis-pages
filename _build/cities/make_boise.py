"""Boise, Idaho: the city's public tennis courts, for /tennis-courts/idaho/boise/.

Which parks have tennis, how you get a court and the addresses come from the city's own park pages (all 83 read on Dec 27, 2026).
The city's own map layer "BPR Park Amenities" (edited Dec 27, 2026) marks tennis at the same 29 parks.
Court counts come from the park pages. Fairmont, Julia Davis and Winstead give no number there, so those three were counted on air photos.
Every court was looked at by eye, for size and a net, on Esri air photos from May 3 and May 6, 2026.
The parks are grouped by how you get a court, because no court here has lights we could confirm.

Run: python3 -I _build/cities/make_boise.py, then uv run -q --offline _build/build_city_pages.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CITY = "https://www.cityofboise.org/departments/parks-and-recreation/"
PARKS = CITY + "parks/"
RULES = CITY + "tennis-court-rules-and-regulations/"
PICKLE = CITY + "activities-classes-and-sports/adult-sports/adult-pickleball/"
OWYHEE = PARKS + "owyhee-park/owyhee-park-master-plan-update-court-conversion-proposal/"
LAYER = "https://services1.arcgis.com/WHM6qC35aMtyAAlN/arcgis/rest/services/BPR_Park_Amenities/FeatureServer/0"
PHONE = "(208) 608-7680"

RESERVE, DROPIN, SHARED = "Reserve or walk on", "Drop-in courts", "Shared with city programs"
# name, lat, lon, address, courts, pickleball lines on every court, note, the park's page
ROWS = {
  RESERVE: [
    ("Camel's Back Park", 43.63403, -116.20109, "1200 Heron St", 4, False, None, "camels-back-park"),
    ("Cassia Park", 43.59594, -116.23738, "4600 W Camas St", 4, False, None, "cassia-park"),
    ("Fairmont Park", 43.62602, -116.28012, "7925 W Northview St", 4, False, "Next to Morley Nelson Elementary School", "fairmont-park"),
    ("Fort Boise Park", 43.61645, -116.18920, "155 E Garrison Rd", 6, False, None, "fort-boise-park"),
    ("Ivywild Park", 43.58216, -116.18921, "416 W Ivywild St", 4, False, None, "ivywild-park"),
    ("Julia Davis Park", 43.60677, -116.19995, "670 Julia Davis Dr", 6, False, "In the middle of the park, near the Greenbelt river path", "julia-davis-park"),
    ("Milwaukee Park", 43.64320, -116.28007, "3950 N Milwaukee St", 6, False, "The courts are beside Capital High School, north of its football field", "milwaukee-park"),
    ("Owyhee Park", 43.57378, -116.22431, "3131 S Owyhee St", 4, False, "The city plans to turn these into 12 pickleball courts. It hasn't set a date", "owyhee-park"),
    ("Sunset Park", 43.64466, -116.22960, "2625 N 32nd St", 4, False, None, "sunset-park"),
    ("Williams Park", 43.58946, -116.18280, "201 W Williams St", 4, False, None, "williams-park"),
    ("Winstead Park", 43.62848, -116.25590, "6150 W Northview St", 4, False, None, "winstead-park"),
  ],
  DROPIN: [
    ("Ann Morrison Park", 43.60751, -116.21952, "1000 S Americana Blvd", 2, False, "4 small kids' courts too", "ann-morrison-park"),
    ("Baggley Park", 43.58250, -116.16469, "1410 E Parkcenter Blvd", 2, True, None, "baggley-park"),
    ("Boise Hills Park", 43.63258, -116.18023, "651 E Clubview Dr", 1, True, None, "boise-hills-park"),
    ("Castle Hills Park", 43.66882, -116.26150, "5350 Eugene St", 2, True, None, "castle-hills-park"),
    ("Catalpa Park", 43.65628, -116.24536, "4516 W Catalpa Dr", 2, False, None, "catalpa-park"),
    ("Cypress Park", 43.56317, -116.16335, "4382 S Tableridge Way", 1, True, None, "cypress-park"),
    ("Eagle Rock Park", 43.60330, -116.16735, "2150 Old Penitentiary Rd", 1, False, "2 separate pickleball courts", "eagle-rock-park"),
    ("Elm Grove Park", 43.63703, -116.21789, "2200 W Irene St", 2, False, None, "elm-grove-park"),
    ("Fairview Park", 43.62302, -116.21942, "2300 W Idaho St", 2, True, "The lines on the east court looked very faded in May 2026", "fairview-park"),
    ("Helen B. Lowder Park", 43.57112, -116.16235, "3450 S Law Ave", 2, True, None, "helen-b-lowder-park"),
    ("Hobble Creek Park", 43.65944, -116.34317, "5835 N Discovery Way", 2, True, "12 separate pickleball courts. Pickleball tournaments can use the tennis courts too", "hobble-creek-park"),
    ("Mountain View Park", 43.63537, -116.26940, "7006 W Ustick Rd", 2, True, None, "mountain-view-park"),
    ("Optimist Youth Sports Complex", 43.69006, -116.31020, "9889 W Hill Rd Pkwy", 1, True, None, "optimist-youth-sports-complex"),
    ("Peppermint Park", 43.58340, -116.33081, "2030 S Sumpter Way", 2, True, None, "peppermint-park"),
    ("Phillippi Park", 43.58201, -116.25003, "2299 S Phillippi St", 1, True, None, "phillippi-park"),
    ("Shoshone Park", 43.57783, -116.21619, "2800 W Canal St", 2, True, None, "shoshone-park"),
    ("Terry Day Park", 43.59272, -116.20572, "1225 S Federal Way", 2, True, None, "terry-day-park"),
  ],
  SHARED: [
    ("Manitou Park", 43.58669, -116.19968, "2001 S Manitou Ave", 4, False, "Tennis only. The city runs programs here and can lock the courts", "manitou-park"),
  ],
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, n, pb, note, page in rows:
        # "One court must be open for public use at all times" at every park that takes reservations
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": n, "lit": 0,
             "reserve": n - 1 if area == RESERVE else 0, "walkon": {RESERVE: 1, DROPIN: n, SHARED: 0}[area], "url": PARKS + page + "/"}
        if pb: r["pickleball"] = n
        if note: r["note"] = note
        parks.append(r)

city = {
  "city": "Boise", "state": "ID", "checked": "2026-12-27", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {a: "Boise" for a in ROWS},
  "words": {"title": "Public tennis courts in Boise, ID: map and how to reserve",
    "desc": "{courts} public tennis courts at {parks} city parks in Boise, Idaho: where they are, which ones you can reserve by phone, which are drop-in only and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks.", "sub": "At 17 parks you just show up. At 11 bigger ones you can also reserve a court by phone.",
    "indoor": "Both of these are membership clubs, with a way in for non-members.", "indoor_head": "Indoor clubs nearby"},
  "book": {"url": RULES, "text": "Court rules", "phone": PHONE, "more": [["All city parks", PARKS]]},
  "rules": [
    ["Reserving", "Call Boise Parks and Recreation at (208) 608-7680. 11 parks take reservations, and one court at each has to stay open for everyone."],
    ["Drop-in", "17 parks don't take reservations. The courts there are open to the public for drop-in play."],
    ["Price", "The city's pages don't list a price for tennis courts, so ask when you call."],
    ["Time limit", "One hour when other players are waiting. A reserved court is exempt."],
    ["School teams", "Boise School District teams come first on weekdays until 5:30 pm, from February to May and from August to October."],
    ["Lights", "The city's pages don't mention lights at any tennis court, and we didn't find any we could confirm on aerial photos. The parks are open from sunrise to sunset, except Julia Davis Park, which stays open until midnight."],
    ["Pickleball", "13 parks have pickleball lines on the tennis courts. At six of them players bring their own net, and play is limited to an hour if a group is waiting."],
    ["Snow", "Courts are closed when they're covered in snow, and the city doesn't allow shoveling them."],
    ["Closed", "The city lists the tennis courts at Willow Lane Park as closed, so they aren't counted here."]],
  "sources": [["The city's park pages", PARKS], ["its tennis court rules", RULES], ["its pickleball page", PICKLE], ["its Owyhee Park plan", OWYHEE], ["its park map data", LAYER]],
  "source_note": "We checked the courts on aerial photos from May 2026, so a court changed since then may differ.",
  "sources_differ": [
    "The city's Owyhee page says it maintains 75 tennis courts across 30 parks. Its park pages and our photo count give 83 at 29 parks. The page doesn't list the 75, so the reason isn't known.",
    "Milwaukee Park: the city's page gives it six courts, next to Capital High School. There are none inside the park's own shape on the May 2026 photo. The only six are 190 m north of it, beyond the school's football field, so that these are the ones is our reading.",
    "Hobble Creek Park: the park page says 5835 N Discovery Way, the pickleball page 6050 N Park Meadow Way. Both are real addresses beside the park.",
    "Peppermint Park: the park page says 2030 S Sumpter Way, the map layer 11855 W Peppermint Dr. The pickleball page repeats Hobble Creek's street by mistake.",
    "Owyhee Park: the park page says 3131 S Owyhee St, the map layer 3400 W Elder St.",
    "Julia Davis Park: the park's address is about 650 m from the courts, so the note says where they are."],
  "labels": [["Downtown", 43.61404, -116.20556], ["North End", 43.63303, -116.21167], ["Garden City", 43.62211, -116.23818], ["Boise Airport", 43.56006, -116.20807], ["Bown Crossing", 43.57443, -116.15468]],
  "parks": parks, "schools": [],
  "left_off": {"Willow Lane Park": "2 courts with nets on the May 2026 photo, but the city's page says \"The tennis courts are closed\"",
    "School courts (Boise State, high schools, junior highs)": "not city park courts, and the city's pages don't say when the public may play tennis there"},
}
courts = sum(r["courts"] for r in parks)
by = {a: (len(v), sum(x[4] for x in v)) for a, v in ROWS.items()}
assert (courts, len(parks)) == (83, 29) and by == {RESERVE: (11, 50), DROPIN: (17, 29), SHARED: (1, 4)}, (courts, len(parks), by)
assert sum(1 for r in parks if r.get("pickleball")) == 13
(HERE / "id-boise.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "parks", courts, "courts", by)
