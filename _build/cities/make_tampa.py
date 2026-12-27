"""Tampa park courts -> _build/cities/fl-tampa.json, which build_city_pages.py reads.
City parks, addresses, court numbers, hours and fees: the city's tennis page (updated Nov 23, 2026). Alexander Park and Skyway: Hillsborough County's own park pages. Lights: the city's Copeland Park page and the county's tennis list; Freedman is open to 9 p.m. and has light poles.
Courts were checked by eye on aerial photos from February 2023. Where the city now lists fewer courts than the photo, the city's number is used. Pins are ours. All read Dec 27, 2026.
School courts, homeowners' and condo courts, colleges, private clubs and courts outside the city limits are left out.
Run: python3 -I _build/cities/make_tampa.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
TENNIS = "https://www.tampa.gov/parks-and-recreation/activities-recreation/athletics/tennis"
PICKLE = "https://www.tampa.gov/parks-and-recreation/activities-recreation/athletics/pickleball"
CLOSED = "https://www.tampa.gov/parks-and-recreation/advisories-and-notices"
COPELAND, LANE = "https://www.tampa.gov/parks-and-recreation/featured-parks/copeland-park", "https://www.tampa.gov/parks-and-recreation/featured-parks/riverfrontpark"
COUNTY = "https://hcfl.gov/residents/parks-and-leisure/outdoor-recreation/tennis"

# name, lat, lon, address, courts, courts with lights, note, park page
ROWS = [
  ("Al Barnes Park", 27.96941, -82.42445, "2902 N 32nd St", 1, 0, "4 pickleball courts too", None),
  ("Alexander Park", 27.99936, -82.51395, "5620 N Lois Ave", 2, 0, "A county park. The courts looked worn in February 2023", "https://hcfl.gov/locations/alexander-park"),
  ("Cal Dickson Tennis Center", 27.93277, -82.51129, "4011 W Watrous Ave", 8, 0, "The city lists a contracted tennis instructor on 2 of the courts", None),
  ("Copeland Park", 28.04898, -82.44098, "11001 N 15th St", 3, 3, "The park closes at sunset. 4 pickleball courts too", COPELAND),
  ("Forest Hills Park", 28.04643, -82.46455, "724 W 109th Ave", 2, 0, "Rebuilt since our photo, so our pin marks the park, not the courts. 2 pickleball courts too", None),
  ("Highland Pines Park", 27.97007, -82.40639, "4505 E 21st Ave", 1, 0, "4 pickleball courts too", None),
  ("Himes Avenue Sports Complex", 27.90009, -82.50332, "4501 S Himes Ave", 4, 0, "The city lists contracted tennis instructors on 2 of the courts", None),
  ("Julian B. Lane Riverfront Park", 27.95294, -82.46814, "1001 N Boulevard", 6, 0, "The city calls 4 of these courts permanent and 2 \"interchangeable\". 2 pickleball courts too", LANE),
  ("Macfarlane Park", 27.95763, -82.49580, "1700 N MacDill Ave", 2, 0, "8 pickleball courts too", None),
  ("Port Tampa Park", 27.86876, -82.52361, "4702 W McCoy St", 2, 0, "Check before you go: the city's tennis page says \"Closed Sept. 6 to resolve drainage issue\" and gives no year or reopening date", None),
  ("Rowlett Park", 28.02819, -82.42996, "2401 E Yukon St", 4, 0, "8 pickleball courts too", None),
  ("Sandra W. Freedman Tennis Complex", 27.93370, -82.45542, "59 Columbia Dr", 8, 8, "Pay to play, open to 9 p.m. on weekdays. Practice wall", None),
  ("Skyway Sports Complex", 27.97431, -82.54986, "3901 George Rd", 2, 2, "On the county's tennis list. The park closes at sunset", "https://hcfl.gov/locations/skyway-sports-complex"),
]
parks = []
for name, lat, lon, address, courts, lit, note, page in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "note": note}
    if page: r["url"] = page
    if "Freedman" in name: r["phone"] = "813-259-1664"; r["surface"] = "Clay"
    parks.append(r)

city = {"city": "Tampa", "state": "FL", "gov": "City of Tampa", "checked": "2026-12-27", "parks_word": "city and county parks",
  "words": {"title": "Public tennis courts in Tampa: map, lights, clay courts and prices",
    "desc": "{courts} public tennis courts at {parks} city and county parks in Tampa: where they are, which have lights, and what the city's clay courts cost. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city and county parks.", "sub": "The city's hard courts are first come, first served, sunrise to sunset. For tennis after dark there are 8 clay courts on Davis Islands, open to 9 p.m. on weekdays, from $4.30 to $6.45 a person.",
    "lit_head": "Courts with lights", "day_head": "Courts for daytime play"},
  "book": {"url": TENNIS, "text": "City tennis page", "phone": "813-259-1664", "more": [["Park closures", CLOSED]]},
  "rules": [
    ["Hard courts", "The city says its outdoor hard courts are first come, first served, open from sunrise to sunset."],
    ["Clay courts", "The Sandra W. Freedman Tennis Complex has 8, with staff on site. Monday to Friday 8 a.m. to 9 p.m., Saturday and Sunday 8 a.m. to 6 p.m. Call to reserve: 813-259-1664."],
    ["Clay court prices", "Adults pay $6.45 a person at prime time and $5.38 at other times. Seniors and youth pay $5.38 and $4.30. Prime time is 9 a.m. to noon and 4 to 9 p.m. Monday to Friday, and 8 a.m. to noon and 4 to 6 p.m. on weekends."],
    ["Lights", "We only list lights where the city or the county says so, or where the courts stay open after dark. We saw light poles at most of the other city courts too, but the city says its hard courts close at sunset."]],
  "sources": [["The city's tennis page", TENNIS], ["its pickleball page", PICKLE], ["its Copeland Park page", COPELAND], ["the county's tennis list", COUNTY]],
  "source_from": "the city and the county",
  "source_note": "We checked the courts on aerial photos from February 2023, so a court changed since then may differ. Where the city now lists fewer tennis courts than the photo shows, we use the city's number.",
  "sources_differ": ["Copeland Park: its park page says four tennis courts; the city's tennis page says three, and the photo shows three beside 4 pickleball courts",
    "Al Barnes, Highland Pines and Macfarlane: the February 2023 photo shows more tennis courts (2, 2 and 4); the city now lists 1, 1 and 2 and new pickleball courts",
    "Forest Hills Park: the photo shows only construction; the city's October 2023 news and its November 2026 tennis page name the new courts",
    "Cal Dickson and Himes: the city's park map layer says the parks are open to 10 p.m.; its tennis page says hard courts close at sunset",
    "Port Tampa Park: the closing note isn't on the city's closures page of December 23, 2026",
    "Skyway: the federal protected areas map (PAD-US, https://doi.org/10.5066/P96WBCHS) shows it as city land; the county has the park page"],
  "labels": [["Downtown", 27.9477, -82.4584], ["Ybor City", 27.9600, -82.4412], ["Westshore", 27.9473, -82.5274], ["Sulphur Springs", 28.0253, -82.4509], ["New Tampa", 28.1280, -82.3697], ["Tampa Airport", 27.9792, -82.5349], ["MacDill AFB", 27.8436, -82.5029]],
  "parks": parks, "schools": [], "left_off": {"Independence Park, Harbor Bay": "2 courts on the photo; not on the city's or the county's list"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (45, 13, 3), (courts, len(parks), lit)
(HERE / "fl-tampa.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
