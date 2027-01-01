"""Skokie, Illinois public courts -> _build/cities/il-skokie.json, which build_city_pages.py reads.
Which parks: the Skokie Park District's own park pages (parks with "Tennis Court(s)").
Counts: aerial photos from March 9, 2026, which match the park table in the district's 2026-2031 master plan park by park (38 courts).
Lights: the district's news story on the tennis center, and light poles on the photo at Oakton Park. All read Dec 31, 2026. High school courts are left out.
Run: python3 -I _build/cities/make_skokie.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.skokieparks.org/"
TC = S + "skokie-park-tennis-center"
TEN = S + "tennis"
PB = S + "pickleball"
PLANS = S + "master-capital-plans"
NEWS = S + "news/refurbished-skokie-park-tennis-center-now-open"
LINES = "Has pickleball lines too"

# name, lat, lon, address, zip, courts, lit, note, page
ROWS = [
  ("Skokie Park Tennis Center", 42.032928, -87.7533185, "8330 Niles Center Rd", "60076", 8, 8, "The biggest group of courts in town, just south of Main Street. Lessons and camps use some of them", "skokie-park-tennis-center"),
  ("Oakton Park", 42.0235279, -87.7436604, "4701 Oakton St", "60076", 2, 2, "The district doesn't mention lights for the tennis courts. We saw light poles around them on a March 2026 photo. Six pickleball courts are separate", "oakton-park"),
  ("Central Park", 42.0513741, -87.7198096, "9350 Central Park Ave", "60203", 4, 0, None, "central-park"),
  ("Devonshire Park", 42.0439037, -87.7395374, "4422 Greenwood St", "60076", 3, 0, None, "devonshire-park"),
  ("Main Hamlin Tennis Complex", 42.0332849, -87.7235644, "3811 Main St", "60076", 3, 0, "Only tennis here, plus a drinking fountain", "main-hamlin-tennis-complex"),
  ("Emerson Park", 42.0509737, -87.7539375, "9350 Lawler Ave", "60077", 2, 0, "We saw pickleball lines on a March 2026 photo", "emerson-park"),
  ("Gleiss Park", 42.0505489, -87.7283883, "9301 Keystone Ave", "60076", 2, 0, LINES, "gleiss-park"),
  ("Laramie Park", 42.01347, -87.7592743, "5251 Sherwin Ave", "60077", 2, 0, "The two pickleball courts next door have lights", "laramie-park"),
  ("Lauth Park", 42.0270494, -87.729872, "8031 Keystone Ave", "60076", 2, 0, LINES, "lauth-park"),
  ("Lockwood Park", 42.0405488, -87.7581492, "5230 Carol St", "60077", 2, 0, LINES, "lockwood-park"),
  ("Lyon Park", 42.0205146, -87.7388942, "7640 Kostner Ave", "60076", 2, 0, None, "lyon-park"),
  ("Schack Park", 42.0081763, -87.7588108, "6940 Laramie Ave", "60077", 2, 0, LINES, "schack-park"),
  ("Terminal Park", 42.0523401, -87.7417423, "9401 Kenton Ave", "60076", 2, 0, LINES, "terminal-park"),
  ("Hamlin Park", 42.0207195, -87.7225348, "7651 Hamlin Ave", "60076", 1, 0, "One tennis court beside one pickleball court", "hamlin-park"),
  ("Lorel Park", 42.0296936, -87.7599028, "8135 Lorel Ave", "60077", 1, 0, LINES, "lorel-park"),
]
parks = []
for n, lat, lon, a, z, c, lit, note, page in ROWS:
    p = {"name": n, "lat": lat, "lon": lon, "address": a, "zip": z, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "url": S + page}
    if lit: p["lights"] = True
    if note: p["note"] = note
    if n == "Skokie Park Tennis Center": p["walkon"] = c
    parks.append(p)

city = {
  "city": "Skokie", "state": "IL", "gov": "the Skokie Park District", "runs": "The park district", "checked": "2026-12-31",
  "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in Skokie, Illinois: map, lights and indoor courts",
    "desc": "{courts} public tennis courts at {parks} parks in Skokie, Illinois: which have lights, which share pickleball lines, and the indoor clubs nearby that let non-members play. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Skokie, Illinois, and 10 of them have lights. They all belong to the Skokie Park District.",
    "sub": "The biggest is the Skokie Park Tennis Center, with eight lighted courts and no reservations. Central Park has four courts, and the rest have one to three each.",
    "lit_head": "Courts with lights",
    "day_head": "Courts without lights",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "We didn't find a public indoor tennis court in Skokie itself. These are in the towns around it, some with rules for guests.",
  },
  "indoor_miles": 6.2,
  "indoor_pages": [["Illinois", "/indoor-tennis/illinois/"]],
  "book": {"url": TC, "text": "The Skokie Park Tennis Center page", "phone": "847-674-1500"},
  "rules": [
    ["Cost and booking", "The park district says the Tennis Center needs no reservation. We didn't find a fee or a way to book for any of the courts, so just turn up."],
    ["Lessons", "The Tennis Center is where most classes and camps are held. When it reopened after its rebuild, the district said two of the eight courts were used for those and the other six were almost always open."],
    ["Park hours", "The parks close at 10pm."],
    ["Pickleball", "The courts at Gleiss, Lauth, Lockwood, Lorel, Schack and Terminal parks have pickleball lines too. Hamlin, Laramie, Oakton and Reid parks have separate pickleball courts."],
    ["Doubles league", "The Skokie Tennis Association runs a social mixed doubles league at the Tennis Center from May through September, on Tuesday and Thursday evenings. It's for adults at about a 3.0 level or better, and costs $40 for residents and $50 for everyone else."],
    ["Dogs", "The district never allows dogs on its tennis courts."],
    ["School courts", "Niles North and Niles West high schools have courts, but we found nothing official about public play there, so we left them out."],
  ],
  "sources": [
    ["Skokie Park District: Skokie Park Tennis Center", TC],
    ["Skokie Park District: tennis", TEN],
    ["Skokie Park District: pickleball", PB],
    ["Skokie Park District: master and capital plans", PLANS],
    ["Skokie Park District: the Tennis Center after its rebuild", NEWS],
  ],
  "source_from": "the Skokie Park District",
  "source_note": "We counted the courts on aerial photos from March 2026, and every park matches the table in the district's 2026 to 2031 master plan.",
  "sources_differ": [
    "Oakton Park: no tennis lights named on the district's pages; 4 light poles around the 2 courts on the March 2026 photo. Counted as lit.",
    "Skokie Park Tennis Center: 60076 on the district's page, 60077 in the Census address file. The district's used.",
    "Emerson Park: pickleball lines on the March 2026 photo, but not on the district's pickleball page. Said in the note.",
  ],
  "labels": [
    ["Old Orchard", 42.0635, -87.7455],
    ["Downtown Skokie", 42.0262, -87.7515],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Niles North and Niles West high schools": "Nothing official found about public play",
    "Reid Park": "Tennis courts turned into 4 pickleball courts",
    "Evanston Golf Club": "Members",
    "Gross Point & Terminal Park": "No courts; a different park from Terminal Park",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (38, 15, 10), tot
(HERE / "il-skokie.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("il-skokie.json", tot)
