"""Riverside (California) public courts -> _build/cities/ca-riverside.json, which build_city_pages.py reads.
Addresses, hours and prices: the City of Riverside's own pages and its 2026/27 fee list. Andulka's rental times: its operator's site.
The city doesn't publish court counts for the other parks, so we looked at all 45 city parks on aerial photos and counted. Pins are ours.
All read Dec 29, 2026. School, university and private courts are left out.
Run: python3 -I _build/cities/make_riverside.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://riversideca.gov/park_rec/"
TENNIS = C + "facilities-parks/outdoor-facilities/tennis-courts"
ANDULKA = C + "programs-sports/sports/adult/andulka-park-tennis-center"
SHELTERS = C + "facilities-parks/picnic-shelters"
FEES = "https://riversideca.gov/finance/PDF/FY%202026-27%20Fees%20%26%20Charges%20The%20City%20of%20Riverside.pdf"
ITENNIS = "https://riverside.i-tennis.com/"

LIT, DAY = "Courts with lights", "Courts where we saw no lights"
# name, lat, lon, address, courts, courts with lights, tennis courts with pickleball lines, note, page, phone
ROWS = {
  LIT: [
    ("Andulka Park Tennis Center", 33.95967, -117.34932, "5201 Chicago Ave", 9, 9, 0, "City tennis center run by iTennis. Non-members can rent a court for $20 an hour, by phone, weekdays 11 a.m. to 3 p.m. and weekends 1 p.m. to 5 p.m. The city says one court is clay", ITENNIS, "951-683-0667"),
    ("Fairmount Park", 33.99496, -117.37167, "2601 Fairmount Blvd", 2, 2, 0, "The paint on one court was peeling badly on an April 2026 aerial photo", None, None),
    ("Reid Park", 34.01318, -117.35347, "701 N Orange St", 3, 3, 0, None, None, None),
  ],
  DAY: [
    ("Bryant Park", 33.93797, -117.46091, "7950 Philbin Ave", 2, 0, 2, None, None, None),
    ("Shamel Park", 33.94444, -117.39454, "3650 Arlington Ave", 2, 0, 2, None, None, None),
    ("Taft Park", 33.92734, -117.3336, "6826 New Ridge Dr", 2, 0, 0, "Worn paint on an April 2026 aerial photo. No restrooms", None, None),
    ("Thundersky Park", 33.89148, -117.30393, "20540 Thundersky Cir", 2, 0, 0, "No restrooms", None, None),
  ],
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pb, note, page, phone in rows:
        r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "area": area}
        if pb:
            r["pickleball"] = pb
        if note:
            r["note"] = note
        if lit:
            r["lights"] = True
        if page:
            r["url"] = page
        if phone:
            r["phone"] = phone
        parks.append(r)

city = {
  "city": "Riverside", "state": "CA", "gov": "City of Riverside", "checked": "2026-12-29",
  "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "Riverside" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Riverside, California: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks in Riverside, California: which have lights, what it costs to reserve one, and when non-members can rent at Andulka Park. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Riverside, California. Three of those parks have lights.",
    "sub": "The city's 2026-27 fee list has $16 an hour to reserve a tennis court. At Andulka Park, the city's tennis center, non-members pay $20 an hour.",
  },
  "book": {
    "url": TENNIS, "text": "The city's tennis court page", "phone": "951-826-2000",
    "more": [["Andulka Park Tennis Center: times and prices", ITENNIS]],
  },
  "rules": [
    ["Reserving a city court", "Call the parks office at 951-826-2000. The fee list adds a $35 processing fee and a $53 refundable deposit to the $16 an hour."],
    ["Andulka Park Tennis Center", "Non-members can call up to 2 hours ahead. It depends on what's free, and some days are blocked out. The center opens at 7:30 a.m. every day. The city and iTennis print different closing times, so call to check."],
    ["Turning up to play", "The city's page doesn't say whether you can play without a reservation. Its court rules say not to hold courts."],
    ["Hours", "The city gives park hours as sunrise to dusk."],
    ["Lights", "iTennis says all nine Andulka courts are lighted. At Fairmount and Reid we saw court lamps on 2026 aerial photos, so we can't say whether they all work or when they're on."],
    ["Pickleball", "The city says its courts are for tennis and pickleball. We saw pickleball lines on both tennis courts at Bryant Park and at Shamel Park. Andulka also has four pickleball courts on a slab of their own."],
    ["Teaching", "Tennis lessons on city courts need the parks department's permission."],
  ],
  "sources": [
    ["City of Riverside: tennis courts", TENNIS],
    ["City of Riverside: Andulka Park Tennis Center", ANDULKA],
    ["City of Riverside: fees and charges, 2026-27 (PDF)", FEES],
    ["City of Riverside: picnic shelters, with the parks that have no restrooms", SHELTERS],
    ["iTennis Riverside: Andulka Park's hours, prices and courts", ITENNIS],
  ],
  "source_from": "these public pages",
  "source_note": "The city doesn't list court counts for its other parks, so we looked at 45 city parks on aerial photos from April and May 2026 and counted the courts ourselves. We looked for later changes on satellite pictures through December 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Andulka Park: the city's page says 10 tennis courts; iTennis says 9, and the April 2026 photo shows 9 plus four pickleball courts.",
    "Andulka Park's closing times: the city says 9:30 p.m. Tuesday to Friday and 7 p.m. on weekends; iTennis says 10 p.m. and 9 p.m.",
  ],
  "labels": [
    ["Downtown", 33.9790, -117.3850],
    ["Arlington", 33.9150, -117.4400],
    ["La Sierra", 33.9180, -117.4900],
    ["UC Riverside", 33.9720, -117.3300],
    ["Orangecrest", 33.9000, -117.3380],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Arlington Park": "Nine new pickleball courts, no tennis courts on the April 2026 photo",
    "Myra Linn Park": "Pickleball and basketball only on the April 2026 photo",
    "UC Riverside": "For the campus, members and their guests, the university's recreation page says",
    "School, university, club and apartment courts": "Not city parks",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (22, 7, 14), tot
assert sum(1 for r in parks if r["lit"]) == 3
(HERE / "ca-riverside.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ca-riverside.json", tot)
