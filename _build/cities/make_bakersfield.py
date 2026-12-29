"""Bakersfield public courts -> _build/cities/ca-bakersfield.json, which build_city_pages.py reads.
Places, addresses, fees and hours: the City of Bakersfield's 2026 park amenities chart, park address list, parks page, proposed 2025-26 fee list
and parks plan, and the North of the River Recreation and Park District's own park pages. The city doesn't post court counts or lights park by park,
so counts and lamps come from aerial photos dated January 31, 2026. Wilson Park was rebuilt after that photo: its count is the city's announced plan (KBAK, February 2026).
Pins are ours. All read Dec 29, 2026.
School, club, apartment and mobile-home community courts are left out.
Run: python3 -I _build/cities/make_bakersfield.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.bakersfieldcity.us/"
API = "https://content.civicplus.com/api/assets/ca-bakersfield/"
PARKS = C + "parks-facilities"
CHART = C + "asset/3b19aacd-76a1-46c9-85d9-0e59b9d95e79"
ADDR = C + "asset/c8dc7089-f48d-403d-9270-f0be7b9f83f3"
FEES = API + "8c9a8e76-09e9-42c1-8e1a-7244438b276c?cache=1800"
PLAN = API + "fc263e0a-13ee-48a2-948b-89157d1630ab?cache=1800"
N = "https://www.norfun.org/"

LIT, DAY, NOR = "City parks with lights", "Other city parks", "North of the River district parks"
# name, lat, lon, address, courts, courts with lights, note, page
ROWS = {
  LIT: [
    ("Beale Park", 35.3615966, -119.0250839, "500 Oleander Ave", 1, 1, "Six pickleball courts beside it", None),
    ("Campus Park South", 35.3147668, -119.099169, "8800 District Blvd", 1, 1, "Three pickleball courts beside it", None),
    ("Centennial Park", 35.360808, -119.052892, "400 Montclair St", 2, 2, "New LED lights since 2025: push a button to turn them on", None),
    ("Dr. Martin Luther King Jr. Park", 35.366414, -118.9912284, "1000 S Owens St", 2, 2, "One of the two nets was missing on a January 2026 aerial photo", None),
    ("Haggin Oaks Park", 35.3321616, -119.1041116, "9200 McInnes Blvd", 1, 1, "Three pickleball courts beside it", None),
    ("Jastro Park", 35.373723, -119.0354235, "2900 Truxtun Ave", 1, 1, "Redone in 2024, with twelve pickleball courts beside it", None),
    ("Siemon Park", 35.4010315, -118.9571816, "3300 Redlands Dr", 4, 4, None, None),
    ("Silver Creek Park", 35.3028267, -119.0809957, "7011 Harris Rd", 2, 2, None, None),
    ("Wayside Park", 35.3408132, -119.0154065, "1200 Ming Ave", 2, 2, "Badly cracked and without nets on a January 2026 aerial photo", None),
  ],
  DAY: [
    ("Belcourt Park", 35.3192998, -119.1368246, "3801 Windermere St", 2, 0, None, None),
    ("City in the Hills Park", 35.4037, -118.89145, "10000 City Hills Dr", 2, 0, None, None),
    ("Wilson Park", 35.3326007, -119.0288183, "2400 Wilson Rd", 1, 0, "Rebuilt in 2026. The city planned one tennis court and two pickleball courts here. We couldn't confirm that they're open yet, or that they have lights", None),
  ],
  NOR: [
    ("Fruitvale Norris Park", 35.4181, -119.07356, "6221 Norris Rd", 2, 2, "Just outside the city limits", N + "fruitvale-norris-park"),
    ("Madison Grove Park", 35.4200714, -119.1163527, "10115 Norris Rd", 2, 2, None, N + "madison-grove-park"),
    ("North Rosedale Park", 35.39334, -119.12839, "3635 Jewetta Ave", 1, 1, "No net on a January 2026 aerial photo", N + "north-rosedale-park"),
    ("Silver Oak Park", 35.37353, -119.17821, "15855 Opus One Dr", 2, 2, "Just outside the city limits", N + "silver-oak-park"),
    ("Stockdale River Ranch Community Park", 35.35067, -119.18398, None, 1, 1, "Off South Heath Road, south of Stockdale Highway. Four pickleball courts beside it", N + "stockdale-river-ranch-community-park"),
    ("Westdale Park", 35.3695655, -119.1607016, "15200 Westdale Dr", 2, 2, None, N + "westdale-park"),
  ],
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, note, page in rows:
        r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "area": area}
        if note:
            r["note"] = note
        if page:
            r["url"] = page
        if lit:
            r["lights"] = True
        parks.append(r)

city = {
  "city": "Bakersfield", "state": "CA", "gov": "City of Bakersfield", "checked": "2026-12-29",
  "parks_word": "parks", "indoor_miles": 11,
  "groups": list(ROWS), "locality": {g: "Bakersfield" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Bakersfield, California: map and lights",
    "desc": "{courts} public tennis courts at {parks} parks in and around Bakersfield, California: which have lights, park hours and what the city charges. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in and around Bakersfield, California. Fifteen of those parks have lights.",
    "sub": "We found no hourly price and no booking rule for tennis on the city's pages, only a day fee for tournaments.",
  },
  "book": {
    "url": PARKS, "text": "City parks and rental information", "phone": "661-326-3866",
    "more": [["North of the River park hours", N + "nor-park-hours"]],
  },
  "rules": [
    ["Turning up to play", "The city's parks page doesn't mention booking a tennis court. When Jastro Park's new courts opened in June 2024, KBAK reported that people could use them without a reservation."],
    ["Price", "The city's proposed 2025-26 fee list has tennis courts only under tournaments, at $62 a day. The $15 an hour in the city's pickleball guide is for pickleball."],
    ["Renting a park", "The city takes park reservations in person, up to 120 days ahead and no later than 1 p.m. two business days before."],
    ["Hours", "The city's pickleball guide gives park hours of 5 a.m. to 10 p.m. North of the River parks are open 6 a.m. to 10 p.m. every day."],
    ["Lights", "The city and the district don't list lights park by park. We marked the parks where an aerial photo from January 31, 2026 shows lamps at the courts, so we can't say whether they all work. At Belcourt and City in the Hills we saw no lamps."],
    ["Where the lists differ", "The city's 2026 amenities chart also marks tennis at Bridle Creek Park, but the January 2026 photo shows no court there, so we left it out. The city's parks plan counts 25 tennis courts. We count 21 in its parks."],
  ],
  "sources": [
    ["City of Bakersfield: parks and facilities", PARKS],
    ["City of Bakersfield: park amenities chart, 2026 (PDF)", CHART],
    ["City of Bakersfield: park addresses (PDF)", ADDR],
    ["City of Bakersfield: proposed fee list 2025-26 (PDF)", FEES],
    ["City of Bakersfield: Recreation and Parks Master Plan (PDF)", PLAN],
    ["North of the River Recreation and Park District: park hours", N + "nor-park-hours"],
    ["KBAK: Centennial Park's courts reopen, July 2025", "https://bakersfieldnow.com/news/local/tennis-courts-at-centennial-park-reopen-after-major-upgrades-led-lighjts-measure-n-fund-project-bakersfield-california"],
    ["KBAK: Jastro Park's new courts, June 2024", "https://bakersfieldnow.com/news/local/bakersfield-welcomes-newly-renovated-pickleball-tennis-courts-to-jastro-park"],
    ["KBAK: new courts planned for Wilson Park, February 2026", "https://bakersfieldnow.com/news/local/new-pickleball-tennis-and-basketball-courts-planned-for-wilson-park-public-safety-vital-services-measure-bakersfield-kern-county-california"],
  ],
  "source_from": "these public pages",
  "source_note": "We compared the counts with aerial photos from January 31, 2026, and with satellite pictures through December 2026. Contains modified Copernicus Sentinel data 2026.",
  "labels": [
    ["Downtown", 35.385, -119.006],
    ["Rosedale", 35.406, -119.158],
    ["Oildale", 35.4200, -119.0200],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Bridle Creek Park": "The city's chart marks tennis, but aerial photos from January 2026 and satellite pictures through December 2026 show no court",
    "Greenacres Community Center": "Its tennis courts are now eight pickleball courts",
    "Jefferson Park": "Basketball only, and no tennis mark on the city's chart",
    "Bakersfield Sports Village": "The city's plan has tennis courts here later; none seen yet",
    "Kern County parks": "No tennis court seen from the air at the county parks in and near the city",
    "Club, apartment, school and mobile-home community courts": "Private, or not on the city's or the district's lists",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (31, 18, 26), tot
assert sum(1 for r in parks if r["lit"]) == 15
assert sum(r["courts"] for r in parks if r["area"] != NOR) == 21
(HERE / "ca-bakersfield.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ca-bakersfield.json", tot)
