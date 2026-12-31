"""Waco (Texas) public courts -> _build/cities/tx-waco.json, which build_city_pages.py reads.
Parks, addresses and rules: the city's park pages. The tennis center: its own site and the city's sports page. Court counts: aerial photos from April 2025.
All read Dec 31, 2026. Pins are ours.
University, college, school and apartment courts are left out.
Run: python3 -I _build/cities/make_waco.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
W = "https://www.waco-texas.com/Departments/Parks-Recreation/"
PARKS = W + "Parks-Playgrounds-Splash-Pads-Trails"
SPORTS = W + "Sports-Leagues"
P = PARKS + "/"
T = "https://www.wacotennis.com/"

# name, lat, lon, address, zip, courts, courts with lights, note, page, extra
ROWS = [
  ("Waco Regional Tennis & Fitness Center", 31.5942427, -97.1680937, "900 W Lake Shore Dr", "76708", 17, 17,
   "$10 a day for full use of the center, or join. Sixteen courts and a stadium court, plus eight pickleball courts",
   T, {"surface": "Hard", "phone": "254-753-7675", "book": T + "court-reservations/"}),
  ("Mountainview Park", 31.542519, -97.2068416, "2325 Mountainview Dr", "76710", 2, 0, None, P + "Mountainview-Park", {}),
  ("Sul Ross Skate Park", 31.5536888, -97.1414103, "1301 Barnard St", "76701", 2, 0, "Next to a basketball court", PARKS, {}),
  ("Council Acres Park", 31.535804, -97.125149, "1500 Bagby Ave", "76706", 1, 0, "On the same slab as a basketball court. The lines were worn in the 2025 photo", P + "Council-Acres-Park", {}),
  ("Jaycee Park", 31.5238077, -97.1971497, "6300 Tennyson Dr", "76710", 1, 0, "Shares its slab with basketball. There's one pickleball court beside it", P + "Jaycee-Park", {}),
  ("Viking Hills Park", 31.5264771, -97.2124401, "7042 Viking Dr", "76710", 1, 0, "Next to a volleyball court. Only part of the tennis lines showed in the 2025 photo", P + "Viking-Hills-Park", {}),
]
parks = []
for name, lat, lon, address, z, courts, lit, note, page, extra in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": page}
    if lit: r["lights"] = True
    if note: r["note"] = note
    parks.append({**r, **extra})

city = {
  "city": "Waco", "state": "TX", "gov": "City of Waco", "checked": "2026-12-31", "parks_word": "places",
  "words": {
    "title": "Public tennis courts in Waco, Texas: map, lights and how to book",
    "desc": "{courts} outdoor tennis courts anyone can use at {parks} places in Waco, Texas, 17 of them with lights. Where they are, which are free, and how to book. Checked {date}.",
    "lead": "{courts} outdoor courts at {parks} places in Waco, Texas. Seven are free, at five city parks.",
    "sub": "The other 17 are at the Waco Regional Tennis & Fitness Center. They all have lights, and you can reserve one without being a member.",
    "lit_head": "Courts with lights",
    "day_head": "Free courts at city parks",
  },
  "book": {
    "url": T + "court-reservations/", "text": "Reserve a court at the tennis center", "phone": "254-753-7675",
    "more": [["All Waco parks", PARKS], ["Tennis center hours", T + "about-wrtf/hours-of-operation/"]],
  },
  "rules": [
    ["Park hours", "City parks are open from 6 a.m. to midnight. The city's pages don't mention lights on the park tennis courts, so plan on daylight."],
    ["Tennis center hours", "Monday to Thursday 5 a.m. to 10 p.m., Friday 5 a.m. to 8 p.m., and weekends 7 a.m. to 6 p.m. Holidays can be shorter."],
    ["Cost", "We found no charge for the park courts. The tennis center has a $10 daily fee for full use of the center, and a $30 week pass for guests from out of town."],
    ["Can I reserve a court?", "At the tennis center, yes. It takes online reservations from members and non-members. We found no way to reserve a tennis court at the parks."],
    ["What isn't allowed", "No alcohol in the parks, and pets have to be on a leash."],
    ["Pickleball", "The tennis center has eight outdoor pickleball courts, and Jaycee Park has one."],
    ["Indoor tennis", "Baylor University has an indoor tennis center in Waco. We found nothing that says the public can book it. We don't know of any other indoor courts in Waco."],
    ["College and school courts", "Baylor, McLennan Community College and some schools have tennis courts too. We found nothing that says when the public can use them, so we don't count them."],
    ["Questions", "Call Waco Parks and Recreation at 254-750-5980, or the tennis center at 254-753-7675."],
  ],
  "sources": [
    ["City of Waco: parks", PARKS],
    ["City of Waco: sports", SPORTS],
    ["City of Waco: Mountainview Park", P + "Mountainview-Park"],
    ["City of Waco: Council Acres Park", P + "Council-Acres-Park"],
    ["City of Waco: Jaycee Park", P + "Jaycee-Park"],
    ["City of Waco: Viking Hills Park", P + "Viking-Hills-Park"],
    ["Waco Regional Tennis & Fitness Center: tennis", T + "tennis/"],
    ["Waco Regional Tennis & Fitness Center: membership and daily fee", T + "about-wrtf/membership/"],
  ],
  "source_note": "We checked every court count on aerial photos from April 2025.",
  "sources_differ": [
    "The city's sports page and a July 2026 USTA article say the tennis center has 18 courts. Its own site says 16 plus a stadium court, and the photos show 17.",
    "The city's parks page puts basketball / tennis courts at Sul Ross Skate Park, 1301 Barnard. The park's own page says 500 N. 14th St. and leaves the courts out.",
  ],
  "labels": [
    ["Downtown", 31.5560, -97.1310],
    ["Baylor University", 31.5480, -97.1170],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Kendrick Park": "The city lists only basketball; the photo shows a long net and faint lines",
    "Crestview Park": "Volleyball nets, no tennis lines on the 2025 photo",
    "Baylor University (McLean courts, Hurd and Hawkins centers)": "No word on public use",
    "McLennan Community College": "No word on public use",
    "Texas State Technical College": "No word on public use",
    "University High School and Indian Spring Middle School": "No word on public use",
    "Ridgewood Country Club": "Members",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (24, 6, 17), tot
(HERE / "tx-waco.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("tx-waco.json", tot)
