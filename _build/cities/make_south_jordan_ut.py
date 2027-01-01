"""South Jordan, Utah public courts -> _build/cities/ut-south-jordan.json, which build_city_pages.py reads.
Parks, addresses and counts: the city's 2025 parks master plan, Table 2.1 (City Park 6, Jordan Ridge Park 2, Stonehaven Park 1).
Same counts on aerial photos from March to May 2025. Satellite pictures from December 2026 show City Park and Jordan Ridge unchanged; Stonehaven's one court is too small to judge on them.
Lights: City Park only, from the photos (four-lamp poles between all the courts). The city's pages don't say which courts are lit.
Reserving: the city's tennis page ("select courts", 10 days ahead, 2 hours a day). It doesn't name the courts. The booking site's robots file turns Claude away, so it isn't read or linked.
Daybreak: the HOA's own page says its courts are for residents and their guests only.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_south_jordan_ut.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.sjc.utah.gov/"
TENNIS = S + "515/Tennis"
LESSONS = S + "630/Binh-Penny-Tennis-Academy"
PARKS = S + "224/Parks-Trails"
PLAN = S + "DocumentCenter/View/8372/2025-Parks-Open-Space-Recreation-and-Trails-Master-Plan-Update"
HOA = "https://www.mydaybreak.com/places___spaces/sport_courts"
FEES = "https://auxiliaryservices.jordandistrict.org/wp-content/uploads/sites/25/Outside-Facility-and-Grass-Field-Fee-Schedule.pdf"

# name, lat, lon, address, zip, courts, lit, page, note
ROWS = [
  ("South Jordan City Park", 40.55243, -111.94133, "10866 S Redwood Rd", "84095", 6, 6, TENNIS, "Lessons and league matches use some of the courts. No pickleball lines"),
  ("Jordan Ridge Park", 40.57883, -111.95264, "9500 S 2500 W", "84095", 2, 0, PARKS, "Trees shade the east court for part of the day. No pickleball lines"),
  ("Stonehaven Park", 40.57061, -111.98838, "9970 S 4075 W", "84009", 1, 0, PARKS, "Next to the parking lot. No pickleball lines"),
]
parks = []
for name, lat, lon, address, z, courts, lit, url, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": url, "note": note}
    if lit: r["lights"] = True
    parks.append(r)

city = {"city": "South Jordan", "state": "UT", "gov": "the City of South Jordan", "checked": "2026-12-31", "parks_word": "parks",
  "words": {"title": "Public tennis courts in South Jordan, Utah: map, lights and reservations",
    "desc": "{courts} public tennis courts at {parks} parks in South Jordan, Utah: which have lights, how to reserve one, when lessons are on and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in South Jordan, Utah. Six of them have lights, all at City Park.",
    "sub": "You can walk on whenever a court isn't reserved. Some courts can be booked, at least 10 days ahead.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "South Jordan has no indoor courts that we know of. At Utah Valley Tennis Club in Lehi, non-members can book one visit at $24 an hour plus a $15 guest fee. Anyone can book at Liberty Park in Salt Lake City, for $30 an hour."},
  "indoor_miles": 15, "indoor_pages": [["Utah", "/indoor-tennis/utah/"]],
  "book": {"url": TENNIS, "text": "How to reserve a court", "phone": "801-253-5203"},
  "rules": [
    ["Walking on", "The city says its tennis courts are open to the public whenever they aren't reserved."],
    ["Reserving", "You can reserve some of the courts for up to two hours a day, at least 10 days ahead. The city doesn't say which ones on its tennis page. Call 801-253-5203, extension 1408, to confirm a booking."],
    ["Cost", "The city's 2025 parks plan lists a court reservation at $10 for residents and $12 for everyone else. It doesn't say how long that covers, so ask when you book."],
    ["Busy times", "Lessons at City Park run from March through October. The 2026 classes were Monday to Thursday, between 4 p.m. and 8:30 p.m. Some courts there are also held for USTA league matches."],
    ["Hours", "We didn't find closing times for these parks, or when the court lights go off."],
    ["Daybreak", "The tennis courts at Eastlake Commons and Church Park belong to the Daybreak homeowners association. Its rules say they're only for Daybreak residents and their guests, so they aren't in our count."],
    ["School courts", "Bingham High School has seven courts. The school district rents out high school tennis courts, and its 2025 price list says $20 an hour for each court if you live in the district. We found nothing about free play, so they aren't in our count."]],
  "sources": [["City of South Jordan: tennis", TENNIS], ["City of South Jordan: 2026 tennis lessons", LESSONS], ["City of South Jordan parks master plan, 2025 (PDF)", PLAN],
    ["Daybreak homeowners association: sport courts", HOA], ["Jordan School District: outside facility prices, February 2025 (PDF)", FEES]],
  "source_from": "these public pages",
  "source_note": "We also counted every court on aerial photos from spring 2025, and checked City Park and Jordan Ridge Park on satellite pictures from December 2026.",
  "labels": [["Redwood Rd", 40.5680, -111.9386], ["South Jordan Pkwy", 40.5623, -111.9640], ["11400 South", 40.5441, -111.9280], ["Bangerter Hwy", 40.5470, -111.9800], ["Daybreak", 40.5560, -112.0120], ["Mountain View Corridor", 40.5457, -112.0260]],
  "parks": parks, "schools": [],
  "left_off": {"Bingham High School": "7 courts, rented by the hour by the school district; no word on free public use",
    "Eastlake Commons and Church Park": "2 courts each, for Daybreak residents and their guests only",
    "Garden Park Village (Daybreak)": "Pickleball courts now, on the March 2025 photo"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert got == (9, 3, 6), got
(HERE / "ut-south-jordan.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
