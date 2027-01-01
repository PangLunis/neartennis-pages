"""Roseville, California public courts -> _build/cities/ca-roseville.json, which build_city_pages.py reads.
Places: every city park whose page or tag says tennis, then all the city's parks looked at on photos in case one was missing from the list.
Counts: the city's own 2026 aerial photos, by eye. Crabb Park's page says one tennis court; the photo shows two.
Lights: the city's tag on each park ("Tennis Courts - Lights" or "No Lights").
Left out: Roccucci, Sierra Crossing and Sullivan parks. The city tags them for tennis, but the 2026 photos show no tennis court.
Renting: the city's field rental page lists tennis at eight of these parks. They aren't set as reserve-only, because nothing says you must book to play.
Streets: the city's page spells Dartmouth Ave "Darthmouth"; the Census has Dartmouth. Woodbridge: the city says Sequoia Ave, the Census Sequoia St, so we use Mariposa St, right by the courts.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_roseville_ca.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
R = "https://www.roseville.ca.gov/"
PRL = R + "prl/parks_recreation/"
CAT = R + "catalogue/"
PLACES = PRL + "parks_places/index.php"
RENT = PRL + "reserve/sports_field_rentals.php"
SPORTS = PRL + "programs_classes/sports.php"
PICKLE = CAT + "Pickleball-Courts-553.php"
JR = "https://www.sparetimesportsclubs.com/clubs/johnson-ranch/tennis/"
LT = "https://www.lifetime.life/locations/ca/roseville/sports/tennis.html"
SI = "https://www.sparetimesportsclubs.com/indoors/"

# name, lat, lon, address, zip, courts, lit, can be rented, note, page
ROWS = [
  ("Mahany Park", 38.76409, -121.33340, "1545 Pleasant Grove Blvd", "95747", 6, 6, True, "A group of four and a pair, on the same grounds as the city's fitness center, library and aquatics center", "Mahany-Park-407.php"),
  ("Central Park", 38.78995, -121.27523, "Pleasant Grove Blvd and Fairway Dr", "95678", 2, 2, True, "Next to the Mike Shellito Indoor Pool", "Central-Park-352.php"),
  ("Hughes Park", 38.79885, -121.33601, "Blue Oaks Blvd and Diamond Creek Blvd", "95747", 2, 2, True, "The city's rental page calls it Hughes Park South", "Hughes-Park-449.php"),
  ("Mahan Park", 38.76968, -121.37087, "Nettleton Dr and Amington Dr", "95747", 2, 2, True, None, "Mahan-Park-468.php"),
  ("Royer Park", 38.74619, -121.28299, "Douglas Blvd and Park Dr", "95678", 2, 2, True, None, "Royer-Park-573.php"),
  ("Woodbridge Park", 38.75776, -121.28017, "Sierra Blvd, near Mariposa St", "95678", 2, 2, True, "The city calls them tennis/pickleball courts, so you may be sharing", "Woodbridge-Park-624.php"),
  ("Crabb Park", 38.76714, -121.23600, "Secret Ravine Pkwy and Scarborough Dr", "95661", 2, 0, False, "The park's page says one tennis court, but we count two on the 2026 photo. Two pickleball courts as well", "Crabb-Park-357.php"),
  ("Goto Park", 38.76163, -121.23325, "Alexandra Dr and Oak Crest Dr", "95661", 2, 0, True, None, "Goto-Park-435.php"),
  ("Wallace Park at Cresthaven", 38.72589, -121.29788, "Dartmouth Ave and Community Dr", "95678", 1, 0, True, "Two pickleball courts as well", "Wallace-Park-at-Cresthaven-614.php"),
]
parks = []
for n, la, lo, ad, z, c, lit, rent, note, page in ROWS:
    r = {"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "url": CAT + page}
    if n == "Woodbridge Park": r["pickleball"] = 2
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Roseville", "state": "CA", "gov": "the City of Roseville", "checked": "2026-12-31", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Roseville, California: map, lights, hours",
    "desc": "{courts} tennis courts at {parks} city parks in Roseville, California: where they are, how many courts each has, which have lights, when parks are open and how to rent a court. Checked {date}.",
    "lead": "{courts} outdoor courts at {parks} city parks in Roseville, California, and 16 of them have lights. Mahany Park has the most, with six.",
    "sub": "City parks open at sunrise and close one hour after sunset."},
  "book": {"url": RENT, "text": "Court rentals", "phone": "916-772-7529", "more": [["City parks page", PLACES]]},
  "rules": [
    ["Hours", "Each of these parks opens at sunrise and closes one hour after sunset, according to its page on the city's site."],
    ["Lights", "The city lists lights for the tennis courts at Central, Hughes, Mahan, Mahany, Royer and Woodbridge parks. Its pages don't say how late they stay on, so call 916-772-7529 before you plan a night match."],
    ["Renting a court", "The city rents out tennis courts at eight of these nine parks, all but Crabb. Organized groups need a permit. The application form was being updated when we looked, and the page doesn't give prices, so call 916-772-7529."],
    ["Just want to play?", "We found nothing on the city's pages that says you have to book for a casual game. Courts can be rented, though, so a group may have one booked."],
    ["Pickleball", "Woodbridge Park's two courts are shared with pickleball. For pickleball only, The Courts at Gibson Park has nine, and Crabb, Wallace, Roccucci and Campus Oaks parks have two each."],
    ["Private clubs", "Johnson Ranch Sports Club has 25 outdoor courts, 20 of them with lights. It's for members, but non-members can join its 90-minute pro drop-in drills for $37.50. Life Time Roseville is a membership club too. Its site says you can also get in with a day or guest pass."],
    ["Indoor tennis", "The closest indoor courts we know of are at Spare Time Indoors in Gold River, south of Roseville. It has four, for members of the Spare Time clubs and their guests."],
    ["No tennis court there", "The city's site lists tennis at Roccucci, Sierra Crossing and Sullivan parks, but we saw no tennis court at any of them on the 2026 photos. We don't count them."],
    ["School courts", "Oakmont High School and West Park High School have six courts each. We found nothing official about public play on them, so they aren't counted here."]],
  "sources": [["City of Roseville: parks and places", PLACES], ["City of Roseville: field and court rentals", RENT], ["City of Roseville: pickleball courts", PICKLE],
    ["Johnson Ranch Sports Club: tennis", JR], ["Life Time Roseville: tennis", LT], ["Spare Time Indoors", SI]],
  "source_from": "these public pages",
  "source_note": "We also counted every court on the city's own aerial photos from 2026.",
  "labels": [["I-80", 38.7300, -121.2846], ["Hwy 65", 38.7748, -121.2606], ["Douglas Blvd", 38.7442, -121.2511], ["Foothills Blvd", 38.7847, -121.3138], ["Blue Oaks Blvd", 38.7917, -121.3519], ["Pleasant Grove Blvd", 38.7725, -121.3131]],
  "parks": parks, "schools": [],
  "left_off": {"Roccucci Park": "Tagged for tennis on the city's site; the 2026 photo shows two pickleball courts and no tennis",
    "Sierra Crossing Park and Sullivan Park": "Tagged for tennis on the city's site; no court on the 2026 photos",
    "Oakmont High School (6) and West Park High School (6)": "We found no page that says the public may just walk on",
    "Johnson Ranch Sports Club, Life Time Roseville, Sierra View Country Club": "Private clubs"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in ROWS if r[7]))
assert got == (21, 9, 16, 8), got
(HERE / "ca-roseville.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places,", got[2], "with lights")
