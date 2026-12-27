"""Minneapolis park board courts -> _build/cities/mn-minneapolis.json, which build_city_pages.py reads.
The Minneapolis Park and Recreation Board runs the parks. Addresses, renting, practice walls and pickleball lines come from its own pages; court fees from its 2027 permit application.
Courts were counted by eye on aerial photos from April 16, 2026, and match the board's own table park by park. Pins are ours. All read Dec 26, 2026.
Run: python3 -I _build/cities/make_minneapolis.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SITE = "https://www.minneapolisparks.org"
RENT = SITE + "/rentals-permits/athletic_field_rentals/"
FEES = SITE + "/wp-content/uploads/2021/07/2027-Athletic-Facility-Permit-Application-Fillable-11.2026.pdf"
PICKLE = SITE + "/activities-events/pickleball/"
NORTH, EAST, WEST, SOUTH = "North", "Northeast and southeast", "Downtown and southwest", "South"
P = "Also lined for pickleball"

# name, lat, lon, address, courts, note
ROWS = {NORTH: [
  ("Bassett's Creek Park", 44.97747, -93.31216, "110 Penn Ave N", 2, None),
  ("Bohanon Park", 45.04545, -93.29378, "4917 Bryant Ave N", 2, P),
  ("Folwell Park", 45.02178, -93.30125, "1615 N Dowling Ave", 4, P),
  ("North Commons Park", 44.99576, -93.30205, "1801 James Ave N", 2, None),
  ("Victory Park", 45.03575, -93.31511, "4414 Upton Ave N", 1, None),
  ("Webber Park", 45.03521, -93.29374, "4300 Webber Pkwy", 5, None),
 ], EAST: [
  ("Cavell Park", 45.03084, -93.24191, "3435 Fillmore St NE", 1, None),
  ("Columbia Park", 45.02983, -93.25463, "800 Columbia Pkwy", 2, "The courts looked worn on the April 2026 photo"),
  ("Holmes Park", 44.98784, -93.25184, "414 3rd Ave SE", 1, "The park board calls it a practice court"),
  ("Logan Park", 44.99918, -93.25322, "690 13th Ave NE", 2, None),
  ("Northeast Athletic Field Park", 45.00451, -93.24176, "1530 Johnson St NE", 4, None),
  ("St. Anthony Park", 44.99385, -93.25453, "425 Jefferson St NE", 1, None),
  ("Tower Hill Park", 44.96835, -93.21327, "55 Malcolm Ave SE", 2, None),
  ("Van Cleve Park", 44.98737, -93.23115, "901 15th Ave SE", 2, None),
  ("Waite Park", 45.02913, -93.23529, "1810 34th Ave NE", 2, None),
  ("Windom Northeast Park", 45.01165, -93.23657, "2251 NE Hayes St", 2, P),
 ], WEST: [
  ("Armatage Park", 44.90110, -93.30943, "2500 W 57th St", 2, "The courts looked worn on the April 2026 photo"),
  ("Beard's Plaisance", 44.92101, -93.31347, "4525 Upton Ave S", 2, None),
  ("Kenny Park", 44.89940, -93.29681, "1328 W 58th St", 2, P),
  ("Kenwood Park", 44.96452, -93.30433, "2101 W Franklin Ave", 6, "The park board's biggest group of courts"),
  ("Linden Hills Park", 44.92620, -93.32097, "3100 W 43rd St", 4, None),
  ("Loring Park", 44.97086, -93.28477, "1382 Willow St", 4, "Renovated in 2021 and 2022. Pickleball has its own courts next to them"),
  ("Lyndale Farmstead Park", 44.93378, -93.29125, "3900 Bryant Ave S", 2, P),
  ("Lynnhurst Park", 44.91346, -93.29875, "1345 W Minnehaha Pkwy", 4, None),
  ("Martin Luther King Jr. Park", 44.92942, -93.27642, "4055 Nicollet Ave S", 2, "Next to InnerCity Tennis, which has indoor courts"),
  ("Minnehaha Creek Park, W 52nd St", 44.90828, -93.30580, "W 52nd St and W Minnehaha Pkwy", 4, None),
  ("Painter Park", 44.94199, -93.28783, "620 W 34th St", 1, "Rebuilt in 2024. Also lined for pickleball"),
  ("Pershing Field Park", 44.91493, -93.32490, "3523 W 48th St", 4, P),
  ("Waveland Triangle", 44.92413, -93.32585, "Drew Ave S, Linden Hills", 2, "Clay courts, open since 2021"),
 ], SOUTH: [
  ("Brackett Field Park", 44.95237, -93.21966, "2728 S 39th Ave", 2, None),
  ("Hiawatha School Park", 44.92672, -93.21054, "4305 E 42nd St", 2, None),
  ("Lake Hiawatha Park", 44.92479, -93.23412, "2701 E 44th St", 5, None),
  ("Longfellow Park", 44.94116, -93.21827, "3435 36th Ave S", 2, None),
  ("Matthews Park", 44.95872, -93.23270, "2318 29th Ave S", 2, P),
  ("McRae Park", 44.91933, -93.26199, "906 E 47th St", 2, "Cracked and patched on the April 2026 photo"),
  ("Minnehaha Creek Park, Bloomington Ave S", 44.91288, -93.25157, "Bloomington Ave S and E 50th St", 2, P),
  ("Pearl Park", 44.90509, -93.26973, "414 E Diamond Lake Rd", 2, P),
  ("Powderhorn Park", 44.94101, -93.25935, "3400 15th Ave S", 5, "This park closes at 10 pm"),
  ("Todd Park", 44.89923, -93.26313, "5600 Chicago Ave S", 2, "The courts looked worn on the April 2026 photo"),
 ]}
WALL = {"Longfellow Park", "McRae Park"}     # "Tennis practice wall available" on the park's own page
OFF = {"Lake Nokomis Park": "3 courts being rebuilt, fall 2026 to spring 2027; the 32nd Ave S clay courts aren't built yet",
  "Neiman Sports Complex": "1 court at Fort Snelling, outside the city limits", "Loring Green, Cedar Woods, Beach Club, The Towers, Loring ramp": "private",
  "University of Minnesota, Minnehaha Academy": "school courts, no public hours found"}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, where, n, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": where, "courts": n, "lit": 0, "reserve": 0, "walkon": 0}
        if name in WALL: r["backboard"] = True
        if note: r["note"] = note
        parks.append(r)
city = {"city": "Minneapolis", "state": "MN", "gov": "the Minneapolis Park and Recreation Board or the City of Minneapolis", "checked": "2026-12-26", "parks_word": "city parks", "indoor_miles": 13,
  "groups": list(ROWS), "locality": {a: "Minneapolis" for a in ROWS},
  "words": {"title": "Public tennis courts in Minneapolis: map, clay courts, how to reserve",
    "desc": "{courts} public tennis courts at {parks} parks in Minneapolis, MN: where they are, which are clay, how to reserve one and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks.", "sub": "To hold a court for one game, call the park's recreation center. Two of the courts are clay.",
    "indoor": "Outdoor courts can be under snow for months, so here are the closest indoor courts we know of that non-members can play on.", "indoor_head": "Indoor tennis centers nearby"},
  "book": {"url": RENT, "text": "Reserve a court for several dates", "phone": "612-230-6400", "more": [["2027 court fees (PDF)", FEES], ["Pickleball courts", PICKLE]]},
  "rules": [
    ["One game", "The park board says to call the recreation center directly to reserve a court for a single practice or game."],
    ["Several dates", "For two or more dates, apply for an athletic permit. In 2027 a permit costs $35 an hour for Minneapolis adults and $40 for adults from elsewhere."],
    ["Walking on", "The park board's tennis pages don't spell out rules for playing without a reservation. A group with a permit has the court to itself, so look for a sign or call first."],
    ["Lights", "The park board doesn't say which courts have lights, so this page doesn't either. Most of its parks are open 6 am to midnight."],
    ["Clay courts", "Waveland Triangle in Linden Hills has 2 clay courts. The park board called them the only free public clay courts in the Twin Cities when they opened in 2021."],
    ["Lake Nokomis", "The 3 courts across from the Nokomis community center are being rebuilt and should reopen in spring 2027, so they aren't counted here."]],
  "sources": [["The park board's park pages", SITE + "/parks-destinations/parks-lakes/"], ["its court rental page", RENT], ["its 2027 fees", FEES], ["its park amenities table", "https://www.arcgis.com/home/item.html?id=85017ccc529e420bb28900228f939009"]],
  "source_from": "the park board", "runs": "The park board",
  "source_note": "We counted the courts on aerial photos from April 2026. The count matches the park board's own table.",
  "labels": [["Downtown", 44.9778, -93.2650], ["Uptown", 44.9490, -93.2990], ["North Loop", 44.9890, -93.2780], ["Dinkytown", 44.9812, -93.2370], ["Longfellow", 44.9480, -93.2280], ["Linden Hills", 44.9290, -93.3150], ["Nokomis", 44.9080, -93.2430], ["Camden", 45.0400, -93.3050], ["Northeast", 45.0130, -93.2480]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); names = {r["name"].split(",")[0] for r in parks}
assert (courts, len(names), len(parks)) == (100, 38, 39), (courts, len(names), len(parks))
(HERE / "mn-minneapolis.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(names), "parks", len(parks), "rows", courts, "courts", {a: sum(x[4] for x in v) for a, v in ROWS.items()})
