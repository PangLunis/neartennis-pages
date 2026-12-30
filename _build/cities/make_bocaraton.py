"""Boca Raton (Florida) public courts -> _build/cities/fl-boca-raton.json, which build_city_pages.py reads.
Court counts, prices, hours and booking rules: the City of Boca Raton's own pages. Patch Reef's 2026 rebuild and the lights planned
at The Racquet Center: the Greater Boca Raton Beach & Park District, which owns both. The two parks just west of the city: Palm Beach
County. Every count was compared with aerial photos from January 29, 2024 and May 15 or November 1, 2025. Pins are ours.
All read Dec 29, 2026. School and university courts, private clubs and condo courts are left out.
Run: python3 -I _build/cities/make_bocaraton.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.myboca.us/"
D = "https://www.mybocaparks.org/"
W = "https://discover.pbcgov.org/parks/"
BTC, PR, RC = C + "2546/Boca-Raton-Tennis-Center", C + "2547/Patch-Reef-Paddle-Racquet-Club", C + "2548/The-Racquet-Center"
BOOK_B, BOOK_R = C + "2630/Reserve-a-court", C + "3027/Reserve-a-court"

CENTER, LIT, DAY = "City tennis centers", "Parks with lights", "Daytime courts"
FIRST = "First come, first served"
NOV = "We saw light poles at the courts on a November 2025 photo"
# name, lat, lon, address, courts, courts with lights, tennis courts with pickleball lines, note, page, booking page, phone
ROWS = {
  CENTER: [
    ("The Racquet Center", 26.35551, -80.13439, "21626 St Andrews Blvd", 26, 20, 0, "Open Monday to Thursday 7:30 a.m. to 10 p.m., Friday to 8 p.m., Saturday to 6 p.m. and Sunday to 5 p.m. Clay courts, also called the Swim and Racquet Center", RC, BOOK_R, "561-367-7095"),
    ("Patch Reef Paddle & Racquet Club", 26.38942, -80.12655, "2000 NW 51st St", 13, 13, 0, "Hard courts, all rebuilt in 2026, and pickleball beside them. $12 for an adult who isn't a resident, $6 for residents. Open Monday to Thursday 7:30 a.m. to 10 p.m., Friday to 9 p.m., Saturday to 6 p.m. and Sunday to 5 p.m. We saw the light poles on a May 2025 photo, before the rebuild", PR, None, "561-367-7090"),
    ("Boca Raton Tennis Center", 26.35294, -80.09039, "271 NW Boca Raton Blvd", 10, 10, 0, "Clay courts in Memorial Park. Open Monday to Thursday 8 a.m. to 9 p.m., Friday to 8 p.m., Saturday to 3 p.m. and Sunday to 1 p.m. $20 for 90 minutes for an adult who isn't a resident, $12 for residents", BTC, BOOK_B, "561-393-7978"),
  ],
  LIT: [
    ("Sand Pine Park", 26.39732, -80.07845, "300 Newcastle St", 2, 2, 2, f"{FIRST}. The park is open until 11 p.m. Monday to Saturday and until sunset on Sunday. {NOV}", C + "2861/Sand-Pine-Park", None, None),
    ("University Woodlands Park", 26.37279, -80.13837, "2501 St Andrews Blvd", 2, 2, 2, f"{FIRST}. The park is open until 11 p.m. Monday to Saturday and until sunset on Sunday. We saw light poles at the courts on a May 2025 photo", C + "2865/University-Woodlands-Park", None, None),
    ("Meadows Park", 26.35802, -80.11475, "1300 NW 8th St", 2, 2, 2, f"{FIRST}. {NOV}, but the park's page doesn't say how late they are on", C + "2892/Meadows-Park", None, None),
  ],
  DAY: [
    ("Hillsboro El Rio Park South", 26.32885, -80.09440, "190 SW 18th St", 2, 0, 0, f"{FIRST}, from 8 a.m. to sunset. Four pickleball courts are beside them", C + "2847/Hillsboro-El-Rio-Park-South", None, None),
    ("Hidden Lake Park", 26.41393, -80.08410, "NW 4th Ave & Country Club Blvd", 2, 0, 2, f"{FIRST}, from 8 a.m. to sunset", C + "2886/Hidden-Lake-Park", None, None),
    ("Boca Tierra Park", 26.38933, -80.13970, "2601 NW 43rd St", 2, 0, 2, f"{FIRST}, from 8 a.m. to sunset. The park's page can be read as four courts, but the aerial photos show two", C + "2872/Boca-Tierra-Park", None, None),
    ("George Snow Park", 26.36445, -80.10887, "1101 NW 15th St", 1, 0, 1, f"{FIRST}, from 8 a.m. to sunset", C + "2869/George-Snow-Park", None, None),
    ("Lake Wyman Park", 26.36365, -80.07682, "1500 NE 5th Ave", 1, 0, 0, f"{FIRST}, from 8 a.m. to sunset", C + "2891/Lake-Wyman-Park", None, None),
  ],
}
parks = []
for area, rows in ROWS.items():
  for name, lat, lon, address, courts, lit, pb, note, page, book, phone in rows:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "area": area, "note": note, "url": page}
    if book: r["book"] = book
    if phone: r["phone"] = phone
    if lit: r["lights"] = True
    if pb: r["pickleball"] = pb
    parks.append(r)

city = {
  "city": "Boca Raton", "state": "FL", "gov": "City of Boca Raton", "checked": "2026-12-29", "parks_word": "places",
  "groups": list(ROWS), "locality": {g: "Boca Raton" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Boca Raton, Florida: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} places in Boca Raton, Florida: where they are, which have lights, what it costs to play and how to reserve. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Boca Raton, Florida. Six of those places have lights.",
    "sub": "The city's three tennis centers take players without a pass. The courts at the other eight parks are first come, first served.",
  },
  "book": {
    "url": BOOK_B, "text": "Reserve at Boca Raton Tennis Center", "phone": "561-393-7978",
    "more": [["Reserve at The Racquet Center", BOOK_R], ["Patch Reef: tennis prices and rules", C + "2563/Tennis-Fees"]],
  },
  "rules": [
    ["Prices without a pass", "At Boca Raton Tennis Center an adult pays $12 as a resident or $20 as a non-resident for 90 minutes, and a junior $8 or $10. At Patch Reef an adult pays $6 or $12 and a junior $4 or $8. We found only pass prices for The Racquet Center, so ask there what a single visit costs."],
    ["Who counts as a resident", "The city's Patch Reef page counts anyone who owns or rents a home in Boca Raton, the Greater Boca Raton Beach & Park District or Palm Beach County. Bring ID to get the resident price."],
    ["Reserving at the centers", "Without a pass you can reserve one day ahead, after 1 p.m. Pass holders can reserve two days ahead, and at The Racquet Center so can Boca Raton residents. Courts are assigned for 90 minutes, and everyone signs in at the pro shop before playing."],
    ["The booking account", "Boca Raton Tennis Center and The Racquet Center take reservations through Playbypoint. At Boca Raton Tennis Center every player needs a Playbypoint account."],
    ["Be on time", "The centers can give your court away if two players haven't checked in within ten minutes of the start time."],
    ["Yearly passes", "They run from October 1 to September 30. For one adult: $280 for residents and $625 for non-residents at Boca Raton Tennis Center, $315 and $690 at Patch Reef, $420 and $1,119 at The Racquet Center. A pass for April through September costs about half."],
    ["New courts at Patch Reef", "The Greater Boca Raton Beach & Park District, which owns Patch Reef, rebuilt all 13 tennis courts in 2026 and said in October that they had reopened."],
    ["More lights at The Racquet Center", "20 of the 26 courts have lights. In September 2026 the district said it was getting permits for lights on the last six and expected work to begin by November 2026."],
    ["Just west of the city", "Palm Beach County has two more places to play. Veterans Memorial Park, 9400 W Palmetto Park Rd, has four courts with lights, at no charge, first come, first served. Burt Aaronson South County Regional Park, 11500 Yamato Rd, has a tennis center where you reserve and pay a court fee. The county says lighted courts at both stay open until 10 p.m."],
  ],
  "sources": [
    ["City of Boca Raton: Boca Raton Tennis Center", BTC],
    ["City of Boca Raton: Boca Raton Tennis Center prices and rules", C + "2629/Boca-Raton-Tennis-Center-Passes-Rules-Re"],
    ["City of Boca Raton: Patch Reef Paddle & Racquet Club", PR],
    ["City of Boca Raton: Patch Reef tennis prices and rules", C + "2563/Tennis-Fees"],
    ["City of Boca Raton: Patch Reef passes and who is a resident", C + "2564/Tennis-Pickleball"],
    ["City of Boca Raton: The Racquet Center", RC],
    ["City of Boca Raton: The Racquet Center passes and rules", C + "2632/The-Racquet-Center-Passes-Rules-Regulati"],
    ["City of Boca Raton: reserve at The Racquet Center", BOOK_R],
    ["Greater Boca Raton Beach & Park District: projects, September 2026", D + "district-capital-improvement-projects-september-2026"],
    ["Greater Boca Raton Beach & Park District: Patch Reef, October 2026", D + "news/one-year-spend-under-cover"],
    ["Palm Beach County: tennis courts", W + "amenities/tennis-courts.aspx"],
    ["Palm Beach County: Burt Aaronson South County Regional Park", W + "Locations/Burt-Aaronson.aspx"],
    ["Palm Beach County: Veterans Memorial Park", W + "Locations/Veterans-Memorial.aspx"],
  ],
  "source_from": "these public pages",
  "source_note": "Each park's own page is linked in its row. We compared every count with aerial photos from January 2024 and from May or November 2025, and looked again on satellite pictures through November 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Boca Tierra Park: the page lists 2 tennis courts and 2 tennis courts with pickleball lines, the photos show 2 courts in all",
    "Burt Aaronson South County Regional Park (outside the city): the county says 16 courts, photos from January 2024 and May 2025 show 19",
  ],
  "labels": [
    ["Old Floresta", 26.3470, -80.1040],
    ["Broken Sound", 26.4000, -80.1090],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Burt Aaronson South County Regional Park": "Palm Beach County park west of the city limits; named in the rules",
    "Veterans Memorial Park": "Palm Beach County park west of the city limits; named in the rules",
    "Florida Atlantic University": "No public court rental page found",
    "School courts": "Not on the city's pages",
    "Club and condo courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (63, 11, 49), tot
assert sum(1 for r in parks if r["lit"]) == 6
(HERE / "fl-boca-raton.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("fl-boca-raton.json", tot)
