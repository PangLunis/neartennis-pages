"""Bellevue, WA: public tennis courts at city parks -> wa-bellevue.json

Area: the city of Bellevue (Census TIGERweb limits, lakes cut away).
Sources: the city's outdoor tennis list, pickleball list, park pages, Robinswood Tennis Center page and news.
Every court was seen from the air: Esri World Imagery, April 16, 2025 (Cherry Crest Mini, Cherry Crest, Enatai,
Hidden Valley, Highland, Killarney Glen, Norwood Village, Sunset, Westwood Highlands, Zumdieck) and January 27, 2025
(the other seven), plus the federal NAIP photo for Crossroads and Lakemont. King County's own newer photos are
licensed for county use only, so they weren't used.
Lights are the city's words (Hidden Valley, Robinswood). Left out: see left_off.
Run: python3 -I _build/cities/make_bellevue.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARKS_HOME = "https://bellevuewa.gov/city-government/departments/parks"
TENNIS = PARKS_HOME + "/sports-and-athletics/outdoor-tennis-courts"
CENTER = PARKS_HOME + "/sports-and-athletics/robinswood-tennis-center"
PICKLE = PARKS_HOME + "/sports-and-athletics/pickleball-courts"
PARK = PARKS_HOME + "/parks-and-trails/parks"
EASTGATE = "https://bellevuewa.gov/city-news/eastgate-park-pickleball"

# name, lat, lon, address, courts, lit, tennis courts with pickleball lines, park page, note
ROWS = [
  ("Robinswood Tennis Center", 47.58853, -122.13780, "2400 151st Pl SE, 98007", 4, 1, 0, None, "Closed for now after a power outage, the city's page said on December 28, 2026. Two of the four are under an air structure in winter. The center has 4 indoor courts too"),
  ("Hidden Valley Park", 47.63060, -122.19368, "1901 112th Ave NE, 98004", 1, 1, 1, "hidden-valley-park", "At the north end of the park"),
  ("Cherry Crest Park", 47.64080, -122.17205, "12404 NE 32nd St, 98005", 3, 0, 0, "cherry-crest-park", None),
  ("Cherry Crest Mini Park", 47.63302, -122.16970, "2532 127th Ave NE, 98005", 1, 0, 1, "cherry-crest-mini-park", "The lines looked worn in April 2025"),
  ("Crossroads Park", 47.62014, -122.12811, "16000 NE 10th St, 98008", 2, 0, 2, "crossroads-park", "The city lists 3 courts. We found 2, beside two basketball courts"),
  ("Enatai Neighborhood Park", 47.58776, -122.19692, "10661 SE 25th St, 98004", 2, 0, 0, "enatai-neighborhood-park", "Pickleball has its own courts here"),
  ("Highland Park", 47.62524, -122.15112, "14224 Bel-Red Rd, 98007", 2, 0, 2, "highland-park", None),
  ("Hillaire Park", 47.61449, -122.12925, "15803 NE 6th St, 98008", 2, 0, 1, "hillaire-park", "There's a separate pickleball court too"),
  ("Killarney Glen Park", 47.59390, -122.20227, "1933 104th Ave SE, 98004", 2, 0, 0, "killarney-glen-park", None),
  ("Lakemont Community Park", 47.55661, -122.11358, "5170 Village Park Dr SE, 98006", 2, 0, 2, "lakemont-community-park", None),
  ("Lakemont Highlands Park", 47.54708, -122.13032, "15800 SE 63rd St, 98006", 1, 0, 0, "lakemont-highlands-neighborhood-park", None),
  ("Norwood Village Park", 47.58975, -122.17377, "12309 SE 23rd Pl, 98005", 2, 0, 2, "norwood-village-neighborhood-park", None),
  ("Silverleaf Park", 47.55858, -122.12198, "4900 164th Ave SE, 98006", 2, 0, 0, "silverleaf-park", "The surface looked worn in January 2025"),
  ("Spiritridge Park", 47.58081, -122.12711, "16100 SE 33rd Pl, 98008", 1, 0, 1, "spiritridge-park", None),
  ("Sunset Park", 47.58693, -122.15568, "2837 139th Ave SE, 98005", 1, 0, 0, "sunset-park", None),
  ("Westwood Highlands Park", 47.55324, -122.15869, "5501 136th Pl SE, 98006", 1, 0, 0, "westwood-highlands-neighborhood-park", "The city says there's no parking"),
  ("Zumdieck Park", 47.62449, -122.19514, "1500 108th Ave NE, 98004", 2, 0, 0, "zumdieck-park", "Called Bovee Park until 2015"),
]

parks = []
for name, lat, lon, address, courts, lit, pb, page, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lit else 0, "reserve": 0, "walkon": 0}
    if page: r["url"] = PARK + "/" + page
    if pb: r["pickleball"] = pb
    if note: r["note"] = note
    if name.startswith("Robinswood"): r.update(url=CENTER, phone="425-452-7690", reserve=courts)
    parks.append(r)

city = {"city": "Bellevue", "state": "WA", "checked": "2026-12-28", "parks_word": "city parks", "indoor_miles": 11,
  "words": {
    "title": "Public tennis courts in Bellevue, WA: map, lights, prices",
    "desc": "{courts} public outdoor tennis courts at {parks} city parks in Bellevue, Washington: where they are, which have lights, what a Robinswood court costs, and indoor tennis nearby. Checked {date}.",
    "sub": "Robinswood Tennis Center takes reservations by phone, but it's closed for now after a power outage. The city's pages don't list a way to reserve its neighborhood courts.",
    "lit_head": "Courts with lights",
    "day_head": "Daylight courts",
    "indoor": "Places in and around Bellevue where non-members can play, a few only as a member's guest. Robinswood is closed for now after a power outage, so call before you go.",
    "indoor_head": "Indoor tennis nearby"},
  "book": {"url": CENTER, "text": "Robinswood Tennis Center", "phone": "425-452-7690", "more": [["City tennis list", TENNIS], ["City pickleball list", PICKLE]]},
  "rules": [
    ["Neighborhood courts", "The city's tennis and park pages don't mention a price or a way to reserve these. Questions go to the parks department at 425-452-6885."],
    ["Closed for now", "The city closed Robinswood Tennis Center after a power outage in December 2026. On December 28 its page still said \"until further notice\"."],
    ["Robinswood reservations", "When it's open, call 425-452-7690 from 8:30 a.m., up to six days ahead. It's one reservation per call, for 60, 75 or 90 minutes, and you don't need a membership."],
    ["Robinswood outdoor prices", "Singles is $18 a court for 60 minutes, $20 for 75 or $22 for 90. Doubles is $29, $31 or $34. Cancel at least 24 hours ahead or you owe the full price."],
    ["Lights", "The city names lights for tennis at two places, Robinswood and Hidden Valley."],
    ["Hours", "City parks are open from dawn to dusk."],
    ["Now pickleball only", "The city said Eastgate Park's two courts would lose their tennis nets on September 1, 2026, and that it had no plans to convert any other shared courts."]],
  "sources": [["Outdoor tennis courts", TENNIS], ["Robinswood Tennis Center", CENTER], ["Pickleball courts", PICKLE], ["City parks", PARK], ["Eastgate Park news", EASTGATE]],
  "source_note": "We checked the number of courts on aerial photos from January and April 2025. A court changed since then may differ.",
  "sources_differ": [
    "Crossroads: the city lists 3 tennis courts. The January 2025 and federal photos show 2 tennis courts beside 2 basketball courts.",
    "Robinswood: the city's outdoor list says 8 courts. Its own page says four indoor and four outdoor, so 4 are counted here.",
    "Hillaire: the tennis list gives 15731 NE 6th St, the park's page 15803. The second is nearer the courts.",
    "Hidden Valley: 1901 112th Ave NE on the tennis list, 1903 on the park's page.",
    "Sunset Park's own page doesn't mention tennis; the city's tennis list and its August 2026 news do."],
  "labels": [["Downtown", 47.61247, -122.20456], ["Factoria", 47.57724, -122.16843], ["Somerset", 47.56538, -122.15697]],
  "parks": parks, "schools": [],
  "left_off": {
    "Eastgate Park": "Pickleball only from September 1, 2026, the city said.",
    "Tam O'Shanter Park": "The city names no tennis there. The four courts nearby are in a private neighborhood.",
    "Goldsmith Neighborhood Park": "The city's page has a sports court, not tennis.",
    "Ivanhoe Park": "Basketball only.",
    "Lewis Creek Park": "Pickleball lines on a basketball court.",
    "Schools": "The city's pages don't offer them for public play."}}

courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
got = (courts, len(parks), lit, sum(r["lit"] for r in parks))
assert got == (31, 17, 2, 5), got
(HERE / "wa-bellevue.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
