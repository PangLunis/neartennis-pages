"""Athens (Georgia) public courts -> _build/cities/ga-athens.json, which build_city_pages.py reads.
Athens and Clarke County are one government, so the page covers the whole county. Court counts, lights, hours and addresses: the county's
own tennis page and park pages, read Dec 30, 2026. Courts were checked by eye on aerial photos from September and October 2025. Pins are
ours. School, university, private club and apartment courts are left out.
Run: python3 -I _build/cities/make_athens.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://www.accgov.com/"
TENNIS = P + "531/Tennis-Courts"
CENTER = P + "5694/Tennis-Center"
BISHOP = P + "2759/Bishop-Park"
HEARD = P + "2761/Heard-Park-previously-E-Athens-Community"
LAY = P + "2766/Lay-Park"
SATTER = P + "2777/Satterfield-Park"
SOUTHEAST = P + "2778/Southeast-Clarke-Park"
SANDY = P + "2776/Sandy-Creek-Park"
FEES = P + "7837/Fees"
ADULT = P + "2443/Adult-Sports"
RESURF = P + "8796/Sub-Project-10-Tennis-Courts"

# name, lat, lon, address, courts, courts with lights, note, page, phone
ROWS = [
  ("Athens-Clarke County Tennis Center", 33.92479, -83.30299, "4460 Lexington Rd", 12, 12, "Hard courts, open to anyone, first come, first served. It has its own driveway off Lexington Road, past the main entrance to Southeast Clarke Park", CENTER, "706-613-3991"),
  ("Bishop Park", 33.96501, -83.41321, "705 Sunset Dr", 9, 9, "First come, first served, unless a program has them. The three courts closest to Sunset Drive also have black pickleball lines", BISHOP, "706-613-3589"),
  ("Satterfield Park", 33.94169, -83.32005, "2950 Cherokee Rd", 3, 3, "These courts have pickleball lines too. The county says improvement work has started at this park, so call before you go", SATTER, "706-613-3991"),
  ("Lay Park", 33.96456, -83.37523, "297 Hoyt St", 1, 1, "The closest park to downtown Athens", LAY, "706-613-3596"),
  ("Heard Park", 33.96017, -83.35600, "400 McKinley Dr", 2, 0, "This was called the East Athens Community Center until 2021. The county's list doesn't mention lights here", HEARD, "706-613-3593"),
  ("Sandy Creek Park", 34.02867, -83.38527, "400 Bob Holman Rd", 2, 0, "The county redid these courts in 2017, but the lines look faint on a photo from October 2025 and its tennis page doesn't list them. Call before you pay to get in", SANDY, "706-613-3631"),
]
parks = []
for name, lat, lon, address, courts, lit, note, page, phone in ROWS:
    parks.append({"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "note": note, "url": page, "phone": phone})

city = {
  "city": "Athens", "state": "GA", "gov": "Athens-Clarke County", "runs": "The county", "checked": "2026-12-30", "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in Athens, Georgia: map, lights and hours",
    "desc": "{courts} public tennis courts at {parks} parks in Athens, Georgia: where they are, which have lights, and hours at the county tennis center. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Athens, Georgia. The county tennis center has 12 of them and Bishop Park has nine, all with lights.",
    "sub": "At the tennis center and Bishop Park it's first come, first served. The tennis center's courts open at 8 a.m. every day.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights",
  },
  "book": {
    "url": CENTER, "text": "The county's tennis center page and hours", "phone": "706-613-3991",
    "more": [["All the county's tennis courts", TENNIS], ["Adult classes and leagues", ADULT]],
  },
  "rules": [
    ["Hours at the tennis center", "The courts, gate and restrooms open at 8 a.m. every day. Staff are there Monday to Friday 8 a.m. to 9 p.m., Saturday 10 a.m. to 6 p.m. and Sunday 1 to 6 p.m. Weather can change the hours."],
    ["Hours at the parks", "Bishop Park and Satterfield Park are open every day from 8 a.m. to sunset. The community centers at Lay Park and Heard Park are open Monday to Friday 8 a.m. to 9 p.m., Saturday 9 a.m. to 6 p.m. and Sunday 2 to 6 p.m. We don't know if the courts there keep the same hours."],
    ["What it costs", "The county's tennis pages don't name a price for playing on these courts. Sandy Creek Park charges $2 per person to get in, and it's free under age 4 and from age 65."],
    ["Sandy Creek Park", "It's closed on Mondays. At the end of December 2026 it was open from 8 a.m. to 5:30 p.m., and the entrance gate closes 30 minutes earlier. The hours change with the season."],
    ["Classes and leagues", "The county has beginner classes, clinics and private lessons at the tennis center, and classes at Bishop Park too. The Clarke Oconee Tennis Association plays its leagues with the county."],
    ["Pickleball", "Southeast Clarke Park has six pickleball courts, without lights. You can also play on the lined courts at Bishop Park and Satterfield Park when they aren't reserved for tennis."],
    ["Indoor tennis", "We know of no indoor courts in Athens that say they're open to the public. Bishop Park has two courts under a roof, but the county says access is limited for now. The University of Georgia has indoor courts, and we found no page that says the public can play there. The closest indoor club on our list that takes the public is the Smithgall Tennis Center in Gainesville, Georgia, about 35 miles away."],
    ["Where the lists differ", "The county's tennis page still names two tennis courts at Southeast Clarke Park, apart from the tennis center. On an aerial photo from August 2025 we see six pickleball courts there and no tennis courts, so we don't count them."],
  ],
  "sources": [
    ["Athens-Clarke County: tennis courts", TENNIS],
    ["Athens-Clarke County: tennis center", CENTER],
    ["Athens-Clarke County: Bishop Park", BISHOP],
    ["Athens-Clarke County: Satterfield Park", SATTER],
    ["Athens-Clarke County: Lay Park", LAY],
    ["Athens-Clarke County: Heard Park", HEARD],
    ["Athens-Clarke County: Sandy Creek Park", SANDY],
    ["Athens-Clarke County: Sandy Creek Park prices", FEES],
    ["Athens-Clarke County: Southeast Clarke Park", SOUTHEAST],
    ["Athens-Clarke County: adult sports, with tennis and pickleball", ADULT],
    ["Athens-Clarke County: courts redone in 2017", RESURF],
  ],
  "source_from": "the county",
  "source_note": "We checked the courts on aerial photos from August to October 2025.",
  "sources_differ": [
    "Southeast Clarke Park: the county's tennis page says two tennis courts; the August 2025 photo shows six pickleball courts",
    "Sandy Creek Park: not on the county's tennis page; two courts on the photos and in the 2017 project",
  ],
  "labels": [
    ["Downtown", 33.9520, -83.3850],
    ["Winterville", 33.9670, -83.2880],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Southeast Clarke Park": "The two old tennis courts are six pickleball courts now",
    "University of Georgia courts": "No page that says the public may play",
    "Clarke Central, Cedar Shoals and Athens Christian schools": "No page that says the public may play",
    "Athens Country Club": "Members",
    "Apartment and condo courts": "Residents",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (29, 6, 25), tot
(HERE / "ga-athens.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ga-athens.json", tot)
