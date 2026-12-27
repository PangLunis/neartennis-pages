"""Scottsdale public courts -> _build/cities/az-scottsdale.json, which build_city_pages.py reads.
Which parks, court counts, rules, prices and closing notices: City of Scottsdale tennis pages and park pages, all read Dec 27, 2026.
Courts were counted, and nets and light poles looked for, by eye on aerial photos from October 2025. Pins are ours.
School courts, private clubs, resorts and homeowners' association courts are left out.
Run: python3 -I _build/cities/make_scottsdale.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.scottsdaleaz.gov/"
P = S + "parks/find-a-park/"
TENNIS, COST, DROPIN = S + "adult-sports/tennis", S + "adult-sports/tennis/cost-policies", S + "adult-sports/tennis/drop-in-schedule"
FEES = S + "docs/default-source/scottsdaleaz/park---recreation/find-a-park-maps/community-services-rates.pdf"
RANCH, INDIAN = "480-312-7774", "480-312-2740"

# name, lat, lon, address, courts (all have lights), note, page
ROWS = [
  ("Aztec Park", 33.61121, -111.86455, "13636 N 100th St", 2, None, "aztec-park"),
  ("Chesnutt Park", 33.50377, -111.89812, "4565 N Granite Reef Rd", 2, None, "chesnutt-park"),
  ("Comanche Park", 33.54761, -111.90001, "7639 Paseo del Norte", 2, None, "comanche-park"),
  ("Grayhawk Park", 33.67361, -111.91779, "20726 N 76th St", 2, None, "grayhawk-park"),
  ("Indian School Park & Tennis Center", 33.49952, -111.90719, "4289 N Hayden Rd", 13, "Call a day ahead to reserve", "indian-school-park-tennis-center"),
  ("Ironwood Park", 33.65502, -111.87954, "18650 N 94th St", 1, "May still be closed: the city's notice says it's being rebuilt, with work expected to last through late November 2026", "ironwood-park"),
  ("Mountain View Park", 33.57076, -111.89578, "8625 E Mountain View Rd", 2, None, "mountain-view-park"),
  ("Northsight Park", 33.61350, -111.89860, "8400 E Thunderbird Rd", 2, "May still be closed: the city's notice says the courts are being improved, with work due to finish in early December 2026", "northsight-park"),
  ("Paiute Park", 33.48332, -111.93933, "3210 N 66th St", 2, None, "paiute-park"),
  ("Rio Montaña Park", 33.58723, -111.79844, "11180 N 132nd St", 2, None, "rio-monta%C3%B1a-park"),
  ("Scottsdale Ranch Park & Tennis Center", 33.57540, -111.85740, "10400 E Via Linda", 18, "Call a day ahead to reserve", "scottsdale-ranch-park-tennis-center"),
  ("Sonoran Hills Park", 33.69540, -111.91243, "7625 E Williams Dr", 1, None, "sonoran-hills-park"),
  ("Thunderbird Park", 33.61199, -111.88305, "9170 E Thunderbird Rd", 2, "May still be closed: the city's notice says the courts are being rebuilt, with work expected to last through mid-November 2026", "thunderbird-park"),
]
CENTERS = {"Indian School Park & Tennis Center": INDIAN, "Scottsdale Ranch Park & Tennis Center": RANCH}
parks = []
for name, lat, lon, address, courts, note, page in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts, "reserve": 0,
         "walkon": 0 if name in CENTERS else courts, "url": P + page}
    if name in CENTERS: r["phone"] = CENTERS[name]
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Scottsdale", "state": "AZ", "gov": "City of Scottsdale", "checked": "2026-12-27", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Scottsdale, AZ: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks in Scottsdale, Arizona, all with lights: where they are, how to reserve, and what the two tennis centers cost. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks, all with lights.",
    "sub": "Two tennis centers have 31 of them, from $3 a person for residents and $5 for everyone else. The rest are first come, first served. Three parks had closing notices when we checked, marked below.",
    "lit_head": "Courts with lights"},
  "book": {"url": COST, "text": "How to reserve and what it costs", "phone": RANCH,
    "more": [["Drop-in doubles times", DROPIN], ["City tennis page", TENNIS]]},
  "rules": [
    ["Reserving at a tennis center", "Call Scottsdale Ranch Park at 480-312-7774 or Indian School Park at 480-312-2740. They take reservations one day ahead, from 9:30 a.m. A reservation is for 90 minutes and a time, not a particular court."],
    ["Prices at the tennis centers", "Until 6 p.m. it's $3 a person for Scottsdale residents and $5 for everyone else. From 6 to 9 p.m. it's $5 and $8. That covers an hour and a half. Ages 12 and under pay less."],
    ["Tennis center hours", "In winter, from the Monday after Thanksgiving until the day before Presidents' Day: weekdays 9 a.m. to 9 p.m., weekends 9 a.m. to 7 p.m. In fall and spring they open at 7:30 a.m. In summer they're open mornings from 6:30 to 10:30, and on weekdays again from 5:30 to 9 p.m."],
    ["Drop-in doubles", "Both centers run drop-in doubles on some weekdays, with no partner needed, for $4 a person. Indian School asks you to register first, which is free. Call to check the day's times."],
    ["Neighborhood parks", "Courts at the other parks are first come, first served, from sunrise until 10:30 p.m. When the courts are full and someone is waiting, play is limited to one hour."],
    ["Closing notices", "On December 27, 2026 the city's pages still said the courts at Ironwood, Northsight and Thunderbird parks were closed for work that was due to finish by early December. We couldn't confirm that they're open again, so check with the city before you go."],
    ["Lights", "The city says its neighborhood courts are lit after sundown. We saw light poles at every park on aerial photos."]],
  "sources": [["The city's tennis page", TENNIS], ["its reservation and price page", COST], ["its drop-in schedule", DROPIN], ["its rate list from July 1, 2026", FEES], ["its park pages", S + "parks/find-a-park"]],
  "source_note": "We counted the courts on aerial photos from October 2025, so a court changed since then may differ.",
  "sources_differ": ["Paiute Park: its own page shows only basketball; the city's tennis page lists 2 courts and the photo shows 2 with nets",
    "Paiute Park: 3210 N 66th St on its park page, 6535 E Osborn Rd on the tennis page",
    "Sonoran Hills Park: Williams Drive on its park page and map, Williams Road on the tennis page",
    "Ironwood, Northsight and Thunderbird: the tennis page's table says open, the notices say closed"],
  "labels": [["Paradise Valley", 33.53243, -111.95051], ["McCormick Ranch", 33.55254, -111.90209], ["Scottsdale Airport", 33.62212, -111.91258], ["WestWorld", 33.63385, -111.87568], ["DC Ranch", 33.66943, -111.86655], ["Pinnacle Peak", 33.73163, -111.86466]],
  "parks": parks, "schools": [],
  "left_off": {"Two courts just east of Sonoran Hills Park (33.69661, -111.91098)": "outside the park on the city's own map; owner not confirmed",
    "High school courts": "no page from the owner says the public can play", "Clubs, resorts and homeowners' association courts": "not public",
    "Two small courts at Scottsdale Ranch Park": "junior size, not counted"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (51, 13, 13), (courts, len(parks), lit)
assert sum(r["courts"] for r in parks if r["name"] in CENTERS) == 31
(HERE / "az-scottsdale.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
