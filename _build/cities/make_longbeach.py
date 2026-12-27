"""Long Beach park courts -> _build/cities/ca-long-beach.json, which build_city_pages.py reads.
Addresses, lights and prices: the city's tennis page. Hours and prices of the two tennis centers: the city's page for each and the centers' own site. Walk-on rules and Somerset Park's tennis times: the city's court rules sheet (December 2023). Pickleball lines: the city's pickleball page.
Courts were counted by eye on aerial photos from April 2026. The city's page still names three parks where the photos show no tennis court any more (see left_off). Pins are ours. All read Dec 27, 2026.
School courts, homeowners' and condo courts, colleges, private clubs and courts outside the city limits are left out.
Run: python3 -I _build/cities/make_longbeach.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
TENNIS = "https://www.longbeach.gov/park/recreation-programs/sports-and-athletics/tennis-courts/"
PICKLE = "https://www.longbeach.gov/park/recreation-programs/sports-and-athletics/pickleball/"
RULES = "https://www.longbeach.gov/globalassets/park/media-library/documents/recreation-programs/pickelball/paddle-sports-court-rules-12-05-23"
SILV = "https://www.longbeach.gov/pw/projects/silverado-park-sports-courts-improvements-project/"
DIR = "https://www.longbeach.gov/park/park-and-facilities/directory/"
CENTERS, BOOK = "https://lbctennis.com/", "https://lbctennis.clubautomation.com/"

# name, lat, lon, address, courts, courts with lights, note, park page
ROWS = [
  ("Billie Jean King Tennis Center", 33.77937, -118.13863, "1040 Park Ave", 8, 8, "In Recreation Park. $10 to $15 an hour, no extra charge for lights", "billie-jean-king-tennis-center/"),
  ("Cherry Park", 33.83886, -118.16837, "1901 E 45th St", 2, 2, None, "cherry-park/"),
  ("College Estates Park", 33.77714, -118.09849, "808 Stevely Ave", 1, 0, "The city says it has no lights", "college-estates-park/"),
  ("Drake Park", 33.77955, -118.20162, "951 Maine Ave", 2, 2, None, "drake-park/"),
  ("El Dorado Tennis Center", 33.80840, -118.09664, "2800 N Studebaker Rd", 15, 15, "In El Dorado Park. $10 to $15 an hour, no extra charge for lights", "el-dorado-tennis-center/"),
  ("Houghton Park", 33.87047, -118.18351, "6301 Myrtle Ave", 2, 2, "The courts looked cracked in April 2026", "houghton-park/"),
  ("Los Cerritos Park", 33.82592, -118.19929, "3750 Del Mar Ave", 2, 2, None, "los-cerritos-park/"),
  ("Marina Vista Park", 33.76888, -118.12811, "Colorado St and Santiago Ave", 1, 0, "The city says it has no lights. 4 pickleball courts too", "marina-vista-park/"),
  ("Naples Tennis Courts", 33.75612, -118.12692, "Tivoli Dr, between Saint Irmo Way and 2nd St", 2, 0, "The city's page gives no price and doesn't mention lights. We saw light poles in April 2026", None),
  ("Ramona Park", 33.87360, -118.15392, "3301 E 65th St", 1, 1, None, "ramona-park/"),
  ("Scherer Park", 33.84450, -118.18688, "4600 Long Beach Blvd", 4, 4, None, "scherer-park/"),
  ("Silverado Park", 33.81427, -118.21310, "1545 W 31st St", 3, 3, "4 pickleball courts too. Work on the basketball courts was due to start in fall 2026", "silverado-park/"),
  ("Somerset Park", 33.83212, -118.17379, "1500 E Carson St", 2, 2, "Shared with pickleball, with set tennis times (see the rules)", "somerset-park/"),
]
PHONE = {"Billie Jean King Tennis Center": "562-438-8509", "El Dorado Tennis Center": "562-425-0553"}
LINES = {"Marina Vista Park": 1, "Somerset Park": 2}
parks = []
for name, lat, lon, address, courts, lit, note, page in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
    if note: r["note"] = note
    if page: r["url"] = DIR + page
    if name in PHONE: r["phone"] = PHONE[name]; r["book"] = BOOK
    if name in LINES: r["pickleball"] = LINES[name]
    parks.append(r)

city = {"city": "Long Beach", "state": "CA", "gov": "City of Long Beach", "checked": "2026-12-27", "parks_word": "city parks and tennis centers",
  "words": {"title": "Public tennis courts in Long Beach, CA: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks and tennis centers in Long Beach, California: where they are, which have lights, and what the two tennis centers cost. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and tennis centers.", "sub": "The city's two tennis centers have 23 lighted courts for $10 to $15 an hour, and you can reserve up to a week ahead. Park courts are first come, first served, and most have lights.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights"},
  "book": {"url": BOOK, "text": "Reserve at a tennis center", "more": [["The two tennis centers", CENTERS], ["City tennis page", TENNIS]]},
  "rules": [
    ["Park courts", "First come, first served, says the city's court rules sheet. When others are waiting, play is limited to one hour per court, per group. The city lists its park courts as free, but gives no price for the Naples courts."],
    ["Tennis centers", "El Dorado has 15 courts and Billie Jean King has 8. Both are open Monday to Friday 7 a.m. to 9:30 p.m., and Saturday and Sunday 7 a.m. to 8 p.m."],
    ["Tennis center prices", "$15 an hour Monday to Thursday from 4 p.m. and weekends until 1 p.m. $10 an hour Monday to Thursday before 4 p.m., all day Friday, and weekends from 1 p.m. There is no extra charge for lights."],
    ["Free hours at the centers", "From 2 to 4 p.m. on weekdays that aren't holidays, play is free for ages 17 and under with a student card, and for ages 65 and over with ID. El Dorado's page says Monday to Thursday only."],
    ["Somerset Park", "Pickleball shares the 2 courts. Tennis goes first Monday, Wednesday, Friday and Saturday 9 a.m. to 5 p.m., and Tuesday and Friday 5 to 8 p.m., except 7 to 8 p.m. when the city has a class. These times are from the city's December 2023 rules sheet."]],
  "sources": [["The city's tennis page", TENNIS], ["its pickleball page", PICKLE], ["its court rules sheet (PDF)", RULES], ["its Silverado Park project page", SILV], ["the tennis centers' own site", CENTERS]],
  "source_from": "the city and its tennis centers",
  "source_note": "We counted the courts on aerial photos from April 2026, so a court changed since then may differ. The city's tennis page also names DeForest, Heartwell and Veterans parks. We left them out because we saw no tennis court there.",
  "sources_differ": ["The city's tennis page says there are 69 tennis courts in the city; it gives no list that adds up to that number",
    "DeForest, Heartwell and Veterans parks: on the city's tennis list, but no tennis court on the April 2026 photos",
    "Ramona Park: its park page says two tennis courts; the photo shows one, beside a soccer court",
    "Marina Vista Park: the city's tennis page gives the corner Colorado and Santiago; its park page gives 5355 Eliot St",
    "Free play for youth and seniors: Billie Jean King's page says Monday to Friday, El Dorado's says Monday to Thursday"],
  "labels": [["Downtown", 33.7680, -118.1930], ["Belmont Shore", 33.7572, -118.1370], ["Bixby Knolls", 33.8356, -118.1767], ["North Long Beach", 33.8600, -118.1856], ["Long Beach Airport", 33.8156, -118.1534], ["Cal State Long Beach", 33.7818, -118.1152], ["Signal Hill", 33.8048, -118.1683]],
  "parks": parks, "schools": [], "left_off": {
    "DeForest Park": "8 pickleball courts and 2 small soccer courts on the April 2026 photo", "Heartwell Park": "only a bare slab and a basketball court on the photo",
    "Veterans Park": "8 pickleball courts and a volleyball court on the photo", "Whaley, Stearns and Wardlow parks": "volleyball and pickleball courts", "Bayshore Park": "basketball, pickleball and a roller rink",
    "Atlantic Plaza Park": "a tennis-size slab with no lines, net or posts"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (45, 13, 10), (courts, len(parks), lit)
(HERE / "ca-long-beach.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
