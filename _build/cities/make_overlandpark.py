"""Overland Park public courts -> _build/cities/ks-overland-park.json, which build_city_pages.py reads.
Parks, rules, fees, hours and lights: the City of Overland Park's tennis court page and its page for each park.
Courts and pickleball lines were counted by eye on aerial photos from January 10, 2026. Pins are ours. All read Dec 28, 2026.
School courts, county parks and private courts are left out.
Run: python3 -I _build/cities/make_overlandpark.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
CITY = "https://www.opkansas.gov/"
TENNIS = CITY + "tennis-courts"

# name, page, lat, lon, address, courts, lit, can be reserved, courts with pickleball lines, note
ROWS = [
  ("Indian Creek Recreation Center", "indian-creek-recreation-center", 38.94168, -94.67219, "10308 Marty St", 8, 1, 1, 0, "Reserve a court or walk on when one is free"),
  ("Switzer Park", "switzer-park", 38.88322, -94.71111, None, 3, 1, 1, 0, "The courts are on the south side of W 135th Street. Reserve a court or walk on when one is free. Pickleball has its own courts beside these"),
  ("Roe Park", "roe-park", 38.94066, -94.64046, "10400 Roe Ave", 2, 1, 0, 0, None),
  ("Antioch Acres Park", "antioch-acres-park", 38.99645, -94.6806, "8202 W 74th St", 2, 0, 0, 0, "Pickleball has its own courts here"),
  ("Bluejacket Park", "bluejacket-park", 38.947, -94.71665, "10101 Bond St", 2, 0, 0, 0, None),
  ("Brookridge Park", "brookridge-park", 38.94589, -94.67808, "10100 Lowell Ave", 2, 0, 0, 0, None),
  ("Hickory Hills Park", "hickory-hills-park", 39.031, -94.68305, "8420 W 54th Terrace", 2, 0, 0, 0, None),
  ("Indian Valley Park", "indian-valley-park", 38.9179, -94.70024, "11606 Knox St", 2, 0, 0, 2, None),
  ("Kensington Park", "kensington-park", 38.9041, -94.69438, "9543 W 123rd St", 2, 0, 0, 2, None),
  ("North Park", "north-park", 39.02878, -94.67369, "7650 W 55th Terrace", 1, 0, 0, 0, None),
  ("Strang Park", "strang-park", 38.96852, -94.69987, "9879 W 88th Terrace", 2, 0, 0, 0, None),
  ("Young's Park", "youngs-park", 38.98772, -94.68326, "7701 Antioch Rd", 2, 0, 0, 0, "Pickleball has its own courts here"),
]
parks = []
for name, slug, lat, lon, address, courts, lit, res, pickle, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lit else 0,
         "reserve": 0, "walkon": 0 if res else courts, "url": CITY + slug}
    if res: r["phone"] = "913-895-6390"
    if pickle: r["pickleball"] = pickle
    if note: r["note"] = note
    parks.append(r)

city = {
  "city": "Overland Park", "state": "KS", "gov": "City of Overland Park", "checked": "2026-12-28",
  "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in Overland Park, Kansas: map, lights and fees",
    "desc": "{courts} public tennis courts at {parks} parks in Overland Park, Kansas: where they are, which have lights, and the two parks where you can reserve a court. Checked {date}.",
    "sub": "Open play is free. At Indian Creek Recreation Center and Switzer Park you can also reserve a court for $8 an hour, plus a $10 permit fee.",
    "day_head": "Courts without listed lights",
    "indoor_head": "Indoor clubs nearby",
    "indoor": "Clubs where non-members can play in some way. At the two in Overland Park that means certain classes or leagues. At Woodside, in Westwood, you come as a member's guest.",
  },
  "indoor_miles": 12,
  "book": {"url": TENNIS, "text": "City's tennis court page", "phone": "913-895-6390"},
  "rules": [
    ["Open play", "The city's courts are first come, first served during park hours, and the city charges no fee for open play."],
    ["Reserving", "Courts at Indian Creek Recreation Center and Switzer Park can be reserved for $8 per hour per court. There is also a $10 permit fee. Call 913-895-6390."],
    ["Hours", "The city gives 5 a.m. to 10 p.m. as the hours for all 12 parks."],
    ["Lights", "The city says the lights at Indian Creek Recreation Center, Roe Park and Switzer Park are on from 5 a.m. to sunrise and from sunset to 10 p.m."],
    ["New courts at Switzer Park", "The city says new tennis and basketball courts are on their way there and expects to finish in 2026. Its page doesn't say how many. We counted the three courts seen from the air in January 2026."],
    ["Pickleball", "The tennis courts at Indian Valley and Kensington parks have pickleball lines. Antioch Acres, Maple Hills, Switzer and Young's parks have separate pickleball courts."],
  ],
  "sources": [
    ["City of Overland Park: tennis courts", TENNIS],
    ["City of Overland Park: pickleball courts", CITY + "pickleball-courts"],
    ["City of Overland Park: park improvement projects", CITY + "park-improvement-projects"],
  ],
  "source_note": "Hours and lights come from the city's page for each park. We counted the courts, and the ones with pickleball lines, on aerial photos from January 2026.",
  "labels": [["Prairiefire", 38.8819, -94.65209], ["Stanley", 38.85464, -94.66816], ["Arboretum", 38.7946, -94.69098]],
  "parks": parks, "schools": [],
  "left_off": {
    "Antioch Park": "A county park in Merriam, outside the city",
    "Maple Hills Park": "Pickleball only",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (30, 12, 13), tot
(HERE / "ks-overland-park.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ks-overland-park.json", tot)
