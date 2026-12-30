"""Orem, Utah public courts -> _build/cities/ut-orem.json, which build_city_pages.py reads.
Counts: the city's park pages (rec.orem.gov), checked on aerial photos from May 27 and June 1, 2025. Northridge has one court, not
the two on its page: the other became four pickleball courts in 2025 (Daily Herald, July 7, 2025). Lights: the 2021 parks master plan,
plus the park pages for Windsor and Cherry Hill. Pins are ours. All read Dec 30, 2026. School, university, apartment and private
courts are left out.
Run: python3 -I _build/cities/make_orem.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
R = "https://rec.orem.gov/"
PLAN = "https://orem.gov/wp-content/uploads/2024/12/21-1214-Orem-Parks-MP-Update-2021-1.pdf"
HERALD = "https://www.heraldextra.com/news/2025/jul/07/new-pickleball-courts-open-at-orems-northridge-park/"
SF = "https://www.spanishfork.gov/recreation-parks-and-culture/fairgrounds/indoor-tennis-courts/"
NORTH, SOUTH = "North Orem", "Central and south Orem"

# name, lat, lon, address, courts, lit, note, page
ROWS = {
 NORTH: [
  ("Windsor Park", 40.3204413, -111.6996587, "200 W 1270 N", 3, 3, "Most of the city's tennis lessons are here", "windsor-park/"),
  ("Orchard Park", 40.3163351, -111.6810223, "1000 N 750 E", 3, 0, "Shared with the school district, so the park is closed during school hours", "orchard-park/"),
  ("Foothill Park", 40.315811, -111.666602, "1011 N 1240 E", 2, 2, "On the east side, with a view of Mount Timpanogos", "foothill/"),
  ("Palisade Park", 40.3149444, -111.6656534, "1313 E 800 N", 2, 0, "In the same park as the Orem Splash Pad", "palisade-park/"),
  ("Bonneville Park", 40.3244087, -111.7150019, "1450 N 800 W", 1, 1, "Four pickleball courts with lights are next to it", "bonneville/"),
  ("Northridge Park", 40.3289315, -111.6920785, "1750 N 165 E", 1, 0, "Redone in 2025, when the park's other tennis court became four pickleball courts", "northridge-park/"),
 ],
 SOUTH: [
  ("Community Park", 40.2936459, -111.7120441, "581 W 165 S", 9, 9, "The biggest group in the city, across from the Orem Fitness Center. The youth league plays here in summer", "community-park/"),
  ("Cascade Park", 40.3003119, -111.673818, "950 E 200 N", 2, 2, "On the west side of the park. Summer lessons use these courts too", "cascade/"),
  ("Cherry Hill Park", 40.2650087, -111.6899508, "240 E 1800 S", 2, 2, "Summer lessons use these courts too", "cherry-hill/"),
  ("Springwater Park", 40.2793103, -111.7354758, "945 Artesia Rd", 1, 0, "On the west side of the city, with a basketball court and a walking path", "springwater-park/"),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, c, lit, note, page in rows:
        r = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "note": note, "url": R + page}
        if lit: r["lights"] = True
        parks.append(r)

city = {
  "city": "Orem", "state": "UT", "gov": "the City of Orem", "checked": "2026-12-30",
  "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "Orem" for g in ROWS}, "indoor_miles": 13,
  "words": {
    "title": "Public tennis courts in Orem, Utah: map, lights and indoor tennis",
    "desc": "{courts} public tennis courts at {parks} city parks in Orem, Utah: where they are, which have lights, what it costs to rent one, and indoor courts nearby for winter. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Orem, Utah. Community Park has nine, all with lights. The other parks have one to three each, and 19 of the {courts} courts are lit.",
    "sub": "Questions: Orem Parks and Recreation, 801-229-7154.",
    "indoor_head": "Indoor tennis near Orem",
    "indoor": "We don't know of an indoor club in Orem that rents courts to everyone. These are the closest that take visitors.",
  },
  "book": {"url": R + "rentals/", "text": "Court rental, prices and request form", "phone": "801-229-7154",
           "more": [["Tennis lessons and youth league", R + "youth-tennis/"]]},
  "rules": [
    ["What it costs", "We found no fee to walk on and play. If you want a court held for you, the city rents them at Community, Orchard, Windsor and Foothill parks for $20 an hour per court (the price since July 1, 2026)."],
    ["Renting a court", "The city asks for insurance, a rental agreement, a $300 deposit and full payment up front, and it prefers three weeks' notice. That suits an event better than a regular game. Renting a pavilion doesn't hold the tennis courts."],
    ["Lights", "Community, Windsor, Foothill, Cascade, Cherry Hill and Bonneville have lights. We found no posted hours for them. City parks are closed from 11 pm to 5 am."],
    ["Lessons", "In 2026 the city ran three-week sessions from April to October for kids and adults, with two one-hour classes a week. Spring sessions cost $48. We haven't seen the 2027 dates yet."],
    ["When courts are busy", "Lessons are at Windsor in spring and fall, and at Windsor, Cascade and Cherry Hill on summer mornings. The league for ages 8 to 14 starts at Community Park on June 1."],
    ["Winter play", "Spanish Fork's city building, about 14 miles south, has four indoor courts for people with a yearly membership. If you live in Orem that's $150 for one person or $220 for a family. A member can also bring you for $5 an hour."],
    ["Dogs and smoking", "Dogs must be on a leash. Smoking and alcohol aren't allowed in city parks."],
  ],
  "sources": [
    ["Orem parks and what's in them", R + "parks/"],
    ["Field and court rentals", R + "rentals/"],
    ["Youth tennis, with the city's list of courts", R + "youth-tennis/"],
    ["Parks master plan, 2021 (PDF)", PLAN],
    ["Daily Herald on Northridge Park, July 2025", HERALD],
    ["Spanish Fork Indoor Tennis Courts", SF],
  ],
  "source_from": "the cities and the Daily Herald",
  "source_note": "The lights come from the city's 2021 parks plan and its park pages. The city's page for Northridge still says two tennis courts; one of them is now four pickleball courts, so we count one. We checked every count on aerial photos from May and June 2025.",
  "sources_differ": ["Northridge: the park page says two tennis courts, the Daily Herald (July 2025) and the photo show one."],
  "labels": [
    ["City Center", 40.2990, -111.6954],
    ["Geneva", 40.3080, -111.7290],
    ["University Place", 40.2745, -111.6800],
    ["Utah Valley University", 40.2785, -111.7135],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Utah Valley University": "Five courts; we found nothing official about public play",
    "Orem High, Orem Junior High and Lakeridge Junior High": "School courts; nothing official about public play",
    "Apartment and private courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (26, 10, 19), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [12, 14]
(HERE / "ut-orem.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ut-orem.json", tot)
