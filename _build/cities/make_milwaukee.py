"""Milwaukee, WI: writes wi-milwaukee.json for build_city_pages.py.

Area: the 18 Milwaukee County parks with tennis courts, 10 in the city and 8 in the suburbs around it.
Court counts, lights, booking and hours: Milwaukee County Parks' tennis page and its sports page. Addresses: the county's
park list and its help article about tennis (June 2025). Towns: the Census Bureau's map, looked up at each pin.
Courts were counted, and nets and light poles looked for, by eye on the county's air photos from spring 2026
(March 28 to April 20). All read Dec 27, 2026.
Left out: the city's playfields (run by Milwaukee Recreation), school courts and private clubs.
Run: python3 -I _build/cities/make_milwaukee.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
TENNIS = "https://county.milwaukee.gov/EN/Parks/Experience/Sports/Tennis"
SPORTS = "https://county.milwaukee.gov/EN/Parks/Experience/Sports-Rec"
PICKLE = "https://county.milwaukee.gov/EN/Parks/Experience/Sports/Pickleball"
HELP = "https://mkecoparks.helpscoutdocs.com/article/258-where-can-i-play-tennis-in-the-parks"
BOOK = "https://wimilwaukeectyweb.myvscloud.com/webtrac/web/search.html?display=detail&module=FR&sort=Facility&Type=TennisCourt"

# name, lat, lon, address, town, courts, courts with lights, by reservation only, backboard, note
ROWS = [
  ("McKinley Park", 43.05396, -87.88551, "1750 N Lincoln Memorial Dr", None, 6, 6, False, True, None),
  ("Lake Park", 43.07245, -87.87053, "3233 E Kenwood Blvd", None, 5, 5, False, True, None),
  ("Kosciuszko Park", 43.00610, -87.92248, "712 W Becher St", None, 5, 5, False, False, "Lights only with a reservation"),
  ("Humboldt Park", 42.99191, -87.90000, "3000 S Howell Ave", None, 4, 4, False, False, "One court has patches in its surface"),
  ("Dineen Park", 43.08462, -87.99815, "6901 W Vienna Ave", None, 5, 2, True, False, "The county lists 4 lighted courts. We count 5, with light poles only around the north pair"),
  ("Sheridan Park", 42.95686, -87.84970, "4800 S Lake Dr", "Cudahy", 2, 2, False, False, None),
  ("Jackson Park", 42.99714, -87.96156, "3500 W Forest Home Ave", None, 1, 1, False, False, "Lights only with a reservation. Pickleball courts next to it"),
  ("Sherman Park", 43.07473, -87.96503, "3001 N 41st St", None, 6, 0, True, False, "Light poles stand by the north four, but the county now lists all 6 as daylight courts"),
  ("Grant Park", 42.91907, -87.85047, None, "South Milwaukee", 6, 0, False, False, "Courts are off S Lake Dr near Pine St"),
  ("Zablocki Park", 42.97324, -87.96098, "3717 W Howard Ave", "Greenfield", 5, 0, False, False, None),
  ("Madison Park", 43.10196, -88.03340, "9800 W Glendale Ave", "Wauwatosa", 4, 0, False, False, "Paint was very worn in spring 2026"),
  ("Greene Park", 42.96820, -87.86616, "4235 S Lipton Ave", "St. Francis", 3, 0, False, False, None),
  ("LaFollette Park", 43.01991, -88.02900, "9418 W Washington St", "West Allis", 3, 0, False, False, "Paint was worn in spring 2026"),
  ("Noyes Park", 43.14706, -88.01243, "8235 W Good Hope Rd", None, 3, 0, False, False, "Very worn, with moss at the edges, in spring 2026"),
  ("Rainbow Park", 43.02323, -88.05952, "700 S 119th St", "West Allis", 3, 0, False, True, None),
  ("Wilson Recreation Center", 42.97156, -87.94426, "4001 S 20th St", None, 2, 0, False, True, None),
  ("Hales Corners Park", 42.93887, -88.05950, "5765 S New Berlin Rd", "Hales Corners", 1, 0, False, False, None),
  ("Kern Park", 43.08239, -87.89374, "3614 N Humboldt Blvd", None, 1, 0, False, False, None),
]
parks = []
for name, lat, lon, address, town, courts, lit, only, wall, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": courts if only else 0, "walkon": 0}
    if town: r["town"] = town
    if wall: r["backboard"] = True
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Milwaukee", "state": "WI", "gov": "Milwaukee County", "checked": "2026-12-27", "parks_word": "county parks", "indoor_miles": 16,
  "words": {
    "title": "Public tennis courts in Milwaukee, WI: map, lights, reservations",
    "desc": "{courts} public tennis courts at {parks} county parks in and around Milwaukee, Wisconsin: where they are, which have lights, how to reserve, and indoor courts nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} county parks in Milwaukee and the suburbs around it.",
    "sub": "Courts are free when nobody has reserved them, except at Dineen and Sherman, which are by reservation only. Reserving costs a fee.",
    "lit_head": "Courts with lights",
    "day_head": "Daylight courts",
    "indoor": "Paley Tennis Center rents courts to non-members. At the Elite clubs you can play as a member's guest.",
    "indoor_head": "Indoor clubs nearby"},
  "book": {"url": BOOK, "text": "Reserve a county court", "phone": "414-257-8030", "more": [["County tennis page", TENNIS], ["Milwaukee Recreation", "https://www.milwaukeerecreation.net/"]]},
  "rules": [
    ["Walk on", "The county says you may use a court at no cost if it isn't reserved. Dineen and Sherman are by reservation only."],
    ["Reserve", "Book online for a fee. The county's tennis page doesn't say how much it is. For questions, call its Organized Sports Office at 414-257-8030."],
    ["Season", "Reservations run from April 1 to November 1, weather permitting. The county says courts stay open as long as the weather allows before winter, and reopen in spring."],
    ["Hours and lights", "Seven parks are lit for night play. At Jackson and Kosciuszko the lights need a reservation. The county lists court hours as dawn to dusk and gives no closing time for the lit courts."],
    ["Pickleball", "The county lists pickleball courts at Jackson, Froemming and West Milwaukee parks."],
    ["City playfields", "Milwaukee's playfields have tennis courts too, including Wick, Vincent, Juneau, Lincoln and Sijan. Milwaukee Recreation runs them, and they aren't in our count."]],
  "source_from": "the county", "runs": "The county",
  "sources": [["Tennis page", TENNIS], ["Sports page", SPORTS], ["Pickleball page", PICKLE], ["Court addresses (June 2025)", HELP]],
  "source_note": "We checked the courts on the county's aerial photos from spring 2026, so a court changed since then may differ.",
  "sources_differ": [
    "Dineen: the county lists 4 lighted courts; the spring 2026 photo shows 5, with light poles only around the north pair. Counted as 5 with 2 lit, with a note.",
    "Sherman and Noyes: the county's June 2025 help article lists 4 and 3 lighted courts; its current tennis page lists only daylight courts. The current page is used.",
    "Jackson: 3 painted courts on the photo, two of them now with pickleball courts. The county lists 1 for tennis.",
    "Sherman and Kosciuszko: the county's two lists give different street addresses. The one closer to the courts is used."],
  "labels": [["Downtown", 43.0341, -87.9173], ["Bay View", 42.9959, -87.8968], ["Airport", 42.9465, -87.8973], ["Wauwatosa", 43.0494, -88.0079], ["West Allis", 43.0167, -88.0070], ["Oak Creek", 42.8987, -87.9178], ["Glendale", 43.1250, -87.9286], ["Franklin", 42.8886, -88.0384]],
  "parks": parks, "schools": [],
  "left_off": {
    "McGovern Park": "One worn court on the photo. In the county's 2025 help article, not on its current tennis page.",
    "Brown Deer Park": "Not on the county's list; the old court pads are a storage yard on the spring 2026 photo.",
    "McCarty Park": "Not on the county's tennis list; worn courts with mixed lines on the photo.",
    "West Milwaukee Park": "The county lists it for pickleball only.",
    "City playfields": "Run by Milwaukee Recreation. Named in the rules, not counted."}}

courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit, sum(r["lit"] for r in parks)) == (65, 18, 7, 25), (courts, len(parks), lit, sum(r["lit"] for r in parks))
(HERE / "wi-milwaukee.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
