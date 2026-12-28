"""Rochester public courts -> _build/cities/ny-rochester.json, which build_city_pages.py reads.
Parks, centers, rules and fees: the City of Rochester's tennis court page, its page for each park and center, and its R-Central booking site.
Courts were counted by eye on aerial photos from May 11 and November 4, 2025, with New York State's spring 2023 photos as a second look.
Pins are ours. All read Dec 28, 2026. School courts and private courts are left out.
Run: python3 -I _build/cities/make_rochester.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
CITY = "https://www.cityofrochester.gov/"
LOC = CITY + "locations/"
DRHS = CITY + "departments/department-recreation-and-human-services-drhs/"
TENNIS = DRHS + "tennis-and-pickleball-courts"
CHART = CITY + "departments/department-recreation-and-human-services/city-park-amenities-matrix"
BOOK = "https://cityofrochester.perfectmind.com/Clients/BookMe4FacilityList/List?calendarId=d58ab016-3013-4b3e-975f-9218a2a95f57&widgetId=c61c82eb-60f6-45ad-8b20-bafed56c7f9c"
OLD = "Not on the city's current tennis page, but on an older city chart of its parks"

# name, page, lat, lon, address, courts, lit, can be reserved, courts with pickleball lines, note
ROWS = [
  ("Genesee Valley Park", LOC + "genesee-valley-park", 43.12336, -77.6406, "131 Elmwood Ave", 8, 1, 1, 1, "Reserve a court or walk on when one is free"),
  ("Cobb's Hill Park", LOC + "cobbs-hill-park-and-washington-grove", 43.13823, -77.57677, "80 Culver Rd", 6, 0, 1, 0, "Reserve a court or walk on when one is free. Light poles stand by the courts on aerial photos, but the city's booking list doesn't mention lights here"),
  ("Maplewood Park", LOC + "maplewood-park-and-rose-garden", 43.19015, -77.62645, "89 Maplewood Dr", 2, 0, 1, 0, "Reserve a court or walk on when one is free. The city's booking list calls this Lower Maplewood Park. Six pickleball courts are next door"),
  ("Edgerton Park", LOC + "edgerton-r-center", 43.17256, -77.63262, "41 Backus St", 2, 0, 0, 0, OLD + ". The chart says four courts. We saw two, with nets, on a November 2025 photo"),
  ("Baden Park", CHART, 43.17011, -77.60342, None, 2, 0, 0, 0, OLD + ". The lines were faded and we couldn't make out nets on a May 2025 photo"),
  ("Farmington Park", LOC + "farmington-park", 43.16532, -77.55558, "600 Merchants Rd", 1, 0, 0, 0, "Freshly painted, with no lines or net yet, on a May 2025 photo. Pickleball has its own two courts here"),
  ("Tryon Park West", LOC + "tryon-park-west", 43.16228, -77.5411, None, 1, 0, 0, 1, "Off Winton Road North, beside the basketball court"),
  ("Humboldt R-Center", LOC + "humboldt-r-center", 43.15645, -77.55587, "1045 Atlantic Ave", 1, 0, 1, 1, "Reserve the court or walk on when it's free"),
  ("Thomas P. Ryan R-Center", LOC + "thomas-p-ryan-r-center", 43.17064, -77.56949, "530 Webster Ave", 1, 0, 1, 1, "Reserve the court or walk on when it's free. We couldn't make out a net on a May 2025 photo"),
  ("Adams Street R-Center", LOC + "adams-street-r-center", 43.14763, -77.61608, "85 Adams St", 1, 0, 0, 1, None),
  ("Carter Street R-Center", LOC + "carter-street-r-center", 43.18587, -77.59148, "500 Carter St", 1, 0, 0, 1, None),
  ("David F. Gantt R-Center", LOC + "david-f-gantt-r-center", 43.17116, -77.59661, "700 North St", 1, 0, 0, 1, None),
  ("Avenue D R-Center", LOC + "avenue-d-r-center", 43.18187, -77.61882, "200 Avenue D", 1, 0, 0, 0, OLD + ". We couldn't make out a net on a November 2025 photo"),
]
parks = []
for name, url, lat, lon, address, courts, lit, res, pickle, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lit else 0,
         "reserve": 0, "walkon": 0 if res or (note or "").startswith(OLD) else courts, "url": url}
    if res: r["book"] = BOOK
    if pickle: r["pickleball"] = pickle
    if note: r["note"] = note
    parks.append(r)

city = {
  "city": "Rochester", "state": "NY", "gov": "City of Rochester", "checked": "2026-12-28",
  "parks_word": "parks and centers",
  "words": {
    "title": "Public tennis courts in Rochester, New York: map, lights and fees",
    "desc": "{courts} public tennis courts at {parks} city parks and recreation centers in Rochester, New York: where they are, which have lights, and which you can reserve. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and recreation centers. The eight at Genesee Valley Park have lights.",
    "sub": "The city says its courts are free to use, first come, first served. You can also ask to reserve one of 18 courts, at $40 for 4 hours.",
    "day_head": "Courts without listed lights",
    "indoor_head": "Indoor clubs nearby",
    "indoor": "At the club in Pittsford, southeast of the city, non-members can book a court by phone. The Midtown club in Rochester takes non-members only as a member's guest.",
  },
  "indoor_miles": 12,
  "book": {"url": TENNIS, "text": "City's tennis court page", "phone": "585-428-6755", "more": [["Reserve a court on R-Central", BOOK]]},
  "rules": [
    ["Walking on", "The city says its courts are open to the public and free to use, first come, first served."],
    ["Reserving", "The city's R-Central site takes requests for 18 courts: all of them at Genesee Valley, Cobb's Hill and Maplewood parks and at the Humboldt and Thomas P. Ryan centers. It lists $40 for 4 hours, with hours from 9 a.m. to 9 p.m. The city has to approve each request."],
    ["Before you pay", "The city's reservation page asks for requests 14 days ahead and full payment when you book. It gives no refunds for bad weather."],
    ["Lights", "The city's booking list marks all eight courts at Genesee Valley Park as having lights. It doesn't mention lights at the other places. We found no hours for the lights."],
    ["Listed by the city, but not counted", "The city's tennis page also names Troup Street Park and JR Wilson Park. On November 2025 aerial photos we could see only a basketball court at each."],
    ["Pickleball", "The city says the courts at Tryon Park West and at the Adams, Carter, Gantt, Humboldt and Ryan centers are lined for both tennis and pickleball. One of the eight at Genesee Valley Park is too. Maplewood and Farmington parks have separate pickleball courts."],
  ],
  "sources": [
    ["City of Rochester: tennis and pickleball courts", TENNIS],
    ["City of Rochester: R-Central court booking list", BOOK],
    ["City of Rochester: reserving parks, fields and courts", DRHS + "reserving-city-shelters-lodges-parks-and"],
    ["City of Rochester: older chart of what each park has", CHART],
  ],
  "source_note": "We counted the courts on aerial photos from May and November 2025.",
  "labels": [["Charlotte", 43.25055, -77.6127], ["ESL Ballpark", 43.1583, -77.61977]],
  "parks": parks, "schools": [],
  "left_off": {
    "Troup Street Park": "Named on the city's tennis page, but only a basketball court is seen on photos from 2023 and November 2025",
    "JR Wilson Park": "Named on the city's tennis page, but only a basketball court is seen on a November 2025 photo",
    "Norton Village": "The old court is grass on a May 2025 photo",
    "Ontario Beach Park": "A county park with pickleball only",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r["courts"] for r in parks if r.get("book")))
assert tot == (28, 13, 8, 18), tot
(HERE / "ny-rochester.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ny-rochester.json", tot)
