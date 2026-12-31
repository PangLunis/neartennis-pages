"""Lansing, Michigan public courts -> _build/cities/mi-lansing.json, which build_city_pages.py reads.
Which parks and how many courts: Table 6 (park facilities inventory, printed pages 34-39, sideways headings, so a text search for "tennis" misses it) in the City of Lansing's 2026-2030 parks master plan: Clifford 3, Elmhurst 2, Georgetown 2, Letts 4, Moores 2, Quentin 2, Ranney 2, Wainwright 2. Also its parks page and its 2025 millage page (Elmhurst, Ranney, Clifford upgraded).
We counted every court again on aerial photos of July 21, 2025: the same, except Clifford (1 tennis + 6 pickleball, as the plan's own text says) and Moores (no nets, basketball hoops).
Pickleball lines, wear and light poles: ours, from those photos. The city says nothing about lights. All pages read Dec 31, 2026.
Pins are ours (the middle of the courts).
Re-check: Letts 4 -> 6 courts (grant application 2025), repairs at Moores and Quentin, the youth program's dates (spring session ends May 21, 2027), MSU's court price each October.
Run: python3 -I _build/cities/make_lansing_mi.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
A = "https://www.lansingmi.gov/"
PARKS, DEPT, MILL = A + "524/Parks", A + "parks-recreation", A + "2025-parks-millage-ballot-proposal-facts"
PLAN = "https://content.civicplus.com/api/assets/mi-lansing/63e4ca1a-17ff-4b3e-9ee9-94b13ec5b348"
KIDS, MSU = "https://www.tmyl.org/school-year-tennis", "https://msutennis.msu.edu/"
MID, SOUTH = "Downtown and the east side", "South side"

# name, lat, lon, address, zip, courts, courts that also have pickleball lines, note
ROWS = {
MID: [
  ("Letts Community Center", 42.73044, -84.57080, "1220 W Kalamazoo St", "48915", 4, 0, "The two courts in the middle are marked for singles only. There are lines for kids' courts too"),
  ("Ranney Park", 42.73462, -84.50447, "3201 E Michigan Ave", "48912", 2, 2, "Upgraded with the city's parks tax. Beside the skatepark"),
], SOUTH: [
  ("Elmhurst Park", 42.70755, -84.57576, "1715 Gordon Ave", "48910", 2, 2, "On the city's list of upgraded courts, but the surface looked worn on the July 2025 photo"),
  ("Georgetown Park", 42.66646, -84.57525, "6300 Haag Rd", "48911", 2, 0, None),
  ("Quentin Park", 42.71607, -84.57450, "1600 Pingree St", "48910", 2, 0, "The surface looked faded and dirty on the July 2025 photo. The city plans to repair these courts"),
  ("Wainwright Park", 42.69120, -84.59599, "4115 Stillwell Ave", "48911", 2, 0, "The surface looked worn on the July 2025 photo"),
  ("Clifford Park", 42.71154, -84.54511, "578 E Mt Hope Ave", "48910", 1, 1, "Resurfaced by the city, with six separate pickleball courts next to it"),
]}
OFF = {
  "Moores Park": "2 old tennis courts. No nets, and basketball hoops on them, in the July 2025 photo. The city plans to repair them",
  "Courts beside Lansing Catholic High School": "8 courts. We found nothing official about public play",
  "The old Eastern High School sports grounds": "6 courts. The youth tennis program uses them in summer, but we found nothing official about walking on",
  "Slater Park": "4 courts, in Lansing Township, just outside the city",
  "Hunter, Cherry Hill, Wilson and St. Joseph parks": "The courts are gone",
  "Michigan State University's outdoor courts": "East Lansing, and no official word about public play",
  "Country Club of Lansing": "Members", "Apartment courts": "Residents",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, lines, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": 0, "lights": False, "reserve": 0, "walkon": 0}
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r)

city = {"city": "Lansing", "state": "MI", "gov": "the City of Lansing", "checked": "2026-12-31", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {a: "Lansing" for a in ROWS},
  "words": {"title": "Public tennis courts in Lansing, Michigan: map, court condition and indoor tennis",
    "desc": "{courts} public tennis courts at {parks} city parks in Lansing, Michigan: where they are, which look worn, which have pickleball lines, and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Lansing, Michigan. The biggest set is the four at Letts Community Center, just west of downtown.",
    "sub": "Ranney Park on the east side has two more in good shape. We didn't find a fee or a booking system for any of the city's courts. When it's cold, the MSU Tennis Center has eight indoor courts that anyone can rent.",
    "indoor_head": "Indoor tennis in Lansing",
    "indoor": "The MSU Tennis Center is open to everyone, with no membership. The other indoor clubs around Lansing are for members and their guests: Court One's two clubs and the Michigan Athletic Club."},
  "indoor_miles": 9.0, "indoor_pages": [["Michigan", "/indoor-tennis/michigan/"]],
  "book": {"url": PARKS, "text": "The city's parks page", "phone": "517-483-4277", "more": [["Kids' tennis program", KIDS], ["MSU Tennis Center", MSU]]},
  "rules": [
    ["Playing in the parks", "The city's parks pages don't mention a court fee or a way to book a tennis court. For questions, Parks and Recreation is at 517-483-4277, Monday through Friday from 8:30 a.m. to 5 p.m."],
    ["Lights", "The city doesn't say that any of its tennis courts have lights. In the July 2025 photo there are light poles beside the courts at Letts and Wainwright, but we don't know if they work."],
    ["Court condition", "Letts and Ranney looked good on the July 2025 photo. Elmhurst and Wainwright looked worn and Quentin looked faded. The city's 2026-2030 parks plan includes repairs at Quentin Park."],
    ["More courts at Letts", "In 2025 the city applied for a $400,000 grant to go from four courts to six at Letts, with a better surface. Its parks plan doesn't say yet if the money was approved."],
    ["Pickleball", "Both courts at Ranney and Elmhurst and the one at Clifford have pickleball lines too. Clifford also has six courts just for pickleball."],
    ["Lessons for kids", "Teaching & Mentoring Young Leaders runs kids' tennis with the city. Thursday classes at Letts for ages 6 to 10 start January 7, 2027 and cost $65 for Lansing residents and $100 for others. Friday Night Tennis at the Michigan Athletic Club, for ages 7 to 18, starts January 8 and costs $70 or $100. You sign up for a waitlist first."],
    ["Indoor courts", "The MSU Tennis Center charges the public $39 an hour for a court. You can book up to three days ahead, online or at 517-355-2209. Its hours change around university breaks, so check before you go."],
    ["Moores Park", "The city's plan lists two tennis courts there, but they had basketball hoops and no tennis nets in the July 2025 photo, so we didn't count them. The city plans to repair them for tennis, pickleball or both."],
    ["School courts", "There are eight courts beside Lansing Catholic High School and six on the old Eastern High School sports grounds. We found nothing official that says anyone can walk on, so we left them out."]],
  "sources": [["parks", PARKS], ["Parks and Recreation", DEPT], ["parks tax projects", MILL], ["2026-2030 parks plan (PDF)", PLAN]],
  "source_from": "the City of Lansing",
  "source_note": "The court counts are in the parks plan's own table, on pages 34 to 39. We also counted every court, and checked the lines and the surfaces, on aerial photos from July 21, 2025. The counts match except at Clifford Park and Moores Park. The table still lists three tennis courts at Clifford, but the same plan says the city turned them into one tennis court and six for pickleball, and that's what the photo shows.",
  "sources_differ": ["Clifford Park: 3 tennis courts in the parks plan's table; 6 pickleball courts and 1 tennis court in the same plan's text and on the July 2025 photo. Counted as 1.", "Moores Park: 2 tennis courts in the table; basketball hoops and no nets on the July 2025 photo. Not counted."],
  "labels": [["Saginaw St", 42.7407, -84.5400], ["Holmes Rd", 42.6974, -84.5468], ["Jolly Rd", 42.6831, -84.5772], ["Miller Rd", 42.6693, -84.5441]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (15, 7, 0, 5), got
(HERE / "mi-lansing.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks")
