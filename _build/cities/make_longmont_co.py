"""Longmont, Colorado public courts -> _build/cities/co-longmont.json, which build_city_pages.py reads.
Places: every park page on longmontcolorado.gov was read on January 1, 2027. Six list tennis.
Counts: made on aerial photos from November 16, 2025. They match the city where it gives a number: 10 at Quail Campus, 4 at Carr, 2 at Collyer.
Lights: seen on the same photos at all six parks. We haven't checked that every light works.
Clark Centennial and Hover Acres had tennis courts in the city's 2014 plan and have pickleball now, so they aren't counted.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_longmont_co.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://longmontcolorado.gov/"
FAC = S + "facilities/"
COURTS = S + "parks-and-natural-resources/pickleball-courts/"
HOURS = S + "news/city-council-approves-neighborhood-park-hours-changes-effective-june-4/"
RULES = S + "parks-and-natural-resources/rules-and-regulations/"
RENT = S + "recreation-services/locations/athletic-facility-rentals/"
GUIDE = S + "wp-content/uploads/2026/04/smr26_sports.pdf"
CLUB = "https://www.longmontathleticclub.com/adult-tennis"

# name, lat, lon, address, zip, courts, page, note
ROWS = [
  ("Quail Campus Community Park", 40.14756, -105.0979, "310 Quail Rd", "80501", 10, "quail-campus-community-park", "Next to the Longmont Recreation Center. The city's tennis lessons are here, and groups can rent the courts"),
  ("Affolter Park", 40.14493, -105.11615, "1400 Holly Ave", "80501", 4, "affolter-neighborhood-park", "The practice wall has its own half court beside the other four"),
  ("Carr Park", 40.19532, -105.1119, "1301 21st Ave", "80501", 4, "carr-neighborhood-park", "The city lists these courts for pickleball too"),
  ("Pratt Park", 40.18544, -105.15089, "1540 Ithaca Ct", "80503", 4, "pratt-neighborhood-park", "Kept for tennis, with no pickleball lines. Next to Longmont Estates Elementary School"),
  ("Collyer Park", 40.16984, -105.09701, "600 Collyer St", "80501", 2, "collyer-neighborhood-park", "The city lists these courts for pickleball too. Tall trees shade them"),
  ("Dawson Park", 40.19118, -105.13872, "1757 Harvard St", "80503", 2, "dawson-neighborhood-park", "By McIntosh Lake"),
]
parks = []
for name, lat, lon, address, z, courts, page, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": courts, "lights": True, "reserve": 0, "walkon": 0, "url": FAC + page + "/", "note": note}
    if name == "Affolter Park": r["backboard"] = True
    parks.append(r)

city = {"city": "Longmont", "state": "CO", "gov": "the City of Longmont", "checked": "2027-01-01", "parks_word": "parks",
  "words": {"title": "Public tennis courts in Longmont, Colorado: map, lights and lessons",
    "desc": "{courts} public tennis courts at {parks} parks in Longmont, Colorado: where they are, how late the lights stay on, lessons and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Longmont, Colorado. All six parks have lights, and ten of the courts are at Quail Campus.",
    "sub": "We found no online booking for tennis, so walk on to an open court. Two of the parks may have courts booked in the afternoon.",
    "lit_head": "Courts with lights",
    "indoor_head": "Indoor tennis",
    "indoor": "Longmont Athletic Club has four indoor courts and rents them to non-members. You pay ahead and call on the day you want to play."},
  "indoor_miles": 11, "indoor_pages": [["Colorado", "/indoor-tennis/colorado/"]],
  "book": {"url": COURTS, "text": "The city's page on booking courts", "phone": "303-774-4800"},
  "rules": [
    ["Lights and hours", "The city says lighted tennis courts in its neighborhood parks stay open until 10 p.m. every day. Without lights, those parks close an hour after sunset. Quail Campus is open from 5 a.m. to 11 p.m. every day."],
    ["Booked courts", "At Carr and Collyer parks the city takes reservations from noon to 5 p.m. every day, starting at 1 p.m. on Wednesdays, for $11 an hour. That's on its pickleball page, which doesn't say if tennis players can book the same way. Call 303-774-4800 to ask."],
    ["Groups", "The ten courts at Quail Campus can be rented for tournaments and other group events. Call the city's sports office at 303-774-3527."],
    ["Lessons", "The city teaches kids from age 5, teens and adults at Quail Campus. In summer 2026, four weeks of kids' lessons cost $66 to $88 if you live in Longmont and $82.50 to $110 if you don't. Adults paid $157.25 or $196.50. Look for 2027 prices in the city's next activity guide."],
    ["Pickleball instead", "Clark Centennial Park and Hover Acres Park used to have tennis courts. They have pickleball courts now, so they aren't in our count."],
    ["School courts", "We found nothing about free play at Longmont High or Skyline High, so their courts aren't in our count."],
    ["Private courts", "Longmont Athletic Club's outdoor courts are for its members, and Fox Hill Club is private."]],
  "sources": [["City of Longmont: Quail Campus Community Park", FAC + "quail-campus-community-park/"], ["City of Longmont: courts, reservations and fees", COURTS], ["City of Longmont: park hours and lights", HOURS],
    ["City of Longmont: park rules", RULES], ["City of Longmont: renting the Quail Campus courts", RENT], ["City of Longmont: summer 2026 sports guide (PDF)", GUIDE], ["Longmont Athletic Club: tennis", CLUB]],
  "source_from": "these public pages",
  "source_note": "We read the city's page for every park, and counted every court on aerial photos from November 2025. We saw the lights on those photos too, but haven't checked that they all work.",
  "labels": [["Hover St", 40.1769, -105.1308], ["Main St", 40.1777, -105.1024], ["Ken Pratt Blvd", 40.1525, -105.1104], ["17th Ave", 40.1886, -105.1258], ["9th Ave", 40.1741, -105.1238]],
  "parks": parks, "schools": [],
  "left_off": {"Clark Centennial Park, Hover Acres Park": "Tennis courts in the city's 2014 plan, pickleball only now",
    "Longmont High, Skyline High": "6 and 4 courts; no word on free public use",
    "Fox Hill Club": "2 courts, private club",
    "40.1988,-105.1454": "2 courts that look like a homeowners' park (owner not confirmed)"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert got == (26, 6, 26), got
(HERE / "co-longmont.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks")
