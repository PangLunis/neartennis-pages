"""Broomfield, Colorado public courts -> _build/cities/co-broomfield.json, which build_city_pages.py reads.
Places: the city's tennis page (five parks and Westlake Middle School) and its page for Interlocken West Park, which lists tennis courts too.
Counts: the city's page gives 2, 2, 2, 2 and 4 for the five parks. Interlocken West Park (2) and Westlake (2) are counted on aerial photos from autumn 2025, which also match the city's counts.
Satellite pictures from December 28, 2026 show the courts still there at six places; Interlocken was in shade.
Lights: Broomfield Community Park only (the city's page, and poles on the photo).
The online booking site's robots file turns Claude away, so it isn't read or linked. The city's own page leads to it.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_broomfield_co.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.broomfield.org/"
TENNIS = S + "595/Tennis-Courts"
PARKS = S + "593/Parks-and-Park-Shelters"
YOUTH = S + "4170/Youth-Athletics"
ADULT = S + "4171/Adult-Athletics"
ANTHEM = S + "4501/Proposed-Anthem-Community-Park-Tennis-an"
FAC = S + "Facilities/Facility/Details/"
CLUB = "https://www.broomfieldswimandtennis.com/"

# name, lat, lon, address, zip, courts, lit, page, note
ROWS = [
  ("Broomfield Community Park", 39.91869, -105.07089, "Main St & 2nd Ave", "80020", 4, 4, FAC + "14", "They run on quarters, from 4 to 11 p.m. These courts can't be booked online"),
  ("Brandywine North Park", 39.92427, -105.03879, "Fern Ave & Perry St", "80020", 2, 0, FAC + "7", "Can be booked online. No pickleball lines"),
  ("Northmoor Park", 39.93716, -105.05812, "E 13th Ave & Birch St", "80020", 2, 0, FAC + "26", "Can be booked online. Has a parking lot"),
  ("Wildgrass Park", 39.96921, -105.04744, "Sheridan Blvd & Buffalo Grass Loop", "80023", 2, 0, FAC + "48", "Can be booked online. The courts are on the west side. The city says parking is very limited"),
  ("Zang Spur Park", 39.93058, -105.09396, "W 10th Ave & Depot Hill Rd", "80020", 2, 0, FAC + "3", "Can be booked online. Trees shade one end"),
  ("Interlocken West Park", 39.92237, -105.12541, "Interlocken Pkwy & Interlocken Blvd", "80021", 2, 0, FAC + "46", "The park's page lists tennis, but the city's tennis page leaves it out. We found no way to book it"),
  ("Westlake Middle School", 39.94078, -105.01905, "2800 W 135th Ave", "80020", 2, 0, TENNIS, "School courts that the city lists. Worn, with patched cracks and basketball lines"),
]
parks = []
for name, lat, lon, address, z, courts, lit, url, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": url, "note": note}
    if lit: r["lights"] = True
    parks.append(r)

city = {"city": "Broomfield", "state": "CO", "gov": "the City and County of Broomfield", "checked": "2026-12-31", "parks_word": "places",
  "words": {"title": "Public tennis courts in Broomfield, Colorado: map, lights and reservations",
    "desc": "{courts} public tennis courts at {parks} places in Broomfield, Colorado: which have lights, which you can book online, what it costs and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Broomfield, Colorado. Four of them have lights, all at Broomfield Community Park.",
    "sub": "Courts are first come, first served unless someone has reserved them. Four parks take online bookings.",
    "lit_head": "Courts with lights", "day_head": "Courts without lights",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Broomfield has no indoor courts that we know of. Apex Tennis Center in Arvada, about nine miles away, rents its courts to anyone. The Meadows Club in Boulder takes non-members only as a member's guest."},
  "indoor_miles": 15, "indoor_pages": [["Colorado", "/indoor-tennis/colorado/"]],
  "book": {"url": TENNIS, "text": "How to reserve a court", "phone": "303-464-5509"},
  "rules": [
    ["Walking on", "The city says the courts at Brandywine, Community, Northmoor, Wildgrass and Zang Spur parks are first come, first served unless they're reserved."],
    ["Reserving", "You can book the courts at Brandywine, Northmoor, Wildgrass and Zang Spur parks online, at least seven days ahead. The city's tennis page has the booking link. For questions about a reservation, call 303-464-5509."],
    ["Cost", "The city charges $8 an hour for each court if you live in Broomfield and $20 if you don't. It doesn't list a price for walking on."],
    ["Lights", "The lights at Broomfield Community Park run on quarters. It takes four to start, then you add one at a time for more play. They work from 4 p.m. to 11 p.m., and an alarm sounds a minute before they go off."],
    ["Hours", "Broomfield's parks are open from 5 a.m. to 11 p.m."],
    ["Lessons", "The city runs tennis lessons and team tennis for ages 5 to 15 in June and July, and sign-up opens in April. Adult lessons are on summer evenings."],
    ["School courts", "The city lists Westlake Middle School's courts but doesn't say when the public can use them, so go outside school hours. We found nothing about free play at the city's high schools, so they aren't in our count."],
    ["Private club", "The six lighted courts beside Community Park belong to the Broomfield Swim & Tennis Club. They aren't in our count, but the club's lessons and drills are open to non-members."],
    ["Coming up", "The city is designing up to two tennis courts and up to eight pickleball courts with lights at Anthem Community Park. It expects to build them in 2027."]],
  "sources": [["City and County of Broomfield: tennis courts", TENNIS], ["City and County of Broomfield: parks and park hours", PARKS], ["City and County of Broomfield: Interlocken West Park", FAC + "46"],
    ["City and County of Broomfield: youth lessons", YOUTH], ["City and County of Broomfield: adult lessons", ADULT], ["City and County of Broomfield: Anthem Community Park courts plan", ANTHEM], ["Broomfield Swim & Tennis Club", CLUB]],
  "source_from": "these public pages",
  "source_note": "We also counted every court on aerial photos from autumn 2025, and checked six of the seven places on satellite pictures from December 2026. Interlocken West Park was in shade on those.",
  "labels": [["W 120th Ave", 39.9142, -105.0578], ["Midway Blvd", 39.9253, -105.0515], ["Baseline Rd", 40.0003, -105.0155], ["Northwest Pkwy", 39.9478, -105.1266], ["Interlocken Loop", 39.9166, -105.1189], ["Lowell Blvd", 39.9843, -105.0369]],
  "parks": parks, "schools": [],
  "left_off": {"Broomfield Swim & Tennis Club": "6 lit courts, private club",
    "Greenway Park Golf Course": "3 worn courts, one net seen on the 2025 photo, not on the city's list",
    "Anthem centers": "Courts at two neighborhood centers that look private (owner not confirmed)",
    "Broomfield High, Legacy High, Aspen Creek PK-8, Holy Family High": "School courts; no word on free public use",
    "Olivean Apartments": "Private"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert got == (16, 7, 4), got
(HERE / "co-broomfield.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
