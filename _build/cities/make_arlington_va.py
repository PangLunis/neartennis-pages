"""Arlington, Virginia public courts -> _build/cities/va-arlington.json, which build_city_pages.py reads. Arlington is a county that runs its own parks; it has no cities in it.
Every place below lists tennis on its own Arlington County page. Counts come from those pages where they give one, and every court was checked by eye on aerial photos dated February 26, 2025. Pins are ours. All pages read Dec 31, 2026.
Lights: only where a county page says the tennis courts are lit (12 places). Madison Manor, Jamestown, Greenbrier and Maury show no poles on the photo. Quincy, Bon Air, Barcroft and Thomas Jefferson: county pages don't say.
Re-check: Bluemont's 9 courts reopen in fall 2027; prices change each July 1; the shared-court schedules are from October and November 2025.
Run: python3 -I _build/cities/make_arlington_va.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
DPR = "https://www.arlingtonva.us/Government/Departments/Parks-Recreation/"
RENT, WALLS, FEES = DPR + "Rentals/Tennis-Courts", DPR + "Rentals/Tennis-Courts/Tennis-Court-Practice-Walls", DPR + "Rentals/DPR-Fee-Schedule"
TENNIS, DUAL, PICKLE = (DPR + "Programs/Sports/" + x for x in ("Tennis-and-Pickleball/Tennis", "Tennis-and-Pickleball/Dual-Court-Schedule", "Pickleball"))
PARK, CENTER = DPR + "Locations/Parks/", DPR + "Locations/Indoor-Facilities/"
PROJ = "https://www.arlingtonva.us/Government/Projects/Project-Types/Parks-Projects/"
BLUEMONT, REED = PROJ + "Bluemont-Park-Tennis-Courts-Renovations", PROJ + "Walter-Reed-Outdoor-Pickleball-Court-Project"
SCHOOLS = "https://www.apsva.us/wp-content/uploads/sites/57/2025/06/K-7-PIP-1-Financial-Management-Use-of-School-Facilities.pdf"
LIT, REST = "Courts with lights", "Other county courts"
W = {"backboard": True}

# name, lat, lon, address, courts, courts that also have pickleball lines, note, page, more
ROWS = {
LIT: [
  ("Virginia Highlands Park", 38.8580925, -77.0609844, "1600 S Hayes St", 6, 0, "Plus two half courts with practice walls, shared with pickleball", PARK + "Virginia-Highlands-Park", W),
  ("Towers Park", 38.8670186, -77.0771498, "801 S Scott St", 4, 0, "Plus two half courts with practice walls", PARK + "Towers-Park", W),
  ("Fort Scott Park", 38.8466079, -77.0590959, "2800 Fort Scott Dr", 3, 2, "Court 3 is set aside for drop-in tennis every day", PARK + "Fort-Scott-Park", W),
  ("Glebe Road Park", 38.9216263, -77.1255684, "4211 N Old Glebe Rd", 3, 2, "Court 3 is set aside for drop-in tennis every day", PARK + "Glebe-Road-Park", {}),
  ("Marcey Road Park", 38.9111972, -77.1089827, "2722 N Marcey Rd", 3, 2, "Court 1 has the practice wall and is set aside for drop-in tennis every day", PARK + "Marcey-Road-Park", W),
  ("Gunston Park", 38.8465067, -77.0675286, "1401 28th St S", 3, 0, None, PARK + "Gunston-Park", {}),
  ("Hayes Park", 38.8899347, -77.1041115, "1516 N Lincoln St", 2, 2, "Drop-in tennis on Tuesday and Thursday mornings", PARK + "Hayes-Park", {}),
  ("Lyon Village Park", 38.8941628, -77.0947186, "1800 N Highland St", 2, 0, "Court 2 has a practice wall. A sign asks people to use the wall between 8 a.m. and 9 p.m. only", PARK + "Lyon-Village-Park", W),
  ("Stratford Park", 38.8997746, -77.1132874, "4321 Old Dominion Dr", 2, 0, None, PARK + "Stratford-Park", {}),
  ("Tuckahoe Park", 38.8916186, -77.1578928, "2400 N Sycamore St", 2, 0, None, PARK + "Tuckahoe-Park", {}),
  ("Jennie Dean Park", 38.843208, -77.0875898, "3630 27th St S", 1, 0, None, PARK + "Jennie-Dean-Park", {}),
  ("Langston-Brown Community Center", 38.8960712, -77.1257983, "2121 N Culpeper St", 1, 0, None, CENTER + "Langston-Brown-Community-Center-and-Park", {}),
], REST: [
  ("Greenbrier Park", 38.9025561, -77.1418085, "2700 N Greenbrier St", 6, 0, "Home park of Yorktown High School. Open sunrise to sunset", PARK + "Greenbrier-Park", {}),
  ("Quincy Park", 38.8842167, -77.1062252, "1021 N Quincy St", 6, 0, "Open from sunrise until half an hour after sunset", PARK + "Quincy-Park", {}),
  ("Thomas Jefferson Community Center", 38.8697933, -77.0941611, "3501 S 2nd St", 4, 0, "Plus a lit practice wall next to the basketball courts", CENTER + "Thomas-Jefferson-Community-Center", W),
  ("Barcroft Park", 38.8493986, -77.099768, "4200 S Four Mile Run Dr", 2, 0, "Next to the Barcroft Sports & Fitness Center", PARK + "Barcroft-Park", {}),
  ("Bon Air Park", 38.8755024, -77.1330595, "850 N Lexington St", 2, 0, "Open sunrise to sunset", PARK + "Bon-Air-Park", {}),
  ("Jamestown Park", 38.9163509, -77.1415138, "3618 N Dickerson St", 2, 0, "Open sunrise to sunset", PARK + "Jamestown-Park", {}),
  ("Madison Manor Park", 38.8826541, -77.1503391, "6225 12th Rd N", 2, 0, "Open sunrise to sunset", PARK + "Madison-Manor-Park", {}),
  ("Maury Park", 38.8811802, -77.1018644, "3550 Wilson Blvd", 2, 0, "Open sunrise to sunset", PARK + "Maury-Park", {}),
]}
OFF = {
  "Bluemont Park": "9 courts, closed for rebuilding since March 2026. Put back when the county reopens them, expected fall 2027",
  "Walter Reed Park": "Its tennis courts are now 6 courts for pickleball only",
  "Wakefield High School, Kenmore Middle School, Hoffman-Boston Elementary School": "14 courts. No page says when anyone can walk on",
  "Clubs, condos and apartments": "Private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lines, note, url, more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if area == LIT else 0, "reserve": 0, "walkon": 0, "url": url}
        if area == LIT: r["lights"] = True
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r | more)

city = {"city": "Arlington", "state": "VA", "gov": "Arlington County", "runs": "The county", "checked": "2026-12-31", "parks_word": "places", "indoor_miles": 9,
  "groups": list(ROWS), "locality": {a: "Arlington" for a in ROWS},
  "indoor_pages": [["Virginia", "/indoor-tennis/virginia/"], ["Washington, DC", "/indoor-tennis/washington-dc/"]],
  "words": {"title": "Public tennis courts in Arlington, Virginia: map, lights, prices",
    "desc": "{courts} public tennis courts at {parks} places in Arlington, Virginia: where they are, which have lights and practice walls, and what a reservation costs. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Arlington, Virginia. The county says the tennis courts are lit at 12 of them.",
    "sub": "Reserving a court costs $12 an hour for Arlington County residents and $24 for everyone else. Courts nobody has reserved are first come, first served.",
    "indoor_head": "Indoor tennis nearby", "indoor": "The YMCA is the only one of these in Arlington, and you can only play there as a member's guest. Three are in Washington, DC, and one is in Falls Church."},
  "book": {"url": RENT, "text": "Reserve on the county's tennis page", "phone": "703-228-4747", "more": [["Shared court schedules", DUAL], ["Fee list", FEES]]},
  "rules": [
    ["Reserving a court", "You can book online for 60 or 90 minutes, from 14 days ahead up to 24 hours ahead. For questions, call 703-228-4747. If you need help during your reservation on a weekend, or after 5 p.m. on a weekday, call 571-238-0265."],
    ["Hours", "County courts are open from sunrise to sunset, and courts with lights close at 10 p.m. For closings because of weather, call 703-228-4715."],
    ["Shared with pickleball", "Fort Scott, Glebe Road, Hayes and Marcey Road have courts with lines for both games. The county posts a weekly schedule for each park that shows which hours are for drop-in tennis, drop-in pickleball or reservations. The ones online now are from October and November 2025, so check for a newer one before you go."],
    ["When people are waiting", "On the shared courts, two players get 60 minutes and four players get 90. Someone with a reservation goes first."],
    ["Practice walls", "Lyon Village, Marcey Road, Thomas Jefferson, Towers and Virginia Highlands have walls to hit against, and the county says those are all lit. Fort Scott's page lists one too. Keep it to 30 minutes when others are waiting. At Virginia Highlands it's an hour for singles and an hour and a half for doubles."],
    ["Lights", "We only list lights where a county page says the tennis courts have them. On an aerial photo from February 2025 we saw no light poles at Greenbrier, Jamestown, Madison Manor or Maury. For Quincy, Thomas Jefferson, Barcroft and Bon Air we couldn't find out, so call 703-228-4747 before you plan a night match there."],
    ["Closed right now", "The nine courts at Bluemont Park, 601 N Manchester St, closed in March 2026 while the county rebuilds them. It expects to finish in fall 2027. They aren't in our count."],
    ["No longer tennis", "The courts at Walter Reed Park are now six courts for pickleball only."],
    ["School courts", "We left out 14 courts at Wakefield High, Kenmore Middle and Hoffman-Boston Elementary. School rules say the county parks department schedules tennis courts at schools, but we couldn't find any hours when anyone can walk on."],
    ["Lessons", "Anyone who teaches on a county court needs a contract with the county."]],
  "sources": [["Reserving tennis courts", RENT], ["practice walls", WALLS], ["fee list from July 2026", FEES], ["tennis in Arlington", TENNIS], ["shared court schedules", DUAL], ["pickleball courts", PICKLE], ["Bluemont Park courts project", BLUEMONT], ["Walter Reed Park project", REED], ["rules for school grounds (PDF)", SCHOOLS]],
  "source_from": "Arlington County and Arlington Public Schools",
  "source_note": "Each place's own page is linked in its row. We checked every count on aerial photos from February 2025.",
  "labels": [["Clarendon", 38.8868, -77.0953], ["Ballston", 38.8815, -77.1130], ["Rosslyn", 38.8968, -77.0716], ["Crystal City", 38.8575, -77.0510], ["Shirlington", 38.8410, -77.0870], ["Pentagon", 38.8719, -77.0563], ["Westover", 38.8850, -77.1420], ["National Airport", 38.8521, -77.0400]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(1 for r in parks if r.get("backboard")), sum(r.get("pickleball", 0) for r in parks))
assert got == (58, 20, 32, 12, 6, 8), got
(HERE / "va-arlington.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
