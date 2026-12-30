"""Macon (Georgia) public courts -> _build/cities/ga-macon.json, which build_city_pages.py reads.
Macon and Bibb County are one government, so the page covers the whole county. The two tennis centers, their hours and their addresses:
the county's tennis page; their court counts: a county bid paper from May 2024, and the photos agree. Recreation centers and parks: the
county's own pages and news posts. Courts were checked by eye on aerial photos from July 13 and October 2, 2025 and on satellite pictures
from December 20, 2025. Pins are ours. All read Dec 30, 2026. School, college, private club and apartment courts are left out.
Run: python3 -I _build/cities/make_macon.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://www.maconbibb.us/"
TENNIS = P + "recreation/tennis-pickleball/"
CENTERS = P + "recreation/recreation-center/"
PARKS = P + "recreation/macon-bibb-county-parks/"
BID = P + "wp-content/uploads/2024/05/24-029-LH-Attachment-B-Scope-of-Work-1.pdf"
AWARD = P + "randystephens92322/"
MEMORIAL = P + "memorialparkribboncutting2026/"
FRANK = P + "community-celebrates-renovations-at-frank-johnson-recreation-center/"
PLAN = P + "frankjohnsonrenovations5525/"
PRICE = P + "recreationupdate5120/"
BURNS = P + "henryburnspark2018/"
SQUARE = P + "picklballstatetourney92223/"
VJDS = "https://visitmacon.org/directory/john-drew-smith-tennis-center/"
VRS = "https://visitmacon.org/directory/randy-stephens-tennis-center/"

# name, lat, lon, address, courts, courts with lights, note, page, phone
ROWS = [
  ("Randy Stephens Tennis Center", 32.70897, -83.69989, "7035 Houston Rd", 23, 23, "Hard courts with LED lights, all wheelchair accessible, and eight small courts for kids that we don't count. It's in the South Bibb Recreation Complex", TENNIS, "478-309-2636"),
  ("John Drew Smith Tennis Center", 32.88834, -83.67971, "3280 N Ingle Pl", 22, 22, "Hard courts, plus six pickleball courts and a court with a hitting wall", TENNIS, "478-216-5939"),
  ("Delores A. Brooks Recreation Center", 32.83152, -83.57256, "3326 Ocmulgee E Blvd", 4, 4, "Blue courts that also have pickleball lines. We see light poles on the photos, but we don't know if they work", CENTERS, None),
  ("L.H. Williams Recreation Center", 32.84483, -83.64788, "325 Pursley St", 2, 2, "Across the street from the center. The county's page for it doesn't mention tennis, but the photos show two courts with light poles", CENTERS, None),
  ("Henry Burns Park", 32.8564, -83.67761, "3298 Ridge Ave", 1, 0, "One court, with pickleball lines too. We don't see light poles on the photos", PARKS, None),
  ("Memorial Park Recreation Center", 32.81577, -83.64692, "2465 2nd St", 1, 0, "A new court for tennis and pickleball. The rebuilt park opened in April 2026", MEMORIAL, None),
  ("Frank Johnson Recreation Center", 32.82725, -83.66355, "2227 Mercer University Dr", 1, 0, "A new court for tennis and pickleball. The county finished the work in September 2026, and we haven't seen a photo of the finished court yet", FRANK, None),
]
parks = []
for name, lat, lon, address, courts, lit, note, page, phone in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "note": note, "url": page}
    if phone: r["phone"] = phone
    parks.append(r)

city = {
  "city": "Macon", "state": "GA", "gov": "Macon-Bibb County", "checked": "2026-12-30", "parks_word": "places",
  "words": {
    "title": "Public tennis courts in Macon, Georgia: map, lights and hours",
    "desc": "{courts} public tennis courts at {parks} places in Macon, Georgia: where they are, which have lights, and hours at the two tennis centers. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Macon, Georgia. The Randy Stephens and John Drew Smith tennis centers have 45 of them, all with lights.",
    "sub": "Both centers are open every day. The last price we found from the county is from May 2020: $4 by day and $5 at night. Call to ask what it is now.",
    "lit_head": "Courts with lights or light poles", "day_head": "Courts without confirmed lights",
  },
  "book": {
    "url": TENNIS, "text": "The county's tennis page and hours", "phone": "478-309-2636",
    "more": [["The county's recreation centers", CENTERS]],
  },
  "rules": [
    ["Hours at the two tennis centers", "Monday to Thursday 8:30 a.m. to 9 p.m., Friday 8:30 a.m. to 7:30 p.m., Saturday 8:30 a.m. to 2:30 p.m. and Sunday 1:30 to 6 p.m. They may close for bad weather and stay open later for big events."],
    ["What it costs", "We didn't find a current price for tennis. When the centers reopened in May 2020, the county charged $4 by day and $5 at night. Call before you go: Randy Stephens is 478-309-2636 and John Drew Smith is 478-216-5939."],
    ["Tournaments", "Both centers host tournaments, so call before a weekend trip."],
    ["For kids", "Randy Stephens has eight small courts for ages 5 to 8, and six of its full-size courts have extra lines for ages 10 and under."],
    ["Recreation center hours", "The recreation center buildings are open Monday to Friday 11 a.m. to 8 p.m. and Saturday 9 a.m. to 3 p.m., and closed on Sunday. In the school year L.H. Williams opens Monday to Friday from 4 to 8 p.m. We don't know if the outdoor courts keep the same hours."],
    ["Indoor tennis", "We know of no indoor tennis courts in Macon. The closest ones on our list are at the Peachtree City Tennis Center, about 68 miles away. Ask them if the public can play."],
    ["Where the lists differ", "Tattnall Square had tennis for years, but its courts are all for pickleball now. Sandy Beach Park at Lake Tobesofkee has pickleball courts only. At Cavalier Fields the old courts are bare ground on photos from 2025."],
  ],
  "sources": [
    ["Macon-Bibb County: tennis and pickleball", TENNIS],
    ["Macon-Bibb County: recreation centers", CENTERS],
    ["Macon-Bibb County: parks", PARKS],
    ["Macon-Bibb County: 2024 bid paper with the court counts (PDF)", BID],
    ["Macon-Bibb County: Randy Stephens award, 2022", AWARD],
    ["Macon-Bibb County: Memorial Park opening, 2026", MEMORIAL],
    ["Macon-Bibb County: Frank Johnson renovation, 2026", FRANK],
    ["Macon-Bibb County: Frank Johnson plans, 2025", PLAN],
    ["Macon-Bibb County: Henry Burns Park, 2018", BURNS],
    ["Macon-Bibb County: prices in May 2020", PRICE],
    ["Macon-Bibb County: pickleball at Tattnall Square, 2023", SQUARE],
    ["Visit Macon: John Drew Smith Tennis Center", VJDS],
    ["Visit Macon: Randy Stephens Tennis Center", VRS],
  ],
  "source_from": "these public pages",
  "source_note": "We checked the courts on aerial photos from July and October 2025 and on satellite pictures from December 2025.",
  "sources_differ": [
    "John Drew Smith: Visit Macon says 24 courts; the county's 2024 bid paper says 22, and the photos agree",
    "John Drew Smith: Visit Macon lists longer hours; we use the county's",
    "L.H. Williams: no tennis on the county's page, two courts on the photos",
  ],
  "labels": [
    ["Downtown", 32.8370, -83.6280],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Tattnall Square Pickleball Center": "All pickleball now",
    "Sandy Beach Park": "Pickleball courts only",
    "Cavalier Fields": "Bare ground where the courts were on the 2025 photos",
    "Mercer University, Wesleyan College, Middle Georgia State University": "College courts",
    "High school courts": "We found no page that says the public may play",
    "Idle Hour Club, Healy Point Country Club": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (54, 7, 51), tot
(HERE / "ga-macon.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ga-macon.json", tot)
