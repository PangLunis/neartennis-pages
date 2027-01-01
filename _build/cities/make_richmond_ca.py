"""Richmond, California public courts -> _build/cities/ca-richmond.json, which build_city_pages.py reads. Eight city parks.
Sources, read Jan 1, 2027: the city's park pages, its Fall 2026 / Winter 2027 activity guide, its rental rates, court request form and rental policy, its MLK Park project page, pointrichmond.com and Richmondside.
Counts: our own, by eye, on aerial photos from Mar 19 and 24, 2026. The city gives a number only for Hurlbut (two), and it matches.
Lights: no city page mentions them. The photos show lamp poles around the four east courts at Nicholl Park and none at the two west courts or the other parks. The page says so.
Nicholl Park's ZIP is left out: the city writes 94804, the Census puts the courts in 94805.
Booker T. Anderson: one tennis court painted over four of the park's six pickleball courts.
Left off: Southside Park and Downtown Plaza (the guide's table marks tennis, the photos show none), Belding-Garcia (a small soccer court now), Marina Bay and other neighborhood courts, high schools, clubs, Contra Costa College (San Pablo).
Re-check in spring 2027: the Nicholl Park renovation plan, the new center at MLK Park, pickleball at Booker T. Anderson.
Pins are ours (on the courts). Run: python3 -I _build/cities/make_richmond_ca.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S, G = "https://www.ci.richmond.ca.us/", "https://www.richmondca.gov/"
RENT, RATES = S + "3094/Facility-and-Park-Rental-Information", S + "DocumentCenter/View/56866/ParkFields-Rates"
FORM, POLICY = S + "DocumentCenter/View/68199/Pickleball--Tennis-Court-Rental-App-fillable", G + "DocumentCenter/View/60565/Comprehensive-Rental-Policy"
GUIDE, MLK = S + "DocumentCenter/View/66240/Activity-Guide---PDF", S + "4934/23065---MLK-Community-Center-and-Park-Re"
POINT, SIDE = "https://www.pointrichmond.com/recreation/", "https://richmondside.org/2026/04/07/richmond-parks-upgrades-soccer-field-shortage/"

# name, lat, lon, address, zip, courts, lit, park page, note, extras
ROWS = [
  ("Nicholl Park", 37.9334631, -122.3393158, "Macdonald Ave & 33rd St", None, 6, 4, "1654/Nicholl-Park", "The most courts in the city: four on the east side of the park and two on the west. Photos show light poles around the four east courts", {"pickleball": 6}),
  ("Hurlbut Tennis & Garden Park", 37.9237416, -122.3844697, "1 East Richmond Ave", "94801", 2, 0, "3559/Hurlbut-Tennis-Garden-Park", "Open to everyone every day, first come, first served. The courts are beside the Plunge, the public pool in Point Richmond, and the back of the pool building is a hitting wall", {"backboard": True}),
  ("Martin Luther King Jr. Park", 37.9258449, -122.3582404, "Harbour Way & Virginia Ave", "94804", 2, 0, "1650/Martin-Luther-King-Jr-Park", "The city is planning a new community center and park here, so call before you go", {}),
  ("Hilltop Green Park", 37.9803314, -122.3107584, "Park Central & Parkway Dr", "94803", 2, 0, "1634/Hilltop-Green-Park", "The only courts on this page in the north of Richmond. The park has a playground too", {}),
  ("Tiller Park", 37.93876, -122.3240, "Key Blvd & Sierra Ave", "94805", 2, 0, "1668/Tiller-Park", "A small park with a playground and a ball field", {}),
  ("Burg Park", 37.9425141, -122.3400177, "30th St & Clinton Ave", "94804", 1, 0, "1625/Burg-Park", "The park has a playground and picnic tables too", {}),
  ("Lucas Park", 37.94318, -122.35957, "10th St & Lucas Ave", "94801", 1, 0, "1644/Lucas-Park", "The tennis court is next to a small soccer court", {}),
  ("Booker T. Anderson Jr. Park", 37.9195237, -122.3251642, "Carlson Blvd & South 47th St", "94804", 1, 0, "1624/Booker-T-Anderson-Jr-Park", "The tennis court is painted over four of the park's six pickleball courts, so pickleball players may be using it", {"pickleball": 1}),
]
parks = []
for n, la, lo, ad, z, c, lit, page, note, more in ROWS:
    r = {"name": n, "lat": la, "lon": lo, "address": ad, "courts": c, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": 0, "url": S + page, "note": note, **more}
    if z: r["zip"] = z
    parks.append(r)

city = {"city": "Richmond", "state": "CA", "gov": "the City of Richmond", "checked": "2027-01-01", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Richmond, California: map, prices, lights",
    "desc": "{courts} public tennis courts at {parks} city parks in Richmond, California: where they are, what a booking costs, and which have light poles. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Richmond, California. Nicholl Park has the most, with six.",
    "sub": "Booking a court costs $16 an hour, with a form from the city's recreation office. The two courts at Hurlbut Park in Point Richmond are first come, first served.",
    "lit_head": "Courts with lights", "day_head": "Daytime courts",
    "indoor_head": "Nearest indoor tennis",
    "indoor": "We don't know of any indoor tennis in Richmond itself. The closest club we know of is across the Richmond-San Rafael Bridge in Larkspur. It's a membership club that offers a free trial visit."},
  "indoor_pages": [["California", "/indoor-tennis/california/"]],
  "book": {"url": RENT, "text": "The city's park rental page", "phone": "510-620-6793",
    "more": [["Court request form (PDF)", FORM], ["Rental rates (PDF)", RATES]]},
  "rules": [
    ["Booking a court", "Fill in the city's court request form, or call the recreation office at 510-620-6793. You must be 18 or older, and requests are first come, first served. You pay for one specific court."],
    ["Price", "$16 an hour on the city's rate sheet. It gives one price for tennis courts at every park."],
    ["Ask about insurance", "The city's rental policy says every facility rental needs liability insurance of at least $1 million. It doesn't say whether that includes an hour of tennis, so ask before you pay."],
    ["Just want to play?", "A Point Richmond community website says the courts at Hurlbut Park are open to everyone every day, first come, first served. The city's pages don't explain how it works at the other parks. Call 510-620-6793 to ask."],
    ["Lights and hours", "The city's pages don't mention court lights or opening hours. Aerial photos show light poles around the four east courts at Nicholl Park, and none at the other courts."],
    ["Free lessons for kids", "Richmond residents ages 8 to 18 can join free tennis practice and homework help, Monday to Friday from 3 to 6 p.m. at the Richmond Recreation Complex by Nicholl Park. The winter session runs from January 4 to May 28, 2027."],
    ["Pickleball", "All six courts at Nicholl Park also have pickleball lines. Booker T. Anderson Jr. Park has six pickleball courts, and its one tennis court shares the space with four of them."],
    ["Planned", "In April 2026 the city was starting to plan a renovation of Nicholl Park. It's also designing a new community center and park at Martin Luther King Jr. Park."],
    ["Other courts", "Kennedy and De Anza high schools have courts, but we couldn't confirm when the public can use them. The courts at Marina Bay and some other neighborhoods are private."]],
  "sources": [["City of Richmond: park and field rental rates (PDF)", RATES], ["City of Richmond: pickleball and tennis court request form (PDF)", FORM], ["City of Richmond: rental policy (PDF)", POLICY], ["City of Richmond: activity guide, fall 2026 and winter 2027 (PDF)", GUIDE]]
    + [["City of Richmond: " + r[0], S + r[7]] for r in ROWS]
    + [["City of Richmond: plans for Martin Luther King Jr. Park", MLK], ["Point Richmond: recreation", POINT], ["Richmondside: park upgrades, April 2026", SIDE]],
  "source_from": "these public pages",
  "source_note": "We counted every court on aerial photos from March 2026. The city's activity guide also lists tennis at Southside Park and Downtown Plaza, but the photos show no courts there. Belding-Garcia Park has a small soccer court now.",
  "labels": [["San Pablo Ave", 37.98822, -122.3343], ["Macdonald Ave", 37.93569, -122.36382], ["I-580", 37.93249, -122.39719], ["Cutting Blvd", 37.92531, -122.33517]],
  "parks": parks, "schools": [],
  "left_off": {"Southside Park and Downtown Plaza": "In the guide's park table, but the March 2026 photos show no courts", "Belding-Garcia Park": "A small soccer court now", "Marina Bay, Brickyard Cove and other neighborhood courts": "Private", "Kennedy High School": "5 courts, public use not confirmed", "De Anza High School": "6 courts, public use not confirmed", "Lakeridge Athletic Club": "Members only", "Contra Costa College": "In San Pablo"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert got == (17, 8, 4), got
(HERE / "ca-richmond.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places,", got[2], "lit")
