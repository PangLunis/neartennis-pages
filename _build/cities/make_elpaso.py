"""El Paso public courts -> _build/cities/tx-el-paso.json, which build_city_pages.py reads.
City parks, court counts and lights: the City of El Paso's own park map (its Park & Recreation Finder).
Ascarate Park: El Paso County's park page and the amenity map it links to.
Every court was also looked at on September 2025 aerial photos, where the pickleball lines come from. All read Dec 29, 2026.
School, university, club, apartment, army post and homeowners' courts are left out.
Run: python3 -I _build/cities/make_elpaso.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.elpasotexas.gov/"
D = C + "assets/Documents/CoEP/Parks/"
MAP = "https://gis.elpasotexas.gov/parksfinder/"
FAQ = C + "parks/faqs"
FEES = D + "Rentals/Rental-and-Permits-updated.pdf"
RULES = D + "ParkRules-updated.pdf"
OLD = D + "Parks/Resources/Tennis-Courts.pdf"
SKY = C + "assets/Press-Releases/2025.04.02-MEDIA-ADVISORY-_Skyline-Optimist-Youth-Park.pdf"
ASC = "https://www.epcountyparks.com/ascaratepark"

LIT, DAY = "Parks with lights", "More courts"
# name, lat, lon, address, courts, lit, tennis courts with pickleball lines, note, link
ROWS = {
  LIT: [
    ("Arlington Park", 31.91100, -106.43421, "10350 Pasadena Cir", 1, 1, 1, None, None),
    ("Cielo Vista Park", 31.78401, -106.36584, "9030 Cosmos Ave", 4, 4, 0, None, None),
    ("Dolphin Park", 31.89021, -106.40163, "5900 Marlin Dr", 2, 2, 2, None, None),
    ("Eastwood Park (Album Park)", 31.78219, -106.34360, "3110 Parkwood St", 1, 1, 0, None, None),
    ("Franklin Park", 31.90258, -106.39690, "6050 Quail Ave", 2, 2, 2, None, None),
    ("Grandview Park", 31.81065, -106.45905, "3100 Jefferson Ave", 2, 2, 2, None, None),
    ("J. P. Shawver Park", 31.71153, -106.36635, "8100 Independence Dr", 2, 2, 2, None, None),
    ("Liz Morayma Gonzalez Park", 31.78101, -106.43708, "4500 E Yandell Dr", 1, 1, 1, None, None),
    ("Lomaland Park", 31.72847, -106.33462, "715 Lomita Dr", 2, 2, 2, None, None),
    ("Madeline Park", 31.78332, -106.49766, "900 E Baltimore Dr", 1, 1, 1, None, None),
    ("Marian Manor Park", 31.71567, -106.33975, "8343 Clifford Ct", 2, 2, 2, None, None),
    ("Memorial Park", 31.79080, -106.45584, "1701 Copia St", 4, 4, 0, None, None),
    ("Milagro Park", 31.89709, -106.41761, "5310 Annette Ave", 2, 2, 2, None, None),
    ("Paul Harvey Park", 31.82662, -106.54326, "6220 Belton Rd", 2, 2, 0, None, None),
    ("Sal Berroteran Park", 31.77062, -106.25525, "2171 Sun Country Dr", 4, 4, 0, None, None),
    ("Sunrise Park", 31.86023, -106.44757, "3800 Sunrise Ave", 2, 2, 2, None, None),
  ],
  DAY: [
    ("Ascarate Park", 31.75779, -106.40039, "6900 Delta Dr", 1, 0, 1, "An El Paso County park. Four pickleball courts beside it. The county doesn't say if the tennis court has lights", ASC),
    ("Mission Hills Park", 31.79090, -106.50185, "3800 O'Keefe Dr", 1, 0, 1, "The city's park map shows no lights here, but its 2015 list said there were some", None),
  ],
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pb, note, url in rows:
        r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "area": area}
        if pb:
            r["pickleball"] = pb
        if note:
            r["note"] = note
        if url:
            r["url"] = url
        if lit:
            r["lights"] = True
        parks.append(r)

city = {
  "city": "El Paso", "state": "TX", "gov": "City of El Paso", "checked": "2026-12-29",
  "parks_word": "parks",
  "groups": list(ROWS), "locality": {g: "El Paso" for g in ROWS},
  "words": {
    "title": "Public tennis courts in El Paso, TX: map, lights and park hours",
    "desc": "{courts} public tennis courts at {parks} parks in El Paso, Texas: which have lights, which have pickleball lines, when the parks close. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in El Paso, Texas. Sixteen of those parks have lights.",
    "sub": "We found no court fee and no way to book a tennis court on the city's site. To ask, call the city's parks office.",
  },
  "book": {
    "url": MAP, "text": "The city's map of parks", "phone": "915-212-0092",
    "more": [["City park rentals and permits (PDF)", FEES], ["Ascarate Park", ASC]],
  },
  "rules": [
    ["Fees and booking", "The city's June 2026 list of park rentals and permits covers shelters, pavilions and park grounds. It has no tennis courts on it. A gathering of 50 or more people in a city park needs a $65 permit."],
    ["City park hours", "City parks close at 10 p.m. from October through April, and at 11 p.m. from May through September. They open again at 6 a.m."],
    ["Parks office", "Open Monday to Thursday 8 a.m. to 5 p.m. and Friday 8 a.m. to noon. To report a problem in a city park, call 311."],
    ["Ascarate Park", "El Paso County runs this one. It's open 5:30 a.m. to 11 p.m. from March through September, and 6 a.m. to 10 p.m. from October to March. The county says there's no gate fee on normal days. Parking costs $5 on Easter, Memorial Day, Independence Day and Labor Day weekends, and $5 to $10 during special events."],
    ["Lights", "The city's park map says how many courts have lights at each park. The city doesn't say when they go on and off."],
    ["Pickleball lines", "The city doesn't list these. We saw them on aerial photos from September 2025, at 13 of the 18 parks."],
    ["Where the lists differ", "The city's park map also shows four tennis courts at MacArthur Park. On a September 2025 aerial photo we saw no nets, posts or clear lines there, so we didn't count them. Skyline Optimist Youth Park has pickleball courts now instead of tennis."],
    ["School courts", "The city's map also shows tennis courts at Austin, Coronado, El Paso and Montwood high schools. It doesn't say when the public can use them, so they aren't on this page."],
  ],
  "sources": [
    ["City of El Paso: map of parks", MAP],
    ["City of El Paso: parks questions and answers", FAQ],
    ["City of El Paso: park rentals and permits, June 2026 (PDF)", FEES],
    ["City of El Paso: park rules (PDF)", RULES],
    ["City of El Paso: list of parks with tennis courts, 2015 (PDF)", OLD],
    ["City of El Paso: new pickleball courts at Skyline Optimist Youth Park, April 2025 (PDF)", SKY],
    ["El Paso County: Ascarate Park and its map", ASC],
  ],
  "source_from": "these public pages",
  "source_note": "We compared the counts with aerial photos from September 2025, and with satellite pictures from 2025 and 2026. Contains modified Copernicus Sentinel data 2026.",
  "labels": [
    ["Downtown", 31.7603, -106.4890],
    ["Airport", 31.8040, -106.3720],
    ["Ysleta", 31.6904, -106.3277],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "MacArthur Park": "Four worn slabs, no nets, posts or clear lines on a September 2025 photo; the city's map says 4 tennis courts",
    "Skyline Optimist Youth Park": "Six pickleball courts since April 2025",
    "Thomas Manor Park": "On the city's 2015 list, not on its current map; two bare pads on a September 2025 photo",
    "High school courts": "The city's map says joint use, but not when the public can play",
    "University, college, club, apartment and army post courts": "Not city or county parks, no public rule found",
  },
  "sources_differ": ["City map 39 courts at 18 city parks, 34 lit; the city's 2015 list 39 courts at 20 parks; we count 35 city courts and 1 county court"],
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (36, 18, 34), tot
assert sum(1 for r in parks if r["lit"]) == 16
assert sum(1 for r in parks if r.get("pickleball")) == 13
(HERE / "tx-el-paso.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(tot)
