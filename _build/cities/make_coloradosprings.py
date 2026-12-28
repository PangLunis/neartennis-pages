"""Colorado Springs, CO: writes co-colorado-springs.json for build_city_pages.py.

Area: 18 city parks and one El Paso County park, all inside the city limits.
Court counts: the city's tennis and pickleball page (13 parks), its neighborhood parks list (Bott, Mary Kyer, Sandstone,
Westmoor) and its Monument Valley Park page. Bear Creek: El Paso County's park page. Addresses: the city's park pages.
Courts were counted, and nets and light poles looked for, by eye on Esri air photos from October 3 and 16, 2025.
All read Dec 27, 2026.
Left out: school courts, Colorado College, resorts and private clubs.
Run: python3 -I _build/cities/make_coloradosprings.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CITY = "https://coloradosprings.gov"
TENNIS = CITY + "/parks/page/tennis-and-pickleball"
HOODS = CITY + "/parks/page/neighborhood-parks"
HOURS = CITY + "/parks/page/park-hours-and-rules"
COUNTY = "https://parks.elpasoco.com/parks-and-recreation/bear-creek-regional-park/"

# name, lat, lon, address, courts, courts with lights, note
ROWS = [
  ("Memorial Park", 38.83000, -104.80041, "1605 E Pikes Peak Ave", 15, 15, "The Tennis Center is here. The city's page doesn't mention lights, but we saw light poles around the courts"),
  ("John Venezia Community Park", 38.96541, -104.75850, "Briargate Pkwy and Union Blvd", 4, 4, "The city's page doesn't mention tennis lights, but we saw light poles at the courts. 8 pickleball courts next to them"),
  ("Bear Creek Regional Park", 38.81989, -104.86036, None, 4, 4, "El Paso County runs this park. Courts are near S 21st St and Argus Blvd, with light poles between them. The county plans two new tennis courts here and will close the work area from early 2027 until about summer 2027"),
  ("Woodmen Valley Park", 38.94652, -104.86744, "2525 W Woodmen Rd", 2, 2, "Pickleball lines too"),
  ("Bonforte Park", 38.86563, -104.81517, "2323 N Wahsatch Ave", 2, 0, "Pickleball lines too"),
  ("Bott Park", 38.84153, -104.86872, "815 S 26th St", 2, 0, "Nearly bare surface, and we saw no nets in October 2025"),
  ("Boulder Park", 38.83977, -104.80067, "1210 E Boulder St", 2, 0, None),
  ("Broadmoor Glen Park", 38.75854, -104.81294, "4035 Danceglen Dr", 2, 0, None),
  ("Cottonwood Creek Park", 38.92760, -104.75281, "7040 Rangewood Dr", 2, 0, None),
  ("Foothills Park", 38.93014, -104.84245, "853 Allegheny Dr", 2, 0, None),
  ("Mid Shooks Run Park", 38.84090, -104.81289, None, 2, 0, "Beside the Shooks Run Trail, near N El Paso St and E Saint Vrain St. Pickleball lines too"),
  ("Monument Valley Park", 38.85070, -104.82814, "170 W Cache La Poudre St", 2, 0, "Paint was badly worn in October 2025. The city calls the park's tennis and pickleball courts lighted, but we saw no light poles at these two"),
  ("Portal Park", 38.88446, -104.80156, "3535 N Hancock Ave", 2, 0, "Four courts are painted here. We count the two that had nets, as the city's tennis page does"),
  ("Sandstone Park", 38.89879, -104.69862, "4650 Pring Ranch Rd", 2, 0, None),
  ("Thorndale Park", 38.84939, -104.85608, "2310 W Uintah St", 2, 0, None),
  ("Westmoor Park", 38.86333, -104.87082, "3315 Water St", 2, 0, "We could make out a net on only one court in October 2025"),
  ("Wilson Ranch Park", 38.93083, -104.87155, "2335 Allegheny Dr", 2, 0, None),
  ("Grant Park", 38.89423, -104.77075, "2821 Shadowglen Dr", 1, 0, None),
  ("Mary Kyer Park", 39.01065, -104.80543, "1102 Middle Creek Pkwy", 1, 0, None),
]
parks = []
for name, lat, lon, address, courts, lit, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Colorado Springs", "state": "CO", "checked": "2026-12-27", "parks_word": "city and county parks", "indoor_miles": 11,
  "words": {
    "title": "Public tennis courts in Colorado Springs, CO: map, lights, free courts",
    "desc": "{courts} public tennis courts at {parks} parks in Colorado Springs, Colorado: where they are, which have lights, court hours, and an indoor club nearby. Checked {date}.",
    "sub": "City courts are free and first come, first served, unless a permit has them booked.",
    "lit_head": "Courts with lights",
    "day_head": "Daylight courts",
    "indoor": "This club is mainly for members, but its lessons take others too.",
    "indoor_head": "Indoor club nearby"},
  "book": {"url": TENNIS, "text": "City tennis page", "phone": "719-385-6023", "more": [["Classes at Springs Tennis", "https://www.springstennis.com/"], ["Bear Creek Regional Park (county)", COUNTY]]},
  "rules": [
    ["Walk on", "The city says all its courts are free to the public and first come, first served, unless a city permit has them booked."],
    ["Is it open today?", "Weather, repairs or events can close courts. A green flag in the parking lot means open and a red flag means closed. The city also records an update by 10 AM each day at 719-385-2149."],
    ["Snow and ice", "Staff decide when courts reopen. Clearing snow or ice yourself without permission isn't allowed."],
    ["Hours", "City parks are open 5 AM to 9 PM from November through April, and 5 AM to 10 PM from May through October. Bear Creek, the county park, is open 5 AM to 9 PM. At Memorial Park the vehicle gates close at 7 PM on Sundays."],
    ["Lights", "The city's own pages mention tennis lights only at Woodmen Valley and Monument Valley. For Memorial, John Venezia and Bear Creek we go by the light poles on the October 2025 aerial photos. The pages don't say when the lights go off."],
    ["Pickleball", "The city lists pickleball at Monument Valley (15 courts, lit), John Venezia (8 courts, lit) and Mid Shooks Run (2 courts)."]],
  "source_from": "the city and El Paso County",
  "sources": [["Tennis and pickleball page", TENNIS], ["Neighborhood parks", HOODS], ["Park hours", HOURS], ["Memorial Park", CITY + "/memorialpark"], ["Monument Valley Park", CITY + "/parks/page/monument-valley-park"], ["Bear Creek Regional Park (El Paso County)", COUNTY]],
  "source_note": "We checked the courts on aerial photos from October 2025, so a court changed since then may differ.",
  "sources_differ": [
    "Memorial: the city's tennis page says 15 courts, the park's own page 12. The October 2025 photo shows 15.",
    "Portal: the tennis page says 2 courts, the neighborhood parks list 4. The photo shows 4 painted courts, nets only on the east pair. Counted as 2, with a note.",
    "Monument Valley, Sandstone, Westmoor, Mary Kyer and Bott aren't on the tennis page, but the city's other park pages name tennis courts there and the photos show them.",
    "Monument Valley: the park page says 'tennis/pickleball courts (lighted)'. No light poles seen at the two tennis courts, so not counted as lit."],
  "labels": [["Broadmoor", 38.7955, -104.8414], ["Briargate", 38.9568, -104.7643], ["Garden of the Gods", 38.8744, -104.8824], ["Airport", 38.8004, -104.7033], ["Air Force Academy", 38.9912, -104.8588]],
  "parks": parks, "schools": [],
  "left_off": {
    "Wildflower Park": "One court on the photo, but the city's pages don't mention tennis there.",
    "Jackson Park": "Two bare or faded courts without nets on the photo; the city's pages don't mention tennis there.",
    "Deerfield Hills Park": "Sand volleyball, not tennis."}}

courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit, sum(r["lit"] for r in parks)) == (53, 19, 4, 25), (courts, len(parks), lit, sum(r["lit"] for r in parks))
(HERE / "co-colorado-springs.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
