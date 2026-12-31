"""Thornton, Colorado public courts -> _build/cities/co-thornton.json, which build_city_pages.py reads.
Which parks: the City of Thornton's list of tennis courts (its answer page, updated Oct 21, 2020) and its 2017 trails map (Cottonwood Park).
Orchard Farms Park belongs to the Orchard Farms Metropolitan District, whose court form has a price for non-residents.
Counts: aerial photos from Sept 6, 2025. Lights: the city's list. All read Dec 30, 2026. School, HOA and apartment courts are left out.
Run: python3 -I _build/cities/make_thornton.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
KB = "https://thorntonco.qscend.com/311/knowledgebase/article/836"
CITY = "https://www.thorntonco.gov/"
CARP = CITY + "parks-recreation/recreation-facilities/carpenter-park"
SPORTS = CITY + "parks-recreation/recreation-programs/sports"
MAP = CITY + "media/file/trails-user-map-parks-and-open-space"
OF = "https://orchardfarmsmetrodistrict.specialdistrict.org/reservations"

# name, lat, lon, address, zip, courts, lit, note, url, phone
ROWS = [
  ("Eastlake Tennis Courts", 39.9216405, -104.9514331, "E 124th Ave & Fillmore St", "80241", 6, 6, "The city's lessons and the Thornton Tennis Association's leagues are here", SPORTS, None),
  ("Carpenter Park", 39.8980965, -104.9431591, "3498 E 112th Ave", "80233", 4, 4, "Park hours are 6am to 11pm", CARP, "303-255-7800"),
  ("Community Park", 39.8672732, -104.9572386, "York St & Thornton Pkwy", "80229", 2, 2, None, KB, None),
  ("Orchard Farms Park", 39.989514, -104.9560991, "16120 Columbine St", "80602", 2, 0, "Run by the Orchard Farms Metropolitan District, not the city. Non-residents can reserve one court for $7 an hour. The other is kept open for drop-in play", OF, None),
  ("Yorkborough Park", 39.8745563, -104.9515658, "E 99th Ave & Detroit St", "80229", 2, 0, None, KB, None),
  ("Summit Grove Park", 39.9384687, -104.9433122, "Summit Grove Pkwy & Garfield Pkwy", "80241", 1, 1, None, KB, None),
  ("Cottonwood Park", 39.9318508, -104.9466485, "Cottonwood Lakes Blvd & Steele Dr", "80241", 1, 0, None, MAP, None),
]
parks = []
for n, lat, lon, a, z, c, lit, note, url, phone in ROWS:
    p = {"name": n, "lat": lat, "lon": lon, "address": a, "zip": z, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "url": url}
    if lit: p["lights"] = True
    for k, v in (("note", note), ("phone", phone)):
        if v: p[k] = v
    parks.append(p)

city = {
  "city": "Thornton", "state": "CO", "gov": "the City of Thornton", "checked": "2026-12-30",
  "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in Thornton, Colorado: map, lights and lessons",
    "desc": "{courts} public tennis courts at {parks} parks in Thornton, Colorado: which have lights, where the city's lessons are, the two courts non-residents can reserve, and indoor courts nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Thornton, Colorado, and 13 of them have lights. More than half are at two places, Eastlake and Carpenter Park.",
    "sub": "Eastlake has six lighted courts, the city's lessons and the local tennis association. Carpenter Park has four, also lighted.",
    "lit_head": "Courts with lights",
    "day_head": "Courts without confirmed lights",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "We don't know of any indoor courts in Thornton. Apex Tennis Center in Arvada is the closest, about 12 miles away, and rents its courts to anyone. Denver Tennis Park does too. The other two are clubs, with rules for guests.",
  },
  "indoor_miles": 16.8,
  "indoor_pages": [["Colorado", "/indoor-tennis/colorado/"]],
  "book": {"url": KB, "text": "Thornton's list of tennis courts", "phone": "720-977-5960"},
  "rules": [
    ["Cost and booking", "We didn't find a court fee, posted court hours or a way to book online for the city's courts. The city gives 720-977-5960 for questions."],
    ["Orchard Farms Park", "These two courts belong to a neighborhood district, but non-residents can reserve one for $7 an hour. Residents pay nothing. The slots are on Monday mornings, Wednesday afternoons and Saturdays. The other court always stays open for drop-in play. The form is from 2018, so check the price before you pay."],
    ["Lessons", "The city's group lessons in June and July 2026 were at Eastlake. For ages 5 to 7 they were $30 for residents and $36 for non-residents, and for ages 8 to 16 they were $50 and $60."],
    ["Leagues", "The Thornton Tennis Association plays at Eastlake. It runs leagues from March to September, plus ladders. Membership is $40 a calendar year for residents and $45 for non-residents."],
    ["Pickleball", "Woodglen Park's tennis court is gone. On a photo from September 2025 there are eight pickleball courts in its place."],
    ["School courts", "Thornton, Horizon and Riverdale Ridge high schools have courts, but we found nothing official about public play there, so we left them out."],
  ],
  "sources": [
    ["City of Thornton: where the tennis courts are", KB],
    ["City of Thornton: Carpenter Park", CARP],
    ["City of Thornton: sports programs", SPORTS],
    ["City of Thornton: summer 2026 activities guide (PDF)", CITY + "media/file/summer-activities-guide-2026"],
    ["City of Thornton: trails map, 2017 (PDF)", MAP],
    ["Orchard Farms Metropolitan District: reservations", OF],
    ["Thornton Tennis Association: sign up", "https://thorntontennis.com/sign-up/"],
  ],
  "source_from": "the city, the Orchard Farms district and the Thornton Tennis Association",
  "source_note": "The city's list of courts is from October 2020, so we checked every count on aerial photos from September 2025. Cottonwood Park isn't on that list, but the city's trails map shows tennis there and the photo shows one court.",
  "sources_differ": [
    "Woodglen Park: 1 tennis court on the city's 2020 list (written 'Woodland Park') and the 2017 map; 8 pickleball courts on the Sept 2025 photo. Left out.",
    "Cottonwood Park: not on the city's 2020 list; tennis on its 2017 map and 1 court on the Sept 2025 photo. Counted as 1.",
    "City total: 17 in the 2017 parks plan; 16 now, after Woodglen's court became pickleball.",
    "Carpenter Park hours: 6 a.m. to 11 p.m. in the page text and the 2026 guide; 6 a.m. to 10 p.m. in the page's hours box.",
  ],
  "labels": [
    ["Eastlake", 39.9236, -104.9607],
    ["Denver Premium Outlets", 39.9474, -104.9854],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Thornton, Horizon and Riverdale Ridge high schools; Rocky Top and Shadow Ridge middle schools": "Nothing official found about public play",
    "Hunters Glen Marina Club, Oakshire, Avens Point and other HOA or apartment courts": "Residents and members",
    "Woodglen Park": "Pickleball only since a photo of Sept 2025",
    "Todd Creek Golf Club": "Outside the city; club",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (18, 7, 13), tot
(HERE / "co-thornton.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("co-thornton.json", tot)
