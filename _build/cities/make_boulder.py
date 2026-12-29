"""Boulder public courts -> _build/cities/co-boulder.json, which build_city_pages.py reads.
Places, addresses, court counts, lights, prices and booking rules: the City of Boulder's tennis, racket sports, fee and park pages,
its 2024 Tennis and Pickleball Court System Plan and its court booking site. Counts were compared with aerial photos from October 2025.
Pins are ours. All read Dec 28, 2026.
School, university, club and apartment courts are left out.
Run: python3 -I _build/cities/make_boulder.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://bouldercolorado.gov/"
L = C + "locations/"
TENNIS, RACKET, FAQ = C + "services/tennis-courts", C + "services/racket-sports", C + "racket-sports-faqs"
BOOK = "https://app.amilia.com/store/en/city-of-boulder/shop/facilitybookings"
FEES = C + "parks-and-recreation-fee-schedule"
FEES27 = C + "media/21617/download?inline="
PLAN = "https://documents.bouldercolorado.gov/WebLink/DocView.aspx?id=192244"
EAST, WATSON = C + "projects/east-boulder-community-park-racket-courts", C + "projects/tom-watson-park-courts-project"
CHAU = C + "events/chautauqua-park-court-opening-celebration"
WORK = C + "news/coot-lake-and-racket-sport-court-improvements-showcase-dedication-taking-care-existing"
BALCH = "https://cubuffs.com/sports/2025/1/14/balch-fieldhouse-indoor-public-tennis-courts"
BALCHNEWS = "https://cubuffs.com/news/2024/10/31/cu-athletics-city-of-boulder-enter-partnership-to-build-indoor-tennis-facility"

LIT, DAY = "Courts with lights", "Other city courts"
# name, lat, lon, address, courts, courts with lights, tennis courts with pickleball lines, note, page
ROWS = {
  LIT: [
    ("East Boulder Community Park", 39.99286, -105.22196, "5660 Sioux Dr", 5, 5, 1, "Each court has a push button for the lights, which go off after 30 minutes. The city plans to turn three of these courts into pickleball courts and build eight new tennis courts here, opening in fall 2028", L + "east-boulder-community-park"),
    ("North Boulder Recreation Center", 40.03255, -105.27975, "3170 Broadway", 4, 4, 2, "The light timers are on the recreation center wall near court 1", L + "north-boulder-recreation-center"),
    ("Tom Watson Park", 40.08505, -105.20524, "6180 63rd St", 4, 4, 0, "Twelve pickleball courts are being built beside the tennis courts, which stay. The park's restroom building is closed for good", L + "tom-watson-park"),
  ],
  DAY: [
    ("Arapahoe Ridge Park", 40.00931, -105.23433, "1220 Eisenhower Dr", 2, 0, 0, "The city replaced these courts in 2024", L + "arapahoe-ridge-park"),
    ("Chautauqua Park", 39.99876, -105.27951, "900 Baseline Rd", 1, 0, 1, "A new court, opened in October 2025", L + "chautauqua-park"),
    ("Columbine Park", 40.03302, -105.26756, "2202 Glenwood Dr", 2, 0, 0, "On school district land, so typically open only outside school hours, evenings and weekends included. The courts were replaced in 2024", L + "columbine-park"),
    ("Harlow Platts Community Park", 39.97435, -105.24805, "1360 Gillaspie Dr", 4, 0, 4, "Next to the South Boulder Recreation Center", L + "harlow-platts-community-park"),
    ("Knollwood", 40.01619, -105.29246, "280 Spruce St", 2, 0, 0, None, None),
    ("Martin Park", 39.98828, -105.2503, "36th St and Eastman Ave", 2, 0, 0, None, L + "martin-park"),
    ("North Palo Park", 40.0482, -105.25394, "30th St and Redwood Pl", 2, 0, 0, None, L + "north-palo-park"),
  ],
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pickle, note, page in rows:
        r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "area": area}
        if note:
            r["note"] = note
        if page:
            r["url"] = page
        if lit:
            r["lights"] = True
        if pickle:
            r["pickleball"] = pickle
        parks.append(r)

city = {
  "city": "Boulder", "state": "CO", "gov": "City of Boulder", "checked": "2026-12-28",
  "parks_word": "places", "indoor_miles": 17,
  "groups": list(ROWS), "locality": {g: "Boulder" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Boulder, Colorado: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} places in Boulder, Colorado: which have lights, how to reserve one and what it costs. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Boulder, Colorado. Three of those places have lights.",
    "sub": "Walk-up play is free when nobody has reserved the court. Reserving one costs $10 an hour.",
    "indoor": "The clubs in Longmont and Arvada rent indoor courts to non-members. The Meadows Club in Boulder takes non-members only as a member's guest.",
    "indoor_head": "Indoor clubs nearby",
  },
  "book": {
    "url": BOOK, "text": "Reserve a court on the city's booking site", "phone": "303-413-7200",
    "more": [["Several courts or an event", C + "special-event-court-rental-requests"], ["University indoor courts", BALCH]],
  },
  "rules": [
    ["Reserving", "Every court on this page can be reserved online, from 7.5 days ahead up to an hour before you play. One reservation per person per day, for up to two hours."],
    ["Price", "$10 per hour for each court. The city's 2027 fee list keeps that price. Since November 2025 a recreation center membership no longer covers court reservations."],
    ["Refunds", "Only when damage, rain or snow affects play. City staff don't clear snow or ice from the outdoor courts."],
    ["Lights", "The city lists lights at East Boulder, North Boulder and Tom Watson. It doesn't promise working lights when you reserve a court after sunset."],
    ["Indoor courts at the university", "The University of Colorado rented three temporary indoor courts in Balch Fieldhouse to anyone from January to April 2025, for $35 to $45 an hour. We couldn't confirm that they're back this winter, so check its page first."],
  ],
  "sources": [
    ["City of Boulder: tennis", TENNIS],
    ["City of Boulder: racket sports and court reservations", RACKET],
    ["City of Boulder: racket sports questions and answers", FAQ],
    ["City of Boulder: court booking site", BOOK],
    ["City of Boulder: parks and recreation fees", FEES],
    ["City of Boulder: 2027 fee list (PDF)", FEES27],
    ["City of Boulder: Tennis and Pickleball Court System Plan, 2024", PLAN],
    ["City of Boulder: courts replaced at Arapahoe Ridge and Columbine", WORK],
    ["City of Boulder: Chautauqua Park's new court, October 2025", CHAU],
    ["City of Boulder: East Boulder Community Park courts project", EAST],
    ["City of Boulder: Tom Watson Park courts project", WATSON],
    ["University of Colorado Athletics: Balch Fieldhouse indoor courts", BALCH],
    ["University of Colorado Athletics: three temporary courts, January to April", BALCHNEWS],
  ],
  "source_from": "these public pages",
  "source_note": "We compared the counts with aerial photos from October 2025, and with satellite pictures through December 2026. Contains modified Copernicus Sentinel data 2026.",
  "labels": [
    ["Downtown", 40.0185, -105.2730],
    ["North Boulder", 40.0570, -105.2790],
    ["Table Mesa", 39.9780, -105.2685],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Foothills Community Park": "Its marked courts are for pickleball and inline hockey, not tennis",
    "University of Colorado outdoor courts": "The rental page doesn't say who may rent them",
    "Centennial, Manhattan, Fairview and Boulder High school courts": "School district courts, not on the city's list of public courts",
    "Former Rocky Mountain Tennis Center": "Closed, and the courts are gone on photos from October 2025",
    "CU South courts": "Taken out for the city's flood project; gone on satellite pictures by December 2026",
    "Club and apartment courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (28, 10, 13), tot
assert sum(1 for r in parks if r["lit"]) == 3
(HERE / "co-boulder.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("co-boulder.json", tot)
