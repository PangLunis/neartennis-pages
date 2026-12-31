"""Evanston, Illinois public courts -> _build/cities/il-evanston.json, which build_city_pages.py reads.
Which parks, how many courts and which have lights: the table on the City of Evanston's athletic courts page. We counted all nine parks on aerial photos from March 9, 2026 (Burnham Shores: April 11, 2025) and got the same numbers. All pages read Dec 31, 2026.
Cartwright Park (2 courts) is NOT counted: the city closed it in July 2026 to rebuild it, courts included, and its project page still said "Construction" on Dec 31. Satellite pictures (Sentinel-2, 10 m) show the ground at the courts changing in November and December 2026.
Fitzsimons Park was closed the same months for other work (the courts aren't named in it), so its two courts stay in, with a note.
Addresses are the street corners in the city's own park amenities sheet; pins are ours (the middle of the courts).
Pickleball lines: the city says Fitzsimons 2, Lovelace 6, Mason 2, Cartwright 2. In the March 2026 photo we see them at Fitzsimons (2) and on Lovelace's three western courts, not on Mason's new surface.
Re-check: spring 2027 (Cartwright and Fitzsimons open again? Cartwright's court count and lines), the court fees, new aerial photos.
Run: python3 -I _build/cities/make_evanston_il.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.cityofevanston.org/"
COURTS = "https://cityofevanston.org/departments/prcs/parks_athletic_fields/athletic_courts.php"
RULES = "https://cityofevanston.org/Documents/Departments/Parks%20Recreation%20and%20Community%20Services/Parks%20and%20Athletic%20Fields/Athletic%20Courts/Evanston%20Court%20Rules%202025v2.pdf"
RESERVE = "https://app.amilia.com/store/en/cityofevanston/shop/facilitybookings"
CART, FITZ = C + "business_detail_T7_R189.php", C + "business_detail_T7_R192.php"
AMEN = "https://docs.google.com/spreadsheets/d/1Yp0iDp9D98-4g8mCJaCLLGtLmZtTWdkupo9HwxCadWs"
NEWS25 = "https://content.govdelivery.com/accounts/ILEVANSTON/bulletins/3eac55f"
NU, NUFEE = "https://nurecreation.com/sports/2015/8/12/openrectennis", "https://nurecreation.com/sports/2015/8/12/pubmembership.aspx?id=59"
LIT, DAY = "Parks with lights", "Parks without lights"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, note, more
ROWS = {
LIT: [
  ("Leahy Park", 42.06139, -87.68699, "Lincoln St and Ridge Ave", "60201", 4, 4, 0, "The courts were renovated in fall 2025", {}),
  ("Robert Crown Center", 42.03542, -87.69867, "Main St and Dodge Ave", "60202", 4, 4, 0, None, {}),
  ("Bent Park", 42.06391, -87.72354, "Central St and Cowper Ave", "60201", 2, 2, 0, None, {}),
  ("Burnham Shores Park", 42.04080, -87.67014, "On the lakefront between Dempster St and Hamilton St", "60202", 2, 2, 0, None, {}),
  ("Fitzsimons Park", 42.03604, -87.68254, "Lee St and Elmwood Ave", "60202", 2, 2, 2, "Has a practice wall. The city closed this park for construction in July 2026, so check that it's open again before you go", {}),
], DAY: [
  ("Lovelace Park", 42.06884, -87.72505, "Gross Point Rd and Isabella St", "60201", 6, 0, 3, "Those are the three western courts", {}),
  ("Ackerman Park", 42.06407, -87.70688, "Central St and McDaniel Ave", "60201", 2, 0, 0, "The courts were renovated in fall 2025", {}),
  ("Mason Park", 42.04741, -87.69664, "Church St and Florence Ave", "60201", 2, 0, 0, "The courts were renovated in fall 2025", {}),
]}
OFF = {
  "Cartwright Park": "2 courts, closed: the city is rebuilding the park and the courts",
  "James Park": "Its 6 tennis courts became 15 pickleball courts in 2025",
  "Foster Park": "The 2 courts are gone; the March 2026 photo shows a building site there",
  "Evanston Township High School": "11 courts, no official word that anyone can walk on",
  "Vandy Christie Tennis Center": "Northwestern University's 15 outdoor courts. Its page says first come, first served, but not that the public may play",
  "Maple Park and Centennial Park": "In Wilmette",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, lit, lines, note, more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": 0}
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r | more)

city = {"city": "Evanston", "state": "IL", "gov": "the City of Evanston", "checked": "2026-12-31", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {a: "Evanston" for a in ROWS},
  "words": {"title": "Public tennis courts in Evanston, Illinois: map, lights and court fees",
    "desc": "{courts} public tennis courts at {parks} city parks in Evanston, Illinois: which have lights, what a reservation costs, and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Evanston, Illinois, and 14 of them have lights until 10 p.m.",
    "sub": "You can walk on when a court is free, or reserve one online for $20 an hour ($26 if you don't live in Evanston). The two courts at Cartwright Park aren't counted, because the city closed the park in July 2026 to rebuild it.",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Combe is on Northwestern University's campus, and only students and members can reserve a court there, but anyone can buy a membership. The others are in nearby towns and in Chicago, some with rules for guests."},
  "indoor_miles": 9.0, "indoor_pages": [["Illinois", "/indoor-tennis/illinois/"]],
  "book": {"url": RESERVE, "text": "Reserve a city court", "more": [["The city's athletic courts page", COURTS]]},
  "rules": [
    ["Walking on", "The courts are open to the public, first come, first served. City programs go first. A person with a reservation gets the court at that time, even if someone is already playing on it."],
    ["Reservations", "You need an account on the city's booking site. It's $20 an hour for residents and $26 for everyone else, and the receipt is your permit. If you cancel more than 24 hours ahead you lose $10. After that you lose the whole fee."],
    ["Hours and lights", "Courts with lights are open from 7 a.m. to 10 p.m., when the lights go off by themselves. The others are open from 7 a.m. to 9 p.m."],
    ["When all the courts are full", "The city uses racks: put your racket up to hold the next open hour, up to two hours ahead. Courts change on the hour, and you can't hold two hours in a row. It takes two people to hold a court, so someone playing alone has to give way."],
    ["Closed for construction", "The city closed Cartwright and Fitzsimons parks in July 2026 and planned to finish in October. On December 31 its project pages still said construction for both. At Cartwright the work includes the two tennis courts, so we left them out. At Fitzsimons the city doesn't mention the courts. To ask, call 847-448-4311."],
    ["Pickleball", "James Park has 15 courts just for pickleball, with lights. The city's table also lists pickleball lines on all six courts at Lovelace and both at Mason. In the March 2026 photo we see them on only three at Lovelace and on none at Mason."],
    ["No tennis here anymore", "James Park's six tennis courts became pickleball courts in 2025, and Foster Park's two courts are gone. Older city pages still list them."],
    ["Northwestern University", "The Combe Tennis Center has six indoor courts. A membership is $60 a month or $635 a year, plus $100 once when you join. Members then pay $18 or $20 an hour for a court. The 15 outdoor courts at Vandy Christie are first come, first served and close in late October. Northwestern doesn't say if the public can use those, so ask first at 847-491-4303."],
    ["School courts", "Evanston Township High School has 11 courts. We found no official word that anyone can walk on, so we left them out."]],
  "sources": [["athletic courts", COURTS], ["court rules (PDF)", RULES], ["park amenities list", AMEN], ["2025 court work", NEWS25], ["Cartwright Park project", CART], ["Fitzsimons Park project", FITZ], ["Northwestern open tennis", NU], ["Northwestern community membership", NUFEE]],
  "source_from": "the City of Evanston and Northwestern University",
  "source_note": "We also counted every court on aerial photos from March 2026 (April 2025 for Burnham Shores), and the numbers match the city's table.",
  "sources_differ": [
    "Tennis courts: the athletic courts page lists nine parks; the older tennis and pickleball page and the park amenities sheet still list James (6) and Foster (2). James is 15 pickleball courts and Foster a building site on the March 2026 photo.",
    "Pickleball lines: Lovelace 6 and Mason 2 in the city's table; 3 and 0 on the March 2026 photo.",
    "Fitzsimons Park is spelled Fitzsimmons in the courts table; the amenities sheet and the 2026 project pages say Fitzsimons."],
  "labels": [["Central St", 42.0645, -87.7150], ["Dempster St", 42.0412, -87.6990], ["Oakton St", 42.0267, -87.6882], ["Emerson St", 42.0521, -87.6834]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (24, 8, 14, 5), got
(HERE / "il-evanston.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks")
