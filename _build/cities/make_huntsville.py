"""Huntsville public courts -> _build/cities/al-huntsville.json, which build_city_pages.py reads.
Places, addresses, hours and prices: the City of Huntsville's tennis, park and community center pages, its winter 2026-2027 program guide, and the Huntsville Tennis Center's own site.
Courts were counted by eye on aerial photos from January 27, 2026. Pins are ours. All read Dec 28, 2026.
School courts, private clubs, neighborhood associations and apartment courts are left out.
Run: python3 -I _build/cities/make_huntsville.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://www.huntsvilleal.gov/environment/parks-recreation/"
CITY, FIND = P + "recreation/tennis/", P + "parks-and-nature/find-a-park/"
MOON = P + "recreation/recreation-centers/sandra-moon-community-complex/"
LAKE = P + "recreation/recreation-centers/lakewood-community-center/"
GUIDES = "https://www.huntsvilleal.gov/parks-recreation-program-guides/"
HTC = "https://huntsvilletenniscenter.com/"

# name, lat, lon, address, courts, courts with lights, walk-on only, note, page, phone
ROWS = [
  ("Huntsville Tennis Center", 34.68591, -86.59063, "2315 Becky Peirce Dr SW", 40, 40, False, "30 clay and 10 hard courts in John Hunt Park. The city lists 8 a.m. to 10 p.m. Monday to Thursday, 8 a.m. to 8 p.m. Friday and Saturday, noon to 6 p.m. Sunday", CITY, "256-883-3986"),
  ("Sandra Moon Community Complex", 34.66134, -86.53718, "7901 Bailey Cove Rd SE", 4, 4, True, "Pickleball has its own lighted courts here", MOON, None),
  ("Archer Park", 34.69603, -86.61322, "3315 Archer Dr SW", 2, 0, True, "Both nets were up on a January 2026 photo, but we couldn't make out any lines", None, None),
  ("Buchanan Park", 34.62367, -86.57714, "10044 Fielding Dr SW", 2, 0, True, "Old courts under trees, with very faint lines on a January 2026 photo", None, None),
  ("California Street Park", 34.72499, -86.57475, "708 California St SE", 2, 0, True, "The paint looked worn on a January 2026 photo", None, None),
  ("Kent Robertson Park", 34.65785, -86.58072, "7620 Logan Dr SW", 1, 0, True, "One tennis court next to a basketball court. Pickleball has its own 2 courts", None, None),
  ("Lakewood Park", 34.77425, -86.58978, "2225 York Rd NW", 2, 0, True, "By the Lakewood Community Center", LAKE, None),
  ("Philpot Park", 34.75035, -86.57033, "1211 Philpot Ave NE", 2, 0, True, "We could see only one net on a January 2026 photo", None, None),
  ("Willow Park", 34.64192, -86.53917, "1928 Aftonbrae Dr SE", 2, 0, True, None, None, None),
]
parks = []
for name, lat, lon, address, courts, lit, walk, note, page, phone in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
         "reserve": 0, "walkon": courts if walk else 0}
    if note:
        r["note"] = note
    if name == "Willow Park":
        r["pickleball"] = 2
    if page:
        r["url"] = page
    if phone:
        r["phone"] = phone
    parks.append(r)

city = {
  "city": "Huntsville", "state": "AL", "gov": "City of Huntsville", "checked": "2026-12-28",
  "parks_word": "city parks and centers",
  "words": {
    "title": "Public tennis courts in Huntsville, Alabama: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks and centers in Huntsville, Alabama: where they are, which have lights, and what it costs to play. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and centers.",
    "sub": "The Huntsville Tennis Center has 40 of the courts, all with lights, for $10 a person for two hours. The city says its other courts are first come, first served.",
    "lit_head": "Courts with lights",
    "day_head": "Courts without confirmed lights",
    "indoor_head": "Indoor tennis nearby",
  },
  "book": {
    "url": HTC + "player-rates/", "text": "Prices at the Huntsville Tennis Center", "phone": "256-883-3986",
    "more": [["The city's tennis page", CITY], ["The city's list of parks", FIND]],
  },
  "rules": [
    ["Prices at the tennis center", "Since October 1, 2026, a court costs $10 a person for two hours, or $5 if you are 18 or under. You pay at the window. The center rents a ball machine for $12 an hour on top of the court fee."],
    ["Passes", "15 plays cost $125, 30 plays $220 and 50 plays $340. A year costs $530 for one person or $800 for a family. Seniors and juniors pay less. The play passes run out a year after you buy them."],
    ["Getting a court at the center", "The center's site doesn't say how to reserve a court, so call before a long drive."],
    ["Neighborhood parks", "The city says these courts are first come, first served. We found no fee for them on the city's pages."],
    ["Lights", "The tennis center says all its courts are lighted, and the city says the tennis courts at Sandra Moon are too. We saw light poles by the courts at Kent Robertson and Willow on aerial photos, but the city's pages don't say if they light the tennis courts."],
    ["More clay courts at the center", "The city planned 36 clay and 10 hard courts there. The center's own site lists 30 clay and 10 hard, and we use that. Satellite pictures suggest six old hard courts were turned into clay by October 2026. Ask the center if they are open."],
    ["Listed by the city, but not counted", "McGucken Park's old tennis courts were being rebuilt on a January 2026 photo, with posts set for pickleball, and we couldn't confirm that tennis is back. We saw no tennis court at Stoner, Hermitage or Mastin Lake parks. Windsor Manor Park is on the city's list too, but we couldn't find its courts."],
  ],
  "sources": [
    ["City of Huntsville: tennis", CITY],
    ["City of Huntsville: find a park", FIND],
    ["City of Huntsville: Sandra Moon Community Complex", MOON],
    ["City of Huntsville: Lakewood Community Center", LAKE],
    ["City of Huntsville: program guides", GUIDES],
    ["City of Huntsville: tennis center expansion", "https://www.huntsvilleal.gov/tennis-center-expansion-will-include-additional-courts/"],
    ["Huntsville Tennis Center: courts", HTC + "our-facility/"],
    ["Huntsville Tennis Center: prices", HTC + "player-rates/"],
    ["Huntsville Tennis Center: October 2026 prices", HTC + "announcement/"],
  ],
  "source_from": "the city and the Huntsville Tennis Center",
  "source_note": "We counted courts on aerial photos from January 27, 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Tennis center courts: the city's tennis page still lists the old 24 clay and 6 hard, and 36 soft and 10 hard when complete; the center's site lists 30 clay and 10 hard.",
    "The city's tennis page says it keeps 75 more courts around the city. Its park list and winter guide name 13 places besides the tennis center, and we could confirm 17 courts at 8 of them.",
    "Philpot and Willow are in the city's park list but have no tennis mark in the winter 2026-2027 guide. Lakewood and Sandra Moon are the other way round. All four have courts on the January 27, 2026 photo.",
  ],
  "labels": [],
  "parks": parks, "schools": [],
  "left_off": {
    "McGucken Park": "Being rebuilt on the January 27, 2026 photo with post pairs about 6 m apart; repainted by April 20, 2026 (satellite); tennis not confirmed",
    "Stoner Park": "No tennis court on the January 27, 2026 photo",
    "Hermitage Park": "No tennis court on the January 27, 2026 photo",
    "Mastin Lake Park": "No tennis court on the January 27, 2026 photo",
    "Windsor Manor Park": "Courts not found on the January 27, 2026 photo",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (57, 9, 44), tot
(HERE / "al-huntsville.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("al-huntsville.json", tot)
