"""Stockton public courts -> _build/cities/ca-stockton.json, which build_city_pages.py reads.
Parks and addresses: the City of Stockton's park list. Oak Park Tennis Center's prices and lights: its own website.
Courts were counted by us on aerial photos from September 13, 2025, because the city's own chart is from 2021. Pins are ours.
All read Dec 28, 2026. School and college courts, private clubs and neighborhood pool clubs are left out.
Run: python3 -I _build/cities/make_stockton.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.stocktonca.gov/"
LIST = C + "community/recreation/parks/park_locations___facilities.php"
RESERVE = C + "community/recreation/parks/reservations.php"
HOURS = C + "business_detail_T26_R505.php"
FACIL = C + "community/recreation/recreation_facilities.php"
GRUPE = C + "services/public_works/projects___studies/grupe_park_pickleball_courts.php"
CHART = C + "Documents/Community/Recreation/Parks/CityofStocktonParks.pdf"
CIP = C + "Documents/Government/Budget%20And%20Financial%20Reports/2026-31_Adopted_CIP_%20FINAL.pdf"
FEES = C + "government/budget___financial_reports/fee_schedule.php"
CENTER, SHOP = "https://oakparktenniscenter.com/", "https://oakparktenniscenter.com/pro-shop"
OPENED = "https://stocktonia.org/news/community/2026/10/28/stockton-pickleball-courts-fritz-grupe-park/"

PAY, TWO, ONE = "Tennis center with lights", "Parks with two or more courts", "Parks with one court"
LINES = "The city lists pickleball lines here, but we couldn't see any on the September 2025 photo"
# name, lat, lon, address, courts, courts with lights, tennis courts with pickleball lines, note, page, phone
ROWS = {
  PAY: [
    ("Oak Park Tennis Center", 37.98297, -121.2956, "3514 N Sutter St", 11, 10, 0, "The center lists ten lighted courts and one pro court. A court is $6 by day or $10 at night with lights, for up to 5 players and an hour and a half. That price page has no date, so call to check", CENTER, "209-547-1522"),
  ],
  TWO: [
    ("Louis Park", 37.95736, -121.34201, "3121 Monte Diablo Ave", 4, 0, 1, None, None, None),
    ("Atherton Park", 37.99566, -121.33377, "1978 Quail Lakes Dr", 2, 0, 2, None, None, None),
    ("Cortez Park", 38.02596, -121.30132, "817 Erie Dr", 2, 0, 0, None, None, None),
    ("Cruz Park", 38.01864, -121.31176, "110 Segovia Ln", 2, 0, 2, None, None, None),
    ("Equinoa Park", 38.03659, -121.27344, "9499 Glacier Point Dr", 2, 0, 0, None, None, None),
    ("Faklis Park", 38.04771, -121.37906, "5250 Cosumnes Dr", 2, 0, 0, None, None, None),
    ("Harrell Park", 37.92721, -121.28935, "2244 S Lincoln St", 2, 0, 1, "The city's 2026 building plan says the tennis lights here don't work", None, None),
    ("Laughlin Park", 38.04142, -121.35052, "2733 Estate Dr", 2, 0, 0, None, None, None),
    ("Loch Lomond Park", 38.02761, -121.31813, "8477 N El Dorado St", 2, 0, 0, None, None, None),
    ("Nelson Park", 37.98665, -121.35923, "3535 Brookview Dr", 2, 0, 0, LINES, None, None),
    ("Panella Park", 38.01169, -121.28219, "5758 Lorraine Ave", 2, 0, 2, None, None, None),
    ("Sandman Park", 38.02882, -121.34691, "8801 Don Ave", 2, 0, 0, "The city's 2021 chart marks the courts here as lighted, but we couldn't confirm the lights work. The third court now has lines for other sports", None, None),
    ("Sherwood Park", 38.00075, -121.30962, "100 W Robinhood Dr", 2, 0, 2, None, None, None),
    ("Sousa Park", 37.95841, -121.24923, "2829 Yellowstone Ave", 2, 0, 2, None, None, None),
    ("Swenson Park", 38.01111, -121.3404, "6803 Alexandria Pl", 2, 0, 1, "Near the Swenson golf course", None, None),
    ("Valverde Park", 38.02972, -121.28362, "2418 Arden Ln", 2, 0, 2, None, None, None),
    ("Van Buskirk Park", 37.91944, -121.29581, "734 Houston Ave", 2, 0, 0, "The city's 2026 building plan says the tennis lights here don't work. " + LINES, None, None),
    ("Victory Park", 37.95977, -121.31287, "1001 N Pershing Ave", 2, 0, 0, None, None, None),
  ],
  ONE: [
    ("Baxter Park", 38.04867, -121.34473, "10410 Muir Woods Ave", 1, 0, 0, None, None, None),
    ("Dentoni Park", 38.03575, -121.33122, "1430 Royal Oaks Dr", 1, 0, 0, "There used to be two. The second court now has lines for other sports", None, None),
    ("Iloilo Sister City Park", 38.05416, -121.38833, "5920 Scott Creek Dr", 1, 0, 0, None, None, None),
    ("Long Park", 37.90234, -121.29559, "4535 Woodchase Ln", 1, 0, 0, None, None, None),
    ("Parma Sister City Park", 38.03304, -121.26198, "9127 Chianti Cir", 1, 0, 0, None, None, None),
    ("Shropshire Park", 37.91517, -121.23882, "4120 Pock Ln", 1, 0, 0, None, None, None),
    ("Unity Park", 38.00994, -121.27518, "5525 Rayanna Dr", 1, 0, 0, None, None, None),
    ("Weston Park", 37.90742, -121.30513, "3603 EWS Woods Blvd", 1, 0, 0, "There used to be two. The city's 2021 chart marks the courts here as lighted, but we couldn't confirm the lights work", None, None),
  ],
}
parks = []
for group, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pickle, note, page, phone in rows:
        r = {"name": name, "area": group, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
             "reserve": 0, "walkon": 0}
        if lit:
            r["lights"] = True
        if note:
            r["note"] = note
        if pickle:
            r["pickleball"] = pickle
        if page:
            r["url"] = page
        if phone:
            r["phone"] = phone
        parks.append(r)

city = {
  "city": "Stockton", "state": "CA", "gov": "City of Stockton", "checked": "2026-12-28",
  "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "Stockton" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Stockton, California: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks in Stockton, California: where they are, how many courts each park has, and what Oak Park Tennis Center costs. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Stockton, California. For tennis under lights, go to Oak Park Tennis Center.",
    "sub": "Oak Park Tennis Center lists $6 a court by day and $10 at night, for up to 5 players and an hour and a half. We found no fee for the courts at the other 26 parks.",
  },
  "book": {
    "url": LIST, "text": "The city's park list",
    "more": [["Oak Park Tennis Center prices", SHOP]],
  },
  "rules": [
    ["Oak Park Tennis Center", "The city owns it and it's open to the public. A 10-play card is $45 and a 20-play card is $84. The ball machine is $15 an hour. The website doesn't give clear hours, so call first."],
    ["Park courts", "The city's 2026-27 fee list names no charge for these courts, and its reservations page is about picnic areas and doesn't mention tennis. For park questions the city gives 209-937-8206."],
    ["Hours", "City parks are open from one hour before sunrise to one hour after sunset."],
    ["Lights", "Oak Park is the only place where we could confirm lights for tennis. The city's 2026 building plan says the tennis lights at Harrell Park and Van Buskirk Park don't work. Repairs are penciled in for 2029, with no money set aside yet."],
    ["Pickleball", "The city lists pickleball lines on the tennis courts at eleven parks: Atherton, Cruz, Harrell, Louis, Nelson, Panella, Sherwood, Sousa, Swenson, Valverde and Van Buskirk."],
    ["No longer tennis", "Grupe Park's tennis courts were replaced with ten pickleball courts, which opened in October 2026. At Weberstown-E Park the old tennis slab is now two basketball courts, though the city's list still names tennis there."],
  ],
  "sources": [
    ["City of Stockton: park locations and facilities", LIST],
    ["City of Stockton: park reservations", RESERVE],
    ["City of Stockton: Swenson Park, with the hours for all parks", HOURS],
    ["City of Stockton: recreation facilities", FACIL],
    ["City of Stockton: Grupe Park pickleball courts", GRUPE],
    ["City of Stockton: parks chart, August 2021 (PDF)", CHART],
    ["City of Stockton: 2026-31 building plan (PDF)", CIP],
    ["City of Stockton: fee schedules", FEES],
    ["Oak Park Tennis Center: court prices", SHOP],
    ["Stocktonia: Grupe Park's pickleball courts open, October 28, 2026", OPENED],
  ],
  "source_from": "these public pages",
  "source_note": "The city's only list of court counts is from 2021, so we counted the courts ourselves on aerial photos from September 13, 2025, and looked for changes on satellite pictures through December 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Sandman Park: the city's 2021 chart says 3 courts; the September 2025 photo shows 2 for tennis.",
    "Dentoni Park and Weston Park: the chart says 2 each; the photo shows 1 for tennis at each.",
    "Loch Lomond Park: the chart says 1 court; the photo shows 2.",
    "Weberstown-E Park: the chart says 2 courts and the city's list names tennis; the photo shows two basketball courts.",
  ],
  "labels": [
    ["Downtown", 37.9540, -121.2850],
    ["Stockton Airport", 37.8944, -121.2427],
    ["Brookside", 37.9760, -121.3560],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Grupe Park": "Tennis courts replaced with ten pickleball courts in 2026",
    "Weberstown-E Park": "Two basketball courts on the old tennis slab on the September 2025 photo",
    "School and college courts": "Not on the city's park list",
    "Club, apartment and neighborhood pool courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (57, 27, 10), tot
(HERE / "ca-stockton.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ca-stockton.json", tot)
