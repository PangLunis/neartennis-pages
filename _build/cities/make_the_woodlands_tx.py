"""The Woodlands, Texas public courts -> _build/cities/tx-the-woodlands.json, which build_city_pages.py reads. One page for The Woodlands Township's parks, grouped by village.
Source of every row: the township's Tennis page and its June 2026 court guide (PDF), read Jan 1, 2027. Both say 80 courts at 27 parks.
Every park page was read for closures (none for tennis). Every place was checked by eye on Esri photos (Nov 2025; May Valley Jan 4, 2026). Trees hide part of Timarron, Grogan's Point and Shadowbend, so those counts rest on the guide's own photos. Pins are ours.
Lights: as the Tennis page says (26 of 27 parks).
Pickleball: the Tennis page counts two pickleball courts per tennis court at seven parks, so all their courts are marked. Alden Bridge has two on four tennis courts, and nothing says which, so that is a note, not a count. The park pages also name lines at Bear Branch and Forestgate, but the Tennis page and guide list none there: not used.
Addresses the township prints two ways: Creekwood 3383 / 3883 (3883 is nearer the courts), Lakeside W. / S. Alden Bridge, Timarron 550 / 200.
Re-check: the court guide each June; court fees each May.
Run: python3 -I _build/cities/make_the_woodlands_tx.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
TW = "https://www.thewoodlandsparks.com/"
TENNIS, DIRECTORY = TW + "Recreation/Tennis", TW + "Parks/Community-Parks/Parks-Directory/"
GUIDE = TW + "files/sharedassets/parks/v/1/documents/recreation/the-woodlands-township-court-numbers-2026.pdf"
FEES = TW + "files/sharedassets/parks/v/2/documents/parks-amp-pathways/township-order-020-09-5212026.pdf"

# name, lat, lon, address, courts, lit courts, courts with pickleball lines, the park's page, note
ROWS = {
  "Grogan's Mill": [
    ("Sawmill Park", 30.1348098, -95.4668021, "2200 Millpark Dr", 5, 5, 0, "Grogans-Mill-Parks/Sawmill-Park", None),
    ("Grogan's Point Park", 30.116102, -95.479561, "180 Grogan's Point Rd", 2, 2, 2, "Grogans-Mill-Parks/Grogans-Point-Park", None),
    ("Tamarac Park", 30.1532778, -95.4573507, "1300 N. Millbend Dr", 2, 2, 0, "Grogans-Mill-Parks/Tamarac-Park", None),
  ],
  "Cochran's Crossing": [
    ("Bear Branch Park", 30.1938904, -95.4898167, "5200 Research Forest Dr", 11, 11, 0, "Cochrans-Crossing-Parks/Bear-Branch-Park", "The most courts in the township"),
    ("Shadowbend Park", 30.1793414, -95.5059, "4995 Lake Woodlands Dr", 5, 5, 5, "Cochrans-Crossing-Parks/Shadowbend-Park", None),
    ("Capstone Park", 30.1947689, -95.5139318, "155 Capstone Cir", 2, 2, 0, "Cochrans-Crossing-Parks/Capstone-Park", "No restrooms"),
    ("Cattail Park", 30.1937933, -95.5265912, "9323 Cochran's Crossing Dr", 2, 2, 0, "Cochrans-Crossing-Parks/Cattail-Park", None),
    ("Copper Sage Park", 30.181291, -95.529514, "75 S. Golden Arrow Cir", 2, 2, 0, "Cochrans-Crossing-Parks/Copper-Sage-Park", "No restrooms, and no parking listed"),
    ("Mystic Forest Park", 30.203271, -95.507525, "10 E. Amberglow Cir", 2, 0, 0, "Cochrans-Crossing-Parks/Mystic-Forest-Park", "No lights and no restrooms"),
  ],
  "Panther Creek": [
    ("Ridgewood Park", 30.1663156, -95.4974436, "4192 Interfaith Way", 4, 4, 0, "Panther-Creek-Parks/Ridgewood-Park", None),
    ("Creekwood Park", 30.153526, -95.496999, "3883 S. Panther Creek Dr", 3, 3, 0, "Panther-Creek-Parks/Creekwood-Park", "Also has five courts just for pickleball"),
    ("Meadowlake Park", 30.1687807, -95.4853339, "9501 N. Panther Creek Dr", 2, 2, 2, "Panther-Creek-Parks/Meadowlake-Park", None),
  ],
  "Alden Bridge": [
    ("Alden Bridge Park", 30.2110039, -95.5154659, "7725 Alden Bridge Dr", 4, 4, 0, "Alden-Bridge-Parks/Alden-Bridge-Park", "Some of the tennis courts have pickleball lines"),
    ("Lakeside Park", 30.2031048, -95.5423086, "5001 S. Alden Bridge Dr", 4, 4, 0, "Alden-Bridge-Parks/Lakeside-Park", None),
    ("Sundance Park", 30.2107088, -95.5531817, "3700 W. Alden Bridge Dr", 2, 2, 2, "Alden-Bridge-Parks/Sundance-Park", None),
    ("Windvale Park", 30.221709, -95.505172, "7600 E. Windvale Cir", 2, 2, 0, "Alden-Bridge-Parks/Windvale-Park", "Also has six courts just for pickleball"),
  ],
  "Indian Springs": [
    ("Falconwing Park", 30.1737777, -95.5182398, "5610 Rush Haven Dr", 2, 2, 0, "Indian-Springs-Parks/Falconwing-Park", "Also has eight courts just for pickleball"),
    ("Forestgate Park", 30.1783992, -95.5440189, "7505 S. Forestgate Dr", 2, 2, 0, "Indian-Springs-Parks/Forestgate-Park", None),
  ],
  "Sterling Ridge": [
    ("Cranebrook Park", 30.1843031, -95.571834, "11800 Cranebrook Dr", 4, 4, 0, "Sterling-Ridge-Parks/Cranebrook-Park", None),
    ("May Valley Park", 30.176132, -95.590001, "11598 May Valley Cir", 2, 2, 2, "Sterling-Ridge-Parks/May-Valley-Park", None),
    ("Pepperdale Park", 30.1894723, -95.5779713, "17 N. Pentenwell Cir", 2, 2, 0, "Sterling-Ridge-Parks/Pepperdale-Park", "No restrooms, and no parking listed"),
    ("Terramont Park", 30.2019661, -95.5572284, "8500 Terramont Dr", 2, 2, 0, "Sterling-Ridge-Parks/Terramont-Park", None),
  ],
  "Creekside Park": [
    ("Wendtwoods Park", 30.140423, -95.557991, "8950 Creekside Green Dr", 4, 4, 0, "Creekside-Park-Parks/Wendtwoods-Park", None),
    ("Timarron Park", 30.154345, -95.55222, "550 N. Green Print Cir", 2, 2, 0, "Creekside-Park-Parks/Timarron-Park", None),
    ("Tupelo Park", 30.148604, -95.529909, "240 W. Tupelo Green Cir", 2, 2, 2, "Creekside-Park-Parks/Tupelo-Park", None),
  ],
  "College Park": [
    ("Avalon Park", 30.1817404, -95.4679928, "8585 Grogan's Mill Rd", 2, 2, 0, "College-Park-Parks/Avalon-Park", "No parking listed"),
    ("Harper's Landing Park", 30.2162032, -95.4479002, "2 Blair Bridge Dr", 2, 2, 2, "College-Park-Parks/Harpers-Landing-Park", None),
  ],
}
OFF = {
  "Schools": "Not on the township's tennis page, and no page found that says when anyone can walk on",
  "The Woodlands Country Club, The Woodlands Resort, apartments and homeowner associations": "Not township courts",
  "Shenandoah Park": "In the city of Shenandoah, outside the township",
  "Lone Star College": "A college's courts, not the township's",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pickle, page, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": DIRECTORY + page}
        if lit == courts: r["lights"] = True
        if pickle: r["pickleball"] = pickle
        if note: r["note"] = note
        parks.append(r)

city = {"city": "The Woodlands", "state": "TX", "gov": "The Woodlands Township", "runs": "The township", "checked": "2027-01-01", "parks_word": "parks",
  "groups": list(ROWS), "locality": {a: "The Woodlands" for a in ROWS},
  "words": {"title": "Public tennis courts in The Woodlands, Texas: map, lights and fees",
    "desc": "{courts} public tennis courts at {parks} parks in The Woodlands, Texas. Which have lights, which have pickleball lines, how to reserve and what it costs. Checked {date}.",
    "lead": "{courts} public courts at {parks} parks in The Woodlands. All have lights except the two at Mystic Forest.",
    "sub": "Walk on when a court is open, or reserve one. It's $10 or $12 an hour for residents and $24 for everyone else."},
  "book": {"url": TENNIS, "text": "See the township's tennis page", "phone": "281-210-3950", "more": [["Court guide (PDF)", GUIDE], ["Courts in Houston", "/tennis-courts/texas/houston/"]]},
  "rules": [
    ["Getting a court", "Open courts are first come, first served, and we found no charge for walking on. You have to give up the court if someone has reserved it, or if a township lesson or league needs it."],
    ["How to reserve", "Call 281-210-3950 or 281-516-7348. You can also reserve online, up to 24 hours before you play. By phone you can book further ahead. September to December opens on the second Monday in August, January to May on the second Monday in December, and June to August on the second Monday in April."],
    ["What it costs", "To reserve, residents pay $10 an hour. It's $12 on weekdays from 8 a.m. to 1 p.m. and from 5 to 8 in the evening. People who live outside The Woodlands pay $24 an hour at any time."],
    ["If you cancel", "Cancel at least 24 hours ahead and you get a credit for next time. With 10 days' notice you get your money back, minus $5."],
    ["Hours and lights", "Courts open at 7 a.m. and the lighted ones close at 11 at night. Mystic Forest has no lights, and its park closes at dusk."],
    ["Parking and restrooms", "Some neighborhood parks have no parking, and the township asks people not to park on the grass. Its pages don't list parking at Avalon, Copper Sage or Pepperdale. Capstone, Copper Sage, Mystic Forest and Pepperdale have no restrooms."],
    ["Addresses", "The township gives two different addresses for Creekwood, Lakeside and Timarron. Our map pins are on the courts, so use the Directions links."],
    ["Pickleball", "17 of the tennis courts, at seven parks, also have pickleball lines, and so do some at Alden Bridge. Bring your own net. Creekwood, Falconwing and Windvale have 19 courts just for pickleball, with nets. Those aren't in our count."],
    ["Not in our count", "This page covers the township's own parks. Courts at schools, clubs, hotels and apartments aren't here."]],
  "sources": [["Tennis page", TENNIS], ["June 2026 court guide", GUIDE], ["court fees", FEES]],
  "source_from": "The Woodlands Township",
  "source_note": "Court counts and lights come from the township's tennis page and its court guide. We checked every park on aerial photos from November 2025 and January 2026.",
  "labels": [["Grogan's Mill", 30.1440, -95.4720], ["Alden Bridge", 30.2165, -95.5290], ["Sterling Ridge", 30.1880, -95.5600], ["Creekside Park", 30.1440, -95.5430], ["College Park", 30.2095, -95.4760]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(r.get("pickleball", 0) for r in parks), sum(1 for r in parks if r.get("pickleball")))
assert got == (80, 27, 78, 26, 17, 7), got
(HERE / "tx-the-woodlands.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks")
