"""St. Louis public courts -> _build/cities/mo-st-louis.json, which build_city_pages.py reads.
Which parks have courts, lights and the no-reservation rule: the city's page for each court. Prices and dates of the tennis centers: each center's own page. The Hudlin courts and the Highlands' lights: Forest Park's map site, run by the park's nonprofit partner, Forest Park Forever.
Courts were counted by eye on aerial photos from March 2026, because many of the city's counts are from before courts were changed to pickleball. Pins are ours. All read Dec 27, 2026.
School, college, club and apartment courts, and courts outside the city limits, are left out.
Run: python3 -I _build/cities/make_stlouis.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
PARKS = "https://www.stlouis-mo.gov/government/departments/parks/parks/browse-parks/"
LIST = PARKS + "amenities.cfm?amenitySubtypeID=46"
FRANCIS = PARKS + "amenity.cfm?id=284"
MARQUETTE = "https://www.stlouis-mo.gov/government/departments/mayor/news/marquette-park-courts.cfm"
DAVIS, DAVIS_BOOK, DAVIS_FORM = "https://www.dwightdavistennis.com/about-us", "https://www.dwightdavistennis.com/reserve-a-court", "https://form.jotform.com/252517098370056"
HIGH, HIGH_MAP = "https://arcisgolf.com/clubs/highlands-golf-and-tennis-center/home", "https://www.forestparkmap.org/highlands-golf-tennis-center"
HUDLIN = "https://www.forestparkmap.org/richard-hudlin-playground-tennis-courts"
GROVE, GROVE_M = "https://www.towergrovepark.org/tennisandpickleball", "https://www.towergrovepark.org/tennis_membership"

POLES = "We saw light poles, but no park page says the courts are lighted"
# name, lat, lon, address, courts, courts with lights, city court page id, note
ROWS = [
  ("Benton Park", 38.59791, -90.22417, "S Jefferson Ave at Arsenal St", 2, 0, 212, POLES + ". 2 pickleball courts too"),
  ("Carondelet Park", 38.55900, -90.26273, None, 2, 2, 228, "By Loughborough Ave. 8 pickleball courts too"),
  ("Chambers Park", 38.64078, -90.22366, None, 2, 0, 173, "By N Compton Ave"),
  ("Compton Hill Reservoir Park", 38.61366, -90.23620, "S Grand Blvd at Russell Blvd", 2, 2, 277, "Park open 6 a.m. to 10 at night"),
  ("Dwight Davis Tennis Center", 38.64267, -90.28476, "5620 Grand Dr, Forest Park", 18, 18, None, "$12 an hour per court. Closed for the winter. 12 pickleball courts too"),
  ("Fairground Park", 38.66614, -90.22638, None, 6, 6, 128, "By Natural Bridge Ave. 6 pickleball courts too"),
  ("Francis Park", 38.58302, -90.30230, None, 6, 0, 284, "By Eichelberger St. Pickleball courts too"),
  ("Francis R. Slay Park", 38.60815, -90.31035, None, 1, 1, 287, "By Canterbury Ave"),
  ("Franz Park", 38.62205, -90.30261, "Prather Ave at Mitchell Ave", 2, 2, 292, None),
  ("Gregory J. Carter Park", 38.69928, -90.25733, None, 1, 0, 200, "By Lillian Ave"),
  ("Highlands Golf & Tennis Center", 38.63580, -90.27145, "5163 Clayton Ave, Forest Park", 13, 4, None, "Call for tennis prices"),
  ("Lindenwood Park", 38.59653, -90.30671, None, 2, 0, 466, "By Prather Ave"),
  ("Penrose Park", 38.68275, -90.24904, None, 3, 0, 370, "By Penrose St"),
  ("Richard Hudlin Tennis Courts", 38.63422, -90.26511, "Forest Park, near Barnes-Jewish Hospital", 4, 0, None, POLES),
  ("Sherman Park", 38.66500, -90.26250, "Academy Ave at Theodosia Ave", 2, 2, 386, None),
  ("Sublette Park", 38.60663, -90.28198, None, 2, 0, 326, "By Arsenal St. " + POLES + ". 6 pickleball courts too"),
  ("Tandy Park", 38.66094, -90.23939, None, 4, 0, 138, "By Billups Ave"),
  ("Tilles Park", 38.60016, -90.28898, "Hampton Ave at Marquette Ave", 1, 0, 334, "6 pickleball courts too"),
  ("Tower Grove Park", 38.60732, -90.25969, "4256 Magnolia Ave", 9, 0, None, "$5 a day outside the free hours. First come, first served. " + POLES + ". 8 pickleball courts and 3 grass courts too"),
  ("Willmore Park", 38.56666, -90.29680, None, 2, 2, 337, "6 pickleball courts too"),
  ("Yeatman Square Park", 38.64887, -90.21706, None, 5, 0, 162, "By Magazine St. The surface looked very worn in March 2026, with moss on three courts"),
]
CENTER = {"Dwight Davis Tennis Center": ("314-361-0177", DAVIS), "Highlands Golf & Tennis Center": ("314-531-7773", HIGH), "Tower Grove Park": ("314-771-2679", GROVE), "Richard Hudlin Tennis Courts": (None, HUDLIN)}
parks = []
for name, lat, lon, address, courts, lit, cid, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
    if cid: r["walkon"] = courts; r["url"] = f"{PARKS}amenity.cfm?id={cid}"      # every one of these city pages says "cannot be reserved"
    if name in CENTER:
        phone, r["url"] = CENTER[name]
        if phone: r["phone"] = phone
    if name.startswith("Dwight"): r["book"] = DAVIS_BOOK
    if name.startswith("Highlands"): r["surface"] = "Clay"
    if note: r["note"] = note
    parks.append(r)
city = {"city": "St. Louis", "state": "MO", "gov": "City of St. Louis", "checked": "2026-12-27", "parks_word": "city parks and tennis centers",
  "words": {"title": "Public tennis courts in St. Louis, MO: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks and tennis centers in St. Louis, Missouri: where they are, which have lights, and what the tennis centers cost. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and tennis centers.",
    "sub": "Forest Park has the most: 18 lighted courts at Dwight Davis for $12 an hour, 13 clay courts at Highlands, and 4 more by the hospital. The courts at 17 other city parks can't be reserved.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights",
    "indoor_head": "Indoor clubs nearby", "indoor": "Clubs near St. Louis where non-members can play, each with limits. O'Fallon is on the Illinois side."},
  "indoor_miles": 17.5, "indoor_links": [["Illinois", "/indoor-tennis/illinois/"]],
  "book": {"url": DAVIS_BOOK, "text": "Reserve at Dwight Davis", "more": [["City court list", LIST], ["Tower Grove Park tennis", GROVE]]},
  "rules": [
    ["Dwight Davis", "$12 an hour per court in 2026, in Forest Park. It was open April 1 to October 30 in 2026, and the 2027 dates and price weren't posted when we checked."],
    ["Highlands", "13 clay courts, also in Forest Park. Forest Park's map site calls them the only public clay courts in the city. They're open in daylight, and four have lights for after sunset. We found no tennis price online, so call first."],
    ["Tower Grove Park", "Nine hard courts, first come, first served. You need a membership or a $5 day pass, except in the free public hours: Monday to Friday noon to 5 p.m., and weekends noon to 10 p.m. Those hours can change, so check with the club house."],
    ["Tower Grove in winter", "From late fall through winter only tennis courts 7, 8 and 9 are open, 7 a.m. to 9 p.m. The club house and restrooms are closed."],
    ["Grass courts", "Tower Grove Park also rents out three grass courts from July to October. We don't count them in the total."],
    ["Other city parks", "The city says the courts at these 17 parks can't be reserved. Its court pages don't say whether there is a charge. At Francis Park, tournaments can rent courts for $12 an hour each."],
    ["Hudlin courts", "They're missing from the city's tennis list, but Forest Park's map site shows them, with park hours of 6 a.m. to 10 p.m. It says there are 6 courts. We saw 4 in March 2026."],
    ["Fewer courts than listed", "At Carondelet, Fairground, Francis, Sublette, Tilles and Willmore parks the city's pages give more tennis courts than we saw in March 2026. All six parks now have pickleball courts too. At Gregory J. Carter Park the city says 2 and we saw 1."],
    ["Not counted", "O'Fallon Park's courts had no lines or nets in March 2026, and Windsor Park's court was broken up. Marquette Park now has pickleball and basketball courts instead. The city's list still shows all three."]],
  "source_from": "the city and the tennis centers",
  "sources": [["The city's tennis court list", LIST], ["its Francis Park page", FRANCIS], ["its Marquette Park news", MARQUETTE], ["Dwight Davis Tennis Center", DAVIS], ["its 2026 court rates", DAVIS_FORM], ["Highlands", HIGH], ["Forest Park's map pages for Highlands", HIGH_MAP], ["and Hudlin", HUDLIN], ["Tower Grove Park", GROVE], ["its membership prices", GROVE_M]],
  "source_note": "We counted the courts on aerial photos from March 2026, so a court changed since then may differ.",
  "sources_differ": ["Forest Park: the city's court page says 17 lighted courts by permit; Dwight Davis Tennis Center's own page says 18, and we saw 18",
    "City counts that are higher than ours: Carondelet 5, Fairground 8, Francis 8, Gregory J. Carter 2, Sublette 4, Tilles 3, Willmore 4",
    "Penrose Park: the city's page says 1 court at a spot that is bare ground now; we saw 3 courts by Penrose St",
    "Hudlin courts: Forest Park's map site says 6; the third pair was taken up by the hospital's construction offices",
    "Lindenwood and Sherman parks: the city lists tennis courts without a number; we saw 2 at each"],
  "labels": [["Downtown", 38.62587, -90.19002], ["Central West End", 38.64245, -90.25798], ["The Hill", 38.61718, -90.27452], ["Soulard", 38.60449, -90.20935], ["Dutchtown", 38.58134, -90.24609], ["St. Louis Hills", 38.58697, -90.29590], ["The Ville", 38.65874, -90.24014], ["Baden", 38.71520, -90.23384], ["Saint Louis Zoo", 38.63517, -90.29091]],
  "parks": parks, "schools": [], "left_off": {
    "O'Fallon Park": "dark slab with no lines and no nets in March 2026; the city lists 6 lighted courts, so look again on a newer photo",
    "Windsor Park": "broken slab, no clear lines or net in March 2026", "Marquette Park": "basketball and pickleball courts now (city news item, July 2024)",
    "Father Filipiak Park": "2 tennis courts on the photo, but the city's page for the park doesn't mention tennis"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (89, 21, 9), (courts, len(parks), lit)
(HERE / "mo-st-louis.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
