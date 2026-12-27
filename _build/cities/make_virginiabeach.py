"""Virginia Beach public courts -> _build/cities/va-virginia-beach.json, which build_city_pages.py reads.
Which parks have tennis, addresses, hours and lights: the City of Virginia Beach's own park pages, its ParkFinder map and its court rental page.
Courts were counted, and nets and light poles looked for, by eye on the city's aerial photos from February 12 to March 22, 2026. Pins are ours. All read Dec 27, 2026.
School courts, apartment courts and private clubs are left out.
Run: python3 -I _build/cities/make_virginiabeach.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://parks.virginiabeach.gov/"
CP = P + "outdoors/city-parks/"
FINDER = "https://vbparkfinder.virginiabeach.gov/"
RENT = P + "sports/sports-facility-rentals"
FORM = "https://vbforms.forms.govos.com/f/SportsFacilityRental"
CAL = "https://calendar.google.com/calendar/embed?src=11e0cbba7359677b207d0300104b0b8e52a4b26f68f640a2dd6b2b81f3741273%40group.calendar.google.com&ctz=America%2FNew_York"
SALT = P + "about-us/planning-design-development/salt-marsh-point-tennis-court-renovations"
PARKING = "https://pw.virginiabeach.gov/parking/sandbridge-parking"

# name, lat, lon, address, courts, courts with lights, pickleball lines on, note, city page
ROWS = [
  ("Bayville Farms Park", 36.9039531, -76.1194871, "4132 First Court Rd", 6, 6, 1, "Next to Bayside Recreation Center", CP + "bayville-farms-park"),
  ("Birchwood-Malibu Park", 36.8499233, -76.0982618, "3632 Royal Palm Arch", 1, 0, 0, "2 separate pickleball courts beside it", None),
  ("Campbells Landing Park", 36.6089441, -76.0111891, "1585 Campbells Landing Rd", 2, 0, 0, "Light poles stand at the corners, but the city doesn't list these courts as lighted", None),
  ("Kings Grant Park", 36.8609706, -76.1044127, "3797 Kings Grant Rd", 4, 0, 2, None, None),
  ("Lago Mar Park", 36.74300, -75.98389, "2701 Atwoodtown Rd", 2, 0, 0, None, None),
  ("Lake Placid Park", 36.78214, -76.04943, "2420 Mirror Lake Dr", 1, 0, 0, "4 separate pickleball courts beside it", None),
  ("Lark Downs Park", 36.8156029, -76.1513275, "828 Monmouth Ln", 6, 6, 0, "Light poles stand along the courts on the 2026 photos, though the city's park map says no lights", None),
  ("Little Island Park", 36.6946446, -75.9245154, "3820 Sandpiper Rd", 1, 1, 0, "2 separate pickleball courts beside it. Parking is $4 a day from May 1 to September 30 and free the rest of the year", CP + "little-island-park"),
  ("Little Neck Park", 36.8768548, -76.0984782, "1277 Little Neck Rd", 2, 0, 1, None, None),
  ("Lynnhaven Park", 36.8665255, -76.0349146, "1246 Bayne Dr", 12, 12, 2, "Next to Lynnhaven Middle School", None),
  ("Old Beach Park", 36.85219, -75.98564, "2520 Cypress Ave", 3, 0, 1, "Near the oceanfront", None),
  ("Red Wing Park", 36.7913537, -75.9882113, "1398 General Booth Blvd", 4, 0, 2, "The courts are about 0.4 mile in from General Booth Blvd. A fifth court has a practice wall where the net would be", CP + "red-wing-park"),
  ("Salt Marsh Point Park", 36.8360208, -75.9924252, "141 Marshview Dr", 1, 0, 0, "Newly renovated, with 2 separate pickleball courts", SALT),
  ("Woodstock Park", 36.8125035, -76.1920889, "5709 Providence Rd", 1, 0, 0, "2 separate pickleball courts beside it", CP + "woodstock-park"),
]
parks = []
for name, lat, lon, address, courts, lit, pb, note, url in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
    if pb: r["pickleball"] = pb
    if note: r["note"] = note
    if url: r["url"] = url
    parks.append(r)

city = {"city": "Virginia Beach", "state": "VA", "gov": "City of Virginia Beach", "checked": "2026-12-27", "parks_word": "city parks", "indoor_miles": 19,
  "words": {"title": "Public tennis courts in Virginia Beach, VA: map and lights",
    "desc": "{courts} public tennis courts at {parks} city parks in Virginia Beach, Virginia: where they are, which have lights, how to rent one, and indoor courts nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks.",
    "sub": "The biggest is Lynnhaven Park, with 12 lighted courts. Bayville Farms and Lark Downs have 6 each. The city rents courts for practices, games and tournaments.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights",
    "indoor": "The closest indoor courts we know of that non-members can play on. The two in Norfolk let anyone book a court. Cape Henry takes drop-ins, so call it first.", "indoor_head": "Indoor clubs nearby"},
  "book": {"url": FORM, "text": "Ask to rent a court", "phone": "757-385-0478", "more": [["How court rentals work", RENT], ["See when courts are rented", CAL]]},
  "rules": [
    ["Renting a court", "The city rents courts for practices, games and tournaments. Check its online calendar for open dates, then send the request form. Staff write back with the rules and application. We didn't find a posted price for tennis courts. Questions: 757-385-0478."],
    ["Playing without a rental", "We didn't find a city page that says how drop-in tennis works or what it costs, if anything. Before you go to Lynnhaven, Bayville Farms, Lark Downs or Red Wing, look at the rental calendar: almost all of its bookings are at those four."],
    ["Hours", "Most of these parks are open from sunrise to sunset. Lynnhaven, Red Wing and Woodstock open at 7:30 a.m. and close at the time posted at the park."],
    ["Lights", "The city lists lights at Bayville Farms, Little Island and Lynnhaven. At Lark Downs we saw light poles on air photos, and the city's calendar has winter rentals there that end at 7 or 8 p.m. We don't know how late the lights stay on, or whether every light works."]],
  "sources": [["The city's park map", FINDER], ["its park pages", CP.rstrip("/")], ["its court rental page", RENT], ["its Salt Marsh Point project page", SALT], ["its beach parking page", PARKING]],
  "source_note": "We counted the courts on the city's aerial photos from February and March 2026, so a court changed since then may differ. Salt Marsh Point's courts come from the city's project page.",
  "sources_differ": ["Lark Downs: the city's map layer says the courts have no lights; the 2026 photos show poles on both sides of each bank of 3, and the rental calendar has 7 bookings from November to February that end at 7 or 8 p.m.",
    "Campbells Landing: floodlight poles at three corners on the 2026 photos; the city's map layer says not lighted",
    "Birchwood-Malibu and Woodstock: the city's map layer calls the tennis court indoor; every photo shows it outdoors",
    "Salt Marsh Point: the early 2026 photo still shows the 2 old tennis courts; the city's project page says the work is complete, with 1 tennis court and 2 pickleball courts",
    "Red Wing: 5 courts by their paint, but the east one is fenced off with a practice wall across the middle"],
  "labels": [["Town Center", 36.8435491, -76.1367855], ["Oceanfront", 36.8461916, -75.9739047], ["Pungo", 36.7231742, -76.0174080], ["Princess Anne", 36.7515388, -76.0529875], ["Creeds", 36.6048746, -76.0263182], ["NAS Oceana", 36.8119877, -76.0279192]],
  "parks": parks, "schools": [],
  "left_off": {"Creeds (Wayside) Park": "the city's map layer says tennis, but no court shows within 300 m on the 2026 photos",
    "Larkspur Greens Park": "the city's map layer says tennis, but no court shows on the 2026 photos",
    "Owl Creek Tennis Center": "now Pickleball Virginia Beach, 44 pickleball courts and no tennis",
    "Level Green Park": "rebuilt; the city's plan took out the old tennis courts and its page lists none"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit, sum(r["lit"] for r in parks)) == (46, 14, 4, 25), (courts, len(parks), lit)
(HERE / "va-virginia-beach.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "parks", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
