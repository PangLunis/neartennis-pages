"""Pompano Beach (Florida) public courts -> _build/cities/fl-pompano-beach.json, which build_city_pages.py reads.
Parks, prices and rules: the city's parks site, its summer 2025 guide, and the tennis center's own site. Court counts: aerial photos from May and November 2025.
All read Dec 31, 2026. Pins are ours.
School, hotel, apartment and condo courts are left out.
Run: python3 -I _build/cities/make_pompano_beach.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://parks.pompanobeachfl.gov/"
PARKS = C + "parks/park-map-and-list"
P = PARKS + "/"
T = C + "tennis"
FEES = T + "/rates-fees"
RENT = C + "facilities-amenities-rentals/court-rentals"
GUIDE = "https://cdn.pompanobeachfl.gov/city/pages/parks/2025_ParksRec_Summer_Quartly_July_Aug_Sept-flip-book.pdf"
OWN = "https://www.pompanotenniscenter.com/"

# name, lat, lon, address, zip, courts, courts with lights, note, page, extra
ROWS = [
  ("Pompano Beach Tennis Center", 26.2399593, -80.1036548, "920 NE 18th Ave", "33060", 16, 16,
   "Adults pay $8 as a resident or $16 as a non-resident. Members can reserve, everyone else is first come, first served",
   T, {"surface": "Clay", "phone": "954-786-4115"}),
  ("Founders Park", 26.2340364, -80.1209954, "306 NE 3rd St", "33060", 3, 3, "Free. The city's page for this park doesn't mention the tennis courts", P + "founders-park", {"surface": "Hard"}),
  ("Mitchell/Moore Park", 26.24235, -80.13532, "901 NW 10th St", "33060", 2, 2, "Free. Next to six pickleball courts", P + "mitchell-moore-park-recreation-center", {"surface": "Hard", "phone": "954-786-4131"}),
  ("Apollo Park", 26.24828, -80.12611, "1580 NW 3rd Ave", "33060", 2, 2, "Free. The two courts are end to end", P + "apollo-park", {"surface": "Hard"}),
  ("George Brummer Park", 26.2185, -80.17498, "4035 W Palm Aire Dr", "33069", 4, 0, "Free. Next to six pickleball courts", P + "george-brummer-park", {"surface": "Hard", "phone": "954-786-4590"}),
  ("Sgt. Kip A. Jacoby Park", 26.22224, -80.12187, "620 S Cypress Rd", "33060", 2, 0, "Free. The park used to be called Norwood Pines Park", P + "sergeant-kip-jacoby-park", {"surface": "Hard", "pickleball": 2}),
  ("Hunters Manor Park", 26.236161, -80.1486748, "1801 NW 4th St", "33069", 1, 0, "Free", P + "hunters-manor-park", {"surface": "Hard"}),
]
parks = []
for name, lat, lon, address, z, courts, lit, note, page, extra in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": page}
    if lit: r["lights"] = True
    if note: r["note"] = note
    parks.append({**r, **extra})

city = {
  "city": "Pompano Beach", "state": "FL", "gov": "City of Pompano Beach", "checked": "2026-12-31", "parks_word": "places",
  "words": {
    "title": "Public tennis courts in Pompano Beach, Florida: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} places in Pompano Beach, Florida, 23 of them with lights. Where they are, which are free, and what the clay courts cost. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Pompano Beach, Florida. Fourteen are free hard courts, at six city parks.",
    "sub": "The other 16 are clay courts with lights at the Pompano Beach Tennis Center. You don't have to be a member to play there.",
    "lit_head": "Courts with lights",
    "day_head": "Daytime courts",
  },
  "book": {
    "url": T, "text": "Tennis center: hours and rules", "phone": "954-786-4115",
    "more": [["Tennis center prices", FEES], ["Rent a court by the hour", RENT], ["All Pompano Beach parks", PARKS]],
  },
  "rules": [
    ["Free courts at the parks", "The city's 2025 guide says its hard courts are free from sunrise to sunset, first come, first served. Keep it to one hour if others are waiting."],
    ["Playing under lights", "Parks open from sunrise to sunset. Where there are lights, the city says play can go on until 11 p.m., or 10 p.m. at Founders Park."],
    ["Tennis center prices", "Adults pay $8 as a resident or $16 as a non-resident, and children $4 or $8. The city calls this a daily fee. The center's own site is older and says it's per hour, so ask when you call. Bring proof of address for the resident price."],
    ["Tennis center hours", "Monday to Thursday 7:30 a.m. to 9 p.m., Friday 7:30 a.m. to 6:30 p.m., and weekends 7:30 a.m. to 3 p.m. It closes at 2 p.m. on New Year's Eve and 1 p.m. on New Year's Day, and all day on Thanksgiving, Christmas Eve and Christmas."],
    ["Can I reserve a court?", "At the tennis center only members can, up to 24 hours ahead. A year costs $318 for one resident adult and $636 for a non-resident. Anyone can apply to rent a tennis court by the hour: $30 for residents and $60 for non-residents, or $32 and $64 with lights."],
    ["What to wear", "The tennis center asks for tennis clothes and shoes made for clay. Running and basketball shoes aren't allowed on the clay."],
    ["McNab Park", "The city still lists tennis at McNab Park, 2250 E Atlantic Blvd. The court was gone in a November 2025 photo, so we don't count it."],
    ["Pickleball", "Pompano Beach Community Park has 12 pickleball courts, and George Brummer and Mitchell/Moore parks have six each. The eight at Sgt. Kip A. Jacoby Park closed on November 30, 2026 for fence repairs, and the city expects them back in January 2027."],
    ["School courts", "Pompano Beach High School and other schools have courts too. We found nothing that says when the public can use them, so we don't count them."],
    ["Questions", "Call the tennis center at 954-786-4115, or Pompano Beach Parks and Recreation at 954-786-4111."],
  ],
  "sources": [
    ["City of Pompano Beach: tennis center", T],
    ["City of Pompano Beach: tennis center prices", FEES],
    ["City of Pompano Beach: court rentals", RENT],
    ["City of Pompano Beach: pickleball", T + "/pickleball"],
    ["City of Pompano Beach: parks guide, summer 2025 (PDF)", GUIDE],
    ["City of Pompano Beach: McNab Park", P + "mcnab-park"],
    ["Pompano Beach Tennis Center: fees and memberships", OWN + "fees-and-memberships"],
  ],
  "source_note": "Each park's own page is linked in its row. We checked every court count on aerial photos from May and November 2025. The lights at Founders and Apollo parks are from the photos too.",
  "sources_differ": [
    "Mitchell/Moore Park: the city's page says four lighted tennis courts, the May 2025 photo shows two, with six pickleball courts beside them",
    "George Brummer Park: the park's own page gives 3500 W Palm Aire Dr, the city's pickleball page 4035 W Palm Aire Dr, which is where maps put the park",
    "McNab Park: the city's page lists tennis, the November 2025 photo shows grass where the court was in January 2024",
    "Tennis center: the city calls $8 / $16 a daily court fee, the center's own older site says per person, per hour",
    "Tennis center: the tennis page says it closes at 9 p.m. Monday to Thursday, the pickleball page says 8 p.m.",
  ],
  "labels": [
    ["Downtown", 26.2315, -80.1240],
    ["Palm Aire", 26.2120, -80.1640],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "McNab Park": "Court gone on the November 2025 photo",
    "Pompano Beach High School": "4 courts, no word on public hours",
    "Blanche Ely High School": "3 courts, no word on public hours",
    "Crystal Lake Middle School": "4 courts, no word on public hours",
    "Wyndham Palm-Aire and condo courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (30, 7, 23), tot
(HERE / "fl-pompano-beach.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("fl-pompano-beach.json", tot)
