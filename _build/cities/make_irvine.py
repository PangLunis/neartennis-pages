"""Irvine public courts -> _build/cities/ca-irvine.json, which build_city_pages.py reads.
Names, addresses, court counts, lights and hours: City of Irvine park pages, its court rules page and its park inventory, all read Dec 27, 2026.
Courts were counted, and light poles looked for, by eye on aerial photos from April 2026. Pins are ours.
School and college courts, private clubs and homeowners' association courts are left out.
Run: python3 -I _build/cities/make_irvine.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://cityofirvine.gov/parks-facilities/"
RULES, PICKLE, HOODS = "https://cityofirvine.gov/racket-sports/court-regulations-and-map", "https://cityofirvine.gov/racket-sports/pickleball", P + "neighborhood-parks"
GREAT = "https://cityofirvine.gov/great-park/sports-complex-facilities"
CHART = "https://cityofirvine.gov/sites/default/files/legacy-documents/civica-26114-2024-athletics-tennis-court-chart-flier.pdf"
SOME = "Some courts also have pickleball lines"

# name, lat, lon, address, courts (all have lights), note, page, phone, pickleball lines on how many
ROWS = [
  ("Citrusglen Park", 33.72177, -117.74979, "12170 Citrusglen", 4, None, None, None, 0),
  ("Colonel Bill Barber Marine Corps Memorial Park", 33.68888, -117.82080, "4 Civic Center Plaza", 6, "The park's page gives its hours as 9 a.m. to 6 p.m. daily", P + "colonel-bill-barber-marine-corps-memorial-park", None, 0),
  ("Cypress Community Park", 33.69171, -117.76314, "255 Visions", 3, None, P + "cypress-community-park", None, 0),
  ("David Sills Lower Peters Canyon Park", 33.71554, -117.77945, "3901 Farwell Ave", 8, None, P + "david-sills-lower-peters-canyon-park", None, 0),
  ("Deerfield Community Park", 33.69235, -117.79135, "55 Deerwood West", 4, "The courts are at the northeast end, beside Venado Middle School", P + "deerfield-community-park", None, 0),
  ("Eastwood Park", 33.71662, -117.75000, "130 Frontier", 2, None, None, None, 0),
  ("Great Park Tennis Center", 33.67581, -117.73653, "8000 Great Park Blvd", 25, "Includes a championship court with seats. Drop-in courts are available daily from 6 a.m. to 10 p.m., says the city. Call first, because camps, leagues and tournaments play here too", GREAT, "949-724-6400", 0),
  ("Heritage Community Park", 33.70247, -117.77921, "14301 Yale Ave", 11, SOME + ". The park's page still says 12 courts; one is now pickleball", P + "heritage-community-park", None, 0),
  ("Hoeptner Park", 33.68591, -117.77580, "5331 Hoeptner", 2, None, None, None, 0),
  ("Homestead Park", 33.73018, -117.78032, "8 Cliffwood", 3, None, None, None, 0),
  ("Knollcrest Park", 33.64878, -117.77377, "2065 Knollcrest", 2, None, None, None, 2),
  ("Las Lomas Community Park", 33.62966, -117.82850, "10 Federation Way", 2, None, P + "las-lomas-community-park", None, 0),
  ("Los Olivos Community Park", 33.63635, -117.74672, "101 Alfonso", 3, SOME + ". Also has separate pickleball courts", P + "los-olivos-community-park", None, 0),
  ("Northwood Community Park", 33.71093, -117.76752, "4531 Bryan Ave", 2, "The playground is being rebuilt and is expected back in summer 2027. Until then some parking spaces may be closed on weekdays", P + "northwood-community-park", None, 0),
  ("Portola Springs Community Park", 33.69735, -117.69890, "900 Tomato Springs", 3, SOME + ". Also has 6 pickleball courts", P + "portola-springs-community-park", None, 0),
  ("Racquet Club Park", 33.71341, -117.77851, "4030 Robon", 2, "A city park, not a club", None, None, 0),
  ("San Carlo Park", 33.68062, -117.82911, "15 San Carlo", 2, None, None, None, 2),
  ("Stonegate Park", 33.70638, -117.74083, "280 Honors", 2, None, None, None, 0),
  ("Turtle Rock Community Park", 33.63274, -117.80422, "1 Sunnyhill", 4, SOME, P + "turtle-rock-community-park", None, 0),
  ("University Community Park", 33.66141, -117.81912, "1 Beech Tree Lane", 4, SOME, P + "university-community-park", None, 0),
  ("Valley Oak Park", 33.66657, -117.77515, "16001 Valley Oak", 2, None, None, None, 0),
]
parks = []
for name, lat, lon, address, courts, note, page, phone, pickle in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts, "reserve": 0, "walkon": 0}
    for k, v in (("note", note), ("url", page), ("phone", phone), ("pickleball", pickle)):
        if v: r[k] = v
    parks.append(r)

city = {"city": "Irvine", "state": "CA", "gov": "City of Irvine", "checked": "2026-12-27", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Irvine: map, lights, hours and rules",
    "desc": "{courts} public tennis courts at {parks} city parks in Irvine, California, all with lights: where they are, when they're open, and how long you can play when others wait. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks, all with lights.",
    "sub": "Open courts are first come, first served. The biggest is the Great Park Tennis Center, with 25 courts and drop-in play from 6 a.m. to 10 p.m.",
    "lit_head": "Courts with lights"},
  "book": {"url": GREAT, "text": "Great Park Tennis Center", "phone": "949-724-6400", "more": [["the city's court rules", RULES], ["the city's court chart, with weekly cleaning times", CHART]]},
  "rules": [
    ["First come, first served", "Open courts go to whoever is there first. Use the waiting board where there is one."],
    ["When others are waiting", "Singles, doubles and rallying get 60 minutes, and one person alone gets 30, warm-up included. If no one is waiting, you can keep playing."],
    ["Hours", "The city lists its community parks as open 6 a.m. to 10 p.m. daily, except Colonel Bill Barber Park. We found no posted hours for the smaller neighborhood parks."],
    ["Cleaning times", "The city's court chart gives each park a weekly cleaning time, about 2 to 4 hours on one weekday."],
    ["Pickleball on tennis courts", "Pickleball or badminton is allowed on a tennis court only when no tennis players are waiting. At the parks with both kinds of lines, a few courts are for either sport."],
    ["City programs and lessons", "City programs come first. Special use needs the city's approval and a permit, and lessons the city hasn't authorized aren't allowed."],
    ["Lights", "The city lists lights at its community parks and the Great Park. At the neighborhood parks we saw light poles at the courts on aerial photos."]],
  "sources": [["The city's court rules page", RULES], ["its court chart", CHART], ["its neighborhood parks page", HOODS], ["its pickleball page", PICKLE], ["the Great Park Sports Complex page", GREAT]],
  "source_note": "We counted the courts on aerial photos from April 2026, so a court changed since then may differ.",
  "sources_differ": ["Heritage: the park page and the city's inventory say 12 courts; the city's chart and the April 2026 photo show 11, with one turned into pickleball courts",
    "Los Olivos: the 2024 chart says 4 courts; the park page and the photo show 3",
    "Racquet Club Park: 4030 Robon on the chart and the neighborhood parks page, 4050 in the inventory",
    "The city gives different counts of courts with both kinds of lines, so we give none"],
  "labels": [["Woodbridge", 33.67592, -117.79994], ["Turtle Rock", 33.64014, -117.81234], ["Northwood", 33.71032, -117.76787], ["Westpark", 33.69135, -117.80884], ["Great Park", 33.66073, -117.72791], ["Portola Springs", 33.69743, -117.71565], ["Quail Hill", 33.64950, -117.77504], ["University Park", 33.66260, -117.81552]],
  "parks": parks, "schools": [],
  "left_off": {"Homeowners' association and apartment courts": "for residents, not the public", "School and college courts": "no page from the owner says the public can play", "Racquet Club of Irvine": "private club, being rebuilt", "North Lake Tennis Club": "members only"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (96, 21, 21), (courts, len(parks), lit)
(HERE / "ca-irvine.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
