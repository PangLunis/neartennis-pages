"""Garland, Texas public courts -> _build/cities/tx-garland.json, which build_city_pages.py reads. Two city tennis centers and four city parks.
Sources, read Jan 1, 2027: the city's tennis and pickleball page, its park pages, its park map and project map (ArcGIS StoryMaps), and the centers' own pages and policy PDF (Impact Activities runs both for the city).
Counts: every court was counted by eye on aerial photos dated October 19 and 21, 2025. One row differs from the city's table:
  Jack Coleman: the table says 13. The October 2025 photo shows the old 13. The center reopened October 1, 2026 with 6 tennis and 18 pickleball courts (its own pages). We use 6.
Lights: the city's table, and the photos show poles. Winters Park: table says yes, photo shows four light poles, the park map says unlighted. Counted as lit, with a note.
Left off: Central Park (4 courts, closed for renovations), Lou Huff Park (1 court, becoming a futsal court), Holford Park (pickleball only), public schools, SpringPark and other private courts.
Re-check: Central Park reopening; resurfacing at Bradfield, Cullom and Groves; the move to CourtReserve on January 4, 2027 and the court prices; Lou Huff in late 2027.
Pins are ours (on the courts). Run: python3 -I _build/cities/make_garland_tx.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://www.garlandtx.gov/"
TENNIS, FAC = G + "1942/Tennis-Pickleball", G + "Facilities/Facility/Details/"
NEWS = G + "4063/Parks-Recreation"     # its news box says the Central Park courts are closed and Bradfield's recreation center shut
I = "https://www.impactactivities.com/"
BOB, COLE, COLE_RES = I + "bobday", I + "jackcoleman", I + "jackcoleman/reserve"

# name, lat, lon, address, zip, courts, lit, page, phone, pickleball lines, note
ROWS = [
  ("Bob Day Tennis Center", 32.91414, -96.60579, "1801 State Highway 66", "75040", 12, 12, BOB, "972-205-2977", 0, "Opened in March 2026 at Tuckerville Park. Two of the courts have terraced seating. There's a pro shop with restrooms and showers"),
  ("Jack Coleman Pickleball & Tennis Center", 32.89042, -96.64170, "845 Briarwood Dr", "75041", 6, 6, COLE, "972-205-2778", 0, "$3 a person for 30, 60 or 90 minutes, paid at the front desk. In Rick Oden Park, with 18 pickleball courts. Closed from noon to 4:30 on weekdays"),
  ("Bradfield Park", 32.92106, -96.62118, "1220 Castle Dr", "75040", 2, 2, FAC + "Bradfield-Park-21", None, 0, "The park's recreation center closed in September 2026, but the city still lists these courts"),
  ("Cullom Park", 32.92396, -96.64607, "1310 Travis St", "75040", 2, 2, FAC + "Cullom-Park-27", None, 0, "The paint looked badly worn in an October 2025 photo"),
  ("Winters Park", 32.95240, -96.65230, "1330 Spring Creek Dr", "75040", 2, 2, FAC + "Winters-Park-72", None, 0, "About 1,000 feet west of the softball fields. The city's tennis page says these have lights, and the photo shows the poles, but the city's park map says they don't. Look before you plan a night game"),
  ("Groves Park", 32.92625, -96.67655, "1510 Bobbie Ln", "75042", 2, 0, FAC + "Groves-Park-39", None, 0, "By the baseball fields, with a parking lot next to the courts"),
]
parks = []
for n, la, lo, ad, z, c, lit, page, phone, lines, note in ROWS:
    r = {"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": 0 if phone else c, "url": page, "area": "City tennis centers" if phone else "Free city parks"}
    if phone: r["phone"] = phone
    if n.startswith("Jack"): r["book"] = COLE_RES
    if lines: r["pickleball"] = lines
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Garland", "state": "TX", "gov": "the City of Garland", "checked": "2027-01-01", "parks_word": "places", "groups": ["City tennis centers", "Free city parks"],
  "words": {"title": "Public tennis courts in Garland, Texas: map, lights, prices",
    "desc": "{courts} public tennis courts at {parks} places in Garland, Texas: the new Bob Day Tennis Center, Jack Coleman and four free city parks, with lights, prices and how to book. Checked {date}.",
    "lead": "{courts} public courts at {parks} places in Garland, Texas. Bob Day Tennis Center, which opened in March 2026, has 12 of them.",
    "sub": "You pay to play at the two city tennis centers. Courts at the four parks are free and first come, first served.",
    "indoor_head": "Closest indoor courts",
    "indoor": "We don't know of an indoor club in Garland. This is the closest one we found that takes players who aren't members."},
  "indoor_miles": 19,
  "indoor_pages": [["Texas", "/indoor-tennis/texas/"]],
  "book": {"url": TENNIS, "text": "The city's tennis page", "phone": "972-205-2750",
    "more": [["Bob Day Tennis Center", BOB], ["Reserve at Jack Coleman", COLE_RES]]},
  "rules": [
    ["Free park courts", "Walk on. The city says these courts are first come, first served, from 6 a.m. to 10 p.m. every day."],
    ["Bob Day Tennis Center", "Reserve a court or drop in. It's open 7:30 a.m. to 10 p.m. on weekdays and 7:30 a.m. to 9 p.m. on weekends. You pay to play, but we couldn't find the price online, so ask at 972-205-2977."],
    ["Jack Coleman", "$3 a person, for 30, 60 or 90 minutes. Pick a time on its website and pay at the front desk. It's open 7 a.m. to noon and 4:30 to 10 p.m. on weekdays, and 7 a.m. to 9 p.m. on weekends."],
    ["Booking at the two centers", "Without a membership you can book up to 3 days ahead, counting today. Members get 8 days. A booking lasts up to 90 minutes, and each person can have one per day. Every player needs an online account and a signed waiver."],
    ["A new booking system", "Both centers move to a system called CourtReserve on January 4, 2027. If you aren't a member, you'll need to make a new account there. Each booking will need at least two players, each with their own account."],
    ["If you can't make it", "Cancel at least 24 hours ahead. Without a membership, you're charged if you cancel late or don't show up. Check in within 15 minutes of your start time, or the center can give the court away."],
    ["Membership", "$25 a month for one person or $54 for a family, plus a fee to join of $69.99 or $99.99. It includes a free outdoor court for 90 minutes a day at every Impact Activities center in Texas. Sales start again on January 4, 2027."],
    ["Central Park", "The four courts here are closed for renovations, so they aren't in our count."],
    ["More park work is coming", "The city plans to resurface the courts at Central, Bradfield, Cullom and Groves parks, add pickleball lines and improve the lights. It was still in design when we checked, so a park could close for a while."],
    ["Pickleball", "Jack Coleman has 18 pickleball courts. Holford Park has three outdoor ones, and they're free."],
    ["School courts", "Some Garland schools have courts too. We couldn't find a page that says when the public can use them, so they aren't in our count."]],
  "sources": [["Tennis and pickleball courts", TENNIS], ["parks news", NEWS], ["Bob Day Tennis Center", BOB], ["Jack Coleman courts and price", COLE_RES]],
  "source_from": "the City of Garland and Impact Activities, which runs both tennis centers",
  "source_note": "We counted the courts on aerial photos from October 2025, except at Jack Coleman. The city's page still lists 13 tennis courts there. It reopened in October 2026 with six for tennis and 18 for pickleball, so we use six.",
  "labels": [["TX-66", 32.90884, -96.62683], ["Bush Turnpike", 32.97064, -96.65051], ["Broadway Blvd", 32.86696, -96.60768], ["I-30", 32.84912, -96.57281], ["Northwest Hwy", 32.86108, -96.64246]],
  "parks": parks, "schools": [],
  "left_off": {"Central Park": "4 courts, closed for renovations", "Lou Huff Park": "1 court in the October 2025 photo; the park is being rebuilt and the court becomes a futsal court", "Holford Park": "Three pickleball courts, no tennis", "O'Banion Middle School, South Garland, North Garland and Lakeview Centennial high schools and others": "No page says when the public can use them", "SpringPark and other neighborhood or apartment courts": "Private"}}
got = (sum(r["courts"] for r in parks), len({r["name"].split(",")[0] for r in parks}), sum(r["lit"] for r in parks))
assert got == (26, 6, 24), got
(HERE / "tx-garland.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks,", got[2], "lit")
