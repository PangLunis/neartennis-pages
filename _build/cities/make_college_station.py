"""College Station (Texas) public courts -> _build/cities/tx-college-station.json, which build_city_pages.py reads.
Court list, addresses, hours, lights and "not reservable": the city's own park map layers, its blog (February 2023) and its capital projects page.
Court counts and pickleball lines: aerial photos from January 17, 2026. All read December 31, 2026. Pins are ours.
University, school, club and apartment courts are left out.
Run: python3 -I _build/cities/make_college_station.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.cstx.gov/"
WORK = C + "your-government/capital-improvement-projects/"
RENT = C + "parks-recreation-culture/facilities-and-rentals/park-and-pavilion-rentals/"
MAP = "https://experience.arcgis.com/experience/0e8f97be3d544d1ab0045144a9aa968c/"
LAYER = "https://gis.cstx.gov/csgis/rest/services/_PublicUse/PublicUse_PKS/MapServer"
BLOG = "https://blog.cstx.gov/2023/02/22/5-reasons-to-take-up-tennis-as-a-fun-lifetime-sport-that-enhances-your-body-mind-and-spirit/"
WTAW = "https://wtaw.com/college-station-city-council-takes-next-step-toward-improvements-in-and-around-thomas-park/"
BRYAN = "https://www.bryantx.gov/parks-and-recreation/adult-programs"
TAMU = "https://recsports.tamu.edu/facilities/tennis-center/"

# name, lat, lon, address, zip, courts, note, page, extra
ROWS = [
  ("Bee Creek Park", 30.602807, -96.309539, "1900 Anderson St", "77840", 4, "Rebuilt in 2025 with new surfaces, lights, nets and windscreens", WORK, {}),
  ("Brian Bachmann Community Park", 30.581149, -96.293444, "1600 Rock Prairie Rd", "77845", 4, "Two courts side by side, twice. Bring your own net for pickleball", BLOG, {"pickleball": 2}),
  ("Castlegate Park", 30.548841, -96.275490, "4455 Castlegate Dr", "77845", 2, None, BLOG, {}),
  ("Stephen C. Beachy Central Park", 30.610463, -96.296102, "1000 Krenek Tap Rd", "77840", 2, "Rebuilt in 2025 with new surfaces, lights, nets and windscreens", WORK, {}),
  ("Thomas Park", 30.623228, -96.322430, "1300 James Pkwy", "77840", 2, "The city plans to start rebuilding this park in January 2027, so the courts may close", WORK, {}),
]
parks = []
for name, lat, lon, address, z, courts, note, page, extra in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": courts, "lights": True, "reserve": 0, "walkon": 0, "url": page}
    if note: r["note"] = note
    parks.append({**r, **extra})

city = {
  "city": "College Station", "state": "TX", "gov": "City of College Station", "checked": "2026-12-31", "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in College Station, Texas: map, lights and hours",
    "desc": "{courts} public tennis courts at {parks} parks in College Station, Texas, all with lights. Where they are, when the parks close, and which courts are about to be rebuilt. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in College Station, Texas. They all have lights.",
    "sub": "Bee Creek and Brian Bachmann have four each. The courts at Bee Creek and Central Park were rebuilt in 2025.",
    "lit_head": "Courts with lights",
  },
  "book": {
    "url": MAP, "text": "The city's park map", "phone": "979-764-3486",
    "more": [["What the city is rebuilding", WORK]],
  },
  "rules": [
    ["Can I reserve a court?", "No. The city's map data lists every one of these courts as not reservable, so it's first come, first served. We found no charge to play."],
    ["Hours", "Parks open at 5 a.m. Bee Creek and Central Park close at 1 a.m. Castlegate and Thomas close at 11 p.m. For Brian Bachmann, the city's map says 11 p.m. and its 2023 tennis list says 1 a.m."],
    ["Thomas Park", "The city says it expects to start work here in January 2027. Local news reported in May 2026 that the plan pays for changing the two tennis courts into one tennis court and three pickleball courts. Call 979-764-3486 before you go."],
    ["Pickleball", "Anderson Park, 900 Anderson St, has three courts for pickleball and futsal that opened in May 2025. Two of the tennis courts at Brian Bachmann have pickleball lines too."],
    ["Covered courts in Bryan", "The Bryan Tennis Center, 2496 Austin's Colony Parkway, has three covered tennis courts with lights, open 6 a.m. to 10 p.m. every day. You need a membership from the City of Bryan. For one person living outside Bryan it's $60 for three months or $216 a year."],
    ["Texas A&M", "The Omar Smith Instructional Tennis Center on campus has 15 tennis courts for classes and Rec Sports members, so we don't count them."],
    ["School courts", "The high schools and some middle schools have tennis courts. We found nothing that says when the public can use them, so we don't count them."],
    ["Questions", "Call College Station Parks and Recreation at 979-764-3486."],
  ],
  "sources": [
    ["City of College Station: tennis courts at its parks, 2023", BLOG],
    ["City of College Station: building projects", WORK],
    ["City of College Station: map data for parks and courts", LAYER],
    ["WTAW: Thomas Park plan, May 2026", WTAW],
    ["City of Bryan: Bryan Tennis Center", BRYAN],
    ["Texas A&M Rec Sports: tennis center", TAMU],
  ],
  "source_note": "We checked every court count on aerial photos from January 2026.",
  "sources_differ": [
    "Brian Bachmann: the city's map layer says the park closes at 11 p.m.; its 2023 blog says curfew 1-5 a.m.",
    "Bee Creek: the 2023 blog and the map layer say pickleball; the rebuilt courts show no pickleball lines on the January 2026 photo and WTAW reported the contract had none",
    "Brian Bachmann: the 2023 blog says 8 pickleball courts; the photo shows lines on the two southeast courts",
  ],
  "labels": [
    ["Texas A&M University", 30.6150, -96.3410],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Texas A&M University": "15 courts for classes and Rec members, 12 varsity courts at the Mitchell Tennis Center",
    "A&M Consolidated High, College Station High, Wellborn Middle, College Station Middle and the courts on Holik St": "No word on public use",
    "Pebble Creek Country Club": "Members",
    "Apartment, condo and neighborhood association courts": "Private",
    "Anderson Park": "Pickleball and futsal only",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (14, 5, 14), tot
(HERE / "tx-college-station.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("tx-college-station.json", tot)
