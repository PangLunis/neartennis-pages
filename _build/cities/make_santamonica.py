"""Santa Monica public courts -> _build/cities/ca-santa-monica.json, which build_city_pages.py reads.
Places, corners, court counts, lights, hours and fees: the City of Santa Monica's tennis pages. Street addresses for Reed, Ocean View and Memorial parks: the city's own pages.
Courts were counted again by eye on aerial photos from April 9, 2026, and matched the city's number at all 7 parks. Pins are ours. All read Dec 28, 2026.
School courts, private clubs and apartment courts are left out.
Run: python3 -I _build/cities/make_santamonica.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.santamonica.gov/"
TENNIS, HOW, PICKLE = C + "programs/tennis", C + "process-explainers/how-to-reserve-a-tennis-court", C + "programs/pickleball"

# name, lat, lon, address, courts, courts with lights, walk-on only courts, pickleball lines on, note, page
ROWS = [
  ("Reed Park", 34.02221, -118.49555, "1133 7th St", 6, 6, 0, 0, "There's a court fee. The city says the courts can be in high demand and suggests reserving", "places/parks/reed-park"),
  ("Memorial Park", 34.02111, -118.48156, "1401 Olympic Blvd", 4, 4, 4, 4, "Free. The city also runs paid pickleball sessions on these courts, Monday to Thursday evenings and on weekends until early afternoon", None),
  ("Marine Park", 34.00513, -118.46636, "Marine St and 17th St", 3, 3, 3, 0, "Free", None),
  ("Clover Park", 34.01532, -118.45629, "Ocean Park Blvd and 25th St", 2, 2, 2, 0, "Free", None),
  ("Douglas Park", 34.03644, -118.47984, "Wilshire Blvd and 25th St", 2, 2, 2, 0, "Free. There's a court on each side of the playground", None),
  ("Los Amigos Park", 34.00671, -118.48166, "6th St and Hollister Ave", 1, 1, 1, 0, "Free, but school classes and programs come first. It's usually open after 6 p.m. on weekdays and all day on weekends", None),
  ("Ocean View Park", 33.99968, -118.48404, "2701 Barnard Way", 6, 0, 0, 0, "Near the beach. There's a court fee. You can reserve for Saturdays and Sundays only", "places/parks/ocean-view-park"),
]
parks = []
for name, lat, lon, address, courts, lit, walk, pickle, note, page in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
         "reserve": 0, "walkon": walk, "note": note}
    if pickle:
        r["pickleball"] = pickle
    if page:
        r["url"] = C + page
    parks.append(r)

city = {
  "city": "Santa Monica", "state": "CA", "gov": "City of Santa Monica", "checked": "2026-12-28",
  "parks_word": "city parks",
  "words": {
    "title": "Public tennis courts in Santa Monica, California: map, lights and fees",
    "desc": "{courts} public tennis courts at {parks} city parks in Santa Monica, California: where they are, which have lights, which are free, and how to reserve. Checked {date}.",
    "sub": "Courts at five of the parks are free, with no booking. Reed Park and Ocean View Park charge a fee and take reservations.",
    "day_head": "Courts without lights",
  },
  "book": {
    "url": HOW, "text": "How to reserve a court", "phone": "310-394-6011",
    "more": [["Fees, free courts and court rules", TENNIS]],
  },
  "rules": [
    ["Free courts", "Clover, Douglas, Los Amigos, Marine and Memorial parks are free and first come, first served. The city lists all but Los Amigos as open 8 a.m. to 10 p.m. every day."],
    ["Courts with a fee", "At Reed Park and Ocean View Park the city lists a court fee of $4 for Santa Monica residents and $5 for everyone else. Its page doesn't say how long that covers."],
    ["Reserving", "Residents can buy a reservation card for $14 a year and book up to three days ahead. Without the card, you can reserve only for the same day."],
    ["Canceling", "Call or visit Reed Park at least six hours ahead, or the city charges $4 for each hour you reserved."],
    ["When others are waiting", "Play one set, with a warm-up of five minutes at most, or rally for 30 minutes. One person can't hold a court when two or more people are waiting."],
    ["Santa Monica High School", "The city says you need a permit to play on the high school's courts, so they aren't counted here."],
  ],
  "sources": [
    ["City of Santa Monica: tennis", TENNIS],
    ["City of Santa Monica: how to reserve a tennis court", HOW],
    ["City of Santa Monica: pickleball", PICKLE],
    ["City of Santa Monica: Reed Park", C + "places/parks/reed-park"],
    ["City of Santa Monica: Ocean View Park", C + "places/parks/ocean-view-park"],
  ],
  "source_note": "We counted the courts on aerial photos from April 9, 2026.",
  "sources_differ": [
    "Ocean View Park: the park's page gives 2701 Barnard Way, the reservation page 2600 Bernard Way. The first is used.",
    "Santa Monica High School: the city says 7 courts, we count 6 on the April 9, 2026 photo. Not on the page.",
    "Memorial Park's weekend pickleball ends at 2 p.m. in one place on the city's page and 2:15 p.m. in another.",
  ],
  "labels": [["Santa Monica Pier", 34.00890, -118.49740], ["Montana Avenue", 34.02683, -118.50178]],
  "parks": parks, "schools": [],
  "left_off": {
    "Santa Monica High School": "School courts, permit needed",
    "John Adams Middle School": "School courts, with set pickleball hours on weekends",
    "Colorado Center Park": "Private land",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (24, 7, 18), tot
(HERE / "ca-santa-monica.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ca-santa-monica.json", tot)
