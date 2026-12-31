"""Santa Ana (California) public courts -> _build/cities/ca-santa-ana.json, which build_city_pages.py reads.
Places: the city's sports page and park pages, plus the court table in its 2022 Parks Master Plan. Court counts and light poles: aerial photos from April 9 and 10, 2026.
Tennis center hours: the city's own pages. The 30 days: the city's Athletic Facility Use Allocation Guide. All read Dec 31, 2026. ZIP codes: the Census address file. Pins are ours.
School, college, neighborhood and apartment courts are left out.
Run: python3 -I _build/cities/make_santa_ana.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://santa-ana.gov/"
SPORTS = S + "sports/"
RESERVE = S + "athletic-facility-reservations/"
PLAN = S + "read-the-parks-master-plan"
MACH = S + "locations/neal-machander-tennis-center"
MACH_NEWS = S + "neal-machander-tennis-center-hours/"

# name, lat, lon, address, zip, courts, courts with lights, courts with pickleball lines, extra fields
ROWS = [
  ("Cabrillo Tennis Center", 33.7515, -117.8411, "800 N Cabrillo Park Dr", "92701", 12, 10, 0,
   {"surface": "9 hard, 3 red clay", "phone": "714-541-0503", "note": "Run by MatchPoint Tennis Academy. Call for court times and prices"}),
  ("Neal Machander Tennis Center", 33.7451367, -117.8754761, "614 W 1st St", "92701", 10, 10, 0,
   {"url": MACH, "note": "Open to the public 6 to 9 p.m. Monday to Friday, and 9 a.m. to 9 p.m. on weekends. Three pickleball courts are here too"}),
  ("Sandpointe Park", 33.6995168, -117.8721465, "3700 S Birch St", "92707", 2, 2, 2, {"url": S + "sandpointe-park/"}),
  ("Santiago Park", 33.7728211, -117.8615377, "600 E Memory Ln", "92706", 2, 2, 2,
   {"url": S + "santiago-park/", "note": "The park's page says its tennis courts can be reserved"}),
  ("Windsor Park", 33.7311033, -117.9078626, "2915 W La Verne Ave", "92704", 2, 2, 2, {"url": S + "windsor-park/"}),
  ("Cabrillo Park", 33.7514913, -117.8392249, "1820 E Fruit St", "92701", 1, 1, 1,
   {"url": S + "cabrillo-park/", "note": "Across the street from the Cabrillo Tennis Center"}),
  ("Morrison Park", 33.7747188, -117.8793988, "2801 N Westwood Ave", "92706", 1, 1, 0,
   {"url": S + "morrison-park/", "note": "Four pickleball courts are next to it"}),
  ("Portola Park", 33.766554, -117.844297, "1700 E Santa Clara Ave", "92705", 1, 1, 1, {"url": S + "portola-park/"}),
]
parks = []
for name, lat, lon, address, z, courts, lit, pb, extra in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "lights": True}
    if pb: r["pickleball"] = pb
    r.update(extra)
    parks.append(r)

city = {
  "city": "Santa Ana", "state": "CA", "gov": "City of Santa Ana", "checked": "2026-12-31", "parks_word": "places",
  "words": {
    "title": "Public tennis courts in Santa Ana, California: map, lights and tennis center hours",
    "desc": "{courts} public tennis courts at {parks} places in Santa Ana, California, 29 of them with lights. Two tennis centers, three red clay courts, six city parks, and when each one is open. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Santa Ana, California, and 29 of them have lights. Most are at the city's two tennis centers, and three of those are red clay.",
    "sub": "The Neal Machander center opens to the public in the evening on weekdays, and from 9 a.m. to 9 p.m. on weekends. The parks are open from 6 a.m. to 10 p.m. every day.",
    "lit_head": "Courts with lights",
    "day_head": "Courts without lights",
  },
  "book": {
    "url": RESERVE, "text": "Ask the city to reserve a court", "phone": "714-571-4225",
    "more": [["The city's list of parks with tennis", SPORTS], ["Neal Machander hours", MACH]],
  },
  "rules": [
    ["Park hours", "The six city parks are open from 6 a.m. to 10 p.m. every day."],
    ["Neal Machander Tennis Center", "Open to the public from 6 to 9 p.m. Monday to Friday, and from 9 a.m. to 9 p.m. on Saturday and Sunday."],
    ["Cabrillo Tennis Center", "MatchPoint Tennis Academy runs these courts. Call 714-541-0503 for hours, prices and how to book, and ask about the red clay."],
    ["Lights", "We saw light poles at all eight places on aerial photos from April 2026. The city's park pages don't say how late the tennis lights stay on."],
    ["Can I reserve a court?", "The city says its tennis courts can be reserved, but how many depends on the park. Call the Reservations Office at 714-571-4225, Monday to Thursday, 8 a.m. to 5 p.m. Requests have to be in at least 30 days ahead."],
    ["Pickleball", "Eight of the park courts have pickleball lines painted on them. Morrison Park and the Neal Machander center have separate pickleball courts."],
    ["Indoor tennis", "We don't know of any indoor tennis courts in or near Santa Ana."],
    ["School courts", "Santa Ana College and several high schools have courts. We couldn't find a page that says the public can use them, so we don't count them."],
    ["Private courts", "Several neighborhoods and apartment complexes have their own courts for the people who live there, so we don't count those."],
  ],
  "sources": [
    ["City of Santa Ana: sports, with the list of parks that have tennis", SPORTS],
    ["City of Santa Ana: Neal Machander Tennis Center", MACH],
    ["City of Santa Ana: Neal Machander weekday hours", MACH_NEWS],
    ["City of Santa Ana: athletic facility reservations", RESERVE],
    ["City of Santa Ana: Parks Master Plan, 2022", PLAN],
    ["City of Santa Ana: Santiago Park", S + "santiago-park/"],
  ],
  "source_note": "We counted the courts on aerial photos from April 2026. The city's 2022 plan lists 30. Since then one court at Morrison Park and one at Neal Machander have become pickleball courts, and Cabrillo has three clay courts that aren't in the plan.",
  "sources_differ": [
    "The Parks Master Plan (2022, Table A-1) lists 30 tennis courts: Morrison 2 (1 on the April 2026 photos), Neal Machander 11 (10), Cabrillo Tennis Center 9 (12 with the clay courts)",
    "The plan's sports lighting column is blank for these parks, so the lights are from the photos. At Cabrillo Tennis Center only one lamp pole shows between the two east clay courts, so those two are not counted as lit",
    "The Neal Machander page gives weekend hours. The city's October 2026 news post only gives the weekday ones",
  ],
  "labels": [
    ["Downtown", 33.7475, -117.8677],
    ["South Coast Metro", 33.6975, -117.8860],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Santa Ana College, Segerstrom, Century and Valley high schools, McFadden and Fitz": "Schools: no official page about public play",
    "South Coast Racquet Club apartments, St. Albans and other neighborhood courts": "Residents",
    "10th and Flower Street Park": "New city park, being built, no tennis planned",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (31, 8, 29), tot
assert sum(r.get("pickleball", 0) for r in parks) == 8, "pickleball lines"
(HERE / "ca-santa-ana.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ca-santa-ana.json", tot)
