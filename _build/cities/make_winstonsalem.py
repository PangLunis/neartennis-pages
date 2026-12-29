"""Winston-Salem public courts -> _build/cities/nc-winston-salem.json, which build_city_pages.py reads.
City places, court counts and lights: the city's park map (Athletic Courts layer) and its list of parks with tennis courts.
Union Cross Park: Forsyth County's own park pages. Joe White Tennis Center: the city's tennis page and the operator's site.
Every court and net was also looked at on October 2025 aerial photos. All read Dec 29, 2026.
School, university, club, apartment and homeowners' courts are left out.
Run: python3 -I _build/cities/make_winstonsalem.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.cityofws.org/"
TENNIS, PARKS, PICKLE = C + "1960/Tennis", C + "932/Parks", C + "3448/Court-Locations"
MAP = "https://experience.arcgis.com/experience/2455f9178c214697be6acbe045240161"
CENTER = "https://servefirstracquetsports.com/"
MEMBER = CENTER + "membership/"
F = "https://www.forsyth.cc/parks/"
UC, UCF, UCR = F + "UnionCross/facilities.aspx", F + "UnionCross/fees.aspx", F + "UnionCross/rules.aspx"
TANGLE = F + "Tanglewood/tennis.aspx"

LIT, DAY = "Parks with lights", "More city courts"
# name, lat, lon, address, courts, lit, practice wall, tennis courts with pickleball lines, note, link, phone
ROWS = {
  LIT: [
    ("Hanes Park (Joe White Tennis Center)", 36.09891, -80.26350, "625 W End Blvd", 20, 20, 1, 0, "Fourteen clay courts and six hard. Book online with a free account, or call. Open 8 a.m. to 8 p.m. Monday to Thursday, 9 a.m. to 3 p.m. Saturday and noon to 6 p.m. Sunday. Closed Friday", CENTER, "336-727-2137"),
    ("Bolton Park", 36.06831, -80.29281, "1590 Bolton St", 3, 3, 0, 0, None, None, None),
    ("Central Park", 36.08189, -80.24008, "801 E Salem Ave", 5, 5, 0, 0, None, None, None),
    ("Fourteenth Street Park", 36.11139, -80.22205, "2020 E 14th St", 3, 3, 0, 0, None, None, None),
    ("Granville Park", 36.08389, -80.25129, "700 Granville Dr", 4, 4, 1, 0, None, None, None),
    ("Leinbach Park", 36.11911, -80.32095, "3511 Sally Kirk Rd", 3, 3, 1, 0, None, None, None),
    ("Miller Park", 36.08541, -80.28214, "400 Leisure Ln", 4, 4, 1, 0, None, None, None),
    ("Parkland Park", 36.05331, -80.25442, "1660 Brewer Rd", 6, 6, 1, 0, None, None, None),
    ("Piney Grove Park", 36.15664, -80.27005, "4725 Indiana Ave", 1, 1, 0, 0, None, None, None),
    ("Reynolds Park", 36.08716, -80.20387, "2450 Reynolds Park Rd", 2, 2, 1, 2, None, None, None),
    ("South Fork Park", 36.08502, -80.32577, "4403 Country Club Rd", 3, 3, 1, 0, None, None, None),
    ("Union Cross Park", 36.04436, -80.13545, "1935 Union Cross Rd", 3, 2, 0, 3, "A Forsyth County park. $5 an hour, or $8 an hour for lessons or teams. Call to reserve", UC, "336-703-2500"),
  ],
  DAY: [
    ("Ardmore Park", 36.07910, -80.27495, "1021 Melrose St", 2, 0, 0, 0, None, None, None),
    ("Griffith Park", 36.04044, -80.26759, "1471 W Clemmonsville Rd", 3, 0, 0, 0, None, None, None),
    ("Helen Nichols Park", 36.13352, -80.20759, "3521 Carver School Rd", 6, 0, 1, 0, None, None, None),
    ("Jerry King Park", 36.15798, -80.23334, "976 Motor Rd", 2, 0, 0, 0, None, None, None),
    ("Kimberley Park", 36.11770, -80.25389, "2001 Pittsburgh Ave", 3, 0, 0, 0, "Some cracks on an October 2025 aerial photo", None, None),
    ("Oak Summit Park", 36.17155, -80.25353, "406 Oak Summit Rd", 1, 0, 0, 0, "Six pickleball courts beside it", None, None),
    ("Polo Park", 36.12860, -80.29812, "1850 Polo Rd", 3, 0, 0, 0, "These courts aren't on the city's court map, so we don't know if they have lights. We saw none on an October 2025 aerial photo", None, None),
    ("Shaffner Park", 36.10432, -80.30572, "900 Yorkshire Rd", 2, 0, 1, 0, "Six pickleball courts beside them", None, None),
  ],
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, wall, pb, note, url, phone in rows:
        r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "area": area}
        if wall:
            r["backboard"] = True
        if pb:
            r["pickleball"] = pb
        if note:
            r["note"] = note
        if url:
            r["url"] = url
        if phone:
            r["phone"] = phone
        if lit:
            r["lights"] = True
        parks.append(r)

city = {
  "city": "Winston-Salem", "state": "NC", "gov": "City of Winston-Salem", "checked": "2026-12-29",
  "parks_word": "parks", "indoor_miles": 30,
  "groups": list(ROWS), "locality": {g: "Winston-Salem" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Winston-Salem, NC: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} parks in Winston-Salem, North Carolina: which have lights, which are free, how to book the clay courts at Hanes Park. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Winston-Salem, North Carolina. Twelve of those parks have lights.",
    "sub": "The city says its courts are free and first come, first served, except at the Joe White Tennis Center in Hanes Park.",
    "indoor_head": "Nearest indoor tennis",
    "indoor": "The closest indoor center we know of that isn't only for members is in Greensboro, about 28 miles east. Taylor Tennis Center in Clemmons has six indoor courts, but its site doesn't say if non-members can play, so call first: 336-766-9195.",
  },
  "book": {
    "url": CENTER, "text": "Joe White Tennis Center: courts and booking", "phone": "336-727-2137",
    "more": [["Joe White membership prices", MEMBER], ["Union Cross Park court fees", UCF]],
  },
  "rules": [
    ["City courts", "The city says all its tennis courts are free and first come, first served, except the ones at Joe White Tennis Center. The center can reserve other city courts for its tennis programs."],
    ["Joe White Tennis Center", "Serve First Racquet Sports runs the center for the city. Its site has yearly memberships that cover court booking: $250 for an adult, $200 for ages 5 to 17 or 55 and over, and $500 for a family. We found no price for a single visit, so call and ask."],
    ["Union Cross Park", "Forsyth County runs this one. Two of its three courts have lights, and all three are for tennis and pickleball. The county's parks are open sunrise to sunset unless a sign says otherwise."],
    ["City park hours", "The city says all its parks are open from 7 a.m. to 10:30 p.m."],
    ["Lights", "The city's court map says which of its parks have lights. The city doesn't say when they go on and off."],
    ["Just outside the city", "Tanglewood Park in Clemmons, a county park, has tennis courts too. Call 336-778-6260 to reserve one, and ask the price. The park charges $2 to drive in."],
    ["Where the lists differ", "The city's tennis page says it has 112 courts and its parks page says 80. We counted 76 at 19 city parks: 73 on the city's court map, plus three at Polo Park. The city's park list also names six parks where we saw no court ready for tennis in October 2025. Little Creek, Old Town and Sedge Garden have pickleball courts now, Weston has a faded court with no net, and we saw no tennis court at Happy Hill or Hathaway. The court map marks the Hanes Park courts as closed, but the tennis center lists open hours."],
  ],
  "sources": [
    ["City of Winston-Salem: tennis", TENNIS],
    ["City of Winston-Salem: parks and what each one has", PARKS],
    ["City of Winston-Salem: court map", MAP],
    ["City of Winston-Salem: pickleball courts", PICKLE],
    ["Joe White Tennis Center: hours and booking", CENTER],
    ["Joe White Tennis Center: memberships", MEMBER],
    ["Forsyth County: Union Cross Park courts", UC],
    ["Forsyth County: Union Cross Park fees", UCF],
    ["Forsyth County: Union Cross Park rules", UCR],
    ["Forsyth County: Tanglewood tennis", TANGLE],
    ["Forsyth County: Tanglewood Park", "https://www.forsyth.cc/parks/Tanglewood/"],
  ],
  "source_from": "these public pages",
  "source_note": "We compared the counts with aerial photos from October 2025, and with satellite pictures from 2025 and 2026. Contains modified Copernicus Sentinel data 2026.",
  "labels": [
    ["Waughtown", 36.0660, -80.2080],
    ["Wake Forest University", 36.1370, -80.2700],
    ["Salem Lake", 36.1019, -80.1683],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Little Creek Park": "On the city's tennis list; pickleball courts only, October 2025 photo and the city's pickleball page",
    "Old Town Park": "On the city's tennis list; pickleball courts only, October 2025 photo and the city's pickleball page",
    "Sedge Garden Park": "On the city's tennis list; pickleball courts only, October 2025 photo and the city's pickleball page",
    "Weston Park": "Half a worn slab with faded tennis lines and no net, October 2025 photo",
    "Happy Hill Park": "On the city's tennis list; no tennis court on an October 2025 photo",
    "Hathaway Park": "On the city's tennis list; no tennis court on an October 2025 photo",
    "Tanglewood Park": "In Clemmons, outside the city",
    "School, university, club, apartment and homeowners' courts": "Not city or county parks",
  },
  "sources_differ": ["Tennis page 112 courts, parks page 80, court map 73; we count 76 city courts and 3 county courts"],
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (79, 20, 56), tot
assert sum(1 for r in parks if r["lit"]) == 12
assert sum(r["courts"] for r in parks if r["name"] != "Union Cross Park") == 76
(HERE / "nc-winston-salem.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(tot)
