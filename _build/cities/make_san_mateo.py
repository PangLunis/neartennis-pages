"""San Mateo, California public courts -> _build/cities/ca-san-mateo.json, which build_city_pages.py reads.
Which parks: the tennis marks in the city's own park table, plus East Hillsdale Park, where the city's 2025 building plan shows a
tennis court. Counts: aerial photos from March 2026, because the city gives no numbers. Beresford's Court 1 is left out: it is
three pickleball courts now. Pins are ours. All read Dec 30, 2026. School, college, club and HOA courts are left out.
Run: python3 -I _build/cities/make_san_mateo.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://www.cityofsanmateo.org/"
TENNIS = G + "3616/Tennis"
FEES = G + "DocumentCenter/View/105420"
PB = G + "4831/Pickleball"
PARKS = G + "3318/Parks-and-Picnic-Areas"
EHP = G + "4569/East-Hillsdale-Park-Development-Project"
CSM = "https://collegeofsanmateo.edu/facilitiesrental/athleticfacilities.php"
LIT, DAY = "Courts with lights", "Daytime courts"

# name, lat, lon, address, courts, lit, note, page
ROWS = {
 LIT: [
  ("Central Park", 37.5622666, -122.3224134, "50 E 5th Ave", 6, 6, "In the same park as the Japanese Garden. The city lists six pickleball courts here too, and some of their lines are on the tennis courts", G + "facilities/facility/details/Central-Park-3"),
  ("Beresford Park", 37.5376378, -122.3140523, "2720 Alameda de las Pulgas", 3, 3, "Tennis is on Courts 2, 3 and 4. San Mateo residents can reserve them for the morning. Court 1 is now three pickleball courts", G + "3336/Beresford-Park"),
  ("Los Prados Park", 37.5432451, -122.2816185, "1837 Bahia St", 2, 2, "Both courts are shared with pickleball", G + "3339/Los-Prados-Park"),
  ("Shoreview Park", 37.5685668, -122.3030209, "950 Ocean View Ave", 1, 1, "It has pickleball lines too. Pickleball players bring their own net", G + "3341/Shoreview-Park-Recreation-Center"),
 ],
 DAY: [
  ("Joinville Park", 37.5664843, -122.2931632, "2111 Kehoe Ave", 2, 0, "Also called Bayside/Joinville Park. Both courts are shared with pickleball", G + "3335/BaysideJoinville-Park"),
  ("East Hillsdale Park", 37.5354363, -122.3031769, "123 31st Ave", 1, 0, "The park reopened in October 2026 with a new playground. We found nothing from the city about hours or lights for this court", EHP),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, c, lit, note, url in rows:
        p = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0,
             "note": note, "url": url}
        if lit: p["lights"] = True
        parks.append(p)

city = {
  "city": "San Mateo", "state": "CA", "gov": "the City of San Mateo", "checked": "2026-12-30",
  "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "San Mateo" for g in ROWS},
  "words": {
    "title": "Public tennis courts in San Mateo, California: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks in San Mateo, California: where they are, which have lights, which are shared with pickleball and how to reserve one. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in San Mateo, California. Four of those parks have lights. Central Park has the most courts, with six.",
    "sub": "Only Beresford Park takes tennis reservations, in the morning and for San Mateo residents. The city's price is $10 an hour from January 1, 2027.",
    "indoor_head": "Nearest indoor tennis",
    "indoor": "We don't know of any indoor tennis in San Mateo itself. The closest is a club in Burlingame, where people who aren't members can only play as a member's guest.",
  },
  "book": {"url": TENNIS, "text": "How to reserve at Beresford Park", "phone": "650-522-7430",
           "more": [["Courts shared with pickleball: hours and lights", PB]]},
  "rules": [
    ["Reserving a court", "Courts 2, 3 and 4 at Beresford Park can be reserved for the morning on the city's website. For now that's only for San Mateo residents."],
    ["What it costs", "The city's fee list has a tennis court reservation at $9.50 an hour through December 31, 2026, and $10 from January 1, 2027. Organizations pay $13 an hour from that date."],
    ["Turning up to play", "Outside the reservation hours, Beresford's courts are first come, first served. It's the only park where the city mentions tennis reservations, and we found no fee for playing at the others."],
    ["Hours", "The city lists the shared courts at Central, Beresford, Los Prados and Shoreview as open 8 am to 10 pm, and Joinville from 8 am to sunset. Those hours are on its pickleball page. We found none just for tennis."],
    ["Pickleball", "The city lists pickleball at every park here except East Hillsdale, so you may have to share or wait."],
    ["College of San Mateo", "The college's tennis courts are closed while beach volleyball courts are built there. Its page expected that to last through October 2026, and on December 30 it still said they were closed."],
    ["Questions", "The city's Athletic Office is at 650-522-7430."],
  ],
  "sources": [
    ["City of San Mateo: tennis", TENNIS],
    ["City of San Mateo: parks, with what each one has", PARKS],
    ["City of San Mateo: pickleball courts, hours and lights", PB],
    ["City of San Mateo: fees, July 2026 to June 2027 (PDF)", FEES],
    ["City of San Mateo: East Hillsdale Park project", EHP],
    ["College of San Mateo: athletic facilities", CSM],
  ],
  "source_from": "the city",
  "source_note": "The city doesn't say how many tennis courts each park has, so we counted them on aerial photos from March 2026. Its page for Shoreview Park says courts, but the photos show one. East Hillsdale Park isn't marked for tennis in the city's park list. The court is on the city's building plan for the park, and the photos show it with a net.",
  "sources_differ": [
    "Shoreview Park: the city's page says tennis courts; the March 2026 photo shows one tennis court with pickleball lines on it",
    "Beresford Park: four slabs with tennis lines, but the city calls Court 1's three pickleball courts permanent",
  ],
  "labels": [
    ["Downtown", 37.5695, -122.3262],
    ["Bay Meadows", 37.5445, -122.2985],
    ["Hillsdale", 37.5285, -122.3125],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "College of San Mateo": "Closed for building work",
    "High school courts": "Nothing official found about public play",
    "Peninsula Tennis Club, San Mateo Elks Lodge": "For members and their guests",
    "Apartment and HOA courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (15, 6, 12), tot
assert sum(1 for r in parks if r["lit"]) == 4
(HERE / "ca-san-mateo.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ca-san-mateo.json", tot)
