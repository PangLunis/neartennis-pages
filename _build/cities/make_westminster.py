"""Westminster, Colorado public courts -> _build/cities/co-westminster.json, which build_city_pages.py reads.
Places, addresses and counts: the City of Westminster's own park pages and its list of athletic fields (Countryside). Counts match
aerial photos from September to November 2025. Pins are ours. All read Dec 30, 2026. Schools, HOA and private courts are left out.
Run: python3 -I _build/cities/make_westminster.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://www.westminsterco.gov/"
PARK = G + "Facilities/Facility/Details/"
FIELDS, PICKLE, RULES, BISHOP = G + "431/Listing-of-Athletic-Fields", G + "318/Adult-Pickleball", G + "284/Rules-Regulations", G + "1183/Bishop-Square-Park-Improvement-Project"
WEST, NORTH, SOUTH = "West side, by Standley Lake", "North and central Westminster", "South Westminster"

# name, lat, lon, address, courts, note, page
ROWS = {
 WEST: [
  ("Countryside Park", 39.88692, -105.11821, "10470 Oak St", 4, "Two courts with tennis lines only, and two that also have pickleball lines. Leagues use the pickleball ones on summer evenings", FIELDS),
  ("Kings Mill Park", 39.85991, -105.09728, "9018 Field St", 2, "Renovated, and open for play, the city says. Tennis lines only", PARK + "30"),
  ("Westbrook Park", 39.87193, -105.10318, "9750 W 97th Ave", 1, "One court beside the inline hockey rink. The surface looked faded on the photo", PARK + "63"),
 ],
 NORTH: [
  ("Sheridan Green Park", 39.89641, -105.06264, "10951 Harlan St", 2, "Called Stratford Park until October 2025. The enlarged park had its grand opening in November 2026", PARK + "55"),
  ("Westfield Village Park", 39.90453, -105.04623, "11550 Wolff St", 2, "The city set resurfacing for May 2024, and the surface looked fresh on the October 2025 photo. Tennis lines only", PARK + "64"),
  ("Windsor Park", 39.89174, -105.03309, "3545 W 107th Ave", 2, "Clear tennis lines on the photo. Close to the Farmers' High Line Canal trail", PARK + "69"),
  ("Carroll Butts Park", 39.87147, -105.03879, "4201 W 94th Ave", 1, "One court by the parking lot. The pickleball courts here are separate", PARK + "12"),
 ],
 SOUTH: [
  ("Westminster Hills Park", 39.84276, -105.0411, "4105 W 80th Ave", 2, "Bright blue courts with clear tennis lines on the photo", PARK + "66"),
  ("Wolff Run Park", 39.83778, -105.04849, "4705 W 76th Ave", 2, "Worn, with long cracks and extra pickleball lines on the October 2025 photo. Nets were up", PARK + "70"),
 ],
}
parks = [{"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": 0, "reserve": 0, "walkon": 0,
          "note": note, "url": url}
         for g, rows in ROWS.items() for n, lat, lon, a, c, note, url in rows]

city = {
  "city": "Westminster", "state": "CO", "gov": "the City of Westminster", "checked": "2026-12-30",
  "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "Westminster" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Westminster, Colorado: map, parks and indoor tennis",
    "desc": "{courts} public tennis courts at {parks} city parks in Westminster, Colorado: where they are, which are shared with pickleball, which park is being rebuilt, and indoor courts nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Westminster, Colorado. Countryside Park has four, six parks have two each, and Westbrook and Carroll Butts have one. Bishop Square's two courts are being rebuilt.",
    "sub": "We found no fee for walking on. Questions: Westminster City Hall, 303-658-2400.",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Apex Tennis Center in Arvada is the closest, about six miles away, and rents its courts to anyone. Denver Tennis Park does too. The other two are clubs, with rules for guests.",
  },
  "indoor_miles": 14.5,
  "indoor_pages": [["Colorado", "/indoor-tennis/colorado/"]],
  "book": {"url": FIELDS, "text": "The city's list of fields and courts to rent", "phone": "303-658-2400",
           "more": [["Pickleball courts and leagues", PICKLE], ["Bishop Square rebuild", BISHOP]]},
  "rules": [
    ["What it costs", "We found no fee for walking on to a court."],
    ["Hours", "City parks are closed from 11 pm to sunrise, unless a park has other hours posted."],
    ["Lights", "The city's pages don't say that any of these courts have lights, so plan on daylight."],
    ["Being rebuilt", "Bishop Square Park, 8150 Hooker St, had two lighted courts. The city planned to take them out from late August 2026 and to build two new ones with LED lights, about nine months of work. We'll add them back when they open."],
    ["Pickleball", "Pickleball leagues used the courts with pickleball lines at Countryside on Tuesday and Thursday evenings, 5:30 to 10 pm, from May 12 to September 24, 2026. For pickleball only, Municipal Park at 3025 W 76th Ave has six lighted courts, open 7 am to 10 pm."],
    ["Renting courts", "Countryside's courts are on the city's list of fields to rent, by email to its Athletic Fields staff. We found no way to reserve the other courts."],
    ["Dogs and alcohol", "Dogs must be on a leash of 15 feet or less. Alcohol needs a permit."],
  ],
  "sources": [
    ["City parks and facilities", G + "Facilities"],
    ["Fields and courts to rent", FIELDS],
    ["Bishop Square rebuild", BISHOP],
    ["Park rules", RULES],
  ],
  "source_from": "the City of Westminster",
  "source_note": "We checked the counts on aerial photos from September to November 2025.",
  "sources_differ": [
    "Westfield Village Park: the city says two courts, Hyland Hills says one; two on the October 2025 photo.",
    "Countryside: the fields list says one of the four courts is striped for pickleball; two have pickleball lines on the November 2025 photo.",
  ],
  "labels": [
    ["Standley Lake", 39.8785, -105.1250],
    ["Historic Westminster", 39.8290, -105.0330],
    ["City Center", 39.8640, -105.0560],
    ["Legacy Ridge", 39.9010, -105.0290],
    ["The Ranch", 39.9130, -105.0130],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Bishop Square Park": "Two courts being rebuilt from August 2026, about nine months. Look again around May or June 2027",
    "Municipal Park": "Pickleball only",
    "School courts": "Nothing official about public play",
    "HOA and club courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (18, 9, 0), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [7, 7, 4]
(HERE / "co-westminster.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("co-westminster.json", tot)
