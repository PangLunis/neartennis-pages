"""Madison, WI: writes wi-madison.json for build_city_pages.py.

Area: the city of Madison. 23 parks on the city's tennis list, plus Warner Park.
Court counts, addresses, surfaces and practice walls: the city's tennis page. Lights: the tennis page (Tenney) and the
Rennebohm Park page. Pickleball lines: the city's pickleball page. Booking: the city's own court booking list (53 tennis
courts, $6 an hour each: every court except court 1 at 22 parks; Nakoma's single court and Warner aren't on it).
Courts were counted, and nets and light poles looked for, by eye on Dane County air photos from March 30, April 5 and
April 7, 2026. All read Dec 27, 2026.
Left out: school and university courts, condo courts, private clubs, the suburbs.
Run: python3 -I _build/cities/make_madison.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARKS = "https://www.cityofmadison.com/parks/find-a-park/"
TENNIS = PARKS + "athletics/courts/tennis"
PICKLE = PARKS + "athletics/courts/pickleball"
RESERVE = PARKS + "athletics"
BOOK = ("https://webtrac.cityofmadison.com/webtrac/web/search.html?Action=Start&blockstodisplay=24&keyword=reservable"
        "&type=tennis+courts&keywordoption=Match+One&display=Detail&search=yes&page=1&module=fr"
        "&frwebsearch_buttonsearch=yes&interfaceparameter=WebTracParks")
WALL = {"Bordner Park", "Brittingham Park", "Elver Park", "Olbrich Park", "Tenney Park", "Waunona Park", "Westmorland Park"}
TILE = {"Reynolds Park", "Westmorland Park"}

# name, page, lat, lon, address, courts, courts with lights, courts with pickleball lines, note
ROWS = [
  ("Rennebohm Park", "rennebohm", 43.07123, -89.46282, "115 N Eau Claire Ave", 6, 3, 6, "The west three courts have the lights. They were rebuilt in 2025"),
  ("Tenney Park", "tenney", 43.09278, -89.36773, "1414 E Johnson St", 3, 3, 3, None),
  ("Quann Park", "quann", 43.04605, -89.38639, "1802 Quann-Olin Pkwy", 12, 0, 0, "Tennis only. The city says leagues use these courts heavily"),
  ("Door Creek Park", "door-creek", 43.09739, -89.25398, "7035 Littlemore Dr", 8, 0, 8, None),
  ("Reindahl (Amund) Park", "reindahl", 43.12573, -89.31704, "1818 Portage Rd", 8, 0, 4, None),
  ("Brittingham Park", "brittingham", 43.06753, -89.38632, "388 S Bassett St", 4, 0, 4, None),
  ("Elver Park", "elver", 43.03814, -89.50148, "1250 McKenna Blvd", 3, 0, 3, None),
  ("Odana Hills East Park", "odana-hills-east-park", 43.04865, -89.45476, "4627 Odana Rd", 3, 0, 0, "Tennis only"),
  ("Warner Park", "warner", 43.12797, -89.36888, "2930 N Sherman Ave", 3, 0, 3, "The city's tennis list leaves these out, but its Warner Park page mentions the tennis courts, and we saw three with nets in spring 2026. The surface looked worn"),
  ("Bordner Park", "bordner-park", 43.07198, -89.47887, "5610 Elder Pl", 2, 0, 2, None),
  ("Heritage Heights Park", "heritage-heights", 43.08852, -89.29464, "701 Meadowlark Dr", 2, 0, 2, None),
  ("Huegel Park", "huegel-park", 43.02517, -89.48432, "5902 Williamsburg Way", 2, 0, 2, None),
  ("Kennedy Park", "kennedy", 43.09394, -89.29461, "5202 Retana Dr", 2, 0, 2, None),
  ("Norman Clayton Park", "norman-clayton-park", 43.04332, -89.49179, "6401 Shoreham Dr", 2, 0, 2, None),
  ("Northland Manor Park", "northland-manor-park", 43.14662, -89.38230, "902 Northland Dr", 2, 0, 2, None),
  ("Olbrich Park", "olbrich", 43.08866, -89.32933, "3527 Atwood Ave", 2, 0, 2, "Shared with pickleball: the city says 4 pickleball courts with portable nets use the same space"),
  ("Reynolds Park", "reynolds-park", 43.08267, -89.37640, "810 E Mifflin St", 2, 0, 2, None),
  ("Richmond Hill Park", "richmond-hill-park", 43.07901, -89.27299, "6117 Cottontail Trl", 2, 0, 2, "The surface looked worn in spring 2026"),
  ("Walnut Grove Park", "walnut-grove", 43.07002, -89.51074, "202 N Westfield Rd", 2, 0, 2, None),
  ("Waunona Park", "waunona-park", 43.04793, -89.35237, "5323 Raywood Rd", 2, 0, 2, None),
  ("Westhaven Trails Park", "westhaven-trails-park", 43.01935, -89.50962, "3020 Cimarron Trl", 2, 0, 2, None),
  ("Westmorland Park", "westmorland", 43.05523, -89.44509, "4114 Tokay Blvd", 2, 0, 2, None),
  ("Wexford Park", "wexford", 43.08212, -89.50796, "1201 N Westfield Rd", 2, 0, 2, None),
  ("Nakoma Park", "nakoma-park", 43.04736, -89.44027, "3801 Cherokee Dr", 1, 0, 1, "The surface looked worn in spring 2026"),
]
NOT_BOOKABLE = {"Nakoma Park", "Warner Park"}
parks = []
for name, page, lat, lon, address, courts, lit, pickle, note in ROWS:
    ahead = 0 if name in NOT_BOOKABLE else courts - 1
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
         "reserve": ahead, "walkon": courts - ahead, "url": PARKS + page}
    if pickle: r["pickleball"] = pickle
    if name in WALL: r["backboard"] = True
    if name in TILE: r["surface"] = "Sport court tile"
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Madison", "state": "WI", "checked": "2026-12-27", "parks_word": "city parks", "indoor_miles": 11,
  "words": {
    "title": "Public tennis courts in Madison, WI: map, lights, reservations",
    "desc": "{courts} public tennis courts at {parks} city parks in Madison, Wisconsin: where they are, which have lights, how to reserve one for $6 an hour, and indoor tennis nearby. Checked {date}.",
    "sub": "Walk on when a court isn't reserved, or book one online for $6 an hour.",
    "lit_head": "Courts with lights",
    "day_head": "Daylight courts",
    "indoor": "Nielsen rents indoor courts to anyone. John Powless is mainly for members, but takes others in its drills and classes.",
    "indoor_head": "Indoor tennis nearby"},
  "book": {"url": BOOK, "text": "Reserve a court", "phone": "608-266-4711", "more": [["City tennis page", TENNIS], ["Reservation rules", RESERVE], ["Pickleball courts", PICKLE]]},
  "rules": [
    ["Walk on", "Courts are first come, first served when nobody has reserved them. Court 1 at each park isn't on the city's online booking list, so that one stays walk-on. Nakoma and Warner have no courts on the list."],
    ["Reserve", "Booking online costs $6 an hour per court, paid in full when you book. Leagues and lessons have to reserve. Booking for the public opens on the third Monday in February each year."],
    ["Change or cancel", "Ask at least 11 days ahead to get part of your money back: 75% from 28 days out, 50% from 11 to 27 days. After that there's no refund, unless there's a weather warning or the courts are unsafe that day. For those, write to the city within 3 business days."],
    ["Lights", "The city lists lights at Tenney (3 courts) and on 3 of the 6 at Rennebohm. For a reservation that runs past sunset the lights are required, and the city charges for them."],
    ["Hours", "All these parks are open 4 AM to 10 PM."],
    ["Closed", "The six courts at Vilas Park are closed. The city says they're beyond repair, and that money to replace them is several years away."],
    ["Pickleball", "Most of these courts have pickleball lines too. Garner Park (6 courts) and Warner Park (8 courts) have courts only for pickleball. From spring 2027 the city plans portable pickleball nets at Elver, Reindahl and Walnut Grove, as at Olbrich now."]],
  "sources": [["Tennis page", TENNIS], ["Pickleball page", PICKLE], ["Reservation rules", RESERVE], ["Court booking list", BOOK], ["Rennebohm Park", PARKS + "rennebohm"], ["Warner Park", PARKS + "warner"], ["Vilas Park project", "https://www.cityofmadison.com/parks/projects/vilas-park-improvements"]],
  "source_note": "We checked the courts on Dane County aerial photos from March and April 2026, so a court changed since then may differ.",
  "sources_differ": [
    "Warner Park: not on the city's tennis list, but the park's own page gives shelter directions by its tennis courts, and the 2026 photos show 3 full courts with nets.",
    "The tennis page says 'nearly 100 tennis courts'. Its list adds up to 76, plus the 6 closed at Vilas.",
    "Rennebohm: the tennis page doesn't mention lights, the park page says three of the six are lit. The photo shows poles round the west three."],
  "labels": [["Lake Mendota", 43.1146, -89.4160], ["Airport", 43.1421, -89.3377], ["Middleton", 43.0963, -89.5120], ["Monona", 43.0622, -89.3340], ["Fitchburg", 43.0021, -89.4238]],
  "parks": parks, "schools": [],
  "left_off": {
    "Vilas Park": "Six courts closed by the city; no nets on the 2026 photos.",
    "Elvehjem Park": "A skate park now stands on the two old courts.",
    "Penn Park": "A small fenced soccer pitch, not tennis.",
    "Garner Park": "Pickleball only."}}

courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
got = (courts, len(parks), lit, sum(r["lit"] for r in parks), sum(r["reserve"] for r in parks))
assert got == (79, 24, 2, 6, 53), got
(HERE / "wi-madison.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
