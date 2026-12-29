"""Reno public courts -> _build/cities/nv-reno.json, which build_city_pages.py reads.
Places and addresses: the City of Reno's tennis page. Reno Tennis Center's prices and lights: Tennis Nation, which runs it for the city.
Courts were counted by us on aerial photos from April and May 2026, because the city's own counts are older at three parks. Pins are ours.
All read Dec 28, 2026. High schools, private clubs, golf courses and apartment courts are left out.
Run: python3 -I _build/cities/make_reno.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.reno.gov/"
TENNIS = C + "parks-and-recreation/recreation/athletics/tennis.php"
PARKS = C + "parks-and-recreation/parks-facilities/index.php"
FEES = C + "Documents/Government/Departments/Finance/City%20Budget/FY26-27%20FinalFeeSchedule.pdf"
CENTER = "https://www.tennisnation.com/facility/"
COURTS, PLANS = CENTER + "tennis-courts/", "https://www.tennisnation.com/membership/"
KOLO = "https://www.kolotv.com/2026/04/15/public-invited-to-reno-tennis-center-community-day/"
RANCH = "https://caughlinhoa.com/meeting-minutes-2/"
WASHOE = "https://washoetennis.org/1-day-pass/"

PAY, TWO, ONE = "Tennis center with lights", "Two or more courts", "One court"
# name, lat, lon, address, courts, courts with lights, tennis courts with pickleball lines, note, page, phone
ROWS = {
  PAY: [
    ("Reno Tennis Center", 39.499292, -119.813371, "2601 Plumas St", 10, 6, 0, "The city's tennis center, open all year. $6 to book a day ahead without an account, or $5 a person two days ahead with a free guest account. There are also 24 pickleball courts and a hitting wall", CENTER, "775-689-2975"),
  ],
  TWO: [
    ("Barbara Bennett Park", 39.523201, -119.818022, "400 Island Ave", 4, 0, 0, "Close to downtown", None, None),
    ("Pine Middle School", 39.478919, -119.780828, "4800 Neil Rd", 4, 0, 0, "School courts that the city lists with its neighborhood courts. Two look newer and two look worn. We found no public hours, so plan on times when school is out", None, None),
    ("Crystal Lake Park", 39.455549, -119.789258, "1190 Country Estates Cir", 2, 0, 0, None, None, None),
    ("Huffaker Park", 39.455256, -119.768449, "1160 E Huffaker Ln", 2, 0, 1, None, None, None),
    ("Manzanita Park", 39.483372, -119.802941, "630 Manzanita Ln", 2, 0, 1, None, None, None),
    ("Mira Loma Park", 39.490881, -119.747141, "3000 S McCarran Blvd", 2, 0, 0, "Next to six pickleball courts", None, None),
    ("Village Green Park", 39.482247, -119.855043, "4785 Caughlin Pkwy", 2, 0, 0, "Both courts were resurfaced in fall 2026. The park belongs to the Caughlin Ranch homeowners, and the city lists its courts with the neighborhood courts", None, None),
    ("Whitaker Park", 39.533526, -119.823394, "550 University Ter", 2, 0, 0, None, None, None),
  ],
  ONE: [
    ("Cyan Park", 39.444881, -119.728782, "2121 Long Meadow Dr", 1, 0, 0, "Next to four pickleball courts", None, None),
    ("Dick Taylor Memorial Park", 39.542504, -119.810316, "1140 Beech St", 1, 0, 0, "Next to four pickleball courts", None, None),
    ("Pickett Park", 39.524442, -119.798079, "250 Kirman Ave", 1, 0, 0, "Beside a basketball court", None, None),
  ],
}
parks = []
for group, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pickle, note, page, phone in rows:
        r = {"name": name, "area": group, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
             "reserve": 0, "walkon": 0}
        if lit:
            r["lights"] = True
        if note:
            r["note"] = note
        if pickle:
            r["pickleball"] = pickle
        if page:
            r["url"] = page
        if phone:
            r["phone"] = phone
        parks.append(r)

city = {
  "city": "Reno", "state": "NV", "gov": "City of Reno", "checked": "2026-12-28",
  "parks_word": "places",
  "groups": list(ROWS), "locality": {g: "Reno" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Reno, Nevada: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} places in Reno, Nevada: where they are, how many courts each has, and what Reno Tennis Center costs. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Reno, Nevada. For tennis under lights, go to Reno Tennis Center.",
    "sub": "Reno Tennis Center costs $5 or $6, depending on how you book. We found no fee for walking on at the other 11 places.",
  },
  "book": {
    "url": COURTS, "text": "Book at Reno Tennis Center",
    "more": [["Reno Tennis Center prices", PLANS], ["The city's tennis page", TENNIS]],
  },
  "rules": [
    ["Reno Tennis Center", "Anyone can play, with no membership. Book online, or check in at the front desk for a court that's open right away. Tennis Nation runs the center for the city."],
    ["Neighborhood courts", "The city's tennis page lists these courts and doesn't mention reservations for them. The city's 2026-27 fee list has a $50 daily permit for an outdoor court, without naming tennis."],
    ["Hours", "City parks are open 6 am to 7 pm from October 1 to March 31. We didn't find the summer hours."],
    ["Lights", "Reno Tennis Center has lights on six of its ten tennis courts. We found no word of lights at the other places."],
    ["Another place to play", "Washoe Tennis Club has six outdoor courts and sells non-members a 1-day pass online for $5 a person."],
    ["On the city's list but not counted", "Northwest Park: the two old courts by the middle school had no lines or nets on the April 2026 photo. Wilkinson Park: the courts there are now for basketball and pickleball."],
  ],
  "sources": [
    ["City of Reno: tennis", TENNIS],
    ["City of Reno: parks and facilities, with winter hours", PARKS],
    ["City of Reno: 2026-27 fee schedule (PDF)", FEES],
    ["Tennis Nation: Reno Tennis Center", CENTER],
    ["Tennis Nation: tennis courts and booking", COURTS],
    ["Tennis Nation: guest accounts and memberships", PLANS],
    ["KOLO: Reno Tennis Center community day, April 15, 2026", KOLO],
    ["Caughlin Ranch homeowners: 2026 board minutes, on the Village Green courts", RANCH],
    ["Washoe Tennis Club: 1-day pass", WASHOE],
  ],
  "source_from": "these public pages",
  "source_note": "We counted the courts ourselves on aerial photos from April and May 2026, and looked for changes on satellite pictures through December 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Mira Loma Park: the city's tennis page says 4 courts; the May 2026 photo shows 2 for tennis and 6 for pickleball.",
    "Cyan Park: the page says 4; the photo shows 1 for tennis and 4 for pickleball.",
    "Dick Taylor Memorial Park: the page says 2; the photo shows 1 for tennis and 4 for pickleball.",
    "Northwest Park and Wilkinson Park: the page says 2 each; the photos show none ready for tennis.",
  ],
  "labels": [
    ["Stead", 39.6480, -119.8790],
    ["Damonte Ranch", 39.4197, -119.7536],
    ["Somersett", 39.5352, -119.9315],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Northwest Park": "Two worn courts with no lines or nets on the April 2026 photo",
    "Wilkinson Park": "Basketball and pickleball courts on the April 2026 photo",
    "High schools": "Not on the city's tennis page",
    "Club and apartment courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (33, 12, 6), tot
(HERE / "nv-reno.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("nv-reno.json", tot)
