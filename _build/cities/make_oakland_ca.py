"""Oakland, California public courts -> _build/cities/ca-oakland.json, which build_city_pages.py reads.
Places and counts: the city's Parks Inventory and Assessment (draft, June 2025), which lists 27 lighted and 4 unlighted tennis courts at 12 places. Every one was looked at on aerial photos from January or March 2026, and the counts agree.
Lights: the same inventory, except Athol Plaza and Chabot. The inventory calls those lighted, but the city's booking pages say the courts have no lighting, so they're down as unlit.
Left out: San Antonio, Concordia and Arroyo Viejo parks (an older city list has tennis there; the inventory doesn't and the 2026 photos show none) and Laney College (portable buildings on the courts, March 2026).
Davie Tennis Stadium is just over the line in Piedmont, but Oakland owns and runs it.
Fees: the city's Master Fee Schedule for 2026-27, section D, Tennis.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_oakland_ca.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
O = "https://www.oaklandca.gov/"
BOOK = "https://cityofoakland.perfectmind.com/23603/Reports/BookMe4FacilityList/List?widgetId=ef709cfd-55bf-4afc-b375-1be4775ff667&calendarId=e4facb93-38df-44e3-8e2e-db4778408327"
INV = O + "files/assets/city/v/1/2025.06.12-oakland-parks-inventory-and-assessment-report-draft.pdf"
FEES = O + "files/assets/city/v/2/finance/documents/financial-reporting/master-fee-schedules/fiscal-year-2026-27-adopted-mfs.pdf"
PARKS = O + "Community/Parks-Facilities"
MONT = O + "Community/Parks-Facilities/Recreation-Centers/Montclair-Recreation-Center"
VISIT = "https://www.visitoakland.com/listing/davie-tennis-stadium/288/"
MEYER = "https://sportsandrec.oakland.northeastern.edu/tennis-court-access-membership/"

# name, lat, lon, address, zip, courts, lit, note, extras
ROWS = [
  ("Davie Tennis Stadium", 37.81646, -122.23014, "198 Oak Rd", "94610", 5, 5, "The only city courts with an hourly fee to play. The city's 2025 inventory said they needed resurfacing and better drainage", {"phone": "510-444-5663", "url": VISIT}),
  ("Montclair Park", 37.82921, -122.21126, "6300 Moraga Ave", "94611", 3, 3, "A pair of courts by Mountain Blvd and a single one farther west. Four lit pickleball courts as well", {"url": MONT}),
  ("Mosswood Park", 37.82333, -122.26100, "3612 Webster St", "94609", 3, 3, "Newly painted blue on the March 2026 photo, but we couldn't see any court lines yet", {}),
  ("Bushrod Park", 37.84531, -122.26440, "560 59th St", "94609", 3, 3, "The city says these are also striped for six pickleball courts", {}),
  ("de Fremery Park", 37.81267, -122.28690, "1651 Adeline St", "94607", 3, 3, "Two of the three can be booked online. The city's 2025 inventory calls the surface newer", {}),
  ("Dimond Park", 37.80360, -122.21543, "3860 Hanly Rd", "94602", 2, 2, "The city's 2025 inventory calls the surface newer", {"phone": "510-482-7831"}),
  ("Brookdale Park", 37.78309, -122.20569, "2535 High St", "94601", 2, 2, "Worn courts. The city's 2025 inventory found significant cracks", {}),
  ("Brookfield Park", 37.73755, -122.18913, "525 Jones Ave", "94603", 1, 1, "Next to a small soccer court. The city found no net here in 2025. The court looked repainted on the January 2026 photo", {}),
  ("Chabot Park", 37.85060, -122.24052, "6850 Chabot Rd", "94618", 3, 0, "Tennis only. The city's booking page says there's no lighting", {}),
  ("Athol Plaza", 37.79983, -122.25452, "1692 2nd Ave", "94606", 2, 0, "Near the south end of Lake Merritt. The city's booking page says there's no lighting", {}),
  ("Elmhurst Plaza", 37.74320, -122.17390, "1201 98th Ave", "94603", 2, 0, "Good surface, but the city found no nets here in 2025. Bring your own or call first", {}),
  ("Burckhalter Park", 37.77523, -122.16331, "4062 Edwards Ave", "94605", 2, 0, "Mostly under trees. The city's 2025 inventory calls them poor, with a lot of cracks and fading", {}),
]
parks = []
for n, la, lo, ad, z, c, lit, note, x in ROWS:
    r = {"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, **x}
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Oakland", "state": "CA", "gov": "the City of Oakland", "checked": "2027-01-01", "parks_word": "places",
  "words": {"title": "Public tennis courts in Oakland, California: map, lights, fees",
    "desc": "{courts} public tennis courts at {parks} places in Oakland, California: where they are, which have lights, what shape they're in, what a court costs and how to book one. Checked {date}.",
    "lead": "{courts} outdoor courts at {parks} places run by the City of Oakland, and 22 of them have lights. Davie Tennis Stadium has the most, with five.",
    "sub": "Walking on is free everywhere except Davie Tennis Stadium.",
    "indoor_head": "Nearest indoor tennis", "indoor": "We don't know of any indoor tennis in Oakland itself. The closest is a club across the bay in Daly City, where people who aren't members can only play as a member's guest."},
  "indoor_miles": 14,
  "book": {"url": BOOK, "text": "Book a court", "phone": "510-444-5663", "more": [["City parks page", PARKS], ["City fees (PDF)", FEES]]},
  "rules": [
    ["Just want to play?", "Walk-on play is free at every city court except Davie Tennis Stadium. Someone with a booking may have the court, though."],
    ["Booking a court", "You can book Athol Plaza, Bushrod, Chabot, Davie, de Fremery, Dimond, Montclair and Mosswood online. Outside Davie, the city's 2026-27 fee list has a reservation at $10 for Oakland residents and $12 for everyone else. It doesn't say how long that covers. You need to give 48 hours' notice to cancel."],
    ["Davie Tennis Stadium", "A court is $13 an hour for Oakland residents and $15 for everyone else. Players 55 and over pay $11 an hour if they walk on between 9 a.m. and 3 p.m. on a weekday. Ball machines and outside private lessons aren't allowed."],
    ["Davie hours", "It opens at 8:30 a.m. every day. It closes at 8 p.m. on Mondays and Fridays, 8:30 p.m. from Tuesday to Thursday and 5 p.m. on weekends."],
    ["Lights", "The city's 2025 inventory lists lights at eight of these places. Online booking runs until 10 p.m. at Montclair, 9 p.m. at Mosswood and 8 p.m. at Dimond (9 p.m. on Mondays). We didn't find shut-off times for the rest, so call 510-444-5663 before you plan a night match."],
    ["Which courts are in good shape?", "The city graded every court in 2025. Athol Plaza, Bushrod, Chabot, de Fremery and Dimond were rated good. Elmhurst came in average to good and Montclair average, though its pair of courts was called poor. Davie, Mosswood, Brookdale, Brookfield and Burckhalter were rated poor. Mosswood and Brookfield look repainted on photos from early 2026."],
    ["Pickleball", "Montclair Park has four lit pickleball courts, and three of them can be booked online. The tennis courts at Bushrod Park have pickleball lines too."],
    ["Meyer Tennis Center", "Northeastern University's Oakland campus has six lit hard courts, a hitting wall and a locked gate. People from the neighborhood can buy a key for the year, August to July, for $400 or $600. It costs less the later you join."],
    ["No tennis court there", "An older city list has tennis at Arroyo Viejo, Concordia and San Antonio parks. The 2025 inventory lists none at any of them, and we saw none on the 2026 photos. Laney College's old courts had portable buildings on them in March 2026."],
    ["School and college courts", "Merritt College, Oakland Tech and Skyline High School have courts. We found nothing official about public play on them, so they aren't counted here."]],
  "sources": [["City of Oakland: court booking", BOOK], ["City of Oakland: Parks Inventory and Assessment, June 2025 draft (a very large PDF)", INV], ["City of Oakland: 2026-27 fee schedule (PDF)", FEES],
    ["City of Oakland: parks and addresses", PARKS], ["City of Oakland: Montclair Recreation Center", MONT], ["Visit Oakland: Davie Tennis Stadium", VISIT], ["Northeastern University Oakland: Meyer Tennis Center", MEYER]],
  "source_from": "these public pages",
  "source_note": "We also looked at every court on aerial photos from January and March 2026.",
  "labels": [["Telegraph Ave", 37.8299, -122.2644], ["Broadway", 37.8382, -122.2501], ["Park Blvd", 37.8045, -122.2288], ["International Blvd", 37.7660, -122.2013], ["98th Ave", 37.7508, -122.1569], ["Hegenberger Rd", 37.7418, -122.1964]],
  "parks": parks, "schools": [],
  "left_off": {"San Antonio Park, Concordia Park, Arroyo Viejo Park": "On an older city list for tennis. Not in the 2025 inventory, and no tennis court on the 2026 photos",
    "Laney College": "Portable buildings on the courts on the March 2026 photo",
    "Meyer Tennis Center (6)": "A yearly key only, so it's in the notes and not in the count",
    "Merritt College (6), Oakland Tech (4), Skyline High (3), East Oakland Pride Elementary (4)": "We found no page that says the public may just walk on",
    "Chabot Canyon Racquet Club, Claremont and Sequoyah country clubs, and other club and apartment courts": "Private"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]))
assert got == (31, 12, 22, 8), got
(HERE / "ca-oakland.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places,", got[2], "with lights")
