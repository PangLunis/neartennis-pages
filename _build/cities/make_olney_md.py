"""Olney, Maryland public courts -> _build/cities/md-olney.json, which build_city_pages.py reads. Olney has no city government: Montgomery Parks, the county's park agency, runs the parks.
Area: the Census Bureau's county district 8 (Olney, Norbeck, Brookeville, Sandy Spring) plus Redland, Derwood, Flower Hill and the town of Laytonsville (md-olney.land.geojson).
Every place below lists tennis on its own Montgomery Parks page, and the counts come from those pages. Every court was checked by eye on the state's winter aerial photos from 2023 and on photos from 2025. Pins are ours. All pages read Jan 1, 2027.
Lights: the four parks whose county page says the tennis courts are lit. Johnson's Park shows light poles around the tennis courts on the 2023 photo and its page says lighted courts close at 11 p.m., but it doesn't say the tennis courts are lit, so it isn't counted as lit.
Pickleball lines: the county's pickleball page and each park's page. They disagree about Flower Hill (one court or both), so it is listed as one.
Greenwood Park: the county's courts are the pair south of the school field, next to the wall. The green pair 200 m north belongs to a swim club, not the county (state map of protected lands).
East Norbeck Park's page still lists a tennis court, but the county's pickleball page and a February 2025 photo show six pickleball courts there now, so it isn't counted.
Run: python3 -I _build/cities/make_olney_md.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
MP = "https://montgomeryparks.org/"
PARK = MP + "parks-and-trails/"
COURTS, POLICY = MP + "services/permits-rentals/sports-courts/", MP + "services/permits-rentals/rules-policies/outdoor-tennis-court-use-permit-policy/"
PICKLE = MP + "projects/directory/pickleball-in-montgomery-parks/"
GREENWOOD = MP + "projects/directory/greenwood-park-playground-renovation/"
def page(slug): return PARK + slug + "/"
W, X = True, False   # the county's page lists a tennis wall
L, N = True, False   # the county's page says the tennis courts have lights

# name, lat, lon, address, town, courts, lights, tennis wall, courts that also have pickleball lines, page, note
ROWS = {
"Olney and Norbeck": [
  ("Olney Manor Recreational Park", 39.1249251, -77.0708587, "16601 Georgia Ave", None, 18, L, W, 0, "olney-manor-recreational-park", "Many of the courts are accessible"),
  ("Flower Valley Park", 39.10902, -77.0916, "4510 Hornbeam Dr", "Rockville", 2, N, W, 0, "flower-valley-park-5", "Hornbeam Drive and Sunflower Drive"),
  ("Greenwood Park", 39.16137, -77.06470, "18700 Georgia Ave", None, 2, N, W, 0, "greenwood-park", "The county plans to rebuild this park, with one tennis court instead of two. Call 301-495-2595 before you go"),
  ("Longwood Park", 39.174455, -77.0618535, "19330 Georgia Ave", None, 2, N, W, 2, "longwood-park", "Listed as accessible"),
  ("Norbeck Meadows Park", 39.1309348, -77.0920036, "4630 Valley Forge Dr", "Norbeck", 1, N, W, 0, "norbeck-meadows-park", None),
  ("Olney Mill Park", 39.1777543, -77.0761041, "19600 Charline Manor Rd", None, 2, L, W, 2, "olney-mill-park-4", None),
  ("Olney Square Park", 39.158762, -77.0836429, "18501 Bowie Mill Rd", None, 2, N, W, 0, "olney-square-park", None),
], "Derwood and Redland": [
  ("Blueberry Hill Park", 39.1296911, -77.1569973, "16617 Bethayres Rd", "Derwood", 2, L, W, 0, "blueberry-hill-park", "Listed as accessible"),
  ("Bowie Mill Park", 39.1402391, -77.1181292, "17311 Bowie Mill Rd", "Derwood", 2, N, W, 0, "bowie-mill-park", "Next to Sequoyah Elementary School"),
  ("Redland Park", 39.1388216, -77.1445168, "17210 Redland Rd", "Gaithersburg", 2, N, W, 0, "redland-park", None),
], "Near Gaithersburg": [
  ("Flower Hill Park", 39.159892, -77.1682418, "8308 Mountain Laurel Ln", "Gaithersburg", 2, N, W, 1, "flower-hill-park", None),
  ("Johnson's Park", 39.1519633, -77.1667231, "18000 Washington Grove Ln", "Gaithersburg", 2, N, X, 0, "johnsons-park", "See the note about lights"),
  ("Nike Missile Park", 39.1615241, -77.1750429, "8500 Snouffer School Rd", "Gaithersburg", 2, N, W, 0, "nike-missile-park", "It also has a sand court with a net that adjusts for beach tennis"),
  ("Stewartown Park", 39.1799329, -77.1898653, "19700 Goshen Rd", "Gaithersburg", 2, N, X, 1, "stewartown-park", None),
  ("Strawberry Knoll Park", 39.1648193, -77.1828891, "18810 Strawberry Knoll Rd", "Gaithersburg", 2, N, W, 0, "strawberry-knoll-park", None),
  ("Washington Square Park", 39.1451668, -77.1704084, "17800 Amity Dr", "Gaithersburg", 2, N, W, 0, "washington-square-park", None),
], "Brookeville and Laytonsville": [
  ("Mount Zion Park", 39.1831394, -77.1035314, "5130 Brookeville Rd", "Brookeville", 2, N, W, 2, "mount-zion-park", None),
  ("Sundown Road Park", 39.2134871, -77.1264509, "6200 Sundown Rd", "Laytonsville", 2, L, W, 2, "sundown-road-park", None),
]}
OFF = {
  "East Norbeck Park": "Six pickleball courts now, no tennis court on a February 2025 photo. Named in the rules",
  "Courts beside the swim club north of Greenwood Park": "Not county land",
  "Public school courts (Sherwood, Magruder and Blake high schools; Farquhar, Rosa Parks, Redland and Shady Grove middle schools)": "No page we can use says when anyone can walk on",
  "Clubs, pools, neighborhood associations and apartments": "Private",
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

city = {"city": "Olney", "state": "MD", "gov": "Montgomery Parks", "runs": "The county", "checked": "2027-01-01", "parks_word": "parks", "indoor_miles": 12.6,
  "groups": list(ROWS), "locality": {a: "Olney" for a in ROWS},
  "indoor_pages": [["Maryland", "/indoor-tennis/maryland/"]],
  "words": {"title": "Public tennis courts in Olney, Maryland: map, lights, rules",
    "desc": "{courts} free public tennis courts at {parks} parks in and around Olney, Derwood and Laytonsville, Maryland: where they are, which have lights and practice walls, and how long you can play. Checked {date}.",
    "lead": "{courts} free public courts at {parks} parks in and around Olney, Maryland. Olney Manor alone has 18, all with lights.",
    "sub": "You don't need a reservation. Courts are first come, first served, and the ones with lights stay open until 11 p.m.",
    "indoor_head": "Indoor tennis nearby", "indoor": "Wheaton Indoor Tennis and Pauline Betz Addie are the county's own indoor centers. Anyone can book a court there up to 8 days ahead."},
  "book": {"url": POLICY, "text": "Read the county's court rules", "phone": "301-495-2525", "more": [["Permit prices", COURTS], ["Courts in Silver Spring", "/tennis-courts/maryland/silver-spring/"], ["Courts in Germantown", "/tennis-courts/maryland/germantown/"]]},
  "rules": [
    ["Getting a court", "Walk on. The county's outdoor courts are free and first come, first served."],
    ["When people are waiting", "Play starts and ends on the hour. If a court is empty and nobody is waiting, you can start right away. Give it up at the end of the next full hour if others want it."],
    ["Hours", "Parks are open from sunrise to sunset. Courts with lights stay open until 11 p.m., when the lights shut off."],
    ["Lights", "The county lists lights on the tennis courts at Olney Manor, Olney Mill, Blueberry Hill and Sundown Road. We saw light poles around the courts at Johnson's Park on a 2023 aerial photo, but the county's page doesn't say its tennis courts are lit, so we don't count them. Call 301-495-2595 before you plan a night match there."],
    ["Biggest place to play", "Olney Manor has 18 tennis courts, more than a third of the courts on this page. If you're meeting a group, start there."],
    ["Changes coming", "Greenwood Park is due to be rebuilt with one tennis court, a hitting wall and three pickleball courts. The county expects to start the main work by June 2027, but the date depends on permits and a land transfer."],
    ["Permits", "These are for lessons, team practices and tournaments. They cost $10 an hour for Montgomery County residents and $12 for everyone else, and you need to ask at least 10 business days ahead. Call the permits office at 301-495-2525, Monday to Friday, 8:30 a.m. to 5 p.m. Someone with a permit for that hour gets the court."],
    ["Courts that stay open", "At local parks, permits can't take more than half of the courts."],
    ["Practice walls", "The county lists a tennis wall at every park here except Johnson's and Stewartown."],
    ["Pickleball", "Longwood, Mount Zion, Olney Mill and Sundown Road have pickleball lines on both tennis courts, and Stewartown has them on one. At Flower Hill it's one or both: the county's pages don't agree. Bring your own net or use the tennis net. East Norbeck Park, 3131 Norbeck Road, now has six courts just for pickleball, with lights."],
    ["Lessons", "Teaching on a county court without a permit is against park rules."],
    ["On the court", "No dogs, bikes, skateboards or roller skates. Don't play if there's a sign saying the court is closed or the gate is locked."],
    ["What we counted", "Olney isn't a city with its own parks department, so we used county parks inside the Census Bureau's outlines of the Olney district, Redland, Derwood, Flower Hill and Laytonsville. Some have a Gaithersburg or Rockville address."],
    ["Not in our count", "We left out courts at clubs, pools and neighborhoods. We also left out the public schools, because we couldn't find a page that says when anyone can walk on."]],
  "sources": [["Outdoor court rules", POLICY], ["permit prices and hours", COURTS], ["pickleball courts", PICKLE], ["Greenwood Park plans", GREENWOOD], ["East Norbeck Park", page("east-norbeck-park-7")]],
  "source_from": "Montgomery Parks, the county's park agency",
  "source_note": "Each park's own page is linked in its row. We checked every count on aerial photos from 2023 and 2025.",
  "labels": [["Olney", 39.1480, -77.0720], ["Norbeck", 39.1190, -77.0800], ["Redland", 39.1310, -77.1400], ["Brookeville", 39.1900, -77.0720], ["Sandy Spring", 39.1480, -77.0200]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(1 for r in parks if r.get("backboard")), sum(r.get("pickleball", 0) for r in parks), sum(1 for r in parks if r.get("pickleball")))
assert got == (51, 18, 24, 4, 16, 10, 6), got
(HERE / "md-olney.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
