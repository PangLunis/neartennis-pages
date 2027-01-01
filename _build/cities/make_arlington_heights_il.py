"""Arlington Heights, Illinois public courts -> _build/cities/il-arlington-heights.json, which build_city_pages.py reads.
Which parks, how many courts, which have lights, and walk-on or permit: the table on the Arlington Heights Park District's outdoor courts page. We counted all 16 places on aerial photos from March 8 and 9, 2026 and got the same numbers. All pages read Dec 31, 2026.
Pickleball lines: Carefree Park's own page says so; at Creekside and Greenbrier we saw them on the photos.
Pins are ours (the middle of the courts). Three park pages give another address than the table (Dryden, Green Slopes, Greenbrier); the table's is used because it is the courts' side.
Re-check: spring 2027 (opening of the courts, permit dates), late May 2027 (Forest View's outdoor price, the clubs' summer prices and hours).
Run: python3 -I _build/cities/make_arlington_heights_il.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
A = "https://www.ahpd.org/"
COURTS, CLUBS, L = A + "parks/outdoor-courts/", A + "facilities/tennis-clubs/", A + "location/"
FV, HTC, CAP = L + "forest-view-racquet-and-fitness-club/", L + "heritage-tennis-club/", A + "about-us/capital-improvements/"
LIT, DAY, PAID = "Parks with lights", "Parks without lights", "Courts you pay for"

# name, lat, lon, address, zip, courts, lit, walk-on only, courts that also have pickleball lines, note, page, more
ROWS = {
LIT: [
  ("Pioneer Park", 42.07681, -87.99252, "500 S Fernandez Ave", "60005", 4, 4, False, 0, None, L + "pioneer-park/", {"phone": "847-577-3035"}),
  ("Camelot Park", 42.12042, -87.96944, "1005 E Suffield Dr", "60004", 3, 3, False, 0, "The courts were replaced in 2026", L + "camelot-park/", {"phone": "847-577-3010"}),
  ("Heritage Park", 42.05488, -87.99121, "506 W Victoria Ln", "60005", 3, 3, False, 0, None, L + "heritage-park/", {"phone": "847-577-3020"}),
  ("Recreation Park", 42.08305, -87.97763, "500 E Miner St", "60004", 3, 3, False, 0, "The courts are new and opened in June 2025", L + "recreation-park/", {"phone": "847-577-3040"}),
  ("Frontier Park", 42.11097, -87.99419, "1913 N Kennicott Dr", "60004", 2, 2, False, 0, None, L + "frontier-park/", {}),
  ("Hasbrook Park", 42.10487, -87.98840, "333 W Maude Ave", "60004", 2, 2, True, 0, None, L + "hasbrook-park/", {"phone": "847-577-3028"}),
], DAY: [
  ("Centennial Park", 42.12892, -87.96564, "1301 E Burr Oak Dr", "60004", 4, 0, False, 0, None, L + "centennial-park/", {}),
  ("Raven Park", 42.12879, -87.98641, "2913 N Mitchell Ave", "60004", 3, 0, False, 0, None, L + "raven-park/", {}),
  ("Wildwood Park", 42.11739, -87.95908, "2321 N Prindle Ave", "60004", 3, 0, False, 0, None, L + "wildwood-park/", {}),
  ("Carefree Park", 42.06083, -87.97559, "508 E Lincoln St", "60005", 2, 0, True, 2, None, L + "carefree-park/", {}),
  ("Creekside Park", 42.14990, -88.00061, "1928 N Schaefer Rd", "60004", 2, 0, True, 2, None, L + "creekside-park/", {}),
  ("Dryden Park", 42.07077, -87.97236, "811 E Rockwell St", "60005", 2, 0, False, 0, "Behind the school, beside six pickleball courts. Renovated in 2022", L + "dryden-park/", {}),
  ("Green Slopes Park", 42.10151, -87.97615, "1341 N Belmont Ave", "60004", 2, 0, False, 0, "Beside four pickleball courts. Open 8 a.m. to dusk, renovated in 2021", L + "green-slopes-park/", {}),
  ("Greenbrier Park", 42.12129, -87.99999, "1410 W Roanoke Dr", "60004", 1, 0, True, 1, None, L + "greenbrier-park/", {}),
  ("Victory Park", 42.05972, -87.99751, "1313 S Harvard Ave", "60005", 1, 0, True, 0, None, L + "victory-park/", {}),
], PAID: [
  ("Forest View Racquet & Fitness Club", 42.04474, -87.97362, "800 E Falcon Dr", "60005", 6, 5, False, 0, "The park district's club. In summer 2026 an outdoor court was $17 an hour, or $14 for members. You pay when you book", FV, {"phone": "847-640-2574"}),
]}
OFF = {
  "John Hersey High School": "8 courts. The park district lists the school as a place it uses, but we found no official word that anyone can walk on",
  "Buffalo Grove High School": "Just outside the village, and nothing official found about public play",
  "Clearwater, Florey, Waverly, South and Cambridge parks, Prospect High School, Kilmer School": "Just outside the village",
  "Apartment and condo courts": "Residents",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, lit, walk, lines, note, url, more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": courts if walk else 0, "url": url}
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r | more)

city = {"city": "Arlington Heights", "state": "IL", "gov": "the Arlington Heights Park District", "runs": "The park district", "checked": "2026-12-31", "parks_word": "places",
  "groups": list(ROWS), "locality": {a: "Arlington Heights" for a in ROWS},
  "words": {"title": "Public tennis courts in Arlington Heights, Illinois: map, lights and indoor courts",
    "desc": "{courts} public tennis courts at {parks} places in Arlington Heights, Illinois: which have lights, when they're open, and what an indoor court costs. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Arlington Heights, Illinois, and 22 of them have lights. 37 are in parks, where you can walk on when a court is free.",
    "sub": "The park district closes its outdoor courts for the winter and opens them again in spring. It also runs two indoor clubs with 14 courts, and you don't have to be a member to play there.",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Heritage and Forest View are the park district's own clubs, open to everyone for the court price plus a guest fee. The others are in nearby towns, some with rules for guests."},
  "indoor_miles": 9.0, "indoor_pages": [["Illinois", "/indoor-tennis/illinois/"]],
  "book": {"url": COURTS, "text": "The park district's outdoor courts page", "more": [["The park district's two tennis clubs", CLUBS]]},
  "rules": [
    ["Winter", "The park district says its outdoor courts are open from spring through fall and closed in winter. It doesn't give exact dates. The nets stay up all year."],
    ["Playing in the parks", "Courts are first come, first served, but park district classes, permits and tournaments go first. If others are waiting, play for an hour and change on the hour. No more than four people on a court. We didn't find a fee for walking on."],
    ["Summer permits", "From June 1 through August 31, some courts are reserved at set times for residents who won a permit in a spring drawing. The park district's page links a schedule for each of those parks. Carefree, Creekside, Greenbrier, Hasbrook and Victory are walk-on only."],
    ["Lights", "The courts page says the lights work until 10:15 p.m. from mid-April to mid-November. Some of the park pages say until 11 p.m., starting around April 1. At Forest View five of the six outdoor courts have lights, until 9 p.m. in spring and fall and 10 p.m. in summer."],
    ["Pickleball", "The park district says no pickleball on its outdoor tennis courts. But Carefree Park's own page calls its two courts tennis and pickleball courts, and Creekside and Greenbrier have the lines too. There are separate pickleball courts at Dryden, Green Slopes and Volz parks."],
    ["Heritage and Forest View clubs", "From September 8, 2026 through May 27, 2027 an indoor court is $36 an hour in prime time and $30 at other times. Without a membership you also pay a guest fee of $14, or $7.50 for juniors. You can reserve an open court up to 24 hours ahead and you pay when you book. Heritage is 847-398-7780 and Forest View is 847-640-2574."],
    ["Joining the clubs", "One membership covers both clubs: $312 a year for an adult, $110 for a junior or $468 for a family. Members can reserve seven days ahead and don't pay the guest fee, but court time still costs extra."],
    ["School courts", "John Hersey High School has eight courts. We found no official word that anyone can walk on, so we left them out."]],
  "sources": [["outdoor courts", COURTS], ["tennis clubs", CLUBS], ["Forest View Racquet & Fitness Club", FV], ["Heritage Tennis Club", HTC], ["capital improvements", CAP]],
  "source_from": "the Arlington Heights Park District",
  "source_note": "Each park has its own page, linked in its row. We also counted every court on aerial photos from March 2026, and the numbers match the park district's table. Pioneer Park's own page says three courts, but the table and the photo both show four.",
  "sources_differ": [
    "Pioneer Park: 'three outdoor courts' on its own page; 4 lighted in the table and 4 on the March 2026 photo. Counted as 4.",
    "Lights: until 10:15 p.m. mid-April to mid-November on the courts page; until 11 p.m. from about April 1 on some park pages.",
    "Pickleball: 'No pickleball to be played on outdoor tennis courts' on the courts page; Carefree Park's page calls its two courts pickleball/tennis courts.",
    "Winter: 'closed during the winter months' in the guidelines; the notice at the top of the same page still said 'open for the season' on Dec 31, 2026."],
  "labels": [["Dundee Rd", 42.1391, -87.9950], ["Rand Rd", 42.1180, -87.9884], ["Northwest Hwy", 42.0923, -88.0013], ["Golf Rd", 42.0513, -87.9860]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["courts"] for r in parks if r["area"] != PAID), sum(r["lit"] for r in parks), sum(r["walkon"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (43, 16, 37, 22, 8, 5), got
(HERE / "il-arlington-heights.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
