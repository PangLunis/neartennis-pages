"""Sioux Falls, South Dakota public courts -> _build/cities/sd-sioux-falls.json, which build_city_pages.py reads.
Which parks: the eight whose own pages on siouxfalls.gov list tennis, the same eight as in the city's 2026 park matrix. Counts and
pins: the city's map inventory, checked on aerial photos from April 21, 2026. Lights: Tomar from news stories, McKennan and Kuehn
from the light poles on those photos. All read Dec 30, 2026. School, university, club, HOA and apartment courts are left out.
Run: python3 -I _build/cities/make_sioux_falls.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://www.siouxfalls.gov/"
PARK = G + "activities-recreation/parks-trails/directory/parks/"
MATRIX = G + "files/assets/public/v/3/parks-and-recreation/parks/park-matrix-for-website-2026.pdf"
OPENED = "https://pigeon605.com/tomar-park-tennis-complex-ready-for-play/"
AWARD = "https://pigeon605.com/improved-tomar-park-brings-more-upgrades-national-tennis-honor/"
VISIT = "https://www.experiencesiouxfalls.com/sports/facilities/tennis"
LIT, DAY = "Courts with lights", "Daytime courts"

# name, lat, lon, address, courts, lit, pickleball lines on, backboard, note, page
ROWS = {
 LIT: [
  ("Tomar Park", 43.50816, -96.72508, "100 W Twin Oaks Rd", 12, 12, 0, 0, "The city's biggest group of courts, opened in 2022, with shade and two small practice courts with backboards. It's also called the GreatLIFE Cares Foundation Tennis Complex", "tomar"),
  ("McKennan Park", 43.53312, -96.72185, "400 E 26th St", 8, 8, 0, 0, "Two small practice areas with backboards are next to the courts", "mckennan"),
  ("Kuehn Park", 43.51913, -96.80398, "2501 S Kuehn Park Rd", 8, 8, 0, 0, "On the west side of the city, in four fenced pairs", "kuehn"),
 ],
 DAY: [
  ("Frank Olson Park", 43.53799, -96.67557, "4001 E 16th St", 3, 0, 0, 0, "On the east side of the city", "frank-olson"),
  ("Laurel Oak Park", 43.50636, -96.68532, "3301 E 49th St", 2, 0, 0, 0, "Eight smaller courts for pickleball and junior tennis are right next to them", "laurel-oak"),
  ("Lewis Park", 43.50212, -96.70299, "1801 E 54th St", 2, 0, 0, 0, "", "lewis"),
  ("Menlo Park", 43.53455, -96.73916, "1200 S Menlo Ave", 2, 0, 2, 0, "", "menlo"),
  ("Mansor-Pioneer Park", 43.56602, -96.7030, "1800 E Walnut St", 1, 0, 0, 0, "An old, worn concrete court. We couldn't see any lines on it on a photo from April 2026", "mansor-pioneer"),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, c, lit, pb, bb, note, page in rows:
        p = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0,
             "url": PARK + page}
        if note: p["note"] = note
        if lit: p["lights"] = True
        if pb: p["pickleball"] = pb
        if bb: p["backboard"] = True
        parks.append(p)

city = {
  "city": "Sioux Falls", "state": "SD", "gov": "the City of Sioux Falls", "checked": "2026-12-30",
  "parks_word": "parks",
  "groups": list(ROWS), "locality": {g: "Sioux Falls" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Sioux Falls, South Dakota: map, lights and rules",
    "desc": "{courts} public tennis courts at {parks} parks in Sioux Falls, South Dakota: where they are, which have lights, and where to play indoors in winter. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Sioux Falls, South Dakota. Three of those parks have lights. Tomar Park has the most courts, with 12.",
    "sub": "All of them are city park courts. In winter there are two places to rent an indoor court, and you don't have to be a member at either one.",
    "indoor_head": "Indoor tennis in Sioux Falls",
    "indoor": "Match Pointe is a public tennis center with ten courts for $24 an hour. Woodlake is a fitness club with four courts. It charges $24 an hour too, and people who aren't members also need a day pass.",
  },
  "book": {"url": G + "activities-recreation/parks-trails", "text": "Parks and Recreation", "phone": "605-367-8222",
           "more": [["What's at each park (PDF)", MATRIX]]},
  "rules": [
    ["Turning up to play", "We found no way to reserve a city tennis court on the city's website, and no fee for playing. In summer the Sioux Falls Tennis Association runs leagues, tournaments and youth lessons with the city, so courts can be busy then, most of all at Tomar Park."],
    ["Hours", "The parks are open from 5 am to 10 pm every day."],
    ["Lights", "Tomar, McKennan and Kuehn have lights. The city's website doesn't say when they go off, but the parks close at 10 pm."],
    ["Winter", "We found nothing from the city about when the nets come down. For a winter game, the two indoor places further down this page are the safe choice."],
    ["Renting indoors", "At Match Pointe you can reserve a court up to seven days ahead. At Woodlake the $24 is split between the players, and a day pass is $20 plus tax. Call 605-361-0445 before you go."],
    ["Pickleball", "Spellerberg Park has six courts just for pickleball, and Laurel Oak Park has eight smaller courts for pickleball and junior tennis."],
    ["Questions", "Parks and Recreation is at 605-367-8222."],
  ],
  "sources": [
    ["City of Sioux Falls: Tomar Park", PARK + "tomar"],
    ["City of Sioux Falls: what's at each park, 2026 (PDF)", MATRIX],
    ["Pigeon605: Tomar Park's 12 new courts, with lights", OPENED],
    ["Pigeon605: Tomar Park's national tennis award", AWARD],
    ["Experience Sioux Falls: tennis", VISIT],
  ],
  "source_from": "the city",
  "source_note": "The number of courts comes from the city's own map data, and we checked it on aerial photos from April 2026. The lights at McKennan and Kuehn come from those photos, where you can see the poles.",
  "sources_differ": [
    "Spellerberg Park: older lists have tennis there; the city's page and map data now show six pickleball courts only",
    "Frank Olson and Menlo: their pages say 4 am on Saturdays only; every other day and park says 5 am",
  ],
  "labels": [
    ["Downtown", 43.5475, -96.7290],
    ["Falls Park", 43.5570, -96.7225],
    ["Empire Mall", 43.5085, -96.7720],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Augustana University's Huether Tennis Centre": "No current rules found about public play",
    "Lincoln, Washington and Jefferson high schools": "Nothing official found about public play",
    "Country Club of Sioux Falls, Minnehaha Country Club": "Members only",
    "HOA and apartment courts": "Residents only",
    "Spellerberg Park, Riverdale Park": "Pickleball only",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (38, 8, 28), tot
assert sum(1 for r in parks if r["lit"]) == 3
(HERE / "sd-sioux-falls.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("sd-sioux-falls.json", tot)
