"""Daytona Beach, Florida public courts -> _build/cities/fl-daytona-beach.json, which build_city_pages.py reads.
Counts: the Florida Tennis Center's own site (24), the city's page for Schnebly (1) and an aerial photo from October 31, 2025 for
Derbyshire (6; the city's 2026 brochure says seven, but the seventh is painted as four pickleball courts). City Island's six courts
were torn down in 2025. Pins are ours. All read Dec 30, 2026. College, school, condo and club courts are left out.
Run: python3 -I _build/cities/make_daytona.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G, FTC = "https://www.daytonabeach.gov/", "https://daytonatenniscenter.com/"
DERBY, SCHN, BRO = G + "1192/Derbyshire-Sports-Complex", G + "1073/Schnebly-Recreation-Center", "https://publication.daytonabeach.gov/view/1003112570/41/"
ISLAND = "https://publication.daytonabeach.gov/view/356584538/3/"
CITY, TC = "City parks", "Clay courts to reserve"

# name, lat, lon, address, courts, lit, note, page
ROWS = {
 CITY: [
  ("Derbyshire Sports Complex", 29.2209059, -81.0577728, "849 Derbyshire Rd", 6, 0, "Six courts by the road, with restrooms, a playground and walking trails in the park. Open sunrise to sunset. Four pickleball courts are next to them", DERBY),
  ("Schnebly Recreation Center", 29.2442097, -81.0174078, "1101 N Atlantic Ave", 1, 0, "One court on the beach side, with pickleball lines painted on it too. Two pickleball courts are next to it. Outdoor courts are open sunrise to sunset: 386-671-3560", SCHN),
 ],
 TC: [
  ("Florida Tennis Center", 29.1897303, -81.1210622, "1 Deuce Ct, Suite 200", 24, 20, "Clay courts, with a pro shop and a ball machine to rent. Anyone can play for a daily fee. Call to reserve: 386-671-8901, option 2", FTC),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, c, lit, note, url in rows:
        r = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "note": note}
        if url: r["url"] = url
        if lit: r["lights"] = True
        parks.append(r)

city = {
  "city": "Daytona Beach", "state": "FL", "gov": "the City of Daytona Beach", "checked": "2026-12-30",
  "parks_word": "places",
  "groups": list(ROWS), "locality": {g: "Daytona Beach" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Daytona Beach, Florida: map, lights and what they cost",
    "desc": "{courts} public tennis courts at {parks} places in Daytona Beach, Florida: where they are, which have lights, how to reserve a clay court, and what a membership costs. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Daytona Beach, Florida. The Florida Tennis Center has 24 of them, all clay, to reserve by phone. Derbyshire has six and Schnebly has one, and we found no fee at either.",
    "sub": "Florida Tennis Center: 386-671-8901. City of Daytona Beach: 386-671-8400.",
  },
  "book": {"url": FTC, "text": "The Florida Tennis Center's site", "phone": "386-671-8901",
           "more": [["Membership", FTC + "membership/"]]},
  "rules": [
    ["What it costs", "We found no fee at Derbyshire or Schnebly. The Florida Tennis Center has a daily fee for anyone who isn't a member, but doesn't print the price, so ask when you call."],
    ["Reserving a clay court", "Call the Florida Tennis Center at 386-671-8901 and choose option 2. Members get priority for courts, so call ahead."],
    ["Opening hours", "The tennis center's home page gives new hours: 8 am to 9 pm Monday to Saturday, and 8 am to 5 pm on Sunday. Another box on the same site shows shorter ones, so check before an evening or late Sunday visit."],
    ["Membership", "At the Florida Tennis Center it's $61 a month for one person, $93.50 for a family and $35 for a full-time student under 22, plus tax. Paying for a year at once takes 5% off."],
    ["Lights", "Only the Florida Tennis Center has courts you can count on after dark: 20 of its 24. The other two places close at sunset."],
    ["City Island is gone", "Some listings still show six courts at City Island, next to Jackie Robinson Ballpark. The city tore them down in 2025 to make room for a new building for the ballpark."],
    ["Lessons", "The tennis center's beginner classes, Tennis 101 to 103, run in the evening. The city is lining up a new lesson company for 2027, so ask what's on."],
    ["Indoor courts", "We don't know of any indoor tennis courts open to the public within 100 miles of Daytona Beach."],
  ],
  "sources": [
    ["Florida Tennis Center", FTC],
    ["Derbyshire Sports Complex", DERBY],
    ["Schnebly Recreation Center", SCHN],
    ["Parks and Recreation brochure, 2026", BRO],
    ["City manager's update on City Island, February 2025", ISLAND],
  ],
  "source_note": "The city's 2026 brochure says Derbyshire has seven tennis courts; we count six, because the seventh is painted as four pickleball courts. We checked every count on aerial photos from October 30 and 31, 2025.",
  "sources_differ": ["The brochure says the Florida Tennis Center has clay and hard courts; the center's own site says all 24 are clay."],
  "labels": [
    ["Beachside", 29.2330, -81.0125],
    ["Downtown", 29.2090, -81.0235],
    ["Speedway", 29.1855, -81.0705],
    ["LPGA", 29.2220, -81.1050],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "City Island Tennis Center": "Torn down in 2025",
    "Embry-Riddle and Daytona State College": "Campus courts for their own people, or public play unknown",
    "School, condo and club courts": "Private, or nothing official about public play",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (31, 3, 20), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [7, 24]
(HERE / "fl-daytona-beach.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("fl-daytona-beach.json", tot)
