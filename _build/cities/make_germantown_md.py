"""Germantown, Maryland public courts -> _build/cities/md-germantown.json, which build_city_pages.py reads. Germantown has no city government: Montgomery Parks, the county's park agency, runs the parks.
Area: the Census place plus ZIP codes 20874, 20876, 20871 (Clarksburg), 20872 (Damascus) and 20841 (Boyds) (md-germantown.land.geojson).
County counts come from each park's own Montgomery Parks page, the TennisPlex count from its own site. Every court was checked by eye on aerial photos from 2025. Pins are ours. All pages read Jan 1, 2027.
Lights: Damascus (county page says the tennis courts are lit), TennisPlex (its own site), Clarksburg (page says lit courts close at 11, photo shows poles at the tennis courts). Ridge Road's page has the same line but no poles were seen at its tennis court, so it isn't counted as lit.
Left out: South Germantown Recreational Park (2 courts closed for repairs since Aug 31, 2026, no end date) and Fox Chapel Park (being rebuilt, one tennis court planned).
Re-check: South Germantown reopening; Fox Chapel early 2027; TennisPlex prices each August (its rates page is for 2026-2027); county permit prices each July.
Run: python3 -I _build/cities/make_germantown_md.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
MP = "https://montgomeryparks.org/"
PARK, PROJ = MP + "parks-and-trails/", MP + "projects/directory/"
COURTS, POLICY = MP + "services/permits-rentals/sports-courts/", MP + "services/permits-rentals/rules-policies/outdoor-tennis-court-use-permit-policy/"
FOX, PICKLE = PROJ + "fox-chapel-park-playground-renovation/", PROJ + "pickleball-in-montgomery-parks/"
TP = "https://www.montgomerytennisplex.com/"
RATES, TPRULES, FAQ = TP + "2026-2027-spot-tennis-court-rates", TP + "tennis-court-rules", TP + "faqs"
def page(slug): return slug if slug.startswith("https:") else PARK + slug + "/"
W, X = True, False   # the county's page lists a tennis wall
L, N = True, False   # the tennis courts have lights

# name, lat, lon, address, town, courts, lights, tennis wall, courts that also have pickleball lines, page, note, more
ROWS = {
"Germantown": [
  ("Fountain Hills Park", 39.1631805, -77.2780815, "18801 Liberty Mill Rd", None, 2, N, X, 0, "fountain-hills-park", None, {}),
  ("Gunner's Branch Park", 39.1601095, -77.2597264, "18509 Cinnamon Dr", None, 2, N, W, 0, "gunners-branch-park", "The courts are in the woods", {}),
  ("Leaman Park", 39.170991, -77.2926873, "14021 Eternity Rd", None, 2, N, X, 0, "leaman-park", None, {}),
  ("Ridge Road Recreational Park", 39.2084497, -77.2427568, "21155 Frederick Rd", None, 1, N, X, 1, "ridge-road-recreational-park", "See the note about lights", {}),
  ("South Gunner's Branch Park", 39.1511124, -77.273132, "12919 Prairie Knoll Ct", None, 2, N, X, 1, "south-gunners-branch-park", None, {}),
  ("Waters Landing Park", 39.1952903, -77.2743145, "13701 Waters Landing Dr", None, 2, N, W, 0, "waters-landing-park", None, {}),
], "Clarksburg, Damascus and Darnestown": [
  ("Clarksburg Park", 39.2255212, -77.2638213, "22501 Wims Rd", "Clarksburg", 2, L, W, 0, "clarksburg-park", "At Frederick Road, Route 355. See the note about lights", {}),
  ("Damascus Recreational Park", 39.2448265, -77.2228834, "23723 Kings Valley Rd", "Damascus", 2, L, X, 2, "damascus-recreational-park", None, {}),
  ("Darnestown Local Park", 39.1071192, -77.2950166, "14211 Darnestown Rd", "Darnestown", 2, N, X, 2, "darnestown-local-park", "Listed as accessible", {}),
  ("Moyer Road Park", 39.265906, -77.2087839, "10000 Moyer Rd", "Damascus", 2, N, W, 1, "moyer-road-park", None, {}),
  ("Piedmont Woods Park", 39.2475572, -77.2679102, "12835 Snowden Farm Pkwy", "Clarksburg", 2, N, X, 2, "piedmont-woods-park", "There's a dog park here too", {}),
], "Pay by the hour": [
  ("Montgomery TennisPlex", 39.152597, -77.30566, "18010 Central Park Cir", "Boyds", 4, L, X, 0, TP, "Outdoor hard courts at the entrance to South Germantown Recreational Park. $20 or $28 an hour plus 8%, no membership needed. Ten more courts are indoors", {"book": RATES, "phone": "240-477-4430", "reserve": 4}),
]}
OFF = {
  "South Germantown Recreational Park": "2 courts, closed for repairs since about August 31, 2026. Named in the rules",
  "Fox Chapel Park": "Being rebuilt, with one tennis court in the new design. Named in the rules",
  "Public school courts, Montgomery College": "No page we can use says when anyone can walk on",
  "Clubs, pools, condos and neighborhood associations": "Private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, town, courts, lights, wall, lines, slug, note, more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0, "url": page(slug)}
        if town: r["town"] = town
        if lights: r["lights"] = True
        if wall: r["backboard"] = True
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        r.update(more)
        parks.append(r)

city = {"city": "Germantown", "state": "MD", "gov": "Montgomery Parks", "runs": "The county", "checked": "2027-01-01", "parks_word": "places", "indoor_miles": 15.5,
  "groups": list(ROWS), "locality": {a: "Germantown" for a in ROWS},
  "indoor_pages": [["Maryland", "/indoor-tennis/maryland/"]],
  "words": {"title": "Public tennis courts in Germantown, Maryland: map, lights, rules",
    "desc": "{courts} public tennis courts at {parks} places in Germantown, Clarksburg and Damascus, Maryland: where they are, which are free, which have lights, and how long you can play. Checked {date}.",
    "lead": "{courts} public courts at {parks} places in and around Germantown, Maryland. 21 are free county courts. The other four are rented by the hour at Montgomery TennisPlex.",
    "sub": "You don't need a reservation at the county parks. Courts there are first come, first served. Three places have lights for night play.",
    "indoor_head": "Indoor tennis nearby", "indoor": "Montgomery TennisPlex has 10 indoor hard courts under three bubbles, and you don't need a membership. An hour costs $34 on weekdays before 4 p.m. and $55 at the busiest times, plus 8%. After 9 p.m. it's $28. The other four are about 12 to 17 miles from the middle of Germantown in a straight line."},
  "book": {"url": POLICY, "text": "Read the county's court rules", "phone": "301-495-2525", "more": [["Permit prices", COURTS], ["TennisPlex prices and booking", RATES]]},
  "rules": [
    ["Getting a county court", "Walk on. The county's outdoor courts are free and first come, first served."],
    ["When people are waiting", "Play starts and ends on the hour. If a court is empty and nobody is waiting, you can start right away. Give it up at the end of the next full hour if others want it."],
    ["Renting at the TennisPlex", "Every court has to be reserved and paid for before you play. You can book up to 72 hours ahead, for one or two hours. Outdoor courts cost $20 an hour Monday to Friday before 4 p.m. and $28 at all other times, plus 8%. Cancel at least 24 hours ahead or you pay in full. It's open 6 a.m. to 11 p.m. every day, with shorter hours on some holidays."],
    ["TennisPlex shoes", "Wear tennis shoes with soles that don't leave marks. Running shoes aren't allowed."],
    ["Closed now", "The two courts at South Germantown Recreational Park closed for repairs around August 31, 2026. The county says it isn't sure how long that will take. Fox Chapel Park, 19129 Staleybridge Road, is being rebuilt, and the county expects to finish this winter. The new plan has one tennis court. We'll add both when they open."],
    ["Hours", "County parks are open from sunrise to sunset. Courts with lights stay open until 11 p.m., when the lights shut off."],
    ["Lights", "The county says the tennis courts at Damascus Recreational Park have lights. The pages for Clarksburg Park and Ridge Road Recreational Park say lit courts close at 11 p.m., but not which courts. Aerial photos show light poles at the tennis courts at Clarksburg. We couldn't see any at Ridge Road's tennis court, so we don't count it as lit. Call 301-495-2595 before you plan a night match."],
    ["Permits", "These are for lessons, team practices and tournaments on county courts. They cost $10 an hour for Montgomery County residents and $12 for everyone else, and you need to ask at least 10 business days ahead. Call the permits office at 301-495-2525, Monday to Friday, 8:30 a.m. to 5 p.m. Someone with a permit for that hour gets the court."],
    ["Courts that stay open", "At local parks, permits can't take more than half of the courts."],
    ["Practice walls", "The county lists a tennis wall at four of these parks: Clarksburg, Gunner's Branch, Moyer Road and Waters Landing."],
    ["Pickleball", "Six of the county parks have pickleball lines on a tennis court. Bring your own net or use the tennis net. You can't reserve pickleball courts."],
    ["Lessons", "Teaching on a county court without a permit is against park rules. The TennisPlex has its own lessons and doesn't allow outside coaching."],
    ["On the court", "No dogs, bikes, skateboards or roller skates. Don't play if there's a sign saying the court is closed or the gate is locked."],
    ["What we counted", "Germantown isn't a city with its own parks department, so we used the Census Bureau's outline and the ZIP codes 20874, 20876, 20871, 20872 and 20841. That takes in Clarksburg, Damascus, Darnestown and Boyds."],
    ["Not in our count", "We left out the courts at public schools and at Montgomery College. We couldn't find a page that says when anyone can walk on."]],
  "sources": [["Outdoor court rules", POLICY], ["permit prices and hours", COURTS], ["pickleball courts", PICKLE], ["South Germantown Recreational Park", page("south-germantown-recreational-park")], ["Fox Chapel Park rebuild", FOX], ["TennisPlex prices", RATES], ["TennisPlex court rules", TPRULES], ["TennisPlex questions and answers", FAQ]],
  "source_from": "Montgomery Parks, the county's park agency, and Montgomery TennisPlex",
  "source_note": "Each park's own page is linked in its row. We checked every count on aerial photos from 2025.",
  "labels": [["Germantown", 39.1790, -77.2640], ["Clarksburg", 39.2370, -77.2840], ["Damascus", 39.2860, -77.2060], ["Darnestown", 39.0945, -77.3150], ["Boyds", 39.1830, -77.3250]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(1 for r in parks if r.get("backboard")), sum(r.get("pickleball", 0) for r in parks), sum(1 for r in parks if r.get("pickleball")))
assert got == (25, 12, 8, 3, 4, 9, 6), got
(HERE / "md-germantown.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
