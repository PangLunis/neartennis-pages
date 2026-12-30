"""Chattanooga, Tennessee public courts -> _build/cities/tn-chattanooga.json, which build_city_pages.py reads.
Places and addresses: the city's own list of parks with tennis. Courts were counted by eye on aerial photos from January 2026.
Pins are ours. All read Dec 30, 2026. Schools and private clubs are left out.
Run: python3 -I _build/cities/make_chattanooga.py"""
import json
from pathlib import Path
from urllib.parse import quote
HERE = Path(__file__).resolve().parent
G = "https://chattanooga.gov/"
DIR = G + "things-to-do/parks/parks-directory"
LIST = DIR + "?field_park_category_target_id=All&field_amenities_target_id=213"
TENNIS = G + "things-to-do/athletic-therapeutic/tennis-and-pickleball"
RULES, RESV = G + "things-to-do/parks/rules", G + "things-to-do/parks/reservations"
FEES = G + "sites/default/files/2024-08/2024_Ordiance_Fees_1.pdf"
BIG, SMALL, CALL = "Parks with five or more courts", "Parks with one or two courts", "Worn court: call before you go"
def pg(name): return DIR + "?combine=" + quote(name)

# name, lat, lon, address, courts, courts with lights, note, page
ROWS = {
 BIG: [
  ("Champions Club", 35.09764, -85.26547, "3400 Lupton Dr", 21, 21, "The city's main tennis center, with a clubhouse. Walking on to one court is free when one is open. The city says 26 courts; we counted 21", TENNIS),
  ("Brainerd Park", 35.02640, -85.21911, "1010 N Moore Rd", 11, 0, "Clear lines, beside the Chris Ramsey Community Center", pg("Brainerd Park")),
  ("Warner Park", 35.04038, -85.28581, "301 N Holtzclaw Ave", 9, 0, "Clear lines, close to downtown", G + "things-to-do/parks/warner-park"),
  ("Rivermont Park", 35.09763, -85.26906, "1096 Lupton Dr", 6, 0, "Right by the Champions Club", pg("Rivermont Park")),
  ("Lakeside Ballfields", 35.08974, -85.17795, "4800 Swan Rd", 6, 0, "Blue courts in good shape, beside the ball fields and a school", pg("Lakeside Ballfields")),
  ("Hixson Park", 35.14490, -85.24010, "5401 School Dr", 5, 0, "Pickleball lines on them too. The city lists pickleball here from sunrise to sunset", pg("Hixson Park")),
 ],
 SMALL: [
  ("Riverview Park", 35.06611, -85.28781, "1000 Barton Ave", 2, 0, "The surface looked stained", pg("Riverview Park")),
  ("Westside Park", 35.04414, -85.31694, "1195 Grove St", 2, 0, "Clear lines, with basketball hoops at the ends. There was a lot of construction around the park in January 2026", pg("Westside Park")),
  ("Frances B Wyatt Park", 35.06933, -85.30256, "406 Colville St", 1, 0, "Clear lines and a net up", pg("Frances B Wyatt Park")),
  ("South Chattanooga Park", 35.0094, -85.3249, "1151 W 40th St", 1, 0, "Net up. It shares its pad with a small pickleball-size court and a basketball half court", pg("South Chattanooga Park")),
 ],
 CALL: [
  ("Glenwood Park", 35.03617, -85.25930, "2610 E 3rd St", 1, 0, "Faded lines, dirt washed over the court and no net that we could see", pg("Glenwood Park")),
 ],
}
parks = []
for group, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, note, page in rows:
        r = {"name": name, "area": group, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
             "reserve": 0, "walkon": 0, "note": note, "url": page}
        if lit:
            r["lights"] = True
        parks.append(r)

city = {
  "city": "Chattanooga", "state": "TN", "gov": "the City of Chattanooga", "checked": "2026-12-30",
  "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "Chattanooga" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Chattanooga, Tennessee: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks in Chattanooga, Tennessee: where they are, which have lights, what it costs, winter hours at the Champions Club, and the nearest indoor courts. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Chattanooga, Tennessee. The Champions Club has 21 of them, and Rivermont Park next door has six more. Brainerd Park has 11 and Warner Park has nine.",
    "sub": "Walking on to one court at the Champions Club is free when one is open. To reserve, call 423-870-3112.",
    "indoor_head": "Nearest indoor tennis",
    "indoor": "We don't know of an indoor court in Chattanooga that anyone can book. These two are the closest we know of: one in Rome, Georgia, about 50 miles south, that anyone can book, and one at the university in Sewanee, about 40 miles west, for members and their guests.",
  },
  "indoor_miles": 56,
  "indoor_pages": [["Georgia", "/indoor-tennis/georgia/"], ["Tennessee", "/indoor-tennis/tennessee/"]],
  "book": {"url": TENNIS, "text": "Champions Club hours and prices", "phone": "423-870-3112",
           "more": [["City parks with tennis", LIST], ["Park reservations", RESV]]},
  "rules": [
    ["What it costs", "At the Champions Club, a walk-up on one court is free if one is open. Groups using two or more courts pay $2 a person before 4 pm and $4 after. We found no fee for walking on at the other parks."],
    ["Champions Club hours", "Spring and fall: 9 am to 9 pm every day. Winter, December 1 to March 1: Monday to Friday 8 am to 4:30 pm, Saturday 10 am to 4 pm, closed Sunday. The city's page doesn't give summer hours, so call 423-870-3112."],
    ["Lights", "The Champions Club is open until 9 pm in spring and fall and runs evening clinics. We also saw light poles by the courts at Brainerd, Warner, Lakeside, Hixson, Westside, Wyatt and Rivermont parks, but found nothing from the city that says those are switched on. Plan on daylight there."],
    ["No tennis now", "The city's list of parks with tennis also has Avondale Park, where we saw only lawn inside the fence, and Batters Place, which is now five pickleball courts."],
    ["Lessons", "The Champions Club ran six-week clinics for adults and kids in fall 2026 for $60. Sign-up is on the city's registration site, under Tennis."],
    ["Dogs and alcohol", "Dogs must be on a leash, and some areas don't allow them. Alcohol isn't allowed in city parks."],
  ],
  "sources": [
    ["City parks with tennis", LIST],
    ["Tennis and pickleball", TENNIS],
    ["Park rules", RULES],
    ["Park fees, 2024 ordinance (PDF)", FEES],
  ],
  "source_from": "the City of Chattanooga",
  "source_note": "We counted courts on aerial photos from January 2026.",
  "sources_differ": [
    "Champions Club: the city says 26 hard courts; 21 on the January 2026 photo.",
    "Avondale Park: in the city's tennis list; a fenced lawn on the January 2026 photo.",
    "Batters Place: in the city's directory as tennis courts; the city's tennis page says five pickleball courts.",
    "Hixson Park: the city's tennis page says four pickleball courts; five tennis courts with pickleball lines on the January 2026 photo.",
  ],
  "labels": [
    ["Downtown", 35.0466, -85.3090],
    ["Hixson", 35.1300, -85.2330],
    ["Brainerd", 35.0170, -85.2170],
    ["St. Elmo", 34.9990, -85.3290],
    ["East Brainerd", 35.0050, -85.1500],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Avondale Park": "No tennis court on the January 2026 photo",
    "Batters Place": "Five pickleball courts",
    "Manker Patten Tennis Club": "Private club; its site mentions no play for non-members",
    "Stuart Heights Pool and Tennis Club": "Members' club",
    "McCallie School": "Indoor courts; nothing official about renting to the public",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (65, 11, 21), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [58, 6, 1]
(HERE / "tn-chattanooga.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("tn-chattanooga.json", tot)
