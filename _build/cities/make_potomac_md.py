"""Potomac, Maryland public courts -> _build/cities/md-potomac.json, which build_city_pages.py reads. Potomac has no city government: Montgomery Parks, the county's park agency, runs the parks.
Area: three Census places, Potomac, North Potomac and Travilah (md-potomac.land.geojson).
Every place below lists tennis on its own Montgomery Parks page, and the counts come from those pages. Every court was checked by eye on the state's winter aerial photos from 2023, most of them on photos from August 2025 too. Pins are ours. All pages read Jan 1, 2027.
Lights: the five parks whose county page says the tennis courts are lit. Quince Orchard Knolls shows light poles on the 2023 photo but its page doesn't mention lights, so it isn't counted as lit.
Pickleball lines: the county's pickleball page (Buck Branch 1, DuFief 1, Glen Hills 2, Quince Orchard Knolls 1).
Cabin John Regional Park (9 courts) and the county's indoor center are inside the Census outline too, but they have a Bethesda address and are on the Bethesda page, so they aren't counted twice.
Run: python3 -I _build/cities/make_potomac_md.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
MP = "https://montgomeryparks.org/"
PARK = MP + "parks-and-trails/"
COURTS, POLICY = MP + "services/permits-rentals/sports-courts/", MP + "services/permits-rentals/rules-policies/outdoor-tennis-court-use-permit-policy/"
INDOOR, PICKLE = PARK + "cabin-john-regional-park/indoor-tennis-center/", MP + "projects/directory/pickleball-in-montgomery-parks/"
def page(slug): return PARK + slug + "/"
W, X = True, False   # the county's page lists a tennis wall
L, N = True, False   # the county's page says the tennis courts have lights

# name, lat, lon, address, town, courts, lights, tennis wall, courts that also have pickleball lines, page, note
ROWS = {
"Potomac": [
  ("Avenel Park", 38.9998199, -77.197192, "10051 Oaklyn Dr", None, 3, N, W, 0, "avenel-park", None),
  ("Beverly Farms Park", 39.0527797, -77.1747561, "8505 Post Oak Rd", None, 2, L, W, 0, "beverly-farms-park", "Behind Beverly Farms Elementary School"),
  ("Buck Branch Park", 39.0313204, -77.1781584, "8704 Bells Mills Rd", None, 2, L, W, 1, "buck-branch-park", None),
  ("Fox Hills West Park", 39.0651868, -77.1839835, "12710 North Commons Way", None, 1, N, W, 0, "fox-hills-west-park", "The lines looked faint on a 2023 aerial photo"),
  ("Glen Hills Park", 39.06576, -77.20916, "12511 Circle Dr", None, 2, L, X, 2, "glen-hills-park", "Listed as accessible"),
  ("Heritage Farm Park", 39.0114362, -77.2126545, "9520 Hall Rd", None, 2, N, W, 0, "heritage-farm-park", "Near River Road and Falls Road"),
  ("Potomac Community Park", 39.0399701, -77.1919009, "11301 Falls Rd", None, 2, L, W, 0, "potomac-community-park", None),
], "North Potomac and Travilah": [
  ("Aberdeen Park", 39.0984851, -77.2590609, "12231 Triple Crown Rd", "North Potomac", 2, N, W, 0, "aberdeen-park", None),
  ("Big Pines Park", 39.0843079, -77.2292911, "13900 Travilah Rd", "Travilah", 2, N, W, 0, "big-pines-park", "Listed as accessible"),
  ("DuFief Park", 39.1007719, -77.2364244, "14997 DuFief Dr", "North Potomac", 3, N, W, 1, "dufief-park", None),
  ("Quince Orchard Knolls Park", 39.1089556, -77.2483056, "11900 Quince Mill Dr", "Darnestown", 2, N, X, 1, "quince-orchard-knolls-park", "See the note about lights"),
  ("Tobytown Park", 39.0619714, -77.2870726, "12552 Pennyfield Lock Rd", "Tobytown", 1, L, W, 0, "tobytown-park", None),
]}
OFF = {
  "Cabin John Regional Park, Pauline Betz Addie Tennis Center": "Bethesda address, counted on the Bethesda page",
  "Tilden Woods Park": "2 lit courts in North Bethesda. Named in the rules",
  "Quince Orchard Valley Park": "In Gaithersburg. The county's page lists a tennis court, but a 2023 photo shows only basketball lines",
  "Public school courts": "No page we can use says when anyone can walk on",
  "Clubs, pools, neighborhood associations, apartments and private schools": "Private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, town, courts, lights, wall, lines, slug, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0, "url": page(slug)}
        if town: r["town"] = town
        if lights: r["lights"] = True
        if wall: r["backboard"] = True
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r)

city = {"city": "Potomac", "state": "MD", "gov": "Montgomery Parks", "runs": "The county", "checked": "2027-01-01", "parks_word": "parks", "indoor_miles": 9.8,
  "groups": list(ROWS), "locality": {a: "Potomac" for a in ROWS},
  "indoor_pages": [["Maryland", "/indoor-tennis/maryland/"], ["Virginia", "/indoor-tennis/virginia/"]],
  "words": {"title": "Public tennis courts in Potomac, Maryland: map, lights, rules",
    "desc": "{courts} free public tennis courts at {parks} parks in Potomac, North Potomac and Travilah, Maryland: where they are, which have lights and practice walls, and how long you can play. Checked {date}.",
    "lead": "{courts} free public courts at {parks} parks in and around Potomac, Maryland. Five of the parks have lights for night play.",
    "sub": "You don't need a reservation. Courts are first come, first served, and the ones with lights stay open until 11 p.m.",
    "indoor_head": "Indoor tennis nearby", "indoor": "Pauline Betz Addie is the county's own indoor center, at Cabin John Regional Park. Anyone can book a court there up to 8 days ahead, for up to two hours a day. Renaissance Tennis Club is across the river in Virginia."},
  "book": {"url": POLICY, "text": "Read the county's court rules", "phone": "301-495-2525", "more": [["Permit prices", COURTS], ["Pauline Betz Addie indoor courts", INDOOR], ["Courts in Bethesda", "/tennis-courts/maryland/bethesda/"]]},
  "rules": [
    ["Getting a court", "Walk on. The county's outdoor courts are free and first come, first served."],
    ["When people are waiting", "Play starts and ends on the hour. If a court is empty and nobody is waiting, you can start right away. Give it up at the end of the next full hour if others want it."],
    ["Hours", "Parks are open from sunrise to sunset. Courts with lights stay open until 11 p.m., when the lights shut off."],
    ["Lights", "The county lists lights on the tennis courts at Beverly Farms, Buck Branch, Glen Hills, Potomac Community and Tobytown. We saw light poles at Quince Orchard Knolls on a 2023 aerial photo, but the county's page doesn't mention them, so we don't count it as lit. Call 301-495-2595 before you plan a night match there."],
    ["Close by", "Cabin John Regional Park, 7400 Tuckerman Lane, has nine courts with lights. It has a Bethesda address, so those are on our Bethesda page. Tilden Woods Park, 6800 Tilden Lane in North Bethesda, has two more with lights."],
    ["Permits", "These are for lessons, team practices and tournaments. They cost $10 an hour for Montgomery County residents and $12 for everyone else, and you need to ask at least 10 business days ahead. Call the permits office at 301-495-2525, Monday to Friday, 8:30 a.m. to 5 p.m. Someone with a permit for that hour gets the court."],
    ["Courts that stay open", "At local parks, permits can't take more than half of the courts."],
    ["Practice walls", "The county lists a tennis wall at every park here except Glen Hills and Quince Orchard Knolls."],
    ["Pickleball", "Buck Branch, DuFief and Quince Orchard Knolls have pickleball lines on one tennis court. Glen Hills has them on both. Bring your own net or use the tennis net. You can't reserve pickleball courts."],
    ["Lessons", "Teaching on a county court without a permit is against park rules."],
    ["On the court", "No dogs, bikes, skateboards or roller skates. Don't play if there's a sign saying the court is closed or the gate is locked."],
    ["What we counted", "Potomac isn't a city with its own parks department, so we used the Census Bureau's outlines of Potomac, North Potomac and Travilah."],
    ["Not in our count", "We left out courts at clubs, neighborhoods and private schools. We also left out the public schools, because we couldn't find a page that says when anyone can walk on."]],
  "sources": [["Outdoor court rules", POLICY], ["permit prices and hours", COURTS], ["pickleball courts", PICKLE], ["Cabin John Regional Park", page("cabin-john-regional-park")], ["Tilden Woods Park", page("tilden-woods-park")], ["Pauline Betz Addie Tennis Center", INDOOR]],
  "source_from": "Montgomery Parks, the county's park agency",
  "source_note": "Each park's own page is linked in its row. We checked every count on aerial photos from 2023 and 2025.",
  "labels": [["Potomac", 39.0235, -77.2130], ["North Potomac", 39.0930, -77.2160], ["Travilah", 39.0700, -77.2500], ["Avenel", 38.9930, -77.1840]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(1 for r in parks if r.get("backboard")), sum(r.get("pickleball", 0) for r in parks), sum(1 for r in parks if r.get("pickleball")))
assert got == (24, 12, 9, 5, 10, 5, 4), got
(HERE / "md-potomac.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
