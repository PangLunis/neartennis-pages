"""Lakeland (Florida) public courts -> _build/cities/fl-lakeland.json, which build_city_pages.py reads.
Places, hours, lights and prices: the city's tennis page and the pages of its parks. Court counts: the city's, and aerial photos from January 29, 2026.
All read Dec 31, 2026. Pins are ours.
College, school, club, golf and apartment courts are left out. Hunt Fountain Park is a county park outside the city, so it's only in a rule line.
Run: python3 -I _build/cities/make_lakeland.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
D = "https://www.lakelandgov.net/departments/parks-recreation-and-cultural-arts/"
T = D + "tennis-pickleball/"
KELLY = D + "kelly-recreation-complex/"
SIMPSON = D + "simpson-park-community-center/"
LP = D + "lake-parker-park/"
REG = D + "online-registration/"
HUNT = "https://www.polkfl.gov/park/hunt-fountain-park/"

# name, lat, lon, address, zip, courts, courts with lights, note, page, extra
ROWS = [
  ("Beerman Family Tennis Center", 28.0121124, -81.9440342, "1000 E Edgewood Dr", "33803", 18, 18,
   "Open 8 a.m. to 9 p.m. every day. Lights are $5, Monday to Friday, paid in the pro shop", T, {"surface": "Hard", "phone": "863-834-2374"}),
  ("Woodlake Park", 28.0016886, -81.9356909, "3415 New Jersey Rd", "33803", 8, 8,
   "Open 8 a.m. to 8 p.m. every day. The lights are on timers and there's no staff. Next to six pickleball courts", T, {"surface": "Hard"}),
  ("Kelly Recreation Complex", 28.0007481, -81.9613791, "404 Imperial Blvd", "33803", 5, 5,
   "Open from dawn to dusk, and until 9 p.m. Monday to Friday. Ask inside the building for the lights. Next to eight pickleball courts", KELLY, {"surface": "Hard", "phone": "863-834-3284"}),
  ("Lake Parker Park", 28.07769, -81.94755, "910 E Granada St", "33805", 2, 0,
   "Use Gate 1. The park is open 7 a.m. to 8 p.m., and the hours change with the season", LP, {"surface": "Hard", "phone": "863-834-2233", "pickleball": 2}),
  ("Simpson Park Community Center", 28.0685746, -81.9600576, "1725 Martin Luther King Jr Ave", "33805", 1, 0,
   "Open from dawn to dusk, first come, first served. The court is behind the building, between two basketball courts", SIMPSON, {"surface": "Hard", "phone": "863-834-2577"}),
]
parks = []
for name, lat, lon, address, z, courts, lit, note, page, extra in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": page}
    if lit: r["lights"] = True
    if note: r["note"] = note
    parks.append({**r, **extra})

city = {
  "city": "Lakeland", "state": "FL", "gov": "City of Lakeland", "checked": "2026-12-31", "parks_word": "places",
  "words": {
    "title": "Public tennis courts in Lakeland, Florida: map, lights and hours",
    "desc": "{courts} public tennis courts at {parks} places in Lakeland, Florida, 31 of them with lights. Where they are, when they're open, and how to get the lights on. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Lakeland, Florida, all of them hard courts. The Beerman Family Tennis Center has 18.",
    "sub": "31 of them have lights, but each place has its own way of turning them on and its own closing time.",
    "lit_head": "Courts with lights",
    "day_head": "Daytime courts",
  },
  "book": {
    "url": T, "text": "The city's tennis page", "phone": "863-834-2374",
    "more": [["Sign up for classes", REG], ["Kelly Recreation Complex", KELLY], ["Lake Parker Park", LP]],
  },
  "rules": [
    ["What it costs", "The city's tennis page gives no court fee, only $5 for lights at the Beerman center. The city also sells an activity pass that covers \"open tennis\", so call 863-834-2374 to ask if you need to pay."],
    ["Activity pass", "It costs $150 for half a year or $300 for a year from age 14 to 59, and $120 or $240 from age 60. It also covers the weight rooms, swimming and some fitness classes."],
    ["Playing after dark", "The Beerman center and Kelly are lit until 9 p.m., Monday to Friday. Woodlake is open until 8 p.m. every day, so it's the one for a weekend evening."],
    ["Beerman pro shop", "Open Monday to Friday 9 a.m. to 9 p.m., and Saturday 9 a.m. to 1 p.m. The courts open an hour earlier. The center also has two racquetball courts."],
    ["Can I reserve a court?", "We found no way to reserve one on the city's site. Simpson Park is first come, first served, and the city sometimes uses its court for other programs."],
    ["Pickleball", "There are eight pickleball courts at Kelly, six at Woodlake, and six at Lake Parker Park, where you use Gate 4 at 820 E Robson St. The two tennis courts at Lake Parker have pickleball lines too."],
    ["Just outside the city", "Hunt Fountain Park, 2020 Duff Rd, is a Polk County park north of Lakeland with two tennis courts. They aren't in our count."],
    ["Indoor tennis", "We don't know of any indoor tennis courts in or near Lakeland."],
    ["College and school courts", "Florida Southern College, Southeastern University and some high schools have courts. We found nothing that says when the public can use them, so we don't count them."],
    ["Questions", "Call the tennis pro shop at 863-834-2374, or Lakeland's parks department at 863-834-2233."],
  ],
  "sources": [
    ["City of Lakeland: tennis and pickleball", T],
    ["City of Lakeland: Kelly Recreation Complex", KELLY],
    ["City of Lakeland: Lake Parker Park", LP],
    ["City of Lakeland: Simpson Park Community Center", SIMPSON],
    ["Polk County: Hunt Fountain Park", HUNT],
  ],
  "source_note": "We checked every court count on aerial photos from January 29, 2026.",
  "sources_differ": [
    "Simpson Park: the tennis page says Martin Luther King Jr Blvd, the center's own page Ave",
  ],
  "labels": [],
  "parks": parks, "schools": [],
  "left_off": {
    "Hunt Fountain Park": "2 courts, Polk County, outside the city",
    "Florida Southern College": "10 courts, no word on public hours",
    "Southeastern University": "2 courts, no word on public hours",
    "Kathleen, Lake Gibson and George Jenkins high schools": "4, 6 and 8 courts, no word on public hours",
    "Lakeland Yacht & Country Club, Grasslands": "5 courts each, members only",
    "Neighborhood and apartment courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (34, 5, 31), tot
(HERE / "fl-lakeland.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("fl-lakeland.json", tot)
