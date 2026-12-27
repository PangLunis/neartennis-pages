"""Houston Parks and Recreation courts -> _build/cities/tx-houston.json, which build_city_pages.py reads.
Parks, addresses, lights and practice walls: the city's list of neighborhood tennis courts (May 5, 2026), with its park inventory (Oct 3, 2025) where the two disagree and the inventory's address is nearer the courts.
Shared pickleball courts: the city's pickleball page. Prices: the city's fee schedule site; 90 minutes and per court: its rules (section 121.5(c)) and a 2016 council paper. Closed parks: the notices on the parks department's homepage.
Courts were counted by eye on the newest aerial photos (September 2025 to January 2026, by place). Pins are ours. All read Dec 26, 2026.
The outline leaves out the thin strips along highways and the far ends of the city that have no courts.
Run: python3 -I _build/cities/make_houston.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SITE = "https://www.houstontx.gov"
TENNIS = SITE + "/parks/tennis.html"
LIST = SITE + "/sites/default/files/parks/2026/tenniscenters.pdf"
INVENTORY = SITE + "/sites/default/files/migrated/parks/pdfs/HPARDInventory.pdf"
PICKLE = SITE + "/parks/pickleballcourts.html"
FEES = "https://cohweb.houstontx.gov/FIN_FeeSchedule/default.aspx"
RULES = SITE + "/parks/parkrules.html"
HOME = SITE + "/parks/"
FORD = "https://houstonparksboard.org/macgregor-park/"
MEMORIAL = "https://anc.apm.activecommunities.com/houstonparks/home?onlineSiteId=10&from_original_cui=true"
LECLEAR = "https://anc.apm.activecommunities.com/houstonparks/home?onlineSiteId=11&from_original_cui=true"
CENTERS, CENTRAL, NORTH, EAST, SW, WEST = "City tennis centers", "Central", "North", "East and southeast", "South and southwest", "West"
WORN = "Surface or lines looked worn"
Y, N, U = True, False, None      # lights: the city's list says yes, says no, or doesn't have the park
W, P = "wall", "pickleball"      # practice wall on the city's list; two pickleball courts share the tennis courts

# name, lat, lon, address, courts, lights, extras, note
ROWS = {CENTERS: [
  ("Memorial Park Tennis Center", 29.776326, -95.435186, "1500 Memorial Loop", 18, Y, (W,), "Reserve or walk on. $4 to $6 for 90 minutes"),
  ("Lee LeClear Tennis Center", 29.679021, -95.529295, "9506 S Gessner", 26, Y, (W,), "In Braeburn Glen Park. Reserve or walk on. $4 to $6 for 90 minutes"),
], CENTRAL: [
  ("Cherryhurst Park", 29.74442, -95.39839, "1700 Missouri", 1, Y, (W,), None),
  ("Cleveland Park", 29.76355, -95.40360, "4100 Memorial", 2, N, (P,), None),
  ("Emancipation Park", 29.73624, -95.36449, "3018 Emancipation", 1, Y, (W,), None),
  ("Fleming Park", 29.72228, -95.40644, "1901 Sunset", 2, N, (P,), None),
  ("Halbert Park", 29.80661, -95.39589, "200 East 23rd", 1, Y, (P,), None),
  ("Jaycee Park", 29.79477, -95.43646, "1300 Seamist", 2, N, (W,), "2 pickleball courts beside them"),
  ("Metropolitan Multi-Service Center", 29.75223, -95.40099, "1475 W Gray", 2, U, (P,), None),
  ("Milroy Park", 29.79312, -95.39992, "1205 Yale", 1, Y, (), WORN),
  ("Montie Beach Park", 29.79939, -95.37837, "915 Northwood", 2, Y, (P,), None),
  ("Moody Park", 29.79346, -95.36547, "3725 Fulton", 2, U, (), None),
  ("Proctor Plaza Park", 29.79331, -95.38128, "803 W Temple", 1, Y, (P,), None),
  ("River Oaks Park", 29.74180, -95.43582, "3600 Locke Lane", 4, N, (), "Also called Pumpkin Park"),
  ("Settegast Park", 29.75231, -95.34329, "3001 Garrow", 1, Y, (), None),
  ("Spotts Park", 29.76611, -95.39488, "401 S Heights", 2, Y, (), None),
  ("Woodland Park", 29.78302, -95.37161, "212 Parkview", 1, Y, (), None),
  ("Wright-Bembry Park", 29.80607, -95.41391, "850 W 23rd", 1, U, (), WORN),
], NORTH: [
  ("Cole Creek Park", 29.85604, -95.49887, "7200 Drowsy Pine", 2, N, (), None),
  ("Dodson Lake Park", 29.84194, -95.33150, "9010 Dodson", 2, Y, (W,), WORN),
  ("Graham Park", 29.81801, -95.40952, "540 West 34th", 1, Y, (), None),
  ("Highland Park", 29.85475, -95.45680, "3316 DeSoto", 2, Y, (W, P), None),
  ("Hutcheson Park", 29.80856, -95.31554, "5400 Lockwood", 1, Y, (), None),
  ("Independence Heights Park", 29.81878, -95.39100, "601 East 35th", 1, Y, (), None),
  ("Keith-Wiess Park", 29.88947, -95.35115, "12300 Aldine-Westfield", 4, Y, (), WORN),
  ("Lincoln Park", 29.88010, -95.42403, "979 Grenshaw", 1, Y, (P,), None),
  ("Mangum Manor Park", 29.82612, -95.46910, "5235 Saxon", 1, N, (W,), WORN),
  ("Melrose Park", 29.87701, -95.37228, "12250 Melrose Park", 4, Y, (), WORN),
  ("Oak Forest Park", 29.82096, -95.43681, "1403 Du Barry", 2, Y, (), None),
  ("R.L. and Cora Johnson Park", 29.84875, -95.53928, "9801 Tanner", 2, Y, (P,), "Carverdale Park on the city's tennis list"),
  ("Scenic Woods Park", 29.86352, -95.29417, "7449 Lakewood", 2, Y, (), None),
  ("Tidwell Park", 29.85258, -95.30539, "9720 Spaulding", 2, Y, (), None),
  ("Winzer Park", 29.86649, -95.44526, "7300 Carver", 2, Y, (), None),
], EAST: [
  ("Beverly Hills Park", 29.61582, -95.23637, "10201 Kingspoint", 1, N, (), WORN),
  ("Charlton Park", 29.68693, -95.27279, "8200 Park Place", 2, N, (), None),
  ("Clinton Park", 29.74431, -95.26296, "200 Mississippi", 2, Y, (), None),
  ("Crestmont Park", 29.63587, -95.34611, "5100 Selinsky", 2, Y, (W,), WORN),
  ("Dow Park", 29.66508, -95.27277, "7942 Rockhill", 1, Y, (W, P), None),
  ("Finnigan Park", 29.76923, -95.32028, "4900 Providence", 2, Y, (), None),
  ("Greenwood Park", 29.78476, -95.19539, "602 Beresford", 2, Y, (), None),
  ("Grimes Park", 29.65803, -95.34622, "5150 Reed", 2, Y, (), None),
  ("Hartman Park", 29.72156, -95.26187, "9311 E Avenue P", 2, Y, (), WORN),
  ("Law Park", 29.66080, -95.32093, "6020 Vassar", 2, Y, (W,), None),
  ("Mason Park", 29.72715, -95.29572, "541 S 75th", 2, Y, (), None),
  ("Meadowcreek Village Park", 29.68106, -95.24195, "5333 Berry Creek", 2, Y, (), WORN),
  ("Sagemont Park", 29.59918, -95.21728, "11507 Hughes", 2, Y, (), None),
  ("Walter Jones Park", 29.60617, -95.27778, "8000 Coastway", 2, N, (), WORN),
  ("Wilson Memorial Park", 29.64073, -95.22001, "100 Gilpin", 2, Y, (), None),
], SW: [
  ("Alief Community Park", 29.70110, -95.58912, "11903 Bellaire", 4, Y, (W, P), None),
  ("Bonham Park", 29.68754, -95.52137, "8401 Braes Acres", 2, Y, (W,), None),
  ("Gail Reeves Park", 29.68267, -95.48783, "8800 Mullins", 2, N, (W,), WORN),
  ("Karl Young Park", 29.69374, -95.44142, "7800 Stella Link", 1, N, (P,), None),
  ("Linkwood Park", 29.68709, -95.43329, "3699 Norris", 2, Y, (W,), WORN),
  ("Meyerland Park", 29.68227, -95.47100, "5151 Jason", 2, Y, (), WORN),
  ("Sharpstown Park", 29.70565, -95.52865, "8200 Bellaire", 1, Y, (), None),
  ("Sunnyside Park", 29.66874, -95.37305, "3502 Bellfort", 2, Y, (), None),
  ("Westbury Park", 29.66562, -95.48458, "5635 Willowbend", 2, Y, (), None),
  ("Westwood Park", 29.67705, -95.44174, "4045 Lemac", 2, Y, (), None),
  ("Willow Park", 29.66805, -95.45460, "10425 Cliffwood", 2, Y, (W, P), None),
  ("Windsor Village Park", 29.61773, -95.47261, "14441 Croquet", 2, Y, (P,), None),
  ("Zollie Scales Park", 29.689795, -95.373642, "3501 Corder", 1, Y, (), None),
], WEST: [
  ("Bendwood Park", 29.77734, -95.55608, "12700 Kimberley", 2, Y, (W,), None),
  ("Briarmeadow Park", 29.73004, -95.50453, "7703 Richmond", 2, Y, (P,), None),
  ("Grady Park", 29.74877, -95.47038, "1700 Yorktown", 1, Y, (), None),
  ("Nottingham Park", 29.77598, -95.59492, "14205 Kimberley", 2, Y, (W,), None),
  ("Schwartz Park", 29.81404, -95.49439, "8203 Vogue", 2, Y, (), WORN),
  ("Tanglewood Park", 29.76177, -95.47997, "5801 Woodway", 2, Y, (), None),
]}
OFF = {"Homer Ford Tennis Center": "closed since Aug 17, 2026 while MacGregor Park is rebuilt (16 courts)", "Anderson Park": "closed Nov 16, 2026 until further notice (2 courts)",
  "Herman Brown Park": "out of service since Mar 25, 2026; no court seen", "Cloverland Park": "mini soccer pitches now; new lighted tennis courts are planned", "Freeway Manor Park": "mini soccer pitch now",
  "Townwood Park": "mini soccer and basketball now", "Chimney Rock Park": "bare slab", "Haviland Park": "bare slab", "Jasper Smokey Park": "bare slab", "Northline Park": "broken slab",
  "Lee Hager Park": "repainted pad without tennis lines or a net", "Nieto Park": "no court seen", "J. Robinson Sr. Park": "no court seen", "Williams Park": "slabs with ramps and a shelter"}

parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lights, extras, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0}
        if lights: r["lights"] = True
        if W in extras: r["backboard"] = True
        bits = [note] if note else []
        if P in extras: bits.insert(0, "Shared with 2 pickleball courts")
        if bits: r["note"] = ". ".join(bits)
        if name.startswith("Memorial Park Tennis"): r["phone"], r["book"] = "832-977-1745", MEMORIAL
        if name.startswith("Lee LeClear"): r["phone"], r["book"] = "346-898-5172", LECLEAR
        parks.append(r)

city = {"city": "Houston", "state": "TX", "gov": "the City of Houston", "checked": "2026-12-26", "parks_word": "city parks", "indoor_miles": 14,
  "groups": list(ROWS), "locality": {a: "Houston" for a in ROWS},
  "words": {"title": "Public tennis courts in Houston: map, lights, how to reserve",
    "desc": "{courts} public tennis courts at {parks} city parks and tennis centers in Houston, TX: where they are, which have lights and how to reserve one. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and tennis centers.", "sub": "Two city tennis centers take reservations, from $4 for 90 minutes.",
    "indoor": "The closest indoor courts we know of that non-members can play on. One rents courts to anyone by the hour. The other is a club that welcomes drop-ins, so call it first.", "indoor_head": "Indoor tennis centers nearby"},
  "book": {"url": MEMORIAL, "text": "Reserve at Memorial Park", "phone": "832-977-1745", "more": [["Reserve at Lee LeClear", LECLEAR], ["City tennis page", TENNIS]]},
  "rules": [
    ["Reserving", "You can reserve a court online at Memorial Park and Lee LeClear. The city's fee list says $4 a court for 90 minutes, $6 at busier times, and $2 for juniors."],
    ["Walking on", "At the two centers, walking on costs $3.50 a court for 90 minutes, or $5.50 at busier times. The city's tennis pages don't list a fee or a way to reserve for the neighborhood courts."],
    ["Hours", "City parks are open from dawn to dusk unless a sign says otherwise. Call the tennis centers for their hours."],
    ["Lights", "Parks marked with lights are the ones the city's own list says have them. We haven't checked that they all work."],
    ["Closed now", "Homer Ford Tennis Center closed in August 2026 while MacGregor Park is rebuilt. Anderson Park has been closed since November. Their courts aren't counted here."],
    ["Worn courts", "The list says so where the surface or lines looked bad on aerial photos taken between September 2025 and January 2026."]],
  "sources": [["The city's tennis page", TENNIS], ["its list of neighborhood courts", LIST], ["its park inventory", INVENTORY], ["its pickleball page", PICKLE], ["its fee schedule", FEES], ["its park rules", RULES], ["its closure notices", HOME], ["the Houston Parks Board on MacGregor Park", FORD]],
  "source_from": "the city and the Houston Parks Board",
  "source_note": "Some courts on the city's list are gone or have become something else, so we counted what is there now on aerial photos taken between September 2025 and January 2026.",
  "labels": [["Downtown", 29.7580, -95.3650], ["Montrose", 29.7440, -95.3930], ["The Heights", 29.7990, -95.4000], ["Galleria", 29.7390, -95.4640], ["Meyerland", 29.6870, -95.4680], ["Alief", 29.7060, -95.5960], ["Memorial", 29.7700, -95.5700], ["Spring Branch", 29.8020, -95.5100], ["Acres Homes", 29.8650, -95.4350], ["Hobby Airport", 29.6460, -95.2770], ["East End", 29.7380, -95.3100], ["Clear Lake", 29.5800, -95.1200]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); names = {r["name"].split(",")[0] for r in parks}
assert (courts, len(names), len(parks)) == (163, 67, 67), (courts, len(names), len(parks))
(HERE / "tx-houston.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(names), "parks", len(parks), "rows", courts, "courts", sum(1 for r in parks if r["lit"]), "parks with lights", sum(r["lit"] for r in parks), "lit", {a: sum(x[4] for x in v) for a, v in ROWS.items()})
