"""Silver Spring, Maryland public courts -> _build/cities/md-silver-spring.json, which build_city_pages.py reads. Silver Spring has no city government: Montgomery Parks, the county's park agency, runs the parks.
Area: the Census place plus the Silver Spring ZIP codes 20901 to 20906 and 20910 (md-silver-spring.land.geojson).
Every place below lists tennis on its own Montgomery Parks page (Wheaton's is the athletic complex page). Counts come from those pages, or from the photo where the page gives no number. Every court was checked by eye on aerial photos from 2020 to 2025. Pins are ours. All pages read Jan 1, 2027.
Lights: only where a county page says the tennis courts are lit (16 places). Argyle, McKenney Hills and Woodside pages only say lit courts stay open until 11 p.m.
Left out: Meadowbrook (closed until March 2027, 2 of 4 courts become pickleball) and Brookview (page says 2 lit courts, photos from 2020-22 and 2023-25 show only basketball).
Re-check: Meadowbrook in March 2027; Wheaton Regional closes for a rebuild (county says winter 2026, done spring 2028); Long Branch Local rebuild summer 2027; Wheaton Forest, Woodside and Rosemary Hills work in 2027; prices change each July.
Run: python3 -I _build/cities/make_silver_spring_md.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
MP = "https://montgomeryparks.org/"
PARK, PROJ = MP + "parks-and-trails/", MP + "projects/directory/"
COURTS, POLICY = MP + "services/permits-rentals/sports-courts/", MP + "services/permits-rentals/rules-policies/outdoor-tennis-court-use-permit-policy/"
INDOOR, WHEATON = PARK + "wheaton-regional-park/indoor-tennis-facility/", PARK + "wheaton-regional-park/orebaugh-area/"
W_PROJ, LB_PROJ, WF_PROJ, PICKLE = PROJ + "wheaton-regional-park-courts-and-parking-improvements-at-rubini-athletic-complex/", PROJ + "long-branch-local-park-park-improvements/", PROJ + "wheaton-forest-park-renovation-project/", PROJ + "pickleball-in-montgomery-parks/"
def page(slug): return slug if slug.startswith("https:") else PARK + slug + "/"
W, X = True, False   # the county's page lists a tennis wall
L, N = True, False   # the county's page says the tennis courts have lights

# name, lat, lon, address, courts, lights, tennis wall, courts that also have pickleball lines, page, note
ROWS = {
"Near downtown Silver Spring": [
  ("Bullis Park", 38.9955262, -77.0199117, "8501 Houston St", 1, N, W, 0, "bullis-park", None),
  ("Dale Drive Park", 38.9956873, -77.0078361, "125 Dale Dr", 2, L, X, 0, "dale-drive-park", "The courts are by Sligo Creek, near Piney Branch Road"),
  ("Ellsworth Park", 39.0013035, -77.0243747, "621 Ellsworth Dr", 2, N, X, 0, "ellsworth-park", "There's a dog park here too"),
  ("Jesup Blair Park", 38.9836439, -77.0228642, "900 Jesup Blair Dr", 2, L, X, 0, "jesup-blair-park-2", "Off Georgia Avenue at the D.C. line"),
  ("Long Branch-Arliss Park", 39.0015531, -76.999983, "8810 Garland Ave", 2, N, X, 1, "long-branch-arliss-park", "The pickleball lines are tape"),
  ("Long Branch Local Park", 39.0022847, -76.9976649, "700 Langley Dr", 2, N, X, 0, "long-branch-local-park", "The county plans to start rebuilding this park in summer 2027"),
  ("Montgomery Hills Park", 39.0103292, -77.0441434, "2103 Seminary Rd", 1, N, W, 0, "montgomery-hills-park", None),
  ("Rosemary Hills-Lyttonsville Park", 38.9996119, -77.0502089, "2450 Lyttonsville Rd", 2, N, W, 0, "rosemary-hills-lyttonsville-park", "Listed as accessible. The soccer field is closed through spring 2027. The county's notice doesn't mention the tennis courts"),
  ("Sligo Avenue Park", 38.9907347, -77.0113063, "500 Sligo Ave", 1, N, W, 0, "sligo-avenue-neighborhood-park", None),
  ("Sligo-Bennington Park", 39.0060961, -77.0173542, "599 Bennington Dr", 2, N, W, 0, "sligo-bennington-park", None),
  ("Woodside Park", 38.9994774, -77.033575, "8800 Georgia Ave", 1, N, X, 0, "woodside-park", "The county plans to start work in this park in 2027 and keep the tennis court. See the note about lights"),
], "Forest Glen and Four Corners": [
  ("Argyle Park", 39.0180194, -77.0275658, "1030 Forest Glen Rd", 2, N, X, 2, "argyle-park", "Listed as accessible. See the note about lights"),
  ("General Getty Park", 39.0200493, -77.0435446, "10000 Woodland Ave", 2, N, W, 2, "general-getty-park", None),
  ("Indian Spring Terrace Park", 39.0157447, -77.0093709, "9717 Lawndale Dr", 2, L, W, 2, "indian-spring-terrace-park", "Listed as accessible"),
  ("McKenney Hills Park", 39.0200196, -77.0546724, "2515 Hayden Dr", 2, N, W, 0, "mckenney-hills-park", "See the note about lights"),
  ("North Four Corners Park", 39.026231, -77.016304, "315 University Blvd W", 2, N, W, 0, "north-four-corners-park", None),
  ("Pinecrest Park", 39.021739, -77.003479, "301 St. Lawrence Dr", 2, N, W, 0, "pinecrest-park", None),
], "Wheaton and Kemp Mill": [
  ("Wheaton Regional Park", 39.0488286, -77.0351294, "11715 Orebaugh Ave", 6, L, X, 2, WHEATON, "At the F. Frank Rubini Athletic Complex. These courts are due to close for a rebuild, so call 301-495-2595 before you go"),
  ("Capitol View-Homewood Park", 39.024824, -77.0595524, "2929 Edgewood Rd", 2, N, W, 2, "capitol-view-homewood-park", "Listed as accessible"),
  ("Evans Parkway Park", 39.027825, -77.0436514, "2001 Evans Pkwy", 2, N, W, 0, "evans-parkway-park", None),
  ("Kemp Mill Estates Park", 39.044587, -77.0104405, "120 Claybrook Dr", 2, L, W, 1, "kemp-mill-estates-park", None),
  ("Sligo-Dennis Avenue Park", 39.0268238, -77.0291945, "10200 Sligo Creek Pkwy", 2, L, W, 0, "sligo-dennis-avenue-park", "Listed as accessible"),
  ("Stoneybrook Park", 39.0633369, -77.0831461, "4105 Havard St", 2, L, W, 0, "stoneybrook-park", None),
  ("Wheaton Forest Park", 39.0366938, -77.0421782, "1700 University Blvd W", 2, N, W, 0, "wheaton-forest-park", "The county plans to rebuild this park in 2027"),
], "Glenmont and Layhill": [
  ("Georgian Forest Park", 39.0740703, -77.0594868, "2720 Silverdale Dr", 2, L, W, 0, "georgian-forest-park", None),
  ("Glenfield Park", 39.0668988, -77.0477125, "12800 Layhill Rd", 2, N, W, 0, "glenfield-park", None),
  ("Layhill Village Park", 39.0860879, -77.0416951, "1920 Queensguard Rd", 3, N, W, 0, "layhill-village-park", "Listed as accessible"),
], "Colesville, White Oak and Fairland": [
  ("Martin Luther King, Jr. Recreational Park", 39.0547336, -76.9832403, "1120 Jackson Rd", 3, N, W, 0, "martin-luther-king-jr-recreational-park", "A child care center is being built here until spring 2027. Follow the detour signs"),
  ("Calverton-Galway Park", 39.06564, -76.94521, "3039 Fairland Rd", 2, N, W, 2, "calverton-galway-park", None),
  ("Cannon Road Park", 39.0683687, -76.9926443, "921 Cannon Rd", 2, L, W, 2, "cannon-road-park", None),
  ("Colesville Park", 39.0852797, -76.998643, "610 Hobbs Dr", 2, L, W, 0, "colesville-park", None),
  ("Countryside Park", 39.0873782, -76.9647597, "2150 Countryside Dr", 2, N, X, 0, "countryside-park", None),
  ("Hillandale Park", 39.0302448, -76.9820817, "10615 New Hampshire Ave", 2, L, X, 2, "hillandale-park", None),
  ("Meadowood Park", 39.0638775, -77.0021843, "12810 New Hampshire Ave", 2, L, W, 2, "meadowood-park", None),
  ("Pilgrim Hills Park", 39.063175, -76.980124, "1615 E Randolph Rd", 2, N, W, 0, "pilgrim-hills-park", None),
  ("West Fairland Park", 39.0766287, -76.9655702, "2201 Fairland Rd", 2, L, W, 0, "west-fairland-park", "Listed as accessible"),
], "Cloverly, Spencerville and Ednor": [
  ("Cloverly Park", 39.10793, -76.99217, "900 Briggs Chaney Rd", 2, N, W, 2, "cloverly-park-13", None),
  ("Ednor Park", 39.13608, -76.98698, "17030 Clear Creek Dr", 2, L, W, 2, "ednor-park", None),
  ("Good Hope Park", 39.0967609, -76.9848012, "14715 Good Hope Rd", 2, L, X, 2, "good-hope-park", "Listed as accessible. The softball fields are closed until March 15, 2027"),
  ("Peachwood Park", 39.097189, -76.9981671, "611 Piping Rock Dr", 2, N, W, 1, "peachwood-park", None),
  ("Spencerville Park", 39.1120242, -76.9773832, "15701 Good Hope Rd", 2, L, W, 0, "spencerville-park", None),
  ("Stonegate Park", 39.1023798, -77.0173646, "14920 Notley Rd", 2, N, W, 0, "stonegate-park", None),
]}
OFF = {
  "Meadowbrook Park": "Closed until March 2027. Named in the rules",
  "Brookview Park": "The county's page lists 2 tennis courts, but aerial photos show only basketball courts. Named in the rules",
  "Silver Spring Intermediate Park": "A Takoma Park address just outside the area. Named in the rules",
  "Strathmore Park, East Norbeck Park": "Now a small soccer court and pickleball courts",
  "Public school courts": "No current official page says when anyone can walk on",
  "Clubs, pools, condos, apartments and private schools": "Private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lights, wall, lines, slug, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0, "url": page(slug)}
        if lights: r["lights"] = True
        if wall: r["backboard"] = True
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r)

city = {"city": "Silver Spring", "state": "MD", "gov": "Montgomery Parks", "runs": "The county", "checked": "2027-01-01", "parks_word": "parks", "indoor_miles": 8.5,
  "groups": list(ROWS), "locality": {a: "Silver Spring" for a in ROWS},
  "indoor_pages": [["Maryland", "/indoor-tennis/maryland/"]],
  "words": {"title": "Public tennis courts in Silver Spring, Maryland: map, lights, rules",
    "desc": "{courts} free public tennis courts at {parks} parks in Silver Spring and Wheaton, Maryland: where they are, which have lights and practice walls, and how long you can play. Checked {date}.",
    "lead": "{courts} free public courts at {parks} county parks in and around Silver Spring, Maryland. The county says the tennis courts at 16 of them have lights.",
    "sub": "You don't need a reservation. Courts are first come, first served, and most of the ones with lights stay open until 11 p.m.",
    "indoor_head": "Indoor tennis nearby", "indoor": "Wheaton Indoor Tennis is the county's own center, next to the outdoor courts at Wheaton Regional Park. Anyone can book a court there up to 8 days ahead, for up to two hours a day."},
  "book": {"url": POLICY, "text": "Read the county's court rules", "phone": "301-495-2525", "more": [["Permit prices", COURTS], ["Wheaton indoor courts", INDOOR]]},
  "rules": [
    ["Getting a court", "Walk on. The county's outdoor courts are free and first come, first served."],
    ["When people are waiting", "Play starts and ends on the hour. If a court is empty and nobody is waiting, you can start right away. Give it up at the end of the next full hour if others want it."],
    ["Closing soon", "The six courts at Wheaton Regional Park are due to close this winter for a rebuild. The county expects to finish in spring 2028, with four tennis courts and six pickleball courts. We didn't see a closing notice on the park's page on January 1."],
    ["Closed now", "Meadowbrook Park, 7901 Meadowbrook Lane in Chevy Chase, is closed for tennis until March 2027. Two of its four courts are being turned into pickleball courts. We'll add it when it opens again."],
    ["Hours", "Parks are open from sunrise to sunset. Courts with lights stay open until 11 p.m., when the lights shut off. Four park pages list lights but give sunset as the closing time: Kemp Mill Estates, Meadowood, Spencerville and West Fairland. Call 301-495-2595 before you plan a night match there."],
    ["Lights", "The pages for Argyle, McKenney Hills and Woodside say lit courts are open until 11 p.m., but not which courts. Aerial photos show light poles at the tennis courts at McKenney Hills and Woodside. We couldn't see any at Argyle."],
    ["Permits", "These are for lessons, team practices and tournaments. They cost $10 an hour for Montgomery County residents and $12 for everyone else, and you need to ask at least 10 business days ahead. Call the permits office at 301-495-2525, Monday to Friday, 8:30 a.m. to 5 p.m. Someone with a permit for that hour gets the court."],
    ["Courts that stay open", "Permits can't take more than half of the courts at a local park, or more than three at Wheaton Regional Park."],
    ["Practice walls", "The county lists a tennis wall at 31 of these parks. Look for it in each park's row."],
    ["Pickleball", "15 parks have pickleball lines on a tennis court. Bring your own net or use the tennis net. You can't reserve pickleball courts."],
    ["Lessons", "Teaching on a county court without a permit is against park rules."],
    ["On the court", "No dogs, bikes, skateboards or roller skates. Don't play if there's a sign saying the court is closed or the gate is locked."],
    ["What we counted", "Silver Spring isn't a city with its own parks department, so we used the Census Bureau's outline and the ZIP codes 20901 to 20906 and 20910. That takes in Wheaton, Colesville and Cloverly. Just outside it, Silver Spring Intermediate Park at 7801 Chicago Avenue in Takoma Park has one court with a practice wall."],
    ["Not in our count", "The county's page for Brookview Park lists two tennis courts, but aerial photos show only basketball courts there. We also left out courts at school buildings. We couldn't find a current page that says when anyone can walk on."]],
  "sources": [["Outdoor court rules", POLICY], ["permit prices and hours", COURTS], ["pickleball courts", PICKLE], ["Wheaton court rebuild", W_PROJ], ["Wheaton Forest project", WF_PROJ], ["Long Branch project", LB_PROJ], ["Meadowbrook Park", page("meadowbrook-park")], ["Silver Spring Intermediate Park", page("silver-spring-intermediate-park")], ["Brookview Park", page("brookview-park")], ["Wheaton Indoor Tennis", INDOOR]],
  "source_from": "Montgomery Parks, the county's park agency",
  "source_note": "Each park's own page is linked in its row. We checked every count on aerial photos from 2020 to 2025. Where a page gives no number, we counted the courts on the photo.",
  "labels": [["Downtown", 38.9945, -77.0275], ["Wheaton", 39.0405, -77.0520], ["Kemp Mill", 39.0385, -77.0190], ["White Oak", 39.0430, -76.9880], ["Colesville", 39.0760, -77.0000], ["Cloverly", 39.1085, -77.0080]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(1 for r in parks if r.get("backboard")), sum(r.get("pickleball", 0) for r in parks), sum(1 for r in parks if r.get("pickleball")))
assert got == (86, 42, 36, 16, 31, 27, 15), got
(HERE / "md-silver-spring.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
