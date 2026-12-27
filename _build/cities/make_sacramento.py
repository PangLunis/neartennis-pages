"""Sacramento city park courts -> _build/cities/ca-sacramento.json, which build_city_pages.py reads.
Parks and addresses: each park's page in the city's park directory. Pickleball lines: the city's list of parks with pickleball, or seen on the photos.
Lights: the city's park pages; for Camellia, Garcia Bend, Glenbrook, Cabrillo, Lewis, Nielsen, Westlake and McKinley, Sacramento County's open park list, checked against aerial photos.
Courts were counted by eye on aerial photos from February and March 2026. Pins are ours. All read Dec 26, 2026.
School courts, courts of other park districts and private courts inside the outline are left out.
Run: python3 -I _build/cities/make_sacramento.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.cityofsacramento.gov/ypce"
DIR, PICKLE, PERMIT = C + "/parks/park-directory", C + "/parks/specialty-parks/parks-with-pickle-ball", C + "/permits"
COUNTY = "https://www.arcgis.com/home/item.html?id=9e014934fe4b4a53b47545de3178fdc7"
Y, N = True, False      # lights: the city or the county says yes AND poles or fixtures show on the photos; N = not listed, or listed and no poles seen

# name, lat, lon, address, courts, lights, courts with pickleball lines, note, page in the directory
ROWS = [
  ("Burberry Park", 38.67440, -121.51851, "2400 Burberry Way", 2, Y, 0, None, "a-b/burberry-park"),
  ("C.K. McClatchy Park", 38.54692, -121.47063, "3500 5th Ave", 2, N, 2, "The county's list says lighted, but we see no light poles from the air", "c-d/ck-mcclatchy-park"),
  ("Camellia Park", 38.50633, -121.41910, "6650 Cougar Dr", 2, Y, 2, None, "c-d/camellia-park"),
  ("Garcia Bend Park", 38.48019, -121.54099, "7654 Pocket Rd", 1, Y, 1, "4 pickleball courts beside it", "g-h/garcia-bend-park"),
  ("Glenbrook Park", 38.55952, -121.39122, "8500 La Riviera Dr", 2, Y, 0, None, "g-h/glenbrook-park"),
  ("Glenn Hall Park", 38.57952, -121.42657, "5415 Sandburg Dr", 2, Y, 0, None, "g-h/glenn-hall-park"),
  ("John Cabrillo Park", 38.49099, -121.49553, "1825 67th Ave", 2, Y, 2, "The lines looked faint in March 2026", "i-j/john-cabrillo-park"),
  ("Joseph Reichmuth Park", 38.51125, -121.51841, "6135 Gloria Dr", 2, Y, 0, None, "i-j/joseph-reichmuth-park"),
  ("Lewis Park", 38.50720, -121.54923, "6570 Park Riviera Way", 2, Y, 2, None, "k-l/lewis-park"),
  ("Magnolia Park", 38.68014, -121.53686, "251 Greg Thatch Circle", 2, N, 2, None, "m-n/magnolia-park"),
  ("North Laguna Creek Park", 38.44345, -121.42640, "6400 Jacinto Ave", 2, N, 0, "The county's list says lighted, but we see no light poles from the air", "m-n/north-laguna-creek-park"),
  ("North Natomas Community Park", 38.66566, -121.49972, "1839 North Bend Dr", 2, Y, 0, None, "m-n/north-natomas-community-park"),
  ("Orchard Park", 38.61253, -121.52611, "2936 West River Dr", 2, Y, 0, None, "o-p/orchard-park"),
  ("Roy Nielsen Park", 38.48090, -121.44342, "7596 Center Pkwy", 1, Y, 0, None, "q-r/roy-nielsen-park"),
  ("Shasta Community Park", 38.45087, -121.41412, "7400 Imagination Pkwy", 2, Y, 2, None, "s-t/shasta-community-park"),
  ("Southside Park", 38.56777, -121.50460, "2115 6th St", 1, Y, 1, "The city's page says two, but the second is now 4 pickleball courts", "s-t/southside-park"),
  ("Sycamore Park", 38.67199, -121.51027, "5400 Banfield Dr", 2, Y, 2, None, "s-t/sycamore-park"),
  ("Valley Oak Park", 38.67363, -121.52905, "2780 Mabry Dr", 2, Y, 2, "Ball wall court too", "u-v/valley-oak-park"),
  ("Westlake Community Park", 38.65600, -121.54678, "4700 Westlake Pkwy", 2, Y, 2, None, "w-x/westlake-community-park"),
  ("Westshore Park", 38.64955, -121.54693, "3822 Lake Katie Way", 1, N, 1, "Opened in March 2025", "w-x/westshore-park"),
  ("William Curtis Park", 38.54359, -121.47956, "3349 West Curtis Dr", 2, Y, 2, None, "w-x/william-curtis-park"),
  ("William McKinley Park", 38.57712, -121.46015, "601 Alhambra Blvd", 8, Y, 0, None, "w-x/william-mckinley-park"),
  ("Woodlake Park", 38.60532, -121.45630, "500 Arden Way", 1, Y, 0, None, "w-x/woodlake-park"),
]
OFF = {"Northgate Park": "two futsal courts with no tennis lines on the 2026 photos, though the city's page says Tennis/Futsal", "Blackbird Park": "no court seen anywhere in the park",
  "R. Burnett Miller Park": "pickleball only on the city's page"}

parks = []
for name, lat, lon, address, courts, lights, pickle, note, page in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0, "url": f"{DIR}/{page}"}
    if pickle: r["pickleball"] = pickle
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Sacramento", "state": "CA", "gov": "City of Sacramento", "checked": "2026-12-26", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Sacramento: map, lights, pickleball lines",
    "desc": "{courts} public tennis courts at {parks} city parks in Sacramento, CA: where they are, which have lights and which have pickleball lines. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks, and 19 of the parks have lights.", "sub": "McKinley Park has the most, with 8. We found no price or booking page for tennis on the city's site.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights"},
  "book": {"url": DIR, "text": "City park directory", "phone": "916-808-6060"},
  "rules": [
    ["Reserving", "The city's pages don't say how to reserve a tennis court, or how long you can play when others are waiting. The Park Permit Office is the place to ask: 916-808-6060."],
    ["Big groups", "A group of 50 or more staying at a park for 30 minutes or longer needs a permit from the city."],
    ["Lights", "The city's pages don't say when the lights go off, so ask before you plan a late match."],
    ["Pickleball", "13 of these parks have pickleball lines on their tennis courts. Garcia Bend and Southside also have 4 pickleball courts each, where a second tennis court used to be."],
    ["Not on this page", "Northgate Park's page says \"Tennis/Futsal Courts\", but our 2026 photos show only futsal lines there. R. Burnett Miller Park has pickleball and no tennis."]],
  "sources": [["The city's park directory", DIR], ["its list of parks with pickleball", PICKLE], ["its permits page", PERMIT], ["Sacramento County's park list", COUNTY]],
  "source_from": "the city and the county",
  "source_note": "Lights come from the city's park pages and, for 8 parks, the county's list, and we looked for the light poles on aerial photos. We counted the courts on photos from February and March 2026.",
  "sources_differ": ["Southside Park: the city's page says two lighted courts; the February 2026 photo shows one and 4 pickleball courts", "Valley Oak Park: the city's data has 3 rows; the third is the small ball wall court",
    "Joseph Reichmuth Park: the city's data says 6305 Gloria Dr; its page and the county say 6135", "McClatchy and North Laguna Creek: lighted on the county's list; no poles on the 2022 or 2026 photos"],
  "labels": [["Downtown", 38.5771, -121.4966], ["North Natomas", 38.6480, -121.5190], ["South Natomas", 38.6275, -121.4979], ["Pocket", 38.4929, -121.5357], ["Oak Park", 38.5451, -121.4632], ["Land Park", 38.5480, -121.4980], ["East Sacramento", 38.5694, -121.4300], ["Del Paso Heights", 38.6360, -121.4300], ["Meadowview", 38.4832, -121.4750], ["Valley Hi", 38.4650, -121.4250]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (47, 23, 19), (courts, len(parks), lit)
print(sum(1 for r in parks if r.get("pickleball")), "parks with pickleball lines")
(HERE / "ca-sacramento.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
