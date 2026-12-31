"""Rancho Cordova (California) public courts -> _build/cities/ca-rancho-cordova.json, which build_city_pages.py reads.
The parks belong to the Cordova Recreation and Park District, not the city. Addresses, hours and lights: the district's park pages, its park rules
(January 2026) and its fall 2026 guide. Court counts: aerial photos from February 3, 2026. All read December 31, 2026. Pins are ours.
Five parks are inside the city limits and are counted. Four just outside, run by the same district, are named in a rule on the page.
Run: python3 -I _build/cities/make_rancho_cordova.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
D = "https://www.cordovarpd.gov/"
GUIDE = D + "DocumentCenter/View/1242/Current-District-Recreation-Guide"
RULES = D + "DocumentCenter/View/467/General-Rules--Regulations"
OLD = D + "DocumentCenter/View/537/CRPD-Inventory-Assessment-Plan"
WORK = D + "220/Park-Development"
ROBERTS = D + "257/Dave-Roberts-Community-Park"

# name, lat, lon, address, zip, town, courts, courts with lights, note, page, extra
ROWS = [
  ("Hagan Community Park", 38.60221, -121.30813, "2197 Chase Dr", "95670", None, 4, 0, "The four older courts between the park and Cordova High's parking lot. The newer blue ones beside them are the school's. A 2012 district report lists lights here, but the park's page doesn't mention them", "269/Hagan-Community-Park", {}),
  ("Lincoln Village Community Park", 38.5677, -121.31868, "3480 Routier Rd", "95827", "Sacramento", 4, 0, "In the city, with a Sacramento mailing address. The park's page lists lighting but doesn't say if it covers the courts", "276/Lincoln-Village-Community-Park", {"pickleball": 2}),
  ("Eagle's Nest Park", 38.54814, -121.23681, "11810 Chrysanthy Blvd", "95742", None, 2, 2, None, "256/Eagles-Nest-Park", {"pickleball": 2}),
  ("Heron Landing Community Park", 38.53817, -121.24145, "11750 Justinian Dr", "95742", None, 2, 0, "Shaded seating between the courts. The district's kids' lessons use them on some Saturdays. The park's page lists lighting but doesn't say if it covers the courts", "286/Heron-Landing-Community-Park", {}),
  ("White Rock Community Park", 38.58536, -121.29822, "10488 White Rock Rd", "95670", None, 2, 0, None, "315/White-Rock-Community-Park", {}),
]
parks = []
for name, lat, lon, address, z, town, courts, lit, note, page, extra in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": D + page}
    if town: r["town"] = town
    if lit: r["lights"] = True
    if note: r["note"] = note
    parks.append({**r, **extra})

city = {
  "city": "Rancho Cordova", "state": "CA", "gov": "the Cordova Recreation and Park District", "checked": "2026-12-31", "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in Rancho Cordova, California: map, lights and lessons",
    "desc": "{courts} public tennis courts at {parks} parks in Rancho Cordova, California: where they are, which have lights, what's closed, and four more parks just outside the city. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Rancho Cordova, California. Hagan and Lincoln Village have four each. The two at Eagle's Nest have lights.",
    "sub": "The Cordova Recreation and Park District runs all of them, plus eight more courts at four parks just outside the city.",
    "lit_head": "Courts with lights",
    "day_head": "Other courts",
  },
  "book": {
    "url": GUIDE, "text": "The park district's activity guide", "phone": "916-842-3300",
    "more": [["What the district is building", WORK]],
  },
  "rules": [
    ["Just outside the city", "The same district has two courts at each of these: Rosemont Community Park, 9326 Americana Way, and Larchmont Community Park, 2449 Stansberry Way, both with lights. It also has two each at Riviera East Park, 9580 Mira Del Rio Dr, and Veteran's Park, 4530 Excelsior Rd in Mather. Neither had lights in the district's 2012 report."],
    ["What it costs", "We found no court fee and no way to reserve a single court online."],
    ["Parking at Hagan", "From May to September, parking at Hagan Community Park costs $6 a car on Saturdays, Sundays and holidays. A season pass is $23."],
    ["Hours and lights", "The parks are open from sunrise to sunset. You can stay later on lighted courts, where the lights turn off by themselves at 10 p.m."],
    ["Lessons", "In fall 2026 the district ran tennis lessons for ages 9 to 14 at Heron Landing and Rosemont, and for ages 16 and up at Rosemont. Look in its guide for the next dates."],
    ["Riviera East", "The fall 2026 guide says the courts there would be resurfaced in late fall. We couldn't find out if the work is done, so call 916-842-3300 first."],
    ["Dave Roberts Community Park", "The old tennis courts at 10820 Mapola Way are out of use and closed to the public, so we don't count them."],
    ["Bikes", "Bikes aren't allowed on the tennis courts."],
    ["Indoor tennis", "The closest indoor courts we know of are at Spare Time Indoors, 11205 Pyrites Way in Gold River. They're for members of the Spare Time clubs, who can bring a guest for a daily fee."],
    ["School courts", "Cordova High School's four courts are next to Hagan's. We found nothing that says when the public can use them, so we don't count them."],
    ["Questions", "Call the Cordova Recreation and Park District at 916-842-3300."],
  ],
  "sources": [
    ["Park district: activity guide, fall 2026 (PDF)", GUIDE],
    ["Park district: park rules, January 2026 (PDF)", RULES],
    ["Park district: inventory of its parks, 2012 (PDF)", OLD],
    ["Spare Time Indoors", "https://www.sparetimesportsclubs.com/indoors/visit/"],
    ["Park district: Dave Roberts Community Park", ROBERTS],
    ["Park district: Rosemont Community Park", D + "296/Rosemont-Community-Park"],
    ["Park district: Larchmont Community Park", D + "271/Larchmont-Community-Park"],
  ],
  "source_from": "the Cordova Recreation and Park District", "runs": "The park district",
  "source_note": "We checked every court count on aerial photos from February 2026.",
  "sources_differ": [
    "Heron Landing: the district's picture says 4 tennis courts, the photo and the guide (Tennis Courts 1 & 2) say 2",
    "Rosemont: the district's picture says 4 tennis courts, from before the 2024 rebuild; 2 tennis courts and separate pickleball courts now",
    "Hagan: lights only in the 2012 inventory; Lincoln Village: 2012 inventory says its lights didn't work then",
    "White Rock: the 2012 inventory lists 2 lighted courts that were removed; the courts there now came after, no word on lights",
  ],
  "labels": [
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Rosemont, Larchmont, Riviera East and Veteran's parks": "Just outside the city limits, 2 courts each; named in a rule on the page",
    "Dave Roberts Community Park": "4 old courts, decommissioned and closed to the public",
    "Cordova High School": "4 courts, no word on public hours",
    "Apartment, condo and backyard courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (14, 5, 2), tot
(HERE / "ca-rancho-cordova.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ca-rancho-cordova.json", tot)
