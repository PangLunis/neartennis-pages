"""Des Moines public courts -> _build/cities/ia-des-moines.json, which build_city_pages.py reads.
Places, addresses and court counts: the City of Des Moines parks directory, park pages and booking site.
Walk-on rule and hours: city council papers, the parks rental guide and the city's park rules.
Courts were counted by eye on aerial photos from March and April 2026. Pins are ours. All read Dec 28, 2026.
School courts are left out, except the two school parks that the city keeps in its own parks directory.
Run: python3 -I _build/cities/make_desmoines.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
D = "https://www.dsm.city/"
PARKS = D + "departments/parks_recreation/parks/directory.php"
GUIDE = D + "departments/parks_recreation/rentals_and_permits/rental_guide.php"
BOOK = "https://secure.rec1.com/IA/des-moines-parks-and-recreation/catalog"
DROPIN = "https://councildocs.dsm.city/Resolutions/20161121/43.pdf"
RULES = "https://cms2.revize.com/revize/desmoines/document_center/Parks%20and%20Recreation/About%20Us/CityofDes%20MoinesPark_Rules.pdf"
CUTS = "https://beaverdale.org/news/city-to-remove-tennis-courts-from-ashby-park/"

# name, lat, lon, address, courts, courts with lights, on the booking site, courts lined for pickleball, note, page
ROWS = [
  ("Birdland Sports Park", 41.61507, -93.6225, "2361 6th Ave", 7, 7, True, 0, "Pickleball has its own 5 courts here", "Birdland_Sports_Park411.php"),
  ("McCollum-Waveland Tennis Complex", 41.5948, -93.6830, "928 Polk Blvd", 12, 0, True, 12, "The biggest group of courts in the city, with two hitting walls", "McCollum-Waveland_Tennis_Complex415.php"),
  ("Brody School Park", 41.5577, -93.6517, "2501 Park Ave", 8, 0, False, 0, "Next to a middle school, which has the courts to itself from 7:45 a.m. to 4 p.m. on school days", "Brody_School_Park349.php"),
  ("Hoover Meredith School Park", 41.6343, -93.68412, "4827 Madison Ave", 6, 0, False, 0, "Next to a high school. The courts looked worn on an April 2026 photo, with some lines gone", None),
  ("Columbus Park", 41.57179, -93.6141, "1921 SE 1st St", 2, 0, True, 0, None, "Columbus_Park356.php"),
  ("Drake Park", 41.59782, -93.6491, "2300 Drake Park Ave", 2, 0, False, 0, "Street parking only", "Drake_Park359.php"),
  ("Grandview Park", 41.61283, -93.5522, "3230 Easton Blvd", 2, 0, True, 0, "The paint looked worn on a March 2026 photo", "Grandview_Park377.php"),
  ("MacRae Park", 41.56615, -93.6290, "1021 Davis Ave", 2, 0, True, 0, "At the top of the hill, by the enclosed shelter", "MacRae_Park456.php"),
  ("Tower Park", 41.61346, -93.68495, "4900 Hickman Rd", 2, 0, True, 2, None, "Tower_Park401.php"),
  ("Witmer Park", 41.60718, -93.6661, "1610 34th St", 2, 0, True, 2, "Very worn on an April 2026 photo, with faded lines, and we couldn't make out the nets", "Witmer_Park408.php"),
  ("Greenwood Park", 41.57862, -93.67931, "100 45th St", 1, 0, True, 0, None, "Greenwood_Park378.php"),
  ("Sheridan Park", 41.62324, -93.5374, "4000 Hull Ave", 1, 0, False, 0, None, "Sheridan_Park398.php"),
  ("Woodlawn Park", 41.63832, -93.6613, "3126 Twana Dr", 1, 0, False, 1, None, "Woodlawn_Park410.php"),
]
parks = []
for name, lat, lon, address, courts, lit, books, pickle, note, page in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
    if pickle:
        r["pickleball"] = pickle
    if note:
        r["note"] = note
    if books:
        r["book"] = BOOK
    if page:
        r["url"] = D + page
    parks.append(r)

city = {
  "city": "Des Moines", "state": "IA", "gov": "City of Des Moines", "checked": "2026-12-28",
  "parks_word": "city parks",
  "words": {
    "title": "Public tennis courts in Des Moines, Iowa: map, lights and booking",
    "desc": "{courts} public tennis courts at {parks} city parks in Des Moines, Iowa: where they are, which have lights, and how to book one. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks.",
    "sub": "You can walk on and play, first come, first served, unless someone has booked the court. Booking one costs $10 an hour, and 30 of the courts can be booked.",
    "lit_head": "Courts with lights",
    "day_head": "Courts without confirmed lights",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "A club in Ames, about 30 miles north of downtown, where anyone can book a court, and a membership club in Urbandale that may let you in with a day or guest pass.",
  },
  "book": {
    "url": BOOK, "text": "Book a court on the city's site", "phone": "515-237-1386",
    "more": [["The city's rental guide", GUIDE], ["The city's list of parks", PARKS]],
  },
  "rules": [
    ["Walking on", "The city's policy, set out in a 2016 council paper, is that drop-in tennis is first come, first served at all its courts, and only an official booking comes before you. It says no more than half the courts at a neighborhood park can be booked at once. McCollum-Waveland and Birdland are the exceptions, for school play and big events."],
    ["Booking", "On the city's booking site, choose Facility Rentals and then the park. The city's guide asks for bookings at least 7 days ahead. Drake, Sheridan, Woodlawn and the two school parks had no tennis courts to book there when we looked."],
    ["Hours", "City parks are closed from 10 p.m. to 6 a.m."],
    ["The two school parks", "At Brody, the school has the courts from 7:45 a.m. to 4 p.m. on school days, from mid-August to early June. The rest of the time they are open to the public from 6 a.m. to 10 p.m. We found no posted school hours for Hoover Meredith, so check the signs there."],
    ["Lights", "Birdland Sports Park is the only place where the city lists lighted tennis courts. We saw light poles by the courts at Hoover Meredith on an aerial photo, but the city's pages don't say if they work."],
    ["Lessons", "You need a permit from the city to give paid private lessons on its courts."],
    ["Courts that are gone", "The city said in January 2026 that it would take out the worn courts at Ashby, Good and Union parks, and they were gone on April 2026 photos. The city turned the court at Burke Park into a multi-use court. Some of the city's lists still name tennis at these parks, and one names a court at Sayers Park that we couldn't find."],
  ],
  "sources": [
    ["City of Des Moines: parks directory", PARKS],
    ["City of Des Moines: booking site", BOOK],
    ["City of Des Moines: parks rental guide", GUIDE],
    ["City of Des Moines: council paper on drop-in play and court bookings, November 2016", DROPIN],
    ["City of Des Moines: park rules, January 2022", RULES],
    ["City of Des Moines: park projects", D + "departments/parks_recreation/about/planning/projects.php"],
    ["Beaverdale Neighborhood Association: courts to be removed, January 2026", CUTS],
  ],
  "source_from": "these public pages",
  "source_note": "We counted courts on aerial photos from March and April 2026.",
  "sources_differ": [
    "Booking price: the city's booking site charges $10 an hour ($5 a half hour at McCollum-Waveland); the 2019 fee ordinance, the newest we found, still says $5 an hour.",
    "The parks directory still lists tennis at Ashby, Burke, Good and Union; the booking site's park notes also name a court at Sayers. None had a tennis court on the April 2026 photos.",
    "In January 2026 the city counted 34 courts after the removals. That matches this page without the two school parks (8 at Brody, 6 at Hoover Meredith).",
  ],
  "labels": [["Drake University", 41.6031, -93.6553], ["State Capitol", 41.5910, -93.6032], ["State Fairgrounds", 41.5954, -93.5464], ["Des Moines Airport", 41.5345, -93.6592], ["Easter Lake", 41.5394, -93.5513]],
  "indoor_miles": 31,
  "parks": parks, "schools": [],
  "left_off": {
    "Ashby Park": "Courts removed; bare ground on the April 27, 2026 photo",
    "Good Park": "Courts removed; bare ground on the April 27, 2026 photo",
    "Union Park": "Court removed; bare ground on the April 27, 2026 photo",
    "Burke Park": "Tennis court turned into a multi-use court",
    "Sayers Park": "No tennis court on the April 10, 2026 photo",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r["courts"] for r in parks if r.get("book")))
assert tot == (48, 13, 7, 30), tot
(HERE / "ia-des-moines.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ia-des-moines.json", tot)
