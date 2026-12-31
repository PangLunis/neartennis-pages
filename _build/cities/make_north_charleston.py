"""North Charleston (South Carolina) public courts -> _build/cities/sc-north-charleston.json, which build_city_pages.py reads.
Parks, addresses and hours: the city's recreation pages, read December 31, 2026. Court counts: aerial photos from October and November 2025.
J.V. Morris: city skatepark page, plus a satellite picture from December 28, 2026 that shows both pairs of courts still there. Pins are ours.
Run: python3 -I _build/cities/make_north_charleston.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
R = "https://recreation.northcharleston.org/"
LIST = R + "parks_facilities/index.php"
COMPLEX = R + "parks_facilities/north_charleston_sport_complex.php"
SPORTS = R + "athletics/adult_sports.php"
SKATE = "https://www.northcharleston.org/government/projects/skatepark.php"
USTA = "https://www.usta.com/en/home/stay-current/southern/madison-keys--kindness-wins-refurbishes-courts-in-north-charlest.html"

# name, lat, lon, address, zip, courts, note, page, extra
ROWS = [
  ("North Charleston Sports Complex", 32.88383, -79.99245, "1455 Monitor St", "29405", 5, "The newest courts in the city, opened in 2024 where the old Danny Jones courts were. The building closes at 8 p.m. Monday to Thursday and 5 p.m. Friday and Saturday, and stays closed on Sunday. The city doesn't list separate hours for the courts", COMPLEX, {"phone": "843-277-2913"}),
  ("Collins Park", 32.86935, -80.04505, "4155 Fellowship Rd", "29418", 5, "The city calls it the Collins Park Tennis Center and runs its lessons and team tennis here. Ten separate pickleball courts are next to the tennis courts", LIST, {"phone": "843-745-1028"}),
  ("J.V. Morris Park", 32.8821, -79.98025, "4824 North Blvd", "29405", 4, "Two blue courts south of the playground, redone in 2023 with help from Madison Keys's foundation, and two older ones north of it. Local TV news reported cracks in the blue courts in August 2026", LIST, {}),
  ("Miner Crosby Community Center", 32.85022, -80.02197, "3901 Paramount Dr", "29405", 2, "Older courts beside the community center, with trees hanging over one end", LIST, {"phone": "843-745-1036"}),
]
parks = []
for name, lat, lon, address, z, courts, note, page, extra in ROWS:
    parks.append({"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": 0, "reserve": 0, "walkon": 0, "url": page, "note": note, **extra})

city = {
  "city": "North Charleston", "state": "SC", "gov": "the City of North Charleston", "checked": "2026-12-31", "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in North Charleston, South Carolina: map, addresses and lessons",
    "desc": "{courts} public tennis courts at {parks} parks in North Charleston, South Carolina: where they are, what shape they're in, where lessons are, and which courts may close for a skatepark. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in North Charleston, South Carolina. The Sports Complex and Collins Park have five each. The Sports Complex courts are the newest, from 2024.",
    "sub": "The city runs all of them. Two of the four at J.V. Morris Park may be lost to a skatepark.",
    "day_head": "City courts",
  },
  "book": {
    "url": LIST, "text": "The city's list of parks", "phone": "843-740-5809",
    "more": [["The skatepark plan at J.V. Morris Park", SKATE], ["Courts in Charleston", "https://neartennis.com/tennis-courts/south-carolina/charleston/"]],
  },
  "rules": [
    ["What it costs", "We found no court fee on the city's pages, and no way to reserve a court online. Call the recreation department at 843-740-5809 if you need a court at a set time."],
    ["Lights", "On photos from fall 2025 we saw light poles at the Sports Complex and Collins Park, but none at J.V. Morris or Miner Crosby. The city's pages don't say if or when the lights are on, so plan on daylight."],
    ["Skatepark at J.V. Morris", "The city plans a skatepark here and expected to break ground in 2026. Local news reports say it will replace the two older courts. A satellite picture from December 28, 2026 showed all four courts still there."],
    ["Lessons and teams", "The city offers tennis lessons for groups and single players, and team tennis for adults, at Collins Park. Call 843-740-5809 for dates and prices."],
    ["E.W. Myers Park", "Photos show two painted courts at 8585 Vistavia Rd, but the city lists only a playground and a ball field there, so we don't count them."],
    ["Tennis centers nearby", "The city of Charleston has bigger centers you can pay to use, like Peggy Bohne, Maybank and LTP Daniel Island. They're on our Charleston page."],
    ["Indoor tennis", "We don't know of any indoor tennis courts in or near North Charleston."],
    ["School courts", "Fort Dorchester High, Academic Magnet High and Charleston Southern University have courts. We found nothing that says when the public can use them, so we don't count them."],
    ["Questions", "Call the North Charleston Recreation Department at 843-740-5809."],
  ],
  "sources": [
    ["City of North Charleston: parks and facilities", LIST],
    ["City of North Charleston: Sports Complex", COMPLEX],
    ["City of North Charleston: adult sports", SPORTS],
    ["City of North Charleston: skatepark project", SKATE],
    ["USTA South Carolina: the J.V. Morris courts, 2023", USTA],
  ],
  "source_from": "the City of North Charleston", "runs": "The city",
  "source_note": "We checked every court count on aerial photos from October and November 2025.",
  "sources_differ": [
    "J.V. Morris: the city's current list says 4824 North Blvd, an older one says 1103 North Blvd",
    "Miner Crosby: ZIP 29406 in the city's 2017 guide, 29405 by the Census map",
    "Collins Park: pickleball sites say 16 or 10 courts; the photo shows 10 of their own plus lines between the tennis courts",
    "J.V. Morris cracks and the two older courts going: WCSC, March 2025 to August 2026, read only in search results because that site closes to us",
  ],
  "labels": [
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "E.W. Myers Park": "2 painted courts on the photo, the city lists only a playground and ball field",
    "Fort Dorchester High, Academic Magnet High, Charleston Southern University": "No word on public hours",
    "Lambs Elementary": "Court gone, building site on the November 2025 photo",
    "Coosaw Creek Country Club": "Members",
    "Apartment and neighborhood courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (16, 4, 0), tot
(HERE / "sc-north-charleston.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("sc-north-charleston.json", tot)
