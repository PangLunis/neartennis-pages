"""Eagan (Minnesota) public courts -> _build/cities/mn-eagan.json, which build_city_pages.py reads.
Parks and closures: the city's park list and parks projects pages. Court counts: aerial photos from April 2026.
All read Dec 30-31, 2026. Pins are ours.
Northview Park's 11 courts are left out of the count while they are rebuilt. School, townhome and backyard courts are left out too.
Run: python3 -I _build/cities/make_eagan.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://cityofeagan.com/"
PARKS = C + "parkslist"
WORK = C + "parkprojects"
FIELDS = C + "sports-fields-court"
RULES = C + "softball-rules"
ADULT = C + "adultsports"

# name, lat, lon, address, zip, courts, courts with lights, note, page, extra
ROWS = [
  ("Rahn Park", 44.7957379, -93.2122578, "4425 Sandstone Dr", "55122", 2, 2, "Rebuilt in 2021, next to nine pickleball courts", PARKS, {}),
  ("Bur Oaks Park", 44.8393599, -93.1148286, "3421 Rolling Hills Dr", "55121", 2, 0, "Resurfaced in 2024", PARKS, {}),
  ("Pilot Knob Park", 44.8446924, -93.1718178, "1475 Towerview Rd", "55121", 2, 0, None, PARKS, {}),
  ("Oak Chase Park", 44.7969982, -93.1536018, "4400 Oak Chase Rd", "55123", 2, 0, None, PARKS, {}),
  ("Evergreen Park", 44.7985494, -93.1713198, "4359 Lodgepole Dr", "55122", 2, 0, None, PARKS, {}),
  ("Woodhaven Park", 44.8155136, -93.202983, "1950 Gold Trl", "55122", 2, 0, None, PARKS, {}),
  ("Ridgecliff Park", 44.7848797, -93.1904339, "1750 Covington Ln", "55122", 2, 0, None, PARKS, {}),
  ("Sky Hill Park", 44.8275582, -93.1924222, "3590 Blue Cross Rd", "55122", 1, 0, "Rebuilt for spring 2026, with four pickleball courts and basketball beside it", PARKS, {}),
  ("Lexington Park", 44.8521018, -93.1421066, "1036 McKee St", "55121", 1, 0, None, PARKS, {}),
  ("Highview Park", 44.8519293, -93.1696699, "1435 Skyline Dr", "55121", 1, 0, "Shares its pavement with a basketball hoop", PARKS, {}),
  ("Country Home Park", 44.8531006, -93.1643402, "839 Beam Ln", "55121", 1, 0, "The surface looked cracked in an April 2026 photo", PARKS, {}),
]
parks = []
for name, lat, lon, address, z, courts, lit, note, page, extra in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": page}
    if lit: r["lights"] = True
    if note: r["note"] = note
    parks.append({**r, **extra})

city = {
  "city": "Eagan", "state": "MN", "gov": "the City of Eagan", "checked": "2026-12-31", "parks_word": "city parks",
  "words": {
    "title": "Public tennis courts in Eagan, Minnesota: map, lights and what's closed",
    "desc": "{courts} public tennis courts at {parks} city parks in Eagan, Minnesota: where they are, which have lights, the Northview Park closure, and indoor courts nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Eagan, Minnesota. The two at Rahn Park have lights.",
    "sub": "The 11 courts at Northview Park, the city's biggest group, closed in May 2026 to be rebuilt. We don't count them until they're open again.",
    "lit_head": "Courts with lights",
    "day_head": "Daytime courts",
    "indoor_head": "Indoor tennis near Eagan",
    "indoor": "We don't know of an indoor club in Eagan that rents courts to everyone. These are the closest we know of.",
  },
  "indoor_miles": 12.5,
  "book": {
    "url": PARKS, "text": "The city's list of parks", "phone": "651-675-5500",
    "more": [["Northview Park court project", WORK], ["Field and court permits for groups", FIELDS]],
  },
  "rules": [
    ["Northview Park", "All 11 courts at 980 Northview Park Rd closed on May 4, 2026. The city's page gave fall 2026 as the estimated finish. At the end of December we found nothing that says they're open again, so call 651-675-5500 before you go."],
    ["Where to play meanwhile", "While Northview is closed, the city suggests Sky Hill, Bur Oaks, Oak Chase, Rahn and Highview parks."],
    ["What it costs", "We found no fee to walk on and play, and no way to reserve a single court online."],
    ["Hours and lights", "All Eagan parks close at 11 p.m. We found no posted hours for the lights at Rahn Park."],
    ["Groups and teams", "The city handles permits for tennis courts through its Sports Fields and Courts page."],
    ["Pickleball", "Rahn Park has nine pickleball courts, Quarry Park has eight and Sky Hill Park has four. The city lists pickleball at Bridgeview Park too."],
    ["School courts", "Black Hawk Middle School has five courts. We found nothing that says when the public can use them, so we don't count them."],
    ["Questions", "Call Eagan Parks and Recreation at 651-675-5500."],
  ],
  "sources": [
    ["City of Eagan: list of parks", PARKS],
    ["City of Eagan: parks projects", WORK],
    ["City of Eagan: sports fields and courts", FIELDS],
    ["City of Eagan: adult sports and pickleball", ADULT],
    ["City of Eagan: park closing time, on the softball rules page", RULES],
  ],
  "source_note": "We checked every court count on aerial photos from April 2026.",
  "sources_differ": [
    "City park list gives no court counts except Northview (11); Sky Hill had 2 tennis courts before the 2025-26 rebuild and has 1 now",
    "Northview: estimated completion fall 2026 on the city page last updated Sept 29, 2026; satellite pictures to Dec 11, 2026 show plain pavement and bare soil around it",
  ],
  "labels": [
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Northview Park": "11 courts, closed since May 4, 2026 for a rebuild; put back when the city reopens them (maybe spring 2027)",
    "Black Hawk Middle School": "5 courts, no word on public hours",
    "Former Metcalf school courts": "5 courts, no nets in April 2026",
    "Townhome and backyard courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (18, 11, 2), tot
(HERE / "mn-eagan.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("mn-eagan.json", tot)
