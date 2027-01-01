"""Sparks, Nevada public courts -> _build/cities/nv-sparks.json, which build_city_pages.py reads.
Parks, addresses, lights and pickleball lines: the city's own park list (the data behind "Find a Park or Facility"), read Dec 31, 2026. It gives 15 tennis courts at 7 parks.
Counts: aerial photos from May 10 and 11, 2026. Oppio Park and Burgess Park have 2 tennis courts and 4 pickleball courts each, where the city still says 3 tennis courts.
The city's project list (April 2023) has both jobs, and 2 News reported Oppio finished on August 24, 2023. So 13 tennis courts, 10 of them with lights.
Lights: the city's park list (light poles show on the photos at all five parks it names). Pah Rah Mountain Park and Woodtrail Park: no lights mentioned, no poles seen.
Park hours: Sparks Municipal Code 12.24.030, as quoted by City Rule Lookup. The code's own host doesn't let Claude read it.
Poulakidas Park and Willowcreek Park have handball courts, not tennis.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_sparks_nv.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.sparksnv.gov/recreation/parks_facilities/"
FIND = S + "find_a_park_or_facility.php"
RENT = S + "park_facility_rentals.php"
PROJECTS = "https://www.washoecounty.gov/parks/board_committees/2023/files/Parks%20Commission%20Project%20Briefing%204.25.2023_Sparks.pdf"
NEWS = "https://www.2news.com/news/new-pickleball-and-tennis-courts-in-sparks/video_96c311f4-dd01-5779-97d5-c9b131cc14b2.html"
CODE = "https://cityrulelookup.com/cities/sparks-nv/curfew"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, note
ROWS = [
  ("Oppio Park", 39.5525, -119.7709, "2355 18th St", "89431", 2, 2, 0, "Resurfaced in 2023, with four pickleball courts alongside. The courts are on the Sullivan Lane side. You can park in the Sparks Middle School lot"),
  ("Burgess Park", 39.5489, -119.7533, "1605 Pyramid Way", "89431", 2, 2, 0, "Four pickleball courts alongside. Restrooms"),
  ("Shelly Park", 39.55527, -119.73425, "2901 N Truckee Ln", "89434", 2, 2, 0, "Restrooms"),
  ("Longford Park", 39.54757, -119.73828, "250 E Greenbrae Dr", "89431", 2, 2, 2, ""),
  ("Aimone Park", 39.56125, -119.74345, "55 Queen Way", "89431", 2, 2, 2, ""),
  ("Pah Rah Mountain Park", 39.56436, -119.7098, "1750 Shadow Ln", "89434", 2, 0, 0, "Restrooms"),
  ("Woodtrail Park", 39.5469, -119.70934, "1730 Golden Spike Dr", "89434", 1, 0, 0, ""),
]
parks = []
for name, lat, lon, address, z, courts, lit, lines, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": courts, "url": FIND, "note": note}
    if lit: r["lights"] = True
    if lines: r["pickleball"] = lines
    parks.append(r)

city = {"city": "Sparks", "state": "NV", "gov": "the City of Sparks", "checked": "2026-12-31", "parks_word": "parks",
  "words": {"title": "Public tennis courts in Sparks, Nevada: map, lights and pickleball lines",
    "desc": "{courts} public tennis courts at {parks} parks in Sparks, Nevada: which have lights, which share pickleball lines, when the parks close and how walking on works. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Sparks, Nevada. Ten of them have lights, two each at Oppio, Burgess, Shelly, Longford and Aimone parks.",
    "sub": "The city doesn't rent out its tennis courts. They're first come, first served.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights"},
  "book": {"url": RENT, "text": "The city's park rental rules", "phone": "775-353-2376"},
  "rules": [
    ["Walking on", "Sparks only rents out Sparks Marina Park and its sports fields. Everything else in the city's parks is first come, first served, and we didn't find a fee for the tennis courts."],
    ["Hours", "City code closes these parks from 10 p.m. to 6 a.m. every day. We didn't find out when the court lights go off."],
    ["Pickleball", "Oppio Park and Burgess Park each have four courts just for pickleball, next to the tennis courts. At Longford Park and Aimone Park the city says the tennis courts are marked for pickleball too."],
    ["Handball, not tennis", "Some maps show a tennis court at Poulakidas Park and Willowcreek Park. Those are handball courts."],
    ["School courts", "Reed High School and Hug High School have tennis courts, but we found nothing official about public play on them, so they aren't on this page."],
    ["Indoor tennis", "We haven't found any indoor tennis courts in Sparks or Reno."]],
  "sources": [["City of Sparks: find a park or facility", FIND], ["City of Sparks: park and facility rentals", RENT], ["City of Sparks park projects, April 2023, on Washoe County's site (PDF)", PROJECTS],
    ["2 News: new courts at Oppio Park, August 2023", NEWS], ["City Rule Lookup: the Sparks city code on park hours", CODE]],
  "source_from": "these public pages",
  "source_note": "We also counted every court on aerial photos from May 2026.",
  "sources_differ": ["Oppio Park and Burgess Park: the city's park list says three tennis courts at each; the May 2026 photos show two for tennis and four for pickleball."],
  "labels": [["Prater Way", 39.5408, -119.7500], ["Greg St", 39.5229, -119.7573], ["Los Altos Pkwy", 39.5736, -119.7034], ["Sparks Blvd", 39.5897, -119.7283], ["Vista Blvd", 39.6070, -119.6947], ["Wingfield Springs", 39.6208, -119.6898]],
  "parks": parks, "schools": [],
  "left_off": {"Poulakidas Park and Willowcreek Park": "Handball courts",
    "Edward C. Reed High School and Procter R. Hug High School": "No word on public use",
    "Springland Village and three unnamed courts": "Private housing or not a public park"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (13, 7, 10, 4), got
(HERE / "nv-sparks.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
