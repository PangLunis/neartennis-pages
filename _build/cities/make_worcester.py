"""Worcester public courts -> _build/cities/ma-worcester.json, which build_city_pages.py reads.
Parks and addresses: the City of Worcester's park pages. Lights: those pages and the city's 2021 Open Space and Recreation Plan.
Courts were counted by us on aerial photos from March 18 and August 3, 2025. Pins are ours.
All read Dec 28, 2026. School and college courts and private clubs are left out.
Run: python3 -I _build/cities/make_worcester.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.worcesterma.gov/"
P = C + "city-parks/"
LIST = P.rstrip("/") + "?field_park_features_value=Tennis+Court"
FEES = C + "parks/policies-procedures/fees-charges"
RULES = C + "parks/policies-procedures/rules-regulations"
POOLS = C + "parks/beaches-pools-spray-parks"
PLAN = C + "parks/document-center/osrp-report-2021.pdf"

LIT, DAY, WORN = "Courts with lights", "Courts without lights", "Worn courts: call before you go"
# name, lat, lon, address, courts, courts with lights, tennis courts with pickleball lines, note, page
ROWS = {
  LIT: [
    ("Elm Park", 42.268703, -71.82432, "701 Pleasant St", 4, 4, 0, "At the park's far west end, by Newton Square. The city says you can park on Pleasant Street", "elm-park"),
    ("Crompton Park", 42.249147, -71.803384, "47 Quinsigamond Ave", 2, 2, 0, "The city's 2021 parks plan lists the lights", "crompton-park"),
    ("Holmes Field", 42.263996, -71.777002, "201 Plantation St", 2, 2, 2, None, "holmes-field"),
    ("Cristoforo Colombo (East) Park", 42.266667, -71.784879, "180 Shrewsbury St", 1, 1, 1, "The city's 2021 parks plan lists the lights", "cristoforo-colombo-east-park"),
    ("Greenwood Park", 42.226822, -71.796811, "14 Forsberg St", 3, 1, 3, "The city's 2021 parks plan lists lights on one of the three. We saw a light pole at the court beside the basketball court", "greenwood-park"),
  ],
  DAY: [
    ("Quinsigamond State Park", 42.259562, -71.753337, "Lake Ave", 6, 0, 0, "On the lake, across from the city's Lake Park. The state runs this park, so its hours may differ from the city parks'", "lake-park"),
    ("Burncoat Street Playground", 42.320891, -71.792705, "524 Burncoat St", 1, 0, 1, None, "burncoat-street-playground"),
    ("Morgan Landing", 42.292839, -71.816321, "580 Grove St", 1, 0, 1, "Beside the parking area and boat launch on Indian Lake. The tennis lines are worn, and the yellow pickleball lines are easier to see", "morgan-landing"),
  ],
  WORN: [
    ("Institute Park", 42.276261, -71.806884, "Salisbury St", 3, 3, 0, "The city's page says these courts have lights. The March 2025 photo shows long cracks, thin lines and no nets", "institute-park"),
    ("Blithewood Park", 42.235686, -71.76382, "10 Blithewood Ave", 1, 0, 0, "The March 2025 photo shows a worn court with faint lines and no net", "blithewood-park"),
  ],
}
parks = []
for group, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pickle, note, page in rows:
        r = {"name": name, "area": group, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
             "reserve": 0, "walkon": 0, "url": P + page}
        if lit:
            r["lights"] = True
        if note:
            r["note"] = note
        if pickle:
            r["pickleball"] = pickle
        parks.append(r)

city = {
  "city": "Worcester", "state": "MA", "gov": "City of Worcester", "checked": "2026-12-28",
  "parks_word": "parks",
  "groups": list(ROWS), "locality": {g: "Worcester" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Worcester, Massachusetts: map and lights",
    "desc": "{courts} public tennis courts at {parks} parks in Worcester, Massachusetts: where they are, how many courts each has, and which have lights. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Worcester, Massachusetts. Six of those parks have lights on at least one court.",
    "sub": "We found no fee for walking on. Two of the parks have worn courts, so call before you go there.",
    "indoor": "One club where non-members can rent a court, and one that takes non-members for lessons and programs.",
    "indoor_head": "Indoor clubs nearby",
  },
  "book": {
    "url": FEES, "text": "Permits and fees", "phone": "508-799-1190",
    "more": [["The city's parks with tennis courts", LIST]],
  },
  "rules": [
    ["Booking a court", "Courts are booked with a city sports permit, for at least two hours a day. The fee list the city approved in December 2026 has $22.50 an hour before 6 pm and $45 after for non-profits, and $45 and $90 for for-profit groups. It names no price for a single player, so ask the parks office."],
    ["Hours", "City parks are closed from 10 pm to 5 am, unless a sign says otherwise."],
    ["State park courts", "Quinsigamond State Park has the most tennis courts of any park here: six. The state runs it, not the city."],
    ["On the city's pages but not counted", "University Park: the 2025 photos show two basketball courts and no tennis court. Vernon Hill Park: its page says two tennis courts, but the March 2025 photo shows none."],
  ],
  "sources": [
    ["Parks with tennis courts", LIST],
    ["Fees and charges", FEES],
    ["Park rules", RULES],
    ["2021 Open Space and Recreation Plan (PDF)", PLAN],
    ["Lake Park, on the state park across the street", P + "lake-park"],
    ["Beaches and pools, on the state parks", POOLS],
  ],
  "source_from": "the City of Worcester",
  "source_note": "We counted the courts ourselves on aerial photos from March and August 2025, and looked for changes on satellite pictures through early December 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Institute Park: the city's page says three lighted tennis courts; the table in its 2021 parks plan lists none.",
    "University Park: the page says one tennis court; the 2025 photos show none.",
    "Vernon Hill Park: the page says two; the March 2025 photo shows none.",
  ],
  "labels": [
    ["Tatnuck", 42.2785, -71.8539],
    ["Webster Square", 42.2452, -71.8317],
    ["Greendale", 42.3070, -71.7953],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "University Park": "Two basketball courts on the 2025 photos",
    "Vernon Hill Park": "No tennis courts on the March 2025 photo",
    "Burncoat school courts": "Three badly cracked courts on the March 2025 photo",
    "College and club courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (24, 10, 13), tot
(HERE / "ma-worcester.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ma-worcester.json", tot)
