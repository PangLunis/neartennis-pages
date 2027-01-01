"""Bethesda, Maryland public courts -> _build/cities/md-bethesda.json, which build_city_pages.py reads. Bethesda has no city government: Montgomery Parks, the county's park agency, runs the parks.
Area: the Census place plus the Bethesda post office ZIP codes 20814, 20816 and 20817 (md-bethesda.land.geojson).
Every place below lists tennis on its own Montgomery Parks page. Counts come from those pages, except Cabin John, which we counted. Every court was checked by eye on aerial photos from February and March 2025. Pins are ours. All pages read Dec 31, 2026.
Lights: only where a county page says the tennis courts are lit (3 places). Burning Tree and Maplewood-Alta Vista pages only say lit courts stay open until 11 p.m.
Re-check: Maplewood-Alta Vista is rebuilt from summer 2027; Glen Mar's project; prices change each July.
Run: python3 -I _build/cities/make_bethesda_md.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
MP = "https://montgomeryparks.org/"
PARK = MP + "parks-and-trails/"
COURTS, POLICY = MP + "services/permits-rentals/sports-courts/", MP + "services/permits-rentals/rules-policies/outdoor-tennis-court-use-permit-policy/"
LIT, REST = "Courts with lights", "Other county courts"
W = {"backboard": True}
INDOOR, PICKLE = PARK + "cabin-john-regional-park/indoor-tennis-center/", MP + "projects/directory/pickleball-in-montgomery-parks/"
MAPLEWOOD = MP + "projects/directory/maplewood-alta-vista-park-renovations/"
def page(slug): return PARK + slug + "/"

# name, lat, lon, address, courts, courts that also have pickleball lines, note, page, more
ROWS = {
LIT: [
  ("Cabin John Regional Park", 39.0301, -77.1503, "7400 Tuckerman Ln", 9, 0, "By the ball fields at 10600 Westlake Drive, in three groups of three", page("cabin-john-regional-park"), {}),
  ("Fleming Park", 39.019811, -77.1106851, "9929 Fleming Ave", 2, 0, None, page("fleming-park"), W),
  ("Whittier Woods Park", 38.9826726, -77.1281369, "7400 Whittier Blvd", 2, 1, "The pickleball lines are tape. The courts are behind the Whittier Woods Center", page("whittier-woods-park"), {}),
], REST: [
  ("Norwood Park", 38.9761718, -77.0933859, "4700 Norwood Dr", 5, 0, "The county's page says the basketball courts have lights, but not the tennis courts", page("norwood-park"), W),
  ("Ayrlawn Park", 39.0047356, -77.1180174, "5652 Oakmont Ave", 2, 0, "Listed as accessible", page("ayrlawn-local-park"), W),
  ("Burning Tree Park", 38.991079, -77.1423917, "7904 Beechtree Rd", 2, 0, "Listed as accessible. See the note about lights above", page("burning-tree-park"), W),
  ("Fernwood Park", 39.00947, -77.1375, "6708 Michaels Dr", 2, 0, "Watch the signs about parking on the streets around it", page("fernwood-park"), W),
  ("Greenwich Park", 38.9940862, -77.1088694, "8400 Old Georgetown Rd", 2, 0, None, page("greenwich-park"), W),
  ("Hillmead Park", 38.9966202, -77.1250032, "8609 Ridge Rd", 2, 0, None, page("hillmead-park"), W),
  ("Lynnbrook Park", 38.9914217, -77.0849942, "8008 Newdale Rd", 2, 0, None, page("lynnbrook-park"), W),
  ("Maplewood-Alta Vista Park", 39.0127987, -77.1065841, "5209 Alta Vista Rd", 2, 0, "The county plans to start rebuilding this park in summer 2027. See the note about lights above", page("maplewood-alta-vista-park"), W),
  ("Merrimac Park", 38.9731009, -77.1314351, "6415 Winston Dr", 2, 0, "Listed as accessible. Open again after the county rebuilt the park", page("merrimac-park"), W),
  ("Sangamore Park", 38.9523729, -77.1236492, "4802 Sangamore Rd", 2, 0, None, page("sangamore-park"), W),
  ("Stratton Park", 39.0205483, -77.1369091, "9925 Harrogate Rd", 2, 0, None, page("stratton-park"), W),
  ("Westmoreland Hills Park", 38.9514066, -77.108925, "5315 Elliott Rd", 2, 0, None, page("westmoreland-hills-park"), W),
  ("Woodacres Park", 38.9668195, -77.1208058, "5850 Wynnwood Rd", 2, 0, "The grass field is closed through March 2027. The county's notice doesn't mention the courts", page("woodacres-park"), W),
  ("Battery Lane Park", 38.992064, -77.1003472, "4960 Battery Ln", 1, 0, "The Bethesda Trolley Trail runs through the park", page("battery-lane-park"), W),
  ("Brookmont Park", 38.944412, -77.1201427, "4232 Silverwood Ln", 1, 0, "The county's page gives the town as Cabin John", page("brookmont-park"), W),
  ("Glen Mar Park", 38.9618155, -77.1195319, "5900 Massachusetts Ave", 1, 0, "The county is planning work on the paths and playground. Signs will say if anything is closed", page("glen-mar-park"), W),
]}
OFF = {
  "Bradley Park": "2 courts that belong to the public schools. The county park page says so. No page says when anyone can walk on",
  "Leland Park, Seven Locks Park, Chevy Chase Park": "Chevy Chase and Cabin John addresses. Leland and Seven Locks are named in the rules",
  "Public school courts": "No current official page says when anyone can walk on",
  "Clubs, condos, apartments and private schools": "Private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lines, note, url, more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if area == LIT else 0, "reserve": 0, "walkon": 0, "url": url}
        if area == LIT: r["lights"] = True
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r | more)

city = {"city": "Bethesda", "state": "MD", "gov": "Montgomery Parks", "runs": "The county", "checked": "2026-12-31", "parks_word": "parks", "indoor_miles": 7.9,
  "groups": list(ROWS), "locality": {a: "Bethesda" for a in ROWS},
  "indoor_pages": [["Maryland", "/indoor-tennis/maryland/"], ["Virginia", "/indoor-tennis/virginia/"]],
  "words": {"title": "Public tennis courts in Bethesda, Maryland: map, lights, rules",
    "desc": "{courts} free public tennis courts at {parks} parks in Bethesda, Maryland: where they are, which have lights and practice walls, and how long you can play. Checked {date}.",
    "lead": "{courts} free public courts at {parks} parks in Bethesda, Maryland. The county says the tennis courts at three of them have lights.",
    "sub": "You don't need a reservation. Courts are first come, first served, and the ones with lights stay open until 11 p.m.",
    "indoor_head": "Indoor tennis nearby", "indoor": "Pauline Betz Addie is the county's own indoor center, and it's in Bethesda. Anyone can book a court there up to 8 days ahead, for up to two hours a day. Two of the others are in Maryland and two are in Virginia."},
  "book": {"url": POLICY, "text": "Read the county's court rules", "phone": "301-495-2525", "more": [["Permit prices", COURTS], ["Pauline Betz Addie indoor courts", INDOOR]]},
  "rules": [
    ["Getting a court", "Walk on. The county's outdoor courts are free and first come, first served."],
    ["When people are waiting", "Play starts and ends on the hour. If a court is empty and nobody is waiting, you can start right away. Give it up at the end of the next full hour if others want it."],
    ["Hours", "Parks are open from sunrise to sunset. Courts with lights stay open until 11 p.m., when the lights shut off."],
    ["Lights", "Cabin John, Fleming and Whittier Woods are the only parks here where the county says the tennis courts have lights. The pages for Burning Tree and Maplewood-Alta Vista say lit courts are open until 11 p.m., but not which courts. We saw no light poles at Burning Tree on aerial photos. Call 301-495-2595 before you plan a night match at either one."],
    ["Permits", "These are for lessons, team practices and tournaments. They cost $10 an hour for Montgomery County residents and $12 for everyone else, and you need to ask at least 10 business days ahead. Call the permits office at 301-495-2525, Monday to Friday, 8:30 a.m. to 5 p.m. Someone with a permit for that hour gets the court."],
    ["Courts that stay open", "At local parks, permits can't take more than half of the courts. At Cabin John they can take up to six, and one group of courts stays open to the public."],
    ["Practice walls", "The county lists a tennis wall at every park here except Cabin John and Whittier Woods."],
    ["Pickleball", "Whittier Woods has pickleball lines taped on one tennis court. Seven Locks Park, just outside Bethesda, has two courts only for pickleball. You can't reserve pickleball courts."],
    ["Lessons", "Teaching on a county court without a permit is against park rules."],
    ["On the court", "No dogs, bikes, skateboards or roller skates. Don't play if there's a sign saying the court is closed or the gate is locked."],
    ["Just outside Bethesda", "Bethesda isn't a city with its own parks department, so we used the Census Bureau's outline and the ZIP codes 20814, 20816 and 20817. Close by, Leland Park at 4300 Elm Street in Chevy Chase has two courts. Seven Locks Park at 6922 Seven Locks Road in Cabin John has two with lights."],
    ["School courts", "The two courts at Bradley Park, 8703 Hartsdale Avenue, belong to the public schools, so they aren't in our count. We left out courts at school buildings too. We couldn't find a current page that says when anyone can walk on."]],
  "sources": [["Outdoor court rules", POLICY], ["permit prices and hours", COURTS], ["pickleball courts", PICKLE], ["Maplewood-Alta Vista project", MAPLEWOOD], ["Bradley Park", page("bradley-park")], ["Leland Park", page("leland-park")], ["Seven Locks Park", page("seven-locks-park")], ["Pauline Betz Addie Tennis Center", INDOOR]],
  "source_from": "Montgomery Parks, the county's park agency",
  "source_note": "Each park's own page is linked in its row. We checked every count on aerial photos from early 2025. Cabin John's page doesn't give a number, so we counted its nine courts on the photo.",
  "labels": [["Downtown", 38.9845, -77.0975], ["NIH", 39.0010, -77.1040], ["Westfield Montgomery", 39.0245, -77.1405], ["Carderock Springs", 38.9808, -77.1785]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(1 for r in parks if r.get("backboard")), sum(r.get("pickleball", 0) for r in parks))
assert got == (45, 19, 13, 3, 17, 1), got
(HERE / "md-bethesda.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
