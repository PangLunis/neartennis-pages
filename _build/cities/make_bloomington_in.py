"""Bloomington (Indiana) public courts -> _build/cities/in-bloomington.json, which build_city_pages.py reads.
Parks, addresses and rules: the city's tennis page and each park's own page. Court counts: the park pages where they give one, and aerial photos from 2025 for all six.
Indoor club: Indiana University's own pages. All read Dec 31, 2026. Pins are ours. The city's Bryan Park sports page gave a server error each time we tried it.
University, high school and apartment courts are left out.
Run: python3 -I _build/cities/make_bloomington_in.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
B = "https://bloomington.in.gov/"
TENNIS = B + "recreation/sports/tennis"
PARKS = B + "parks/parks"
WINSLOW = B + "parks/facilities/winslow-sports-complex"
PICKLE = B + "recreation/sports/pickelball"
IU = "https://recsports.indiana.edu/"
IUTC = IU + "facilities/tennis-center/"

# name, lat, lon, address, zip, courts, courts with lights, backboard, note, page
ROWS = [
  ("Winslow Sports Complex", 39.1391098, -86.5139611, "2801 S Highland Ave", "47401", 6, 6, False, "Each court has its own timer for the lights, and they only come on during set hours. The city put in new LED bulbs in 2024", WINSLOW),
  ("Bryan Park", 39.1571562, -86.5230325, "1001 S Henderson St", "47401", 5, 5, False, "The courts are on the Woodlawn Avenue side, across the street from a parking lot", PARKS + "/bryan-park"),
  ("Park Ridge East Park", 39.1675479, -86.4749523, "4421 E Morningside Dr", "47408", 2, 0, False, "One of the two courts has pickleball lines too", PARKS + "/park-ridge-east-park"),
  ("RCA Community Park", 39.144262, -86.5456087, "1400 W RCA Park Dr", "47403", 2, 0, False, "Six pickleball courts are next to them. There are light poles here, but the city's page doesn't mention lights", PARKS + "/rca-community-park"),
  ("Sherwood Oaks Park", 39.1292378, -86.5136716, "1600 E Elliston Dr", "47401", 2, 0, True, None, PARKS + "/sherwood-oaks-park"),
  ("Southeast Park", 39.1501608, -86.5045924, "1600 S Sycamore Ct", "47401", 2, 0, False, "At the north end of the park, with parking off Moores Pike", PARKS + "/southeast-park"),
]
parks = []
for name, lat, lon, address, z, courts, lit, wall, note, page in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": courts, "url": page}
    if lit: r["lights"] = True
    if wall: r["backboard"] = True
    if note: r["note"] = note
    parks.append(r)

city = {
  "city": "Bloomington", "state": "IN", "gov": "City of Bloomington", "checked": "2026-12-31", "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in Bloomington, Indiana: map, lights and indoor courts",
    "desc": "{courts} free public tennis courts at {parks} parks in Bloomington, Indiana, 11 of them with lights. Where they are, the rules, and what indoor court time costs. Checked {date}.",
    "lead": "{courts} free public outdoor courts at {parks} parks in Bloomington, Indiana. The city doesn't take reservations for casual play, so it's first come, first served.",
    "sub": "Winslow Sports Complex and Bryan Park have 11 of them, all with lights. For winter, Indiana University's tennis center has eight indoor courts, and anyone can join.",
    "lit_head": "Courts with lights",
    "day_head": "Courts for daytime play",
    "indoor_head": "Indoor tennis in Bloomington",
    "indoor": "The IU Tennis Center is on the university campus, north of Assembly Hall, but you don't have to be a student. The basic membership has no yearly fee, and court time with it is $44 an hour.",
  },
  "indoor_miles": 11,
  "indoor_pages": [["Indiana", "/indoor-tennis/indiana/"]],
  "book": {
    "url": TENNIS, "text": "The city's tennis page", "phone": "812-349-3700",
    "more": [["All Bloomington parks", PARKS], ["IU Tennis Center court time", IUTC + "court-time.html"]],
  },
  "rules": [
    ["Hours", "City parks are open from 5 a.m. to 11 p.m. unless a sign says otherwise."],
    ["Cost", "The outdoor courts are free."],
    ["Can I reserve a court?", "No. The city's page says they're first come, first served."],
    ["Lights", "At Winslow the lights run on a clock and only come on during set hours. The city's page doesn't give the hours, so call 812-349-3700 before a late game."],
    ["What isn't allowed", "No dogs or other pets on the courts, and no other sports such as soccer."],
    ["Pickleball", "RCA Community Park, Switchyard Park, Park Ridge East Park and Hopewell Commons have free outdoor pickleball. The city's tennis page lists Switchyard Park and Hopewell Commons too, but we found no tennis courts there."],
    ["University courts", "Indiana University also has outdoor courts on Woodlawn Avenue and Eagleson Avenue. Its pages don't say whether people from outside the university can use them, so we don't count them."],
    ["High school courts", "Bloomington High School North and South have ten courts each. We found nothing that says when the public can use them, so we don't count them."],
    ["Questions", "Call Bloomington Parks and Recreation at 812-349-3700, or the IU Tennis Center at 812-855-5750."],
  ],
  "sources": [
    ["City of Bloomington: tennis", TENNIS],
    ["City of Bloomington: parks and hours", PARKS],
    ["City of Bloomington: Winslow Sports Complex", WINSLOW],
    ["City of Bloomington: pickleball", PICKLE],
    ["Indiana University: IU Tennis Center", IUTC + "index.html"],
    ["Indiana University: IU Tennis Center memberships", IUTC + "membership.html"],
    ["Indiana University: tennis and pickleball", IU + "activites/tennis.html"],
  ],
  "source_note": "We checked every court count on aerial photos from 2025. The lights at Bryan Park are from those photos too, because the city's page about its courts was down when we looked.",
  "sources_differ": [
    "The city's list of facilities says Winslow Sports Complex has four tennis courts. Its own page says six, and the photos show six.",
  ],
  "labels": [
    ["Downtown", 39.1665, -86.5345],
    ["Indiana University", 39.1745, -86.5130],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Indiana University outdoor courts": "No word on public use",
    "Bloomington High School North and South": "No word on public use",
    "Hopewell Commons and Switchyard Park": "Pickleball only, as far as we can tell",
    "Woodbridge Place and other apartment or neighborhood courts": "Residents",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (19, 6, 11), tot
(HERE / "in-bloomington.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("in-bloomington.json", tot)
