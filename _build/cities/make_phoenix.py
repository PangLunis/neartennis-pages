"""City of Phoenix Parks and Recreation courts -> _build/cities/az-phoenix.json, which build_city_pages.py reads.
Parks and court places: the City of Phoenix open data layer "Tennis and pickleball courts" (CC BY). Addresses, phones, hours: the city's page for each park.
Lights: the city's older A-Z park pages (2023), its news page about Pierce Park (August 2026) and the Phoenix Tennis Center's own site.
Tennis center prices, hours and booking rules: phxtenniscenter.com. Pickleball: the city's fall 2026 flyer.
Courts were counted by eye on aerial photos from October 2025 to May 2026; Pierce Park, rebuilt since, from the city's news page. Mountain View: 6 counted before its 2026 renovation; the city's bond committee (Oct 3, 2022) was told the six tennis courts would be renovated and not converted. Pins are ours. All read Dec 26, 2026.
Other cities' courts, school courts and private courts inside the outline are left out.
Run: python3 -I _build/cities/make_phoenix.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
DEPT = "https://www.phoenix.gov/administration/departments/parks/activities-facilities"
PARK, COMPLEX = DEPT + "/city-parks/", DEPT + "/sports-complexes/"
TENNIS, PTC = COMPLEX + "tennis-pickleball.html", "https://phxtenniscenter.com"
PIERCE = "https://www.phoenix.gov/newsroom/parks-news/celebrating-the-ribbon-cutting-of-pierce-park-sports-courts-.html"
FLYER = "https://www.phoenix.gov/content/dam/phoenix/parkssite/documents/pickleball/2026/2026%20Fall%20Pickleball%20Flyer.pdf"
CENTRAL, NORTH, WEST, SOUTH = "Central and east", "North Phoenix", "West Phoenix", "South Phoenix and Ahwatukee"
Y, U = True, None      # lights: the city or the tennis center says yes, or doesn't say

# name, lat, lon, address, courts, lights, courts with pickleball lines, note, page, phone, booking link
ROWS = {CENTRAL: [
  ("Phoenix Tennis Center", 33.53062, -112.10505, "6330 N 21st Ave", 25, Y, 0, "At Washington Park. $8 an hour for singles, $16 for doubles, plus $4 for lights. Free hitting wall", PTC + "/", "602-249-3712", PTC + "/courts"),
  ("Coronado Park", 33.46900, -112.05598, "1717 N 12th St", 2, Y, 0, None, PARK + "coronado-park.html"),
  ("Encanto Park", 33.47269, -112.09088, "2121 N 15th Ave", 8, Y, 0, "3 pickleball courts beside them", COMPLEX + "encanto-sports-complex.html", "602-261-8443"),
  ("G.R. Herberger Park", 33.49115, -111.95660, "5802 E Indian School Rd", 2, Y, 0, "4 pickleball courts beside them", PARK + "gr-herberger-park.html"),
  ("Granada Park", 33.53149, -112.03505, "6505 N 20th St", 4, Y, 0, None, PARK + "granada-park.html"),
  ("Madison Park", 33.49872, -112.05142, "1440 E Glenrosa Ave", 2, Y, 0, "Surface looked worn in May 2026", PARK + "madison-park.html"),
  ("Pierce Park", 33.46981, -111.98388, "2150 N 46th St", 2, Y, 0, "New courts, opened August 2026. 6 pickleball courts too", PARK + "pierce-park.html"),
], NORTH: [
  ("Deem Hills Park", 33.72777, -112.16770, "5050 W Andrea Ln", 1, Y, 0, "2 pickleball courts beside it", PARK + "deem-hills-park.html"),
  ("Deer Valley Park", 33.66364, -112.10249, "19602 N 19th Ave", 2, Y, 0, "6 pickleball courts beside them", PARK + "deer-valley-park.html"),
  ("Dynamite Park", 33.74239, -111.98228, "4550 E Dynamite Blvd", 2, Y, 0, None, PARK + "dynamite-park.html"),
  ("Lookout Mountain Park", 33.61788, -112.04323, "14441 N 18th St", 2, Y, 0, None, PARK + "lookout-mountain-park.html"),
  ("Moon Valley Park", 33.62653, -112.08113, "502 W Coral Gables Dr", 2, Y, 0, None, PARK + "moon-valley-park.html"),
  ("Mountain View Community Center Park", 33.64829, -112.05881, "1104 E Grovers Ave", 6, U, 0, "Renovated in 2026, with pickleball courts added. We counted these 6 before the work, and the city planned to keep them all", PARK + "mountain-view-community-center-park.html"),
  ("Roadrunner Park", 33.59753, -112.00804, "3502 E Cactus Rd", 4, Y, 0, "4 pickleball courts beside them", PARK + "roadrunner-park.html"),
  ("Rose Mofford Sports Complex", 33.57645, -112.11044, "9833 N 25th Ave", 8, U, 0, "3 pickleball courts beside them. The city says to call for hours", COMPLEX + "rose-mofford-sports-complex.html", "602-261-8011"),
  ("Sandpiper Park", 33.61565, -111.94006, "6530 E Hearn Rd", 2, Y, 0, "4 pickleball courts beside them", PARK + "sandpiper-park.html"),
], WEST: [
  ("Cielito Park", 33.50309, -112.13253, "3402 W Campbell Ave", 2, Y, 0, None, PARK + "cielito-park.html"),
  ("Desert West Park", 33.47620, -112.20213, "6501 W Encanto Blvd", 1, Y, 0, None, PARK + "desert-west-park.html"),
  ("La Pradera Park", 33.53669, -112.14357, "6830 N 39th Ave", 1, Y, 0, "2 pickleball courts beside it", PARK + "la-pradera-park.html"),
  ("Mariposa Park", 33.54838, -112.12815, "3203 W Morten Ave", 4, Y, 0, None, PARK + "mariposa-park.html"),
], SOUTH: [
  ("Aguila Park", 33.37395, -112.14408, "7858 S 35th Ave", 8, U, 0, "Cesar Chavez Park on the city's older pages", PARK + "aguila-park.html"),
  ("Desert Foothills Park", 33.30609, -112.06020, "1010 E Marketplace SE", 2, Y, 2, None, PARK + "desert-foothills-park.html", "602-534-2562"),
  ("El Reposo Park", 33.39059, -112.06708, "502 E Alta Vista Rd", 3, Y, 0, "Surface looked badly worn in May 2026, with a net on only one court", PARK + "el-reposo-park.html"),
  ("Esteban Park", 33.39821, -112.01055, "3345 E Roeser Rd", 2, Y, 0, None, PARK + "esteban-park.html"),
  ("Harmon Park", 33.43461, -112.07910, "1425 S 5th Ave", 1, Y, 0, None, PARK + "harmon-park.html"),
  ("Highline Park", 33.37116, -112.05632, "1346 E South Mountain Ave", 1, Y, 0, "Circle K Park on the city's older pages", PARK + "highline-park.html"),
  ("Nevitt Park", 33.38645, -111.98395, "6815 S 44th Way", 1, Y, 0, "2 pickleball courts beside it", PARK + "nevitt-park.html"),
  ("Pecos Park", 33.29269, -111.97946, "17010 S 48th St", 2, U, 0, "16 pickleball courts beside them", PARK + "pecos-park.html"),
  ("Sun Ray Park", 33.31989, -111.99661, "4059 E Ray Rd", 2, Y, 0, None, PARK + "sun-ray-park.html"),
  ("Western Star Park", 33.35320, -111.98664, "4425 E Western Star Blvd", 2, Y, 0, None, PARK + "western-star-park.html"),
]}
OFF = {"Perry Park": "the tennis court became a skate plaza; the court with lines is for volleyball", "Farmland Park, Harvest Park, Solano Park, Paseo Highlands Park, Telephone Pioneers of America Park": "pickleball courts only",
  "Eastlake Park, Hermoso Park, Nueve Park, Playa Margarita Park, Starlight Park": "tennis on the city's older pages, no tennis court on the newest photo", "Club West, Aviano and Ranch Circle parks": "not city parks"}

parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lights, pickle, note, page, *more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0, "url": page}
        if lights: r["lights"] = True
        if pickle: r["pickleball"] = pickle
        if note: r["note"] = note
        if more: r["phone"] = more[0]
        if len(more) > 1: r["book"] = more[1]
        parks.append(r)

city = {"city": "Phoenix", "state": "AZ", "gov": "the City of Phoenix", "checked": "2026-12-26", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {a: "Phoenix" for a in ROWS},
  "words": {"title": "Public tennis courts in Phoenix: map, lights, how to reserve",
    "desc": "{courts} public tennis courts at {parks} city parks in Phoenix, AZ: which you can reserve, what they cost, and which have lights. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks.", "sub": "The Phoenix Tennis Center has 25 you can reserve, from $8 an hour. The city says dozens of its parks have courts that can't be reserved."},
  "book": {"url": PTC + "/courts", "text": "Reserve at the tennis center", "phone": "602-249-3712", "more": [["City tennis page", TENNIS]]},
  "rules": [
    ["Reserving", "Phoenix Tennis Center courts can be reserved online or by phone up to 2 days ahead, for at least an hour. You can also walk in, but the center calls that risky at busy times. Cancel at least 24 hours ahead, or you get no refund unless it rains or the center has a problem."],
    ["Price", "At the tennis center a court is $8 an hour for singles and $16 for doubles. Lights add $4 an hour. A ball machine is $25 an hour."],
    ["Other parks", "The city says dozens of its parks have tennis and multi-use courts that can't be reserved. It also says several smaller tennis places have courts you can reserve, but doesn't name them. Encanto (602-261-8443) and Rose Mofford (602-261-8011) are city sports complexes, so call before you count on a court there."],
    ["Hours", "Many of these parks open at 5:30 am and close at 10 or 11 pm. The tennis center closes in the middle of the day: from September to May its weekday hours are 7:30 am to 12:30 pm and 3 to 9 pm. In summer it opens at 7 am, closes at noon and opens again from 5:30 to 9 pm, except Saturday evening."],
    ["Lights", "Parks marked with lights are the ones the city or the tennis center says have them. For most parks that comes from the city's older park pages, from 2023, and we haven't checked that they all work."],
    ["Not counted here", "Scottsdale, Tempe, Glendale, Chandler and other nearby cities have public courts of their own."]],
  "sources": [["The city's tennis page", TENNIS], ["the Phoenix Tennis Center", PTC + "/courts"], ["the city's news about Pierce Park", PIERCE], ["its fall 2026 pickleball flyer", FLYER], ["its October 2026 project report", "https://www.phoenix.gov/content/dam/phoenix/bondsite/documents/October-2026-GO-Bond-Status-Update-2.pdf"], ["its open data on courts", "https://maps.phoenix.gov/pub/rest/services/Public/ParksOpenData/MapServer/9"]],
  "source_note": "Each park's own page is linked above. Court locations come from City of Phoenix open data (CC BY). Some courts in that data are now pickleball or gone, so we counted what is there on aerial photos from October 2025 to May 2026. Pierce Park was rebuilt after that, so its count comes from the city. Mountain View was renovated after our photo too: the city's plan was to keep its 6 tennis courts.",
  "labels": [["Downtown", 33.4484, -112.0740], ["Sky Harbor", 33.4350, -112.0080], ["Maryvale", 33.5000, -112.1800], ["Laveen", 33.3650, -112.1700], ["Ahwatukee", 33.3300, -112.0150], ["Arcadia", 33.4950, -111.9850], ["Sunnyslope", 33.5670, -112.0700], ["Deer Valley", 33.6900, -112.1200], ["Desert Ridge", 33.6800, -111.9700]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); names = {r["name"].split(",")[0] for r in parks}
assert (courts, len(names), len(parks)) == (106, 30, 30), (courts, len(names), len(parks))
(HERE / "az-phoenix.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(names), "parks", courts, "courts", sum(1 for r in parks if r["lit"]), "parks with lights", sum(r["lit"] for r in parks), "lit", {a: sum(x[4] for x in v) for a, v in ROWS.items()})
