"""Manchester, New Hampshire public courts -> _build/cities/nh-manchester.json, which build_city_pages.py reads.
Which places: the five on the city's own tennis page. Counts, addresses and hours: the city's booking site (Derryfield 4, Livingston 3,
Youngsville 2; the two high schools have no number there) and an aerial photo from May 12, 2025, where all five were counted.
All read Dec 30, 2026. Private school, university, apartment and backyard courts are left out.
Run: python3 -I _build/cities/make_manchester.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
M = "https://www.manchesternh.gov/Departments/Parks-and-Recreation/"
TENNIS = M + "Programs-and-Activities/Activities/Tennis"
PARK = M + "Parks-Trails-and-Facilities/Parks/"
REC = "https://manchesternh.recdesk.com/Community/Facility"
BOOK = REC + "?type=9"
D = REC + "/Detail?facilityId="
CITY, HS = "City parks", "High schools"

# name, lat, lon, address, courts, note, page, phone
ROWS = {
 CITY: [
  ("Derryfield Park", 42.9981267, -71.4411169, "Bridge St and Highland St", 4, "Northeast of downtown. The courts looked worn and cracked on a photo from May 2025", PARK + "Derryfield-Park", ""),
  ("Livingston Park", 43.0080191, -71.4575617, "156 Hooksett Rd", 3, "In the north end, with a parking lot next to the courts. They looked in good shape on a photo from May 2025", PARK + "Livingston-Park", ""),
  ("Youngsville Park", 43.0000625, -71.3994759, "Candia Rd", 2, "Near the Auburn line. The city says these two can be used for pickleball too. They looked worn on a photo from May 2025", PARK + "Youngsville-Park", ""),
 ],
 HS: [
  ("Memorial High School", 42.9684386, -71.4336361, "1 Crusader Way", 6, "The city's booking site shows shorter hours here, 8 am to 5 pm", D + "192", ""),
  ("West High School", 42.9872372, -71.4735836, "9 Notre Dame Ave", 6, "Across the river from downtown. The school district looks after these courts and takes the bookings by phone", D + "1", "603-624-6300"),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, c, note, page, phone in rows:
        p = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": 0, "reserve": 0, "walkon": 0,
             "url": page, "note": note}
        if phone: p["phone"] = phone
        parks.append(p)

city = {
  "city": "Manchester", "state": "NH", "gov": "the City of Manchester", "checked": "2026-12-30",
  "parks_word": "places",
  "groups": list(ROWS), "locality": {g: "Manchester" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Manchester, New Hampshire: map, hours and rules",
    "desc": "{courts} public tennis courts at {parks} places in Manchester, New Hampshire: where they are, when they're open, how to book, and where to play indoors in winter. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Manchester, New Hampshire. The two high schools have the most, with 6 each.",
    "sub": "Three city parks have the other nine courts. We found no lights listed at any of the 21, so plan on playing in daylight.",
    "indoor_head": "Indoor clubs near Manchester",
    "indoor": "We didn't find an indoor club in Manchester that rents courts to people who aren't members. These two clubs outside the city do.",
  },
  "indoor_miles": 16,
  "book": {"url": BOOK, "text": "Manchester's court list and booking site", "phone": "603-624-6444"},
  "rules": [
    ["Turning up to play", "The city calls all of these public tennis courts. We found no rule that says you have to book, and no price for a court."],
    ["Booking a court", "The city's booking site lists every court with its hours. To book at West High School, call the school district at 603-624-6300."],
    ["Hours", "The booking site shows 7 am to 8 pm every day at the three parks, 8 am to 8 pm at West High School, and 8 am to 5 pm at Memorial High School. Livingston Park itself is open from sunrise to sunset."],
    ["School days", "The city doesn't say how school classes and teams share the high school courts with the public, so call before you go on a school day."],
    ["Lights", "The city doesn't list lights at any of these courts. If you want to play after dark, ask Parks and Recreation first."],
    ["Pickleball", "Prout Park and Rock Rimmon Park have six pickleball courts each. The two tennis courts at Youngsville Park can be used for pickleball too."],
    ["Playing indoors", "In Bow, anyone can rent the one indoor court. In Nashua, people who aren't members can call up to 7 days ahead. The indoor club in Hooksett, just outside Manchester, is for members only."],
    ["Season", "We didn't find dates for when the nets go up in spring or come down in the fall."],
    ["Questions", "Manchester Parks and Recreation is at 603-624-6444."],
  ],
  "sources": [
    ["City of Manchester: public tennis courts", TENNIS],
    ["City of Manchester: tennis courts and hours on the booking site", BOOK],
    ["City of Manchester: Livingston Park", PARK + "Livingston-Park"],
    ["City of Manchester: Youngsville Park", PARK + "Youngsville-Park"],
    ["City of Manchester: Parks and Recreation contact page", M + "Contact-Parks"],
  ],
  "source_note": "The city's website doesn't give the number of courts at the two high schools, so we counted those on an aerial photo from May 2025. The numbers for the parks come from the city and match the same photo.",
  "sources_differ": [],
  "labels": [
    ["Downtown", 42.9925, -71.4560],
    ["North End", 43.0215, -71.4655],
    ["West Side", 42.9990, -71.4870],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "The Derryfield School, Southern New Hampshire University": "Nothing found about public play",
    "Prout Park, Rock Rimmon Park": "Pickleball only",
    "Wolfe Park": "Basketball now",
    "Apartment and condominium courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (21, 5, 0), tot
(HERE / "nh-manchester.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("nh-manchester.json", tot)
