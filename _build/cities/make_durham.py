"""Durham, NC: writes nc-durham.json for build_city_pages.py.

Area: the city of Durham. The 12 city parks on Durham Parks and Recreation's tennis court table.
Court counts, lights and lines: the city's court tables (tennis page and court rental page). Addresses, practice walls:
each park's own page. Booking: the city's online list (52 tennis courts at 9 parks). Fees: the city's table for
January 1, 2027. Closings: the city's news of September 21, 2026 and its park closings page.
Courts were counted, and nets and light poles looked for, by eye on aerial photos from February 14, 2025.
All read Dec 28, 2026.
Left out: school and university courts, apartment and neighborhood courts, private clubs, Chapel Hill and Raleigh.
Run: python3 -I _build/cities/make_durham.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = "https://www.dprplaymore.org/"
PARK = SITE + "Facilities/Facility/Details/"
TENNIS = SITE + "332/Tennis"
RENT = SITE + "612/Tennis-Court-Rentals-Online"
FEES = SITE + "622/Athletic-Fields-and-Courts-Rental-Fees"
PICKLE = SITE + "450/Pickleball"
CLOSED = SITE + "531/ParkPlayground-Updates"
ROCK = SITE + "m/newsflash/home/detail/619"
BOOK = "https://anc.apm.activecommunities.com/dprplaymore/reservation/landing/search?locale=en-US&eventTypeIds=42"

# name, page, lat, lon, address, courts, courts with lights, how (book / walk / closed), backboard, note
ROWS = [
  ("Elmira Avenue Park", "Elmira-Avenue-Park-23", 35.96374, -78.90381, "540 Elmira Ave", 8, 8, "book", True, "Courts 1 and 2 are set aside for free open play days"),
  ("Southern Boundaries Park", "Southern-Boundaries-Park-68", 35.95715, -78.92760, "3400 Third Fork Rd", 8, 8, "book", True, "Courts 7 and 8 are set aside for free open play days"),
  ("Whippoorwill Park", "Whippoorwill-Park-79", 36.04730, -78.92264, "1632 Rowemont Dr", 8, 8, "book", False, "Courts 1 and 2 are set aside for free open play days"),
  ("Rock Quarry Park", "Rock-Quarry-Park-60", 36.03298, -78.89906, "701 Stadium Dr", 8, 8, "closed", False, "Closed until early 2027 while the city puts in new lights. After that, courts 1 and 2 are for free open play days"),
  ("Garrett Road Park", "Garrett-Road-Park-28", 35.92192, -78.95963, "6815 Garrett Rd", 6, 6, "book", True, "Court 1 is set aside for free open play days and has pickleball lines too. The restrooms are closed"),
  ("Morreene Road Park", "Morreene-Road-Park-46", 36.00807, -78.95561, "1102 Morreene Rd", 5, 5, "book", True, "Pickleball lines too"),
  ("East End Park", "East-End-Park-20", 35.99775, -78.88493, "1200 N Alston Ave", 4, 4, "book", False, "Parts of the park are fenced off because of lead in the soil. The city says the tennis courts stay open. Demolition work in the park runs from January to June 2027, so check before you go"),
  ("Forest Hills Park", "Forest-Hills-Park-24", 35.97952, -78.91419, "1639 University Dr", 4, 4, "book", True, "Pickleball lines on court 4"),
  ("Bethesda Park", "Bethesda-Park-4", 35.94432, -78.84633, "1816 Stage Rd", 2, 2, "book", False, "Both courts are under a roof and shared with pickleball. Tennis has them Monday, Friday and Saturday 2:30 to 10 PM, and Tuesday, Thursday and Sunday 7 AM to 2:30 PM. No tennis on Wednesday"),
  ("W.D. Hill Recreation Center", "WD-Hill-Recreation-Center-90", 35.98077, -78.90116, "1308 Fayetteville St", 2, 2, "walk", False, "Behind the building. Court 1 is set aside for free open play days. The lines looked faded in February 2025"),
  ("Northgate Park", "Northgate-Park-47", 36.02308, -78.89583, "300 W Club Blvd", 2, 0, "walk", False, "Parts of the park are fenced off because of lead in the soil. The city's closings page doesn't list the tennis courts"),
  ("Oval Drive Park", "Oval-Drive-Park-54", 36.01685, -78.92801, "2200 W Club Blvd", 1, 0, "walk", False, "There are two courts, but the city closed one after a tree fell on it in 2024. Both looked worn in February 2025"),
]
parks = []
for name, page, lat, lon, address, courts, lit, how, wall, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
         "reserve": 0, "walkon": courts if how == "walk" else 0, "url": PARK + page, "note": note}
    if how == "book": r["book"] = BOOK
    if wall: r["backboard"] = True
    parks.append(r)

city = {"city": "Durham", "state": "NC", "checked": "2026-12-28", "parks_word": "city parks", "indoor_miles": 12.5,
  "words": {
    "title": "Public tennis courts in Durham, NC: map, lights, reservations",
    "desc": "{courts} public tennis courts at {parks} city parks in Durham, North Carolina: where they are, which have lights, how to book one, the 2027 prices, and indoor tennis nearby. Checked {date}.",
    "sub": "Book a court online at eight parks, or just walk on at three. The eight courts at Rock Quarry Park are closed until early 2027.",
    "lit_head": "Courts with lights",
    "day_head": "Daylight courts",
    "indoor": "This club in Carrboro, about 12 miles from the middle of Durham, rents its indoor courts to non-members. Its indoor season starts in October.",
    "indoor_head": "Indoor club nearby"},
  "book": {"url": BOOK, "text": "Reserve a court", "phone": "919-560-4355", "more": [["City tennis page", TENNIS], ["Court rentals", RENT], ["2027 court fees", FEES], ["Bethesda court times", PICKLE]]},
  "rules": [
    ["Walk on", "The city says any court that isn't on its online list is first come, first served. That's Northgate, Oval Drive and W.D. Hill."],
    ["Free open play days", "The city also sets some courts aside for free open play, first come, first served: Elmira Avenue 1 and 2, Garrett Road 1, Rock Quarry 1 and 2 (closed for now), Southern Boundaries 7 and 8, W.D. Hill 1, and Whippoorwill 1 and 2. Keep it to an hour when others are waiting. We couldn't find the days posted, so call 919-560-4355."],
    ["Reserve", "From January 1, 2027 a court costs $5 an hour if you live in the city and $10 if you don't. The covered courts at Bethesda cost $10 or $20. The city's pages don't say whether you can walk on to one of these courts when nobody has booked it."],
    ["Lights", "Lights add $5 an hour per court for city residents and $15 for everyone else when you book. For open play, the city says they run on a schedule or come on with a push button."],
    ["Hours", "Each park's page says dawn to dusk. Tennis at Bethesda runs to 10 PM on Monday, Friday and Saturday."],
    ["Closed for now", "Rock Quarry's eight courts closed in September and October 2026 for new lights. The city says they'll stay closed until early 2027. One of the two courts at Oval Drive is closed too, with no date for repairs."],
    ["Kids and pickleball", "Forest Hills, Garrett Road, Rock Quarry, Southern Boundaries and Whippoorwill have lines for players 10 and under. Piney Wood Park has 12 lighted courts only for pickleball."]],
  "sources": [["Tennis page", TENNIS], ["Court rentals page", RENT], ["Court fees", FEES], ["Pickleball page", PICKLE], ["Park closings", CLOSED], ["Rock Quarry news", ROCK], ["Court booking list", BOOK]],
  "source_note": "We checked the courts on aerial photos from February 2025, so a court changed since then may differ.",
  "sources_differ": [
    "Bethesda: the rental page says only court 1 can be booked; the booking list showed both on Dec 28, 2026.",
    "Whippoorwill: 8 courts in the city's table and on the photo, 7 on the booking list (no court 7).",
    "W.D. Hill: on the rental page's court table, missing from the tennis page's table.",
    "Rock Quarry's own page doesn't mention the closing; the city's news of September 21, 2026 does.",
    "Oval Drive: 2 courts in the table; the closings page says one is closed. Counted as 1."],
  "labels": [["Downtown", 35.99621, -78.89881], ["Southpoint", 35.90419, -78.94371], ["Treyburn", 36.11776, -78.86729]],
  "parks": parks, "schools": [],
  "left_off": {
    "Cook Road Park": "One court, not on the city's tennis list, and the park's page doesn't mention tennis.",
    "Audubon Park": "Two courts beside a neighborhood pool, not a city list.",
    "Piney Wood Park": "Pickleball only."}}

courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
got = (courts, len(parks), lit, sum(r["lit"] for r in parks), sum(1 for r in parks if r.get("book")))
assert got == (58, 12, 10, 55, 8), got
(HERE / "nc-durham.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
