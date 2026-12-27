"""Fresno public courts -> _build/cities/ca-fresno.json, which build_city_pages.py reads.
Which parks have tennis, addresses, price and booking rules: the City of Fresno's own park maps, fee schedule and court rules.
Courts were counted, and nets and light poles looked for, by eye on aerial photos from February 8, 2026. Pins are ours. All read Dec 27, 2026.
School and college courts, apartment courts and private clubs are left out.
Run: python3 -I _build/cities/make_fresno.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
F = "https://www.fresno.gov/"
U = F + "wp-content/uploads/"
MAPS = F + "parks/registration-reservations/individual-field-maps/"
RULES = U + "2026/08/Athletic-Facility-Reservation-Policy_Updated-8.24.26-10w1781.pdf"
FEES = U + "2026/07/FY-2026-MFS-ED-2025.06.30-10w1678.pdf"
PLAN = U + "2024/12/PMP-Adopted-12_5_2024_s.pdf"
VISIT = F + "parks/parks-trails-facilities/"
BOOK = "https://parcsonline.fresno.gov/webtrac/web/splash.html"
NONET = "No net was up on the February 2026 air photo"

# name, lat, lon, address, courts, courts with lights, pickleball lines on, note
ROWS = [
  ("Einstein Park", 36.78657, -119.76465, "3566 E Dakota Ave", 2, 2, 0, NONET),
  ("Hinton Park", 36.71502, -119.80406, "2385 S Fairview Ave", 1, 1, 0, NONET + ". The court beside it is now marked for futsal"),
  ("Holmes Playground", 36.74154, -119.77347, "212 S First St", 1, 1, 0, NONET + ". The court beside it has tennis lines too, but the city's map gives it to volleyball"),
  ("Lafayette Park", 36.775435, -119.791951, "1516 E Princeton Ave", 2, 2, 0, NONET + ", and the courts looked worn and patched"),
  ("Lions Park", 36.80165, -119.84221, "4650 N Marks Ave", 1, 1, 1, "The city's map shows volleyball on this court too"),
  ("Logan Park", 36.81603, -119.85159, "5450 N Santa Fe Ave", 1, 1, 1, "The city's map shows volleyball on this court too"),
  ("Melody Park", 36.77996, -119.68427, "5935 E Shields Ave", 1, 0, 0, NONET + ". Light poles stand beside the court, but the city's parks plan lists it as unlit"),
  ("Orchid Park", 36.83906, -119.85343, "3420 W Fir Ave", 2, 2, 2, None),
  ("Quigley Park", 36.788181, -119.821701, "808 W Dakota Ave", 2, 2, 0, None),
  ("Roeding Park", 36.75609, -119.82592, "890 W Belmont Ave", 11, 11, 0, "Near the Olive Avenue entrance. Park entry is $5 a vehicle. 4 separate pickleball courts"),
  ("Rotary East Park", 36.83095, -119.75366, "6464 N Cedar Ave", 2, 2, 2, "8 separate pickleball courts beside them"),
  ("Vinland Park", 36.80246, -119.74145, "4695 E Gettysburg Ave", 2, 2, 2, NONET + ". 4 separate pickleball courts"),
]
parks = []
for name, lat, lon, address, courts, lit, pb, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
    if pb: r["pickleball"] = pb
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Fresno", "state": "CA", "gov": "City of Fresno", "checked": "2026-12-27", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Fresno, CA: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks in Fresno, California: where they are, which have lights, which had no net up, and what it costs to reserve one. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks.",
    "sub": "The biggest is Roeding Park, with 11 courts. Reserving a city court costs $5 an hour. At 6 of the smaller parks, no net was up on the February 2026 air photos.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights"},
  "book": {"url": BOOK, "text": "Reserve a city court", "phone": "559-621-7529", "more": [["Court rules (PDF)", RULES], ["City park maps", MAPS]]},
  "rules": [
    ["Reserving a court", "$5 an hour for each court, in 1-hour slots from 8 a.m. to 9 p.m. every day. Reserve online, by phone at 559-621-7529, or in person at Dickey Youth Center, 1515 E Divisadero St. You must be 18 or older, and one person can reserve up to twice a month. The city says same-day reservations may be available."],
    ["Canceling", "Cancel at least 10 business days ahead and you get your money back less $15. After that, the fee is lost."],
    ["Playing without a reservation", "The city's rules say a reservation comes before drop-in play, so give up the court if someone has it reserved. We didn't find a page that says what drop-in tennis costs, if anything."],
    ["Nets", "On air photos from February 8, 2026, we saw no net at Einstein, Hinton, Holmes, Lafayette, Melody or Vinland. Nets may have gone up since. To ask, call the parks department at 559-621-7529."],
    ["Roeding Park entry", "$5 a vehicle, $3 with a driver or passenger age 65 or older, and $7 on holidays. The park is open daily from 6 a.m. to 10 p.m."],
    ["Lights", "The lights we list come from the city's parks plan, from light poles we saw at the courts on air photos, or from both. We don't know how late they stay on, or whether every light works."]],
  "sources": [["The city's park maps", MAPS], ["its court rules", RULES], ["its fee schedule for fiscal year 2026", FEES], ["its parks plan", PLAN], ["its park hours and entry fees", VISIT]],
  "source_note": "We counted the courts on aerial photos from February 2026, so a court changed since then may differ.",
  "sources_differ": ["Parks plan table (as of 2018) lists 14 courts at Roeding, 2 at Hinton, Holmes, Lions and Logan; the city's newer park maps and the 2026 photos show 11, 1, 1, 1 and 1",
    "Parks plan table lists no tennis at Rotary East; the city's map (August 2025) and the photos show 2 courts",
    "Hinton: the city's map calls the second court a tennis and soccer combo; on the photo it has futsal lines and goals and no tennis lines",
    "Holmes: the city's map has Tennis Court 1 and Volleyball Court 1; both have tennis lines on the photo, neither has a net",
    "Melody: the parks plan says the tennis court has no lights; the photo shows twin-head poles between it and the basketball court",
    "Lions: the parks plan says lighted; fixtures are hard to make out on the photo",
    "Rotary East: lights come from twin-head poles on the photo only, the parks plan has no tennis there"],
  "labels": [["Downtown", 36.7396859, -119.7844657], ["Tower District", 36.7580069, -119.8014525], ["Fresno State", 36.8210007, -119.7372795], ["Airport", 36.7760060, -119.7197446], ["Woodward Park", 36.8675359, -119.7854835], ["Clovis", 36.8252277, -119.7029194], ["Sunnyside", 36.7331133, -119.6924980], ["Highway City", 36.8123758, -119.8861483]],
  "parks": parks, "schools": [],
  "left_off": {"Cary Park": "the city's map (September 2026) gives the tennis-lined court to volleyball", "Mosqueda": "the city's map shows basketball only", "Calwa Park": "no tennis lines or net on the 2026 photo"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit, sum(r["lit"] for r in parks), sum(1 for r in parks if NONET in r.get("note", ""))) == (28, 12, 11, 27, 6), (courts, len(parks), lit)
(HERE / "ca-fresno.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "parks", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
