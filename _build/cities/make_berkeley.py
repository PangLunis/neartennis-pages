"""Berkeley public courts -> _build/cities/ca-berkeley.json, which build_city_pages.py reads.
Places, addresses, lights, practice walls and which courts can be reserved: the City of Berkeley's courts page and park pages. Notes: the city's booking site.
Fees: the city's recreation fee schedule in the council papers of January 20 and May 19, 2026 (the same in both).
Courts were counted again by eye on aerial photos from March 24, 2026, and matched the city's number at all 8 parks. Pins are ours. All read Dec 28, 2026.
School and university courts and private clubs are left out.
Run: python3 -I _build/cities/make_berkeley.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://berkeleyca.gov/"
COURTS = C + "community-recreation/parks-recreation/facilities/sports-fields-and-courts"
PARKS = C + "community-recreation/parks-recreation/parks/"
FEES = C + "sites/default/files/2026-05/2026-05-19%20Item%2026%20Changes%20to%20Selected%20Recreation.pdf"
RULES = C + "sites/default/files/2022-02/Tennis-Court-Rules.pdf"
FORM = C + "sites/default/files/2022-02/Tennis-Court-Permit.pdf"
BOOK = "https://ca-berkeley.civicrec.com/CA/berkeley-ca/catalog/index/50900cc08e08223966673cbdc0c1b7e3?filter=c2VhcmNoPVRlbm5pcyUyMGNvdXJ0JnJlbnRhbCU1QmZyb20lNUQ9JnJlbnRhbCU1QnRvJTVEPQ=="

# name, page, lat, lon, address, courts, to reserve, lit, practice wall, note
ROWS = [
  ("San Pablo Park", "san-pablo-park", 37.85488, -122.28430, "2800 Park St", 6, 2, 1, 1, "The booking site takes reservations for all six courts"),
  ("Grove Park", "grove-park", 37.85677, -122.27178, "1730 Oregon St", 3, 2, 1, 0, None),
  ("James Kenney Park", "james-kenney-park", 37.87247, -122.29715, "1720 8th St", 2, 1, 1, 1, "The booking site takes reservations for both courts. The city also lists one walk-up pickleball court here"),
  ("Live Oak Park", "live-oak-park", 37.88360, -122.26878, "1301 Shattuck Ave", 2, 1, 1, 1, "The booking site takes reservations for both courts"),
  ("Willard Park", "willard-park", 37.86111, -122.25712, "2730 Hillegass Ave", 2, 2, 1, 1, "Court 2 is for pickleball from 8 a.m. to noon, then for tennis until closing"),
  ("Strawberry Creek Park", "strawberry-creek-park", 37.86578, -122.28610, "1260 Allston Way", 1, 1, 1, 0, "Press the button next to the court to turn on the lights. They stay on for 60 minutes"),
  ("Berkeley Rose Garden", "berkeley-rose-garden-park", 37.88575, -122.26346, "1201 Euclid Ave", 3, 2, 0, 1, "The practice wall is on a half court beside the three full courts"),
  ("Cedar Rose Park", "cedar-rose-park", 37.87747, -122.28817, "1300 Rose St", 2, 1, 0, 0, "The booking site takes reservations for both courts. Pickleball has its own courts next to them. Some maps call these the Roy E. Oakes Tennis Courts"),
]
parks = []
for name, page, lat, lon, address, courts, ahead, lit, wall, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lit else 0,
         "reserve": ahead, "walkon": courts - ahead, "url": PARKS + page}
    if wall: r["backboard"] = True
    if name == "Willard Park": r["pickleball"] = 1
    if note: r["note"] = note
    parks.append(r)

city = {
  "city": "Berkeley", "state": "CA", "gov": "City of Berkeley", "checked": "2026-12-28",
  "parks_word": "city parks",
  "words": {
    "title": "Public tennis courts in Berkeley, California: map, lights and fees",
    "desc": "{courts} public tennis courts at {parks} city parks in Berkeley, California: where they are, which have lights, where you can walk on, and what it costs to reserve. Checked {date}.",
    "sub": "Six of the parks have walk-up courts. Reserving a court costs Berkeley residents $8 an hour by day and everyone else $10.",
    "day_head": "Courts without listed lights",
  },
  "book": {
    "url": BOOK, "text": "Reserve a court", "phone": "510-981-5150",
    "more": [["City courts page", COURTS], ["Paper reservation form (PDF)", FORM]],
  },
  "rules": [
    ["Walk on", "The city's courts page lists 9 walk-up courts, but its booking site also takes reservations for 7 of them. The walk-up courts at Berkeley Rose Garden and Grove Park are the two that can't be booked there. The city's fees are for reservations, and its page names no charge for walking on."],
    ["Fees", "In the city's 2026 fee schedule, adults who live in Berkeley pay $8 an hour by day and $12 at night on a lighted court. Other adults pay $10 and $14."],
    ["Lower fees", "Youth, seniors and people with disabilities pay $6 by day and $10 at night if they live in Berkeley, or $7 and $12 if they don't. The city says to call about these discounts."],
    ["Reserving", "You need an account on the city's booking site. It offers courts from 7 a.m. to 10 p.m. You can also hand in or mail a paper form to the Recreation Office at 1720 8th St. The city doesn't give court permits to anyone under 18."],
    ["How long", "The paper form books by the hour, two hours at most. It dates from 2021 and still shows lower prices."],
    ["Park hours", "The city lists all 8 parks as open 6 a.m. to 10 p.m. unless otherwise indicated."],
  ],
  "sources": [
    ["City of Berkeley: sports fields and courts", COURTS],
    ["City of Berkeley: tennis court booking site", BOOK],
    ["City of Berkeley: recreation fee schedule in the May 19, 2026 council paper (PDF)", FEES],
    ["City of Berkeley: court permit rules (PDF)", RULES],
  ],
  "source_note": "We counted the courts on aerial photos from March 24, 2026.",
  "sources_differ": [
    "Courts to reserve: the city's courts page says 12, its booking site offers 19. The page's numbers are used in the rows, and the difference is named.",
    "Fees: the paper form from April 2021 says $7/$8 by day and $10/$12 at night. The 2026 fee schedule is used.",
    "Berkeley Rose Garden: the park's page gives 1201 Euclid Avenue, the courts page 1200. The first is used.",
  ],
  "labels": [["UC Berkeley", 37.87207, -122.25785], ["Berkeley Marina", 37.86787, -122.31305]],
  "parks": parks, "schools": [],
  "left_off": {
    "Martin Luther King Jr. Middle School": "School courts, not on the city's list",
    "University of California courts": "University courts, not on the city's list",
    "The Berkeley Tennis Club": "Private club",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r["reserve"] for r in parks))
assert tot == (21, 8, 16, 12), tot
(HERE / "ca-berkeley.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ca-berkeley.json", tot)
