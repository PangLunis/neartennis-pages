#!/usr/bin/env python3
"""Roswell, Georgia: writes ga-roswell.json for _build/build_city_pages.py. Read from the pages in "sources" on December 30, 2026."""
import json
from pathlib import Path
HERE = Path(__file__).parent

G = "https://www.roswellgov.com/facilities/"
TENNIS = "https://www.roswellgov.com/government/departments-division/recreation-parks-historic-cultural-affairs/parks-facilities/tennis-courts/"
AREA = G + "roswell-area-park/roswell-area-park-tennis-center/"
EAST = G + "east-roswell-park/east-roswell-park-tennis-center/"
HEMBREE = G + "hembree-park/"
GRIMES = G + "grimes-bridge-pickleball-tennis-center/"
LAKE = G + "lake-charles-tennis-courts/"
BOOK = "https://app.amilia.com/store/en/city-of-roswell/shop/facilitybookings"
RECAP = "https://roswellconnections.com/mayor-and-council-meeting-recap-aug-10-2026/"
CRAB = "https://roswellconnections.com/roswell-residents-share-input-during-crabapple-center-courts-listening-session/"
APPEN = "https://www.appenmedia.com/alpharetta_roswell/roswell-city-council-signs-off-on-9-million-for-transportation-work/article_bcee65ac-d5f0-4752-a662-a4ba96a47874.html"
AJC = "https://www.ajc.com/neighborhoods/north-fulton/roswell-to-rebuild-tennis-courts-at-roswell-area-park/AXQMCVHT6JFDPJRGF2CRAZS37M/"
PHONE = "770-641-3775"

# name, lat, lon, address, courts, courts with lights, note, page
ROWS = [
  ("Roswell Area Park Tennis Center", 34.03645, -84.36372, "10495 Woodstock Rd", 12, 12, "Restrooms and picnic tables. Ten of the 12 courts are on the city's booking site, all but 9 and 10, so call about those two", AREA),
  ("East Roswell Park Tennis Center", 34.00176, -84.29862, "9000 Fouts Rd", 8, 8, "Courts 7 and 8 are shared with pickleball. The city plans to replace four of the courts, so some may be closed for a while. Call before you go", EAST),
  ("Hembree Park", 34.06279, -84.3348, "850 Hembree Rd", 4, 4, "Restrooms at the courts", HEMBREE),
  ("Grimes Bridge Pickleball & Tennis Center", 34.02123, -84.34808, "830 Grimes Bridge Rd", 2, 2, "Both courts have pickleball lines too, and four pickleball courts are next to them. We saw the lights on photos; the city's page doesn't mention them", GRIMES),
  ("Lake Charles Tennis Courts", 34.04646, -84.38328, "740 Jones Rd", 2, 0, "The city's tennis page says there's no fee here, but the page for these courts lists the usual prices. You can't book them online. We saw no lights on the photos", LAKE),
]
parks = [{"name": n, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "note": note, "url": page} for n, lat, lon, a, c, lit, note, page in ROWS]

city = {
  "city": "Roswell", "state": "GA", "gov": "City of Roswell", "checked": "2026-12-30", "parks_word": "places", "indoor_miles": 16,
  "words": {
    "title": "Public tennis courts in Roswell, Georgia: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} places in Roswell, Georgia: where they are, which have lights, what an hour costs and how to book. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Roswell, Georgia, and 26 of them have lights.",
    "sub": "An hour costs $6 if you live in Roswell and $9 if you don't. The city's tennis page says the two courts at Lake Charles have no fee.",
    "lit_head": "Courts with lights", "day_head": "Courts without lights",
    "indoor_head": "Nearest indoor tennis",
    "indoor": "We don't know of any indoor courts in Roswell itself. These three are the closest that let in people who aren't members: Life Time with a day or guest pass, James Creek for same-day play, and Windy Hill only as a member's guest.",
  },
  "book": {
    "url": BOOK, "text": "Book a court on the city's site", "phone": PHONE,
    "more": [["The city's tennis page", TENNIS]],
  },
  "rules": [
    ["What it costs", "$6 an hour for people who live in Roswell and $9 for everyone else, at every city court except Lake Charles. A yearly pass is $120 for residents and $180 for others."],
    ["Booking", "Book online for all the courts but Lake Charles. One person or group can have two courts at most, for up to three hours each. Bring your ID and the receipt."],
    ["Hours", "The city's pages don't give hours for the courts. Look at the booking site before you go, or call " + PHONE + "."],
    ["Work at East Roswell Park", "In August 2026 the city council approved a $197,760 contract to replace four of the tennis courts there. We couldn't find out which weeks they'll be closed, so call first."],
    ["Crabapple Center has no tennis now", "The two old courts at 10700 Crabapple Road became six pickleball courts in early 2026. In March the city council voted to keep them closed after neighbors complained about noise. City staff had suggested turning them back into tennis courts, and we found no decision on that yet."],
  ],
  "sources": [
    ["City of Roswell: tennis courts and prices", TENNIS],
    ["City of Roswell: Roswell Area Park Tennis Center", AREA],
    ["City of Roswell: East Roswell Park Tennis Center", EAST],
    ["City of Roswell: Hembree Park", HEMBREE],
    ["City of Roswell: Grimes Bridge Pickleball & Tennis Center", GRIMES],
    ["City of Roswell: Lake Charles tennis courts", LAKE],
    ["City of Roswell: court booking", BOOK],
    ["Roswell Connections: council meeting, August 10, 2026", RECAP],
    ["Roswell Connections: Crabapple Center courts, 2026", CRAB],
    ["Appen Media: council vote on the Crabapple courts, March 2026", APPEN],
    ["Atlanta Journal-Constitution: Roswell's tennis courts, 2022", AJC],
  ],
  "source_from": "these public pages",
  "source_note": "We checked the courts on aerial and satellite photos from October 2025.",
  "sources_differ": [
    "Roswell Area Park: the city's page says 12 courts and its booking site has 10; the photos show 12",
    "Lake Charles: the city's tennis page says there's no fee; the page for those courts lists the usual prices, and the booking site doesn't have them",
  ],
  "labels": [["Canton Street", 34.0267, -84.3614]],
  "parks": parks, "schools": [],
  "left_off": {
    "Crabapple Center": "Pickleball courts since early 2026, and closed",
    "Waller Park": "No tennis on the city's page; the Grimes Bridge courts next to it are counted here",
    "Roswell High School and other schools": "We found no page that says the public may play",
    "Newtown Park": "In Johns Creek",
    "Country Club of Roswell, Horseshoe Bend, Brookfield": "Private",
    "Neighborhood courts": "For residents",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (28, 5, 26), tot
(HERE / "ga-roswell.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ga-roswell.json", tot)
