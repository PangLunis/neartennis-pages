"""Aurora, CO: writes co-aurora.json for build_city_pages.py.

Area: the city of Aurora. 16 of the 18 parks the city's park list names for tennis.
Court counts, addresses and most lights: the city's park list. La Parquita's count and lights, backboards and shared
pickleball lines: the city's 2022 court chart. Booking: the city's own tennis page and its court booking list.
Courts were counted by eye on aerial photos from June 1, November 8 and November 13, 2025. Horizon, Panorama and
Village Green were bare new concrete on the June photo; Copernicus Sentinel-2 images show them surfaced by
September 2, 2025. All read Dec 28, 2026.
Left out: school courts, private clubs, courts at Cherry Creek and in the other suburbs.
Run: python3 -I _build/cities/make_aurora.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CITY = "https://www.auroragov.org"
PARKS = CITY + "/things_to_do/parks__open_space___trails/park_listing"
TENNIS = CITY + "/things_to_do/recreation___sports_programs/tennis__pickleball___racquet_sports"
CHART = CITY + "/UserFiles/Servers/Server_1881137/Image/PROS/TennisLocation_2022%20(1).pdf"
HOWTO = CITY + "/UserFiles/Servers/Server_1881137/File/Things%20to%20Do/Sports/Tennis%20%20Pickleball%20Court%20Reservation%20Directions.pdf"
BOOK = "https://anc.apm.activecommunities.com/auroracolorado/reservation/landing/search?eventTypeIds=28"
PROJECTS = "https://www.arcgis.com/apps/dashboards/42d2a7f4048f43c2a37a17f5bd3fdd5d"
FULTON = CITY + "/news/whats_new/aurora_celebrates_reopening_of_fulton_park"
NEW = "Rebuilt in 2025. We haven't seen a photo of the finished %s, so the count is the city's"

# name, lat, lon, address, courts, lit, on the booking list, backboard, courts with pickleball lines, note
ROWS = [
  ("Utah Park", 39.68372, -104.84552, "1800 S Peoria St", 10, 1, 1, 1, 0, "Nine of the ten courts are on the booking list. The city is designing a full redo of this tennis center and hasn't given dates"),
  ("Del Mar Park", 39.72517, -104.84992, "12000 E 6th Ave", 4, 1, 0, 1, 0, None),
  ("Expo Park", 39.70449, -104.85846, "10955 E Exposition Ave", 4, 1, 1, 0, 0, None),
  ("Meadowood Park", 39.66157, -104.79822, "3054 S Laredo St", 4, 1, 1, 1, 0, None),
  ("La Parquita Park", 39.64334, -104.79705, "4040 S Mission Pkwy", 1, 1, 1, 0, 0, "Two pickleball courts share the fence"),
  ("Meadow Hills Golf Course", 39.65002, -104.81907, "3609 S Dawson St", 4, 0, 1, 0, 0, "Shaded seating"),
  ("Aqua Vista Park", 39.62974, -104.76981, "18700 E Wagon Trail Cir", 2, 0, 1, 0, 2, None),
  ("Havana Heights Park", 39.67717, -104.86041, "10901 E Warren Ave", 2, 0, 0, 0, 0, None),
  ("Hilltop Park", 39.65511, -104.78623, "3242 S Richfield St", 2, 0, 0, 0, 0, "The court lines were very faded in June 2025"),
  ("Horizon Park", 39.64475, -104.77278, "3901 S Reservoir Rd", 2, 0, 1, 0, 0, NEW % "courts"),
  ("Pheasant Run Park", 39.63667, -104.81331, "14971 E Pheasant Run Pkwy", 2, 0, 0, 0, 0, None),
  ("Sunrise Park", 39.64526, -104.75887, "3960 S Genoa Way", 2, 0, 0, 0, 0, "Rebuilt in 2025"),
  ("Tierra Park", 39.68137, -104.81492, "14777 E Asbury Ave", 2, 0, 0, 0, 2, None),
  ("Village Green Park", 39.69258, -104.81429, "1300 S Chambers Cir", 2, 0, 0, 0, 0, NEW % "courts"),
  ("Panorama Park", 39.69328, -104.78643, "17400 E Arizona Ave", 1, 0, 0, 0, 0, NEW % "court" + ". The city lists pickleball here too"),
  ("Tollgate Crossing Neighborhood Park", 39.62240, -104.70163, "24600 E Belleview Ave", 1, 0, 1, 0, 0, "Two pickleball courts share the fence"),
]
parks = []
for name, lat, lon, address, courts, lit, book, wall, pickle, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lit else 0, "reserve": 0, "walkon": 0}
    if book: r["book"] = BOOK
    if wall: r["backboard"] = True
    if pickle: r["pickleball"] = pickle
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Aurora", "state": "CO", "checked": "2026-12-28", "parks_word": "city parks", "indoor_miles": 15,
  "words": {
    "title": "Public tennis courts in Aurora, CO: map, lights, reservations",
    "desc": "{courts} public tennis courts at {parks} city parks in Aurora, Colorado: where they are, which have lights, how to reserve one for $10 an hour, and indoor tennis nearby. Checked {date}.",
    "sub": "Courts are first come, first served, or reserve one at eight of the parks online for $10 an hour.",
    "lit_head": "Courts with lights",
    "day_head": "Daylight courts",
    "indoor": "Denver Tennis Park rents courts to anyone. The other two are clubs: Parker Racquet Club takes non-members in its drills and clinics, and Life Time Centennial with a day or guest pass.",
    "indoor_head": "Indoor tennis nearby"},
  "book": {"url": BOOK, "text": "Reserve a court", "phone": "303-739-7000", "more": [["City tennis page", TENNIS], ["How to reserve (PDF)", HOWTO], ["City park list", PARKS]]},
  "rules": [
    ["Walk on", "Courts are first come, first served unless someone has reserved them. If people are waiting, the city asks you to stop after an hour."],
    ["Reserve", "Reserving costs $10 an hour, for up to two hours in a row. Book between 10 days and 24 hours ahead. You need an account on the city's booking site, with money on it before you book."],
    ["Which courts you can reserve", "The booking site listed tennis at Aqua Vista, Expo, Horizon, La Parquita, Meadow Hills, Meadowood, Tollgate Crossing and Utah when we checked."],
    ["Lights", "The city lists lights at Del Mar, Expo, La Parquita, Meadowood and Utah. Its pages don't say when they go off."],
    ["Hours", "City parks are open 5 AM to 11 PM every day."],
    ["Lessons", "Private paid lessons aren't allowed on city courts. The city runs its own tennis programs."],
    ["Not counted", "Sidecreek Park is on the city's list with two courts, but we saw no lines or nets there in November 2025, and the city is still planning work on its sports courts. Fulton Park is on the list with one, but its resurfaced courts are for basketball and pickleball."],
    ["Pickleball", "Tierra and Aqua Vista have pickleball lines that use the tennis nets. The booking site also lists pickleball courts at Crestridge, Highland Hollows and Fulton."]],
  "sources": [["Tennis page", TENNIS], ["Park list", PARKS], ["2022 court chart", CHART], ["Reservation directions", HOWTO], ["Court booking list", BOOK], ["Park projects", PROJECTS], ["Fulton Park reopening", FULTON]],
  "source_note": "We checked the courts on aerial photos from June and November 2025, and the rebuilt ones on satellite images (contains modified Copernicus Sentinel data 2025), so a court changed since then may differ.",
  "sources_differ": [
    "La Parquita: the park list says 2 tennis courts. The 2022 chart, the booking list and the June 2025 photo say 1 tennis and 2 pickleball.",
    "Sunrise: the park list says 3960 S Genoa Way, the 2022 chart 4050. Pheasant Run: 14971 E Pheasant Run Pkwy, or 14971 E Radcliff Dr on the chart. We use the park list.",
    "Fulton: the park list and the 2022 chart still say one tennis court; the city's March 2024 news item and the November 2025 photo say basketball and pickleball.",
    "Utah: the park list says 10 courts, the booking list shows 9. The photo shows 10."],
  "labels": [["Buckley Space Force Base", 39.7078, -104.7583], ["Cherry Creek Reservoir", 39.6310, -104.8620], ["Anschutz Medical Campus", 39.7446, -104.8387], ["Southlands", 39.6037, -104.7080]],
  "parks": parks, "schools": [],
  "left_off": {
    "Sidecreek Park": "On the city's list with 2 courts. Bare worn pad on the November 8, 2025 photo, no lines or nets, and no change on satellite images through October 2, 2026. The city's court work there is still in design.",
    "Fulton Park": "Now basketball and pickleball.",
    "Nome Park": "Six worn courts beside a high school; the city's entry for the park doesn't list tennis.",
    "Hoffman Park": "A futsal court, not tennis."}}

courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
got = (courts, len(parks), lit, sum(r["lit"] for r in parks), sum(1 for r in parks if r.get("book")))
assert got == (45, 16, 5, 23, 8), got
(HERE / "co-aurora.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
