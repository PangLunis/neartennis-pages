"""Plano public courts -> _build/cities/tx-plano.json, which build_city_pages.py reads.
Which courts are public, and their lights: the City of Plano's tennis page. High Point's hours, prices and booking rules: its own site. School addresses: the federal school list (NCES, 2024-25).
Courts were counted by eye on aerial photos from October 2025. Pins are ours. All read Dec 27, 2026.
Other school courts, neighborhood pools' courts and private clubs are left out.
Run: python3 -I _build/cities/make_plano.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
CITY = "https://www.plano.gov/pickleball-tennis-courts"
HP, FAC = "https://highpointtennis.com/", "https://highpointtennis.com/facility-information/"
BOOK = "https://anc.apm.activecommunities.com/planoparksandrec/reservation/landing"
PB = "The city says 8 pickleball courts are marked here too"

# name, lat, lon, address, tennis courts with pickleball lines, note
SCHOOLS = [
  ("Hendrick Middle School", 33.07811, -96.72321, "7400 Red River Dr", 0, "Worn surface on the October 2025 photo"),
  ("Jasper High School", 33.06846, -96.78270, "6800 Archgate Dr", 0, None),
  ("Otto Middle School", 33.00619, -96.64882, "504 N Star Rd", 4, PB),
  ("Rice Middle School", 33.09416, -96.75909, "8500 Gifford Dr", 4, PB),
  ("Robinson Middle School", 33.06543, -96.78095, "6701 Preston Meadow Dr", 4, PB),
  ("Shepton High School", 33.01807, -96.81093, "5505 W Plano Pkwy", 0, None),
  ("Williams High School", 33.02379, -96.68781, "1717 17th St", 0, None),
]
parks = [{"name": "High Point Tennis Center", "lat": 33.05839, "lon": -96.70056, "address": "421 W Spring Creek Pkwy", "courts": 21, "lit": 21, "reserve": 21, "walkon": 0,
  "url": HP, "book": BOOK, "phone": "972-941-7170", "surface": "Hard", "note": "$4 a player for Plano residents and $5.50 for everyone else, plus tax, for 90 minutes. Also has 8 pickleball courts, and lines for 8 more on other courts"}]
for name, lat, lon, address, pb, note in SCHOOLS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": 4, "lit": 0, "reserve": 0, "walkon": 0}
    if pb: r["pickleball"] = pb
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Plano", "state": "TX", "gov": "City of Plano", "checked": "2026-12-27", "parks_word": "places",
  "words": {"title": "Public tennis courts in Plano, TX: map, lights, prices and school courts",
    "desc": "{courts} public tennis courts at {parks} places in Plano, Texas: the lighted center you can reserve, the school courts open after hours, and what it costs. Checked {date}.",
    "lead": "{courts} public outdoor courts at one tennis center and seven schools.",
    "sub": "High Point Tennis Center has 21 lighted courts you reserve for 90 minutes. The school courts are free after school hours.",
    "lit_head": "Tennis center with lights", "day_head": "School courts open after school hours",
    "indoor_head": "Indoor club nearby", "indoor": "This one takes players who aren't members."},
  "book": {"url": BOOK, "text": "Reserve at High Point", "phone": "972-941-7170", "more": [["High Point's court rules and fees", FAC], ["the city's tennis page", CITY]]},
  "rules": [
    ["Reserving at High Point", "Reserve up to two days ahead for 90 minutes, online, by phone or at the pro shop. Everyone playing needs a Plano Parks & Recreation account and checks in at the pro shop. A court is released if nobody claims it within 15 minutes."],
    ["Prices at High Point", "Each player pays the court fee: $4 plus tax for Plano residents, $5.50 plus tax for everyone else. A year's pass is $150 for a resident or $230 for a non-resident, plus tax. For a family it's $345 or $480."],
    ["Hours at High Point", "Opens at 9 a.m. from October to March and 7:30 a.m. from April to September. Closes at 10 p.m. Monday to Thursday, 9 p.m. Friday and Saturday, and 8 p.m. Sunday. Closed New Year's Day, Thanksgiving Day and Christmas Day."],
    ["School courts", "The city says these courts are free and open to the public after school hours, when the school district isn't using them. Follow the rules posted at the courts."],
    ["Lights", "The city says all of High Point's courts have lights. It doesn't mention lights at the school courts, so don't count on them after dark."]],
  "sources": [["The city's tennis and pickleball page", CITY], ["High Point Tennis Center", FAC]],
  "source_from": "the city and its tennis center",
  "source_note": "We counted the courts on aerial photos from October 2025, so a court changed since then may differ. The city's page also names Haggard Middle School, but its courts were gone on those photos, so it isn't counted.",
  "sources_differ": ["Haggard Middle School: on the city's list; 2 courts on an older federal photo, none on the October 20, 2025 photo, with building work beside it"],
  "labels": [["Downtown Plano", 33.0208, -96.7009], ["Legacy West", 33.0811, -96.8262], ["Arbor Hills", 33.0486, -96.8520], ["Willow Bend", 33.0313, -96.8321], ["Collin Creek", 33.0140, -96.7130]],
  "parks": parks, "schools": [],
  "left_off": {"Haggard Middle School": "its courts are gone on the October 2025 photo", "Plano Senior High School, Plano East Senior High School": "not on the city's public list, and the courts are gone on the October 2025 photos",
    "Plano West Senior High School; Armstrong, Bowman, Carpenter, Fowler, Renner, Schimelpfenig, Vines and Wilson school courts": "not on the city's list of school courts the public may use"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (49, 8, 1), (courts, len(parks), lit)
(HERE / "tx-plano.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights")
