"""West Palm Beach (Florida) public courts -> _build/cities/fl-west-palm-beach.json, which build_city_pages.py reads.
New prices, dates and who runs the tennis centers: Stet News and WLRN, 2025 and 2026. The county's own page for its two parks. The city's site doesn't let us in.
Court counts: aerial photos from January 2024, May and November 2025, and satellite pictures from August to November 2026. All read Dec 31, 2026. Pins are ours.
School, university, hotel, apartment and country club courts are left out.
Run: python3 -I _build/cities/make_west_palm_beach.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
STET = "https://stetnews.org/"
DEC = STET + "2026/12/14/days-of-free-tennis-in-west-palm-are-about-to-end/"
OCT = "https://www.wlrn.org/government-politics/2026-10-06/west-palm-tennis-turmoil-nears-resolution"
OLD = STET + "2025/12/01/west-palm-tennis-center-shake-up-angers-players/"
SHOP = "https://www.thetennisproshop.com/"
COUNTY = "https://discover.pbc.gov/parks/Amenities/Tennis-Courts.aspx"
CURRIE = "https://www.wptv.com/news/region-c-palm-beach-county/west-palm-beach/currie-park-boat-ramps-parking-lot-will-be-closed-until-at-least-spring-2027-in-west-palm-beach"
GUIDE = "https://wpbparks.com/west-palm-beach-parks/"

# name, lat, lon, address, zip, courts, courts with lights, note, extra
ROWS = [
  ("South Olive Tennis Center", 26.6512, -80.0551, "345 Summa St", "33405", 12, 12, "Resurfaced in 2025 with three new courts. Free until a new operator takes over on May 1, 2027", {"surface": "Hard", "phone": "561-762-3047"}),
  ("Howard Park Tennis Center", 26.70375, -80.06053, "1302 Parker Ave", "33401", 9, 9, "Seven clay courts and two hard courts, next to four pickleball courts. New prices start on January 4, 2027", {"phone": "561-804-4929"}),
  ("Gaines Park Tennis Center", 26.72696, -80.0679, "1501 N Australian Ave", "33401", 8, 8, "Resurfaced in 2026 with two new courts and a clubhouse. Residents pay $6 an hour at peak times", {"surface": "Hard"}),
  ("Coleman Park", 26.73289, -80.06396, "1116 21st St", "33407", 1, 1, "Next to a basketball court", {"surface": "Hard", "phone": "561-804-4965"}),
  ("Blum Park", 26.73442, -80.05516, "2301 Spruce Ave", "33407", 1, 1, "In the Pleasant City neighborhood", {"surface": "Hard"}),
  ("Phipps Park", 26.67263, -80.05732, "4715 S Dixie Hwy", "33405", 4, 0, "Open sunrise to sunset", {"surface": "Hard"}),
  ("Chillingworth Park", 26.70971, -80.08405, "414 Erie Pl", "33409", 1, 0, "Open sunrise to sunset. Next to a basketball court", {"surface": "Hard"}),
  ("Vedado Park", 26.67837, -80.06588, "3710 Paseo Andalusia", "33405", 1, 0, "Next to a basketball court", {"surface": "Hard", "phone": "561-804-4990"}),
]
parks = []
for name, lat, lon, address, z, courts, lit, note, extra in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
    if lit: r["lights"] = True
    if note: r["note"] = note
    parks.append({**r, **extra})

city = {
  "city": "West Palm Beach", "state": "FL", "gov": "City of West Palm Beach", "checked": "2026-12-31", "parks_word": "places",
  "words": {
    "title": "Public tennis courts in West Palm Beach, Florida: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} places in West Palm Beach, Florida, 31 of them with lights. Where they are, and what the new prices are at the three tennis centers. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in West Palm Beach, Florida. Most are at three tennis centers, and those are switching to paid courts between December 2026 and May 2027.",
    "sub": "The other eight courts are at five neighborhood parks. The new prices don't cover them.",
    "lit_head": "Courts with lights",
    "day_head": "Daytime courts",
  },
  "book": {
    "url": DEC, "text": "What's changing at the tennis centers", "phone": "561-804-4900",
    "more": [["South Olive tennis shop", SHOP], ["County courts nearby", COUNTY]],
  },
  "rules": [
    ["What's changing", "A company called Let's Play Tennis is taking over the city's three tennis centers. It started at Gaines Park on December 15, 2026. Howard Park is next on January 4, 2027, then South Olive on May 1, 2027."],
    ["New prices", "At peak times, residents pay $6 an hour at Gaines Park, $9 at South Olive and $13 at Howard Park. The middle of the day costs less, and non-residents pay nearly double. A yearly permit for all three costs up to $1,380."],
    ["Until the change", "The hard courts at South Olive should stay free until May 1, 2027. Howard Park has been charging residents $8 and non-residents $10 for its clay courts."],
    ["Can I reserve a court?", "Under the new operator you'll have to book online and play at your set time. We haven't found the booking page yet, so call the city's Parks and Recreation office at 561-804-4900 before you go."],
    ["Neighborhood parks", "The new prices are only for the three tennis centers. We found no charge for the courts at Phipps, Coleman, Blum, Chillingworth and Vedado parks."],
    ["Currie Park", "The three courts at Currie Park closed in January 2026 while the park is rebuilt. Satellite pictures from October 2026 show a building site there, so we don't count them. The city has said the new park should open in spring 2027."],
    ["Just outside the city", "Palm Beach County has free courts with lights at Lake Lytal Park (3645 Gun Club Rd, four courts) and Okeeheelee Park (7715 Forest Hill Blvd, six courts). They're first come, first served until 10 p.m. Keep it to an hour if others are waiting."],
    ["School and private courts", "Several schools and Palm Beach Atlantic University have courts too. We found nothing that says when the public can use them, so we don't count them."],
  ],
  "source_from": "local news, the county and our own look at aerial photos",
  "sources": [
    ["Stet News: days of free tennis are about to end, December 2026", DEC],
    ["WLRN: West Palm tennis, October 2026", OCT],
    ["Stet News: tennis center shake-up, December 2025", OLD],
    ["WPTV: Currie Park closed for its rebuild", CURRIE],
    ["The Tennis Pro Shop at South Olive", SHOP],
    ["Palm Beach County: tennis courts", COUNTY],
    ["WPB Parks, a local guide to the parks", GUIDE],
  ],
  "source_note": "We couldn't open the city's own site. We counted every court on aerial photos from 2024 and 2025, and checked the two newest centers on satellite pictures from November 2026. The lights at Blum Park are from an online listing.",
  "sources_differ": [
    "South Olive: the local guide still says nine courts, the December 2025 news story and the November 2025 photo say twelve",
    "Phipps Park: the local guide doesn't list tennis, the November 2025 photo shows four tennis courts with players on them",
    "Chillingworth Park: listings give 414, 420 and 474 Erie Pl",
  ],
  "labels": [
    ["Downtown", 26.7135, -80.0530],
    ["Northwood", 26.7440, -80.0590],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Currie Park": "3 courts, closed January 2026, building site on the October 2026 satellite picture",
    "Rinker Athletic Campus": "Palm Beach Atlantic University, 13 courts",
    "The Greene School": "Private school, 4 courts",
    "Palm Beach Lakes High and the middle schools": "No word on public hours",
    "Bear Lakes Country Club and condo courts": "Private",
    "Lake Lytal and Okeeheelee parks": "County parks outside the city limits, in a rule instead",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (37, 8, 31), tot
(HERE / "fl-west-palm-beach.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("fl-west-palm-beach.json", tot)
