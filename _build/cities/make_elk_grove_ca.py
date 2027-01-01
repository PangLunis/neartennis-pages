"""Elk Grove, California public courts -> _build/cities/ca-elk-grove.json, which build_city_pages.py reads.
Elk Grove's parks belong to the Cosumnes Community Services District (Cosumnes CSD), not the city. The city's own site turns Claude away, so it isn't read or linked. In-Shape's site did the same on January 1, 2027, so it isn't linked either.
Places: all of the district's park pages were read on January 1, 2027. Seventeen list tennis courts, all inside the city limits.
Counts: made on aerial photos from February and March 2026. They match the district at Bartholomew (4) and Oasis (2), where it gives a number, and at Batey (three, in a photo caption).
Lights: the district's pages list lighted tennis courts at Bartholomew and Oasis only.
Houde Park (2 courts): its page says the tennis courts are closed for repairs, so it isn't counted.
Zimbelman Park: the district's capital plan says "Tennis Courts not installed". Mendes Ranch Park: the plan approved in November 2026 has pickleball and no tennis.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_elk_grove_ca.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.cosumnescsd.gov/"
RENT = S + "401/Sport-Facilities"
LIST = S + "596/Parks-List"
RULES = S + "1435/Parks-Recreation-Regulations"
ORD = S + "DocumentCenter/View/1599/Cosumnes-CSD-Parks-and-Recreation-Regulations-Ordinance-15-PDF"
PICKLE = S + "1410/Pickleball"
YOUTH = S + "1283/Youth-Tennis"
LC = "https://www.sparetimesportsclubs.com/clubs/laguna-creek/"
SI = "https://www.sparetimesportsclubs.com/indoors/"
two = "Two pickleball courts are marked on the tennis courts"
four = "Four pickleball courts are marked on the tennis courts, and pickleball players bring their own nets"

# name, lat, lon, address, zip, courts, lit, page, note
ROWS = [
  ("Bartholomew Sports Park", 38.391529, -121.423652, "10150 Franklin High Rd", "95757", 4, 4, "584/Bartholomew-Sports-Park", "The district's youth tennis classes are held here and at Oasis Park"),
  ("Oasis Park", 38.393839, -121.407526, "8015 Poppy Ridge Rd", "95757", 2, 2, "1219/Oasis-Park", "Six separate pickleball courts with lights as well"),
  ("Batey Park", 38.418943, -121.423779, "6820 Seasons Dr", "95758", 3, 0, "588/Batey-Park", two),
  ("Backer Park", 38.380420, -121.429696, "10400 Stathos Dr", "95757", 2, 0, "567/Backer-Park", None),
  ("Fite Park", 38.430006, -121.454044, "4312 Careyback Ave", "95758", 2, 0, "580/Fite-Park", None),
  ("Foulks Park", 38.416552, -121.409491, "9433 Trenholm Dr", "95758", 2, 0, "583/Foulks-Park", None),
  ("Horseshoe Park", 38.401900, -121.407124, "9800 Denali Cir", "95757", 2, 0, "714/Horseshoe-Park", two),
  ("Johnson Park", 38.411991, -121.465508, "9645 Lakepoint Dr", "95758", 2, 0, "637/Johnson-Park", None),
  ("Jones Park", 38.444517, -121.381319, "8840 Shasta Lily Dr", "95624", 2, 0, "648/Jones-Park", None),
  ("Kammerer Park", 38.382278, -121.378175, "8801 Upbeat Way", "95757", 2, 0, "877/Kammerer-Park", four),
  ("Miwok Park", 38.415541, -121.403333, "9344 Village Tree Dr", "95758", 2, 0, "640/Miwok-Park", "The district calls these junior tennis, but they look full size on a 2026 photo"),
  ("Mix Park", 38.433553, -121.377299, "8770 Goldy Glen Way", "95624", 2, 0, "650/Mix-Park", two),
  ("Simpson Park", 38.415395, -121.341146, "9565 Crisswell Dr", "95624", 2, 0, "632/Simpson-Park", two),
  ("Van Doren Park", 38.420138, -121.363147, "9100 Neponset Dr", "95624", 2, 0, "652/Van-Doren-Park", two),
  ("Wackman Park", 38.429189, -121.440864, "5851 Laguna Quail Dr", "95758", 2, 0, "654/Wackman-Park", four),
  ("Womack Park", 38.414600, -121.452815, "9340 Castleview Dr", "95758", 2, 0, "657/Womack-Park", two),
]
parks = []
for name, lat, lon, address, z, courts, lit, page, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": S + page}
    if lit: r["lights"] = True
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Elk Grove", "state": "CA", "gov": "Cosumnes CSD", "runs": "The park district", "checked": "2027-01-01", "parks_word": "parks",
  "words": {"title": "Public tennis courts in Elk Grove, California: map, lights, hours",
    "desc": "{courts} public tennis courts at {parks} parks in Elk Grove, California: where they are, which have lights, when parks are open, how to rent a court and youth classes. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Elk Grove, California. Six of them have lights, at Bartholomew Sports Park and Oasis Park.",
    "sub": "The Cosumnes Community Services District runs these parks, not the city. Parks open at sunrise and close one hour after sunset unless a sign says otherwise.",
    "lit_head": "Courts with lights", "day_head": "Courts without lights"},
  "book": {"url": RENT, "text": "Court rentals", "phone": "916-405-5600", "more": [["List of parks", LIST]]},
  "rules": [
    ["Just want to play?", "We found nothing on the park district's pages that says you have to book for a casual game. If someone with a permit for the court shows up, the district's rules say you have to leave it to them."],
    ["Renting a court", "The park district rents out outdoor courts. Send in the application 7 to 10 days ahead. The page doesn't give prices, so call 916-405-5600 and ask about the court you want."],
    ["Lights", "The park district lists lights on all four tennis courts at Bartholomew Sports Park and both at Oasis Park. We didn't find how late they stay on, so call before you plan a night match."],
    ["Closed for repairs", "The two courts at Houde Park are closed for repairs, according to the park's page. It doesn't say when they'll reopen, so they aren't in our count."],
    ["Youth classes", "The park district runs tennis classes for ages 6 to 18 at Oasis and Bartholomew. Its winter and spring 2027 guide lists them, and you sign up online."],
    ["Pickleball", "Eight of these parks have pickleball courts marked on the tennis courts, so you may be sharing. The rules say the courts are for racquet sports only."],
    ["Private clubs", "Laguna Creek Sports Club has 19 outdoor courts with lights for its members and their guests. In-Shape Elk Grove is a membership club too, so ask there about guest passes before you go."],
    ["Indoor tennis", "The closest indoor courts we know of are at Spare Time Indoors in Gold River. It has four, for members of the Spare Time clubs and their guests."],
    ["School courts", "Several Elk Grove high schools have tennis courts. We found nothing official about public play on them, so they aren't counted here."]],
  "sources": [["Cosumnes CSD: list of parks", LIST], ["Cosumnes CSD: court and field rentals", RENT], ["Cosumnes CSD: park rules", RULES], ["Cosumnes CSD: Ordinance 15 (PDF)", ORD], ["Cosumnes CSD: pickleball courts", PICKLE],
    ["Cosumnes CSD: youth tennis", YOUTH], ["Cosumnes CSD: Houde Park", S + "603/Houde-Park"], ["Laguna Creek Sports Club", LC], ["Spare Time Indoors", SI]],
  "source_from": "these public pages",
  "source_note": "We also counted every court on aerial photos from February and March 2026.",
  "labels": [["Hwy 99", 38.4020, -121.3835], ["Laguna Blvd", 38.4262, -121.4680], ["Elk Grove Blvd", 38.4068, -121.3490], ["Franklin Blvd", 38.3998, -121.4315], ["Sheldon Rd", 38.4380, -121.3250], ["Bond Rd", 38.4236, -121.3210]],
  "parks": parks, "schools": [],
  "left_off": {"Houde Park": "2 courts, closed for repairs",
    "Zimbelman Park": "The district's capital plan says its tennis courts were never installed",
    "Laguna Creek Sports Club, In-Shape Elk Grove": "Membership clubs",
    "38.4097,-121.4349": "2 lit courts, owner not confirmed",
    "Monterey Trail, Cosumnes Oaks, Pleasant Grove, Laguna Creek, Franklin and Elk Grove high schools": "School courts; no word on free public use",
    "Glenbrooke by Del Webb": "Private community"}}

assert len(parks) == 16 and sum(p["courts"] for p in parks) == 35 and sum(p["lit"] for p in parks) == 6
assert sum("marked on the tennis courts" in p.get("note", "") for p in parks) == 8
(HERE / "ca-elk-grove.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("parks", len(parks), "courts", sum(p["courts"] for p in parks), "lit", sum(p["lit"] for p in parks))
