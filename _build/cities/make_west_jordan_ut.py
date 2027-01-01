"""West Jordan, Utah public courts -> _build/cities/ut-west-jordan.json, which build_city_pages.py reads.
Parks and addresses: the city's parks master plan (2019), Table 2.1. It gives 11 tennis courts at these 6 parks, with 4 at Constitution Park.
Counts: aerial photos from March to May 2025. Constitution Park has 2 tennis courts now and pickleball courts on the other half, so 9 courts.
Satellite pictures from September 2026 show the courts at Veterans Memorial, Constitution and Ron Wood parks unchanged after that year's building work.
Lights: Ron Wood Park only, from the photos (a four-lamp pole between the courts and poles along the fence). The city's pages don't say which courts are lit.
Park hours: the city's reservations page (Ron Wood and Constitution only). The city code's host and the city's live map data don't let Claude read them.
Pebblecreek: two courts beside a neighborhood pool and clubhouse, not a city park.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_west_jordan_ut.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.westjordan.utah.gov/"
PARKS = S + "parks-department/"
RENT = S + "parks-department/reservations/"
PLAN = "https://assets.westjordan.utah.gov/ugd/41b712_d0872116b55b41e7afefe3a11a1baab5.pdf"
NEWS = S + "newsroom/2026/04/parks-update-new-amenities-coming-to-west-jordan/"
FEES = "https://auxiliaryservices.jordandistrict.org/wp-content/uploads/sites/25/Outside-Facility-and-Grass-Field-Fee-Schedule.pdf"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, page, note
ROWS = [
  ("Ron Wood Park", 40.59398, -112.03540, "5900 W New Bingham Hwy", "84081", 2, 2, 0, RENT, "Open 7 a.m. to 11 p.m. Pickleball courts just east of the tennis courts. The park is being expanded until spring 2027"),
  ("Constitution Park", 40.62331, -111.97019, "3200 W 7000 S", "84084", 2, 0, 0, RENT, "Open 7 a.m. to 10 p.m. Pickleball courts on the south side of the tennis courts"),
  ("Veterans Memorial Park", 40.60619, -111.94475, "1985 W 7800 S", "84088", 2, 0, 0, RENT, "Next to the playground"),
  ("Browns Meadow Park", 40.58510, -111.95384, "9160 S 2490 W", "84088", 1, 0, 1, PARKS, "Concrete court, next to half a basketball court"),
  ("Jordan Meadows Park", 40.61494, -111.94978, "7480 S 2290 W", "84084", 1, 0, 1, PARKS, "Shaded by trees on both sides"),
  ("Teton Estates Park", 40.58127, -111.99066, "9380 S 4170 W", "84088", 1, 0, 1, PARKS, ""),
]
parks = []
for name, lat, lon, address, z, courts, lit, lines, url, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": courts, "url": url, "note": note}
    if lit: r["lights"] = True
    if lines: r["pickleball"] = lines
    parks.append(r)

city = {"city": "West Jordan", "state": "UT", "gov": "the City of West Jordan", "checked": "2026-12-31", "parks_word": "parks",
  "words": {"title": "Public tennis courts in West Jordan, Utah: map, lights and pickleball lines",
    "desc": "{courts} public tennis courts at {parks} parks in West Jordan, Utah: which have lights, which share pickleball lines, when the parks close and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in West Jordan, Utah. Two of them have lights, both at Ron Wood Park.",
    "sub": "The city's reservations page doesn't offer tennis courts, so plan on walking on.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "West Jordan has no indoor courts that we know of. The closest ones anyone can book are at Liberty Park in Salt Lake City, for $30 an hour. The Sports Mall in Murray is closer, but it's a private club with a trial guest pass."},
  "indoor_miles": 14, "indoor_pages": [["Utah", "/indoor-tennis/utah/"]],
  "book": {"url": RENT, "text": "What the city rents out", "phone": "801-569-5704"},
  "rules": [
    ["Walking on", "The city takes reservations for pavilions and ball fields. Tennis courts aren't on that list, and we didn't find a fee for them."],
    ["Hours", "The city lists Ron Wood Park as open from 7 a.m. to 11 p.m. and Constitution Park from 7 a.m. to 10 p.m. We didn't find hours for the other four parks, or when the court lights go off."],
    ["Building work", "Ron Wood Park is getting new fields and parking, which the city expects to finish by spring 2027. Satellite pictures from September 2026 still show the tennis courts."],
    ["Pickleball", "Constitution Park and Ron Wood Park have separate pickleball courts next to the tennis courts. The single courts at Browns Meadow, Jordan Meadows and Teton Estates are marked for both."],
    ["School courts", "West Jordan High School and Copper Hills High School have eight courts each. The school district rents out high school tennis courts, and its 2025 price list says $20 an hour for each court if you live in the district. We found nothing about free play, so they aren't in our count."],
    ["Not a public park", "Some maps show tennis courts at Pebblecreek. They're next to a neighborhood pool and clubhouse, so we haven't counted them."]],
  "sources": [["City of West Jordan: reservations and park hours", RENT], ["City of West Jordan: parks department", PARKS], ["City of West Jordan parks master plan, 2019 (PDF)", PLAN],
    ["City of West Jordan: park projects, April 2026", NEWS], ["Jordan School District: outside facility prices, February 2025 (PDF)", FEES]],
  "source_from": "these public pages",
  "source_note": "We also counted every court on aerial photos from spring 2025 and checked three of the parks on satellite pictures from September 2026.",
  "sources_differ": ["Constitution Park: the city's 2019 plan says four tennis courts; the May 2025 photo shows two for tennis, with pickleball courts where the others were."],
  "labels": [["7800 South", 40.6094, -111.9660], ["9000 South", 40.5879, -111.9750], ["Redwood Rd", 40.5960, -111.9387], ["Bangerter Hwy", 40.5985, -111.9771], ["5600 West", 40.6040, -112.0242], ["Jordan Landing", 40.6156, -111.9880]],
  "parks": parks, "schools": [],
  "left_off": {"West Jordan High School and Copper Hills High School": "8 courts each, rented by the hour by the school district; no word on free public use",
    "Pebblecreek": "Neighborhood courts next to a private pool",
    "Jordan Ridge Park and Ivory Highlands Park": "Just outside the city limits"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (9, 6, 2, 3), got
(HERE / "ut-west-jordan.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
