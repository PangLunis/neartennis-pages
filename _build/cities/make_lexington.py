"""Lexington public courts -> _build/cities/ky-lexington.json, which build_city_pages.py reads.
Parks, addresses, hours and rules: the City of Lexington's tennis, pickleball, parks list, policies and project pages. All read Dec 28, 2026.
Courts, nets and light poles were looked at by eye on aerial photos from October 5 and 13, 2025. Pins are ours.
The map shows the built-up part of the county (Census urban area inside the Lexington-Fayette limits); the rest is mostly farmland.
Run: python3 -I _build/cities/make_lexington.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
PLAY = "https://www.lexingtonky.gov/playing/"
TENNIS = PLAY + "athletics-sports/tennis"
PLACES = PLAY + "parks-natural-areas/city-park-locations"
TRACKER = PLAY + "parks-administration/parks-recreation-projects/parks-recreation-project-tracker"
BIG, TWO, CALL = "Parks with four or more courts", "Parks with two courts", "Worn courts: call before you go"

# group: name, lat, lon, address, courts, courts with pickleball lines, note
ROWS = {
  BIG: [
    ("Shillito Park", 37.9844, -84.53539, "300 W Reynolds Rd", 8, 0, "The courts are at the south end of the park, about two-thirds of a mile from the street address, beside 20 pickleball courts. Light poles stand along both sides. The city's project list shows a tennis court pole being replaced, with winter 2026 as the target"),
    ("Ecton Park", 38.01425, -84.48945, "956 Turkey Foot Rd", 4, 0, None),
    ("Woodland Park", 38.0348, -84.49145, "601 E High St", 4, 0, "Two pairs of courts. The city's list says 4.5, but we could see four"),
  ],
  TWO: [
    ("Belleau Woods Park", 37.97175, -84.50076, "3770 Forest Green Dr", 2, 2, "Rebuilt and reopened in June 2026"),
    ("Constitution Park", 38.06622, -84.46461, "1670 Old Paris Rd", 2, 0, "Three pickleball courts are beside the tennis courts"),
    ("Gainesway Park", 37.98354, -84.48107, "3460 Campus Way", 2, 0, None),
    ("Lansdowne-Merrick Park", 38.00027, -84.49147, "3190 Montavesta Rd", 2, 2, None),
    ("Meadowthorpe Park", 38.07374, -84.52029, "333 Larch Ln", 2, 2, None),
    ("Mount Tabor Park", 37.99913, -84.45175, "550 Elk Lake Dr", 2, 2, None),
    ("Southland Park", 38.01747, -84.53952, "625 Hill-n-Dale Rd", 2, 2, None),
    ("Waverly Park", 37.98919, -84.57458, "4244 Southmoor Park", 2, 0, None),
  ],
  CALL: [
    ("Addison Park", 38.04438, -84.5285, "1150 Garrison Ave", 2, 0, "Faded lines and no nets that we could see in October 2025. The city's project list has a court replacement here, still in design in July 2026"),
    ("Castlewood Park", 38.05667, -84.47425, "201 Castlewood Dr", 3, 0, "Worn, with no nets that we could see in October 2025. Light poles stand beside the courts. The city plans to rebuild the sports courts here"),
    ("Douglass Park", 38.0713, -84.50055, "726 Georgetown St", 2, 0, "Worn in October 2025, and trees hid the net lines from us. Light poles stand at the corners"),
    ("Marlboro Park", 38.08056, -84.46255, "1870 Benton Pl", 2, 0, "The lines were almost gone in October 2025 and we saw no nets. The city plans a sport court renovation here"),
  ],
}
parks = []
for group, rows in ROWS.items():
    for name, lat, lon, address, courts, pickle, note in rows:
        r = {"name": name, "area": group, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": 0,
             "reserve": 0, "walkon": 0 if group == CALL else courts}
        if pickle: r["pickleball"] = pickle
        if note: r["note"] = note
        parks.append(r)

city = {
  "city": "Lexington", "state": "KY", "gov": "City of Lexington", "checked": "2026-12-28",
  "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "Lexington" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Lexington, Kentucky: map and park list",
    "desc": "{courts} public tennis courts at {parks} city parks in Lexington, Kentucky: where they are, which have pickleball lines, and which are worn enough to call about first. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks. The nine at Addison, Castlewood, Douglass and Marlboro looked worn from the air, so call first about those.",
    "sub": "Courts are first come, first served unless a league has reserved them, the city says. We found no fee on the city's website.",
    "indoor_head": "Indoor clubs nearby",
    "indoor": "Two clubs in Nicholasville, just south of Lexington, where non-members can book a court.",
  },
  "book": {"url": TENNIS, "text": "City's list of tennis parks", "phone": "859-288-2900", "more": [["Park addresses", PLACES], ["Park projects", TRACKER]]},
  "rules": [
    ["Getting a court", "Just show up. The city says its courts are first come, first served unless they're reserved for league play. We found no way to reserve one on the city's website, and no fee. Parks & Recreation is at 859-288-2900, 8 a.m. to 5 p.m. on weekdays."],
    ["Worn courts", "Addison, Castlewood, Douglass and Marlboro parks are on the city's tennis list, but their courts looked worn on aerial photos from October 2025. We saw no nets at Addison, Castlewood or Marlboro, so call before you drive over."],
    ["Planned work", "The city's project list has work in design at three of those parks: a court replacement at Addison, a rebuild of the sports courts at Castlewood (target spring 2027) and a sport court renovation at Marlboro (target summer 2027). It doesn't say which courts are included. A satellite picture from November 16, 2026 showed no new courts at any of the three."],
    ["Hours", "City parks are open from dawn until dusk. Lit courts are an exception, the city says. Woodland Park has its own hours, posted at the park."],
    ["Lights", "The city's pages don't say which tennis courts have lights. In October 2025 we saw light poles beside the courts at Shillito, Castlewood and Douglass parks. Call to ask if they're working."],
    ["Pickleball lines", "Belleau Woods, Lansdowne-Merrick, Meadowthorpe, Mount Tabor and Southland have lines for both sports on their two courts, the city says."],
    ["Lessons", "Private lessons in the parks need an instructor permit from the city, $50 for a calendar year. The permit doesn't give anyone the courts to themselves."],
  ],
  "sources": [
    ["City of Lexington: tennis", TENNIS],
    ["City of Lexington: pickleball", PLAY + "athletics-sports/pickleball"],
    ["City of Lexington: park locations and hours", PLACES],
    ["City of Lexington: park project tracker", TRACKER],
    ["City of Lexington: parks policies", PLAY + "parks-administration/parks-recreation-policies-procedures"],
    ["City of Lexington: June 2026 news on Belleau Woods Park", "https://www.lexingtonky.gov/news/city-serves-rebuilt-sports-courts-belleau-woods-park"],
  ],
  "source_note": "We counted the courts and looked for nets on aerial photos from October 5 and 13, 2025. The courts at Belleau Woods were still being rebuilt then, so their count comes from the city. Contains modified Copernicus Sentinel data 2026.",
  "labels": [["Rupp Arena", 38.04941, -84.50236], ["Hamburg Pavilion", 38.02574, -84.41925]],
  "parks": parks, "schools": [],
  "left_off": {
    "River Hill Park": "Four pickleball courts and no tennis court on the October 2025 photo",
    "Kirklevington Park": "Not on the city's tennis list; an old slab with no tennis net on the October 2025 photo",
    "Berry Hill Park": "Basketball court on the October 2025 photo",
    "Valley Park": "Not on the city's tennis list; one old, faded court on the October 2025 photo",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks))
assert tot == (41, 15), tot
(HERE / "ky-lexington.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ky-lexington.json", tot)
