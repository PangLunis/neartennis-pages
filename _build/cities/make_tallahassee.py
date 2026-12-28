"""Tallahassee public courts -> _build/cities/fl-tallahassee.json, which build_city_pages.py reads.
Places, addresses, hours, lights and prices: the City of Tallahassee's tennis, reservation, pickleball and park pages.
Courts were counted by eye on aerial photos from February 1, 2024. Pins are ours. All read Dec 28, 2026.
School and college courts, county parks outside the city limits, private clubs and apartment courts are left out.
Run: python3 -I _build/cities/make_tallahassee.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://www.talgov.com/parks/"
FEES, COURTS, RESERVE, PICKLE = P + "tennis", P + "tennis-courts", P + "tennis-reservations", P + "sports-pickleball"

# name, lat, lon, address, courts, courts with lights, walk-on only, tennis courts with pickleball lines, note, page, phone
ROWS = [
  ("Forestmeadows Park & Athletic Center", 30.53353, -84.27932, "4750 N Meridian Rd", 19, 19, False, 0, "14 clay and 5 hard courts, plus backboards. Open Monday to Friday 7:30 a.m. to 10 p.m., weekends 7:30 a.m. to 6 p.m. No free play here", FEES, "850-891-4979"),
  ("Tom Brown Park Tennis Center", 30.4442, -84.21548, "501 Easterwood Dr", 12, 12, False, 4, "You pay Monday to Thursday 5:30 to 8:30 p.m., and Tuesday, Thursday and Saturday 8:30 a.m. to 1 p.m. All other times are free, first come, first served", COURTS, "850-509-4031"),
  ("Winthrop Park Tennis Center", 30.46403, -84.26748, "1601 Mitchell Ave", 6, 6, False, 0, "You pay Monday to Thursday 5:30 to 8:30 p.m. and Saturday 8:30 a.m. to 1 p.m. All other times are first come, first served. Pickleball is played on these courts too", COURTS, "850-363-0784"),
  ("Walker-Ford Tennis Courts", 30.41768, -84.29339, "2301 Pasco St", 3, 3, True, 3, None, COURTS, None),
  ("Myers Park", 30.43202, -84.27225, "Myers Park Dr", 3, 3, True, 0, None, COURTS, None),
  ("Jake Gaither Tennis Courts", 30.40451, -84.29738, "801 Tanner Dr", 2, 2, True, 2, None, COURTS, None),
  ("Fourth Avenue Tennis Courts", 30.45392, -84.28824, "450 W 4th Ave", 2, 0, True, 2, "At the LeVerne Payne Community Center. Pickleball open play uses the courts Tuesday, Thursday and Saturday 8 a.m. to noon, and 2 to 5 p.m. on Saturday", COURTS, None),
  ("Lafayette Park", 30.45227, -84.27413, "403 Williams St", 2, 0, True, 2, "By the Sue McCollum Community Center", COURTS, None),
  ("Jack L. McLean Park", 30.40704, -84.27193, "700 Paul Russell Rd", 2, 0, True, 0, "The city planned to have these courts resurfaced by December 5, 2025, and lists painted pickleball lines here", COURTS, None),
]
parks = []
for name, lat, lon, address, courts, lit, walk, pickle, note, page, phone in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
         "reserve": 0, "walkon": courts if walk else 0}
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
  "city": "Tallahassee", "state": "FL", "gov": "City of Tallahassee", "checked": "2026-12-28",
  "parks_word": "city parks and centers",
  "words": {
    "title": "Public tennis courts in Tallahassee, Florida: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks and centers in Tallahassee, Florida: where they are, which have lights, when they are free and what it costs to reserve. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and centers. The city lists lights at six of them.",
    "sub": "Six parks are free to walk on. Tom Brown and Winthrop charge only at set times. Forestmeadows, the one with clay courts, always charges.",
    "lit_head": "Courts with lights",
    "day_head": "Courts open sunrise to sunset",
  },
  "book": {
    "url": RESERVE, "text": "How to reserve a court", "phone": "850-891-4940",
    "more": [["Courts and hours", COURTS], ["Prices at Forestmeadows", FEES]],
  },
  "rules": [
    ["Free courts", "The city lists six parks for free walk-in play: Walker-Ford, Myers Park, Jake Gaither, Fourth Avenue, Lafayette Park and Jack L. McLean Park. When the courts are full, keep it to an hour and a half."],
    ["Hours", "Lighted courts at the walk-in parks are open from sunrise to 11 p.m. The others are open from sunrise to sunset."],
    ["Prices at Forestmeadows", "Per person for an hour and a half: clay is $9.75 for singles or $7 for doubles, and hard courts are $5.75 or $4.25. Seniors pay less."],
    ["Prices at Tom Brown and Winthrop", "At the paid times you sign in and pay at the monitor station before you play. The city's pickleball page lists $5.75 a person for singles or $4.25 for doubles. Its tennis pages give no price for these two parks, so ask when you reserve."],
    ["Reserving", "Call 850-891-4940. For Tom Brown and Winthrop you can also reserve online, and you need a CourtReserve account either way. The staff can make one for you. You can reserve up to 6 days ahead, twice a week at each place."],
    ["Busy times at Winthrop", "From September through April, a league uses 5 courts on Tuesdays and all 6 on Thursdays, 9 a.m. to noon. School teams use the courts 3:30 to 5 p.m. from January through April."],
    ["Pickleball at Tom Brown", "Tennis courts 1 to 4 have pickleball lines too. Pickleball open play uses some of them Monday and Wednesday 8 a.m. to noon, and Sunday 8 a.m. to noon and 5 to 8:30 p.m."],
    ["Not counted", "The city's rules still mention Hilaman Park, but its tennis courts were gone on a February 2024 photo. Leon County's parks outside the city aren't on this page."],
  ],
  "sources": [
    ["Tennis courts, hours and rules", COURTS],
    ["Tennis prices", FEES],
    ["Court reservations", RESERVE],
    ["Pickleball courts and schedules", PICKLE],
    ["Parks", P + "parks"],
    ["Map and chart of parks, January 2025 (PDF)", "https://www.talgov.com/Uploads/Public/Documents/parks/parks/parkmap.pdf"],
  ],
  "source_from": "the City of Tallahassee",
  "source_note": "We counted courts on aerial photos from February 1, 2024, and checked on satellite pictures through December 2026 that they are still there. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Hilaman Park: the city's court rules and its January 2025 park chart still name tennis there; the February 1, 2024 photo shows bare ground where the courts were.",
    "Tom Brown Park's street: the city writes 501 Easterwood Avenue; the Census and OpenStreetMap call it Easterwood Drive.",
    "Winthrop: the city lists 6 pickleball courts on the tennis courts; we saw no pickleball lines on the February 1, 2024 photo.",
    "Jack L. McLean: the city lists 2 pickleball courts with painted lines; the February 1, 2024 photo, from before the resurfacing, shows none.",
  ],
  "labels": [
    ["Killearn Estates", 30.51185, -84.23586],
    ["Southwood", 30.40193, -84.22195],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Hilaman Park": "Courts gone on the February 1, 2024 photo; bare ground on satellite pictures in 2025 and 2026",
    "Macon Community Park": "Four worn courts on the February 1, 2024 photo, but the city's January 2025 chart ticks basketball there and not tennis; the slab was redone in another colour in 2025",
    "Canopy Oaks Community Park": "Outside the city limits (Leon County)",
    "Chaires": "Outside the city limits (Leon County)",
    "Southwood Community Center": "Not on the city's list of public courts",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (51, 9, 45), tot
assert sum(1 for r in parks if r["lit"]) == 6
(HERE / "fl-tallahassee.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("fl-tallahassee.json", tot)
