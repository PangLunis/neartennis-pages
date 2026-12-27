"""Baton Rouge, LA: writes la-baton-rouge.json for build_city_pages.py.

Area: Baton Rouge, the city of St. George next to it, and five parks right beside their line. All courts belong to BREC,
the parks agency of East Baton Rouge Parish.
Court counts, lights and pickleball lines: BREC's court list (revised Feb. 12, 2026). Prices, booking and hours: its tennis page and the
tennis center pages. Park hours: its park rules. Pins: BREC's map of sports courts.
Courts were counted, and nets and light poles looked for, by eye on air photos from October 2025. All read Dec 27, 2026.
School courts, college courts and private clubs are left out.
Run: python3 -I _build/cities/make_batonrouge.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = "https://www.brec.org/park/"
TENNIS = "https://www.brec.org/tennis"
LIST = "https://www.brec.org/assets/Tennis/2026/BRECTennisandPickleballCourts_REV10.pdf"
WORK = "https://www.brec.org/page/HighlandImprovements"
RULES = "https://www.brec.org/ParkRules"

# name, lat, lon, address, courts, courts with lights, pickleball lines on every court, note, park page, phone
ROWS = [
  ("Highland Road Community Park", 30.35229, -91.07329, "14024 Highland Rd", 17, 17, False, "Staffed tennis center with a hitting wall, plus 5 youth courts not in our count. Courts are being resurfaced in stages, so call first", P + "HighlandTennis", "225-766-0247"),
  ("Forest Community Park", 30.42646, -91.02730, "13900 S Harrell's Ferry Rd", 11, 11, False, "Staffed tennis center with a hitting wall", P + "ForestParkTennisCenter", "225-756-3312"),
  ("Independence Community Park", 30.44655, -91.11039, "7505 Independence Blvd", 11, 11, False, "Staffed tennis center with a hitting wall. It also has 2 indoor courts, not in our count", P + "IndependenceTennisCenter", "225-923-2792"),
  ("City-Brooks Community Park", 30.43492, -91.16790, "1515 Dalrymple Dr", 7, 7, False, "Capital One Tennis Center, staffed, with a hitting wall. Two older courts elsewhere in the park aren't on BREC's list or in our count", P + "CapitalOneTennisCenter", "225-343-3767"),
  ("Jefferson Highway Park", 30.42344, -91.10279, "8133 Jefferson Hwy", 2, 2, False, None, None, None),
  ("Parkview Park", 30.44641, -91.08947, "9000 N Parkview Dr", 2, 2, False, "Worn surface. Pickleball lines too", None, None),
  ("Mayfair Park", 30.37512, -91.10858, "655 S Sabine Dr", 3, 0, False, None, None, None),
  ("Antioch Boulevard Park", 30.39390, -91.00073, "6229 Antioch Blvd", 2, 0, True, None, None, None),
  ("Baringer Road Park", 30.38402, -91.01822, "7401 Baringer Rd", 2, 0, True, None, None, None),
  ("Flannery Road Park", 30.45113, -91.03610, "801 S Flannery Rd", 2, 0, False, "Worn surface. One court also has basketball lines", None, None),
  ("Howell Community Park", 30.48093, -91.13682, "5509 Winbourne Ave", 2, 0, True, "Badly worn surface", None, None),
  ("Jefferson Terrace Park", 30.39899, -91.06995, "10202 Cal Rd", 2, 0, True, None, None, None),
  ("Perkins Road Community Park", 30.39883, -91.11706, "7122 Perkins Rd", 2, 0, True, None, None, None),
  ("Riverbend Park", 30.38571, -91.20185, "5800 Riverbend Lakes Dr", 2, 0, False, "Pickleball lines too", None, None),
  ("Sharp Road Park", 30.45000, -91.06915, "501 Sharp Rd", 2, 0, False, "Pickleball lines too", None, None),
  ("Bayou Manchac Park", 30.34796, -90.98738, "19010 Jefferson Hwy", 1, 0, True, None, None, None),
  ("Brookfield Park", 30.35850, -90.99961, "17650 Brookfield Ave", 1, 0, True, None, None, None),
  ("Cedarcrest Park", 30.42792, -91.07191, "2490 Silverest Ave", 1, 0, False, "No net on the October 2025 photo", None, None),
  ("Drusilla Lane Park", 30.42763, -91.08540, "2546 Drusilla Ln", 1, 0, True, None, None, None),
  ("Erich and Lea Sternberg Park", 30.37044, -90.99845, "8715 Round Oak Dr", 1, 0, True, None, None, None),
  ("Gentilly Court Park", 30.37061, -91.06362, "13750 Gentilly Ct", 1, 0, False, None, None, None),
  ("Goodwood Park", 30.44257, -91.12841, "6025 Sevenoaks Ave", 1, 0, True, None, None, None),
  ("Lafitte Drive Park", 30.45877, -91.02880, "400 Lafitte Dr", 1, 0, False, "Worn surface, and a basketball hoop on the court", None, None),
  ("Longridge Park", 30.42128, -91.04598, "12127 Longridge Ave", 1, 0, False, "Faint lines", None, None),
  ("Meadow Park", 30.37069, -91.06840, "6951 Meadow Park Ave", 1, 0, False, "Lines nearly worn away", None, None),
  ("North Sherwood Forest Community Park", 30.47954, -91.05745, "3140 N Sherwood Forest Dr", 1, 0, True, None, None, None),
  ("Old Hammond Highway Park", 30.43153, -91.08691, "8900 Old Hammond Hwy", 1, 0, False, "Lines nearly worn away", None, None),
  ("Parklawn Park", 30.40392, -91.04555, "12248 Parklawn Ave", 1, 0, True, "BREC lists 2 courts here. On the October 2025 photo the other one shows only basketball", None, None),
  ("Red Oaks Park", 30.46777, -91.06275, "2100 Green Oak Dr", 1, 0, False, None, None, None),
  ("Rue LeBouef Park", 30.36953, -91.09160, "11600 Rue LeBouef", 1, 0, True, None, None, None),
  ("Santa Maria Park", 30.34185, -91.01097, "18460 Santa Maria Pkwy", 1, 0, True, None, None, None),
  ("Thomas Maher Park", 30.48365, -91.10408, "8200 Oak View Dr", 1, 0, False, None, None, None),
  ("West Brookstown Park", 30.49198, -91.13123, "4500 E Brookstown Dr", 1, 0, False, "No net on the October 2025 photo", None, None),
]

parks = []
for name, lat, lon, address, courts, lit, pb, note, url, phone in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
    if pb: r["pickleball"] = courts
    for k, v in (("note", note), ("url", url), ("phone", phone)):
        if v: r[k] = v
    parks.append(r)

city = {"city": "Baton Rouge", "state": "LA", "gov": "BREC", "checked": "2026-12-27", "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in Baton Rouge, LA: map and prices",
    "desc": "{courts} public tennis courts at {parks} parks in and around Baton Rouge, Louisiana: where they are, which have lights, what they cost, and indoor courts nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Baton Rouge, in St. George and right beside them.",
    "sub": "Neighborhood park courts are free. The four staffed tennis centers charge adults $5 an hour before 6 p.m. and $8 after, and you reserve by phone.",
    "lit_head": "Courts with lights",
    "day_head": "Courts without confirmed lights",
    "indoor": "Two tennis centers in Baton Rouge rent indoor courts to the public.",
    "indoor_head": "Indoor tennis centers nearby"},
  "book": {"url": TENNIS, "text": "BREC tennis page", "more": [["All of BREC's courts (PDF)", LIST]]},
  "rules": [
    ["Reserving a court", "Call the tennis center you want. Every Sunday from 1 p.m. the centers take reservations for the following Monday through Sunday. You can book up to 2.5 hours per person per court, in half-hour steps. They need your name and phone number, and a court is released 15 minutes after the start if nobody shows up."],
    ["Prices at the tennis centers", "Adults pay $5 an hour outdoors before 6 p.m. and $8 after. Players under 12 pay $2.50 an hour before 6 p.m. and $8 after. Indoor courts at Independence are $12 an hour. A ball machine is $8 an hour plus the court fee."],
    ["Tennis center hours", "Monday to Thursday 8 a.m. to 10 p.m., Friday to Sunday 8 a.m. to 6 p.m. The centers close on January 1."],
    ["Neighborhood courts", "BREC says tennis and pickleball on its neighborhood courts are at no charge. Neighborhood parks close at dark and community parks at 10 p.m."],
    ["Work at Highland Road", "BREC is replacing and resurfacing the Highland Road courts in stages and expects to finish in winter 2026. Some courts may be closed, so call first."],
    ["Farther out", "BREC also runs courts in Baker, Central, Zachary and other parts of the parish. Its court list has them all."]],
  "source_from": "BREC, the parish's parks agency",
  "runs": "BREC",
  "sources": [["Tennis page", TENNIS], ["Court list", LIST], ["Highland Road work", WORK], ["Park rules", RULES]],
  "source_note": "We checked the courts on aerial photos from October 2025, so a court changed since then may differ.",
  "sources_differ": [
    "Highland Road: BREC's list says 17 full-size courts; 18 were counted on the October 2025 photo. BREC's number is used.",
    "Parklawn: BREC's list says 2; one of the two slabs shows only basketball. Counted as 1, with a note.",
    "Gentilly Court: BREC's list says 14443, its map says 13750. The Census address file knows 13750."],
  "labels": [["Downtown", 30.44837, -91.18758], ["Mid City", 30.44725, -91.14114], ["Shenandoah", 30.40377, -91.00426], ["LSU", 30.40620, -91.18541]],
  "parks": parks, "schools": [],
  "left_off": {
    "Gus Young Park": "On BREC's list with 1 court, but the photo shows two basketball courts and no tennis court.",
    "Scotlandville Parkway": "On BREC's map; cracked slabs and basketball only on the photo.",
    "Anna T. Jordan Community Park": "BREC's 2026 list has it as pickleball only.",
    "City-Brooks, older pair": "Two courts away from the tennis center, not on BREC's list. Named in the note, not counted."}}

courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit, sum(r["lit"] for r in parks)) == (87, 33, 6, 50), (courts, len(parks), lit)
(HERE / "la-baton-rouge.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
