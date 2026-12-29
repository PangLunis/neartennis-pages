"""Cleveland public courts -> _build/cities/oh-cleveland.json, which build_city_pages.py reads.
Places, addresses, court counts, practice walls, pickleball lines and park hours: the City of Cleveland's 2026 parks inventory (as of March 31, 2026)
and its open park data (Open Database License, credit City of Cleveland). Booking and price: the city's online catalog and spring 2026 recreation catalog.
Lights: Signal Cleveland for the Rockefeller Park courts, lamps on 2025 aerial photos for Jefferson and Thurgood Marshall.
Court points are the city's. All read Dec 29, 2026.
School, university, club and private courts are left out.
Run: python3 -I _build/cities/make_cleveland.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.clevelandohio.gov/"
BOOK = "https://secure.rec1.com/OH/cleveland-oh/catalog"
INV = C + "sites/clevelandohio/files/mocap/cleveland-parks-and-recreation-inventory-2026-05-01.pdf"
CAT = C + "sites/clevelandohio/files/aging/Service%20flyers/Spring%202026%20Recreation%20Catalog%20V3.pdf"
PROJ = C + "city-hall/office-mayor/capital-projects/parks-recreation"
MAP = "https://experience.arcgis.com/experience/2c10b4e9e56c4140bf99eb2a8e7bdfb1"
S = "https://signalcleveland.org/"

LIT, DAY = "City parks with lights", "Other city parks"
# name, lat, lon, address, courts, courts with lights, tennis courts with pickleball lines, practice wall, note
ROWS = {
  LIT: [
    ("Jefferson Park", 41.456197, -81.781353, "13221 Lorain Ave", 8, 8, 2, False, None),
    ("Rockefeller Park", 41.512308, -81.616389, "1051 Martin Luther King Jr Dr", 7, 7, 0, True, "The Judge Jean Murrell Capers Tennis Courts, rebuilt in 2025"),
    ("Thurgood Marshall Park", 41.511535, -81.628009, "8611 Hough Ave", 4, 4, 0, True, None),
  ],
  DAY: [
    ("Archmere Park", 41.425675, -81.712964, "4716 W 41st St", 2, 0, 0, False, "One of the two nets was missing on an April 2025 aerial photo. Pickleball courts beside it"),
    ("Clark Field", 41.474456, -81.684732, "950 Clark Ave", 2, 0, 2, False, "Part of the park's 2023 renovation"),
    ("Crossburn Park", 41.424293, -81.783825, "13222 Sprecher Ave", 2, 0, 0, False, "No nets on an April 2025 aerial photo"),
    ("Drakefield Park", 41.447823, -81.806203, "15601 Drakefield Ave", 1, 0, 0, False, None),
    ("Forest Hills Park", 41.530862, -81.59775, "12310 Arlington Ave", 1, 0, 0, False, "Worn and without a net on a July 2025 aerial photo"),
    ("Frederick Douglass Park", 41.444975, -81.571754, "15401 Miles Ave", 2, 0, 0, False, "One of the two nets was missing on a June 2025 aerial photo"),
    ("Gunning Park", 41.434314, -81.814533, "16700 Puritas Ave", 2, 0, 0, False, None),
    ("Harmody Park", 41.43779, -81.692965, "1600 Plymouth Rd", 2, 0, 0, False, None),
    ("Humphrey Park", 41.577193, -81.565366, "16401 Grovewood Ave", 2, 0, 0, False, "Faint lines and no nets on a July 2025 aerial photo"),
    ("Impett Park", 41.466539, -81.805807, "3170 W 153rd St", 6, 0, 2, True, "Courts renovated in 2022"),
    ("Kerruish Park", 41.430641, -81.562226, "17200 Tarkington Ave", 3, 0, 3, False, "Courts renovated in 2023"),
    ("Loew Park", 41.425829, -81.703479, "2919 Oak Park Ave", 1, 0, 0, False, "Not on the city's booking list"),
    ("Luke Easter Park", 41.470841, -81.604378, "3155 Martin Luther King Jr Dr", 3, 0, 0, False, None),
    ("Mark Tromba Park", 41.555077, -81.564931, "16407 Mandalay Ave", 1, 0, 0, False, None),
    ("Michael Zone Park", 41.473405, -81.729695, "6301 Lorain Ave", 2, 0, 0, False, None),
    ("Warsaw Park", 41.44922, -81.643667, "4007 E 64th St", 2, 0, 0, False, "Worn, and one of the two nets was missing on an April 2025 aerial photo"),
  ],
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pb, wall, note in rows:
        r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "area": area}
        if pb:
            r["pickleball"] = pb
        if wall:
            r["backboard"] = True
        if note:
            r["note"] = note
        if lit:
            r["lights"] = True
        parks.append(r)

city = {
  "city": "Cleveland", "state": "OH", "gov": "City of Cleveland", "checked": "2026-12-29",
  "parks_word": "city parks", "indoor_miles": 16,
  "groups": list(ROWS), "locality": {g: "Cleveland" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Cleveland, Ohio: map, lights and booking",
    "desc": "{courts} public tennis courts at {parks} city parks in Cleveland, Ohio: which have lights, how to reserve one, park hours and indoor courts nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Cleveland, Ohio. Three of those parks have lights.",
    "sub": "The city's booking site lists its tennis courts at $0 per half hour.",
    "indoor_head": "Indoor clubs nearby",
    "indoor": "Medical Mutual Tennis Pavilion, downtown, is Cleveland State University's indoor center. The university says it's for its teams, the campus and the public. Paramount in Westlake and Center Court in Broadview Heights let non-members into adult classes.",
  },
  "book": {
    "url": BOOK, "text": "Request a court on the city's booking site",
    "more": [["City map of parks and courts", MAP]],
  },
  "rules": [
    ["Reserving a court", "On the booking site, open the tab for ballfield, tennis and basketball permits and pick a park. The city's spring 2026 catalog asks for requests at least two weeks ahead, and says they depend on what's available."],
    ["Turning up to play", "We found no city rule about playing without a reservation."],
    ["Price", "The booking site shows $0 per half hour for every tennis court on it. The spring 2026 catalog says fees may apply at some locations, so check before you confirm. Signal Cleveland's April 2026 guide says anyone, from the city or not, can use the city's parks for free."],
    ["Hours", "The city's park data gives 6 a.m. to 9 p.m. for these parks."],
    ["Lights", "The city doesn't list lights park by park. Signal Cleveland reported that the seven Rockefeller Park courts are lighted. At Jefferson and Thurgood Marshall we saw lamps on April 2025 aerial photos, so we can't say whether they all work."],
    ["Closed or changed", "The city's 2026 inventory marks the eight Harold T. Clark courts on South Marginal Road and R.J. Taylor Park as closed. Halloran Park and Neff Park have pickleball courts only."],
    ["Where the lists differ", "The city's 2026 inventory prints four courts at Tillman Triangle and two at Willard Park. The city's own map and aerial photos show them at Thurgood Marshall Park and Warsaw Park, one row up in the same table. The city's map has pickleball lines on one Kerruish Park court; a July 2025 photo shows them on all three. It also marks three pickleball courts at Luke Easter Park, where an April 2025 photo shows no pickleball lines."],
  ],
  "sources": [
    ["City of Cleveland: parks and recreation inventory, 2026 (PDF)", INV],
    ["City of Cleveland: parks and recreation map and open data (Open Database License)", MAP],
    ["City of Cleveland: booking site", BOOK],
    ["City of Cleveland: spring 2026 recreation catalog (PDF)", CAT],
    ["City of Cleveland: park projects by year", PROJ],
    ["Signal Cleveland: the Capers courts and the Tri-City tournament, 2025", S + "cleveland-judge-capers-courts-serve-up-79th-tri-city-tennis-tournament/"],
    ["Signal Cleveland: guide to the city's parks, April 2026", S + "a-guide-to-cleveland-public-spaces-breaking-down-the-citys-parks-and-recreation-centers/"],
    ["Cleveland State University: Medical Mutual Tennis Pavilion", "https://csuvikings.com/facilities/medical-mutual-tennis-pavilion/6"],
  ],
  "source_from": "these public pages",
  "source_note": "We compared the counts with aerial photos from March to July 2025, and with satellite pictures from 2025 and 2026. Contains modified Copernicus Sentinel data 2026.",
  "labels": [
    ["Downtown", 41.4950, -81.683],
    ["Glenville", 41.5385, -81.622],
    ["Collinwood", 41.5660, -81.583],
    ["Airport", 41.4110, -81.848],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Harold T. Clark Tennis Courts": "Marked closed in the city's 2026 inventory",
    "R.J. Taylor Park": "Marked closed in the city's 2026 inventory; worn courts without nets on a July 2025 photo",
    "Halloran Park and Neff Park": "Pickleball only in the city's 2026 inventory",
    "Glendale Park": "Rebuilt in 2024 without tennis courts; grass on a June 2025 photo",
    "Stella Walsh Recreation Center": "Not on the city's tennis lists; no net or center line on an April 2025 photo",
    "Bratenahl Village Park": "In the village of Bratenahl, not a Cleveland city park",
    "School, university, club and private courts": "Not on the city's lists",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (53, 19, 19), tot
assert sum(1 for r in parks if r["lit"]) == 3
(HERE / "oh-cleveland.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("oh-cleveland.json", tot)
