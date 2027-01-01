"""Howard County, Maryland public courts -> _build/cities/md-howard-county.json, which build_city_pages.py reads. One page for the county's own parks (Columbia, Ellicott City, Elkridge, Laurel, Savage and the west), like Fairfax County's.
Source of every row: the county's Parks, Playgrounds & Trails page, read Jan 1, 2027.
Every place was checked by eye on two sets of photos: Esri (Feb 23, 2025; Warfield's Pond May 20, 2025) and the state's 2023 photos. Pins are ours.
Lights: as the county's page says. Rockburn Branch isn't listed with lights, so it isn't counted, but the photos show light poles.
Columbia Association: its website refused our reader, so its courts are left out and the page says so.
Re-check: Rockburn Branch lights; the lights-off time; the Waterloo playground in spring 2027.
Run: python3 -I _build/cities/make_howard_county_md.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
HC = "https://www.howardcountymd.gov/"
PARKS, RENT = HC + "parks-playgrounds-trails", HC + "recreation-parks/rentals"

# name, lat, lon, address, town, courts, lit courts, courts with pickleball lines, note
ROWS = {
  "Columbia": [
    ("Blandair Regional Park, East Area", 39.2104607, -76.831635, "5749 Oakland Mills Rd", "Columbia", 5, 5, 0, "Six lighted pickleball courts are in the West Area"),
    ("Cedar Lane Park, East", 39.2320869, -76.8839631, "10745 Route 108", "Columbia", 4, 0, 0, None),
    ("Atholton Park", 39.1856259, -76.8661724, "6875 Greenleigh Dr", "Columbia", 2, 0, 2, "Also has two courts just for pickleball"),
    ("Holiday Hills Park", 39.1810804, -76.8781354, "10524 Vista Rd", "Columbia", 1, 0, 0, None),
  ],
  "Ellicott City": [
    ("Centennial Park, West Area", 39.2419000, -76.8666500, "4651 Centennial Ln", "Ellicott City", 5, 5, 0, "One is a tournament court with bleachers"),
    ("Centennial Park, North Area", 39.2494212, -76.8521102, "9801 Old Annapolis Rd", "Ellicott City", 2, 0, 0, None),
    ("Centennial Park, East Area", 39.2401373, -76.8503358, "4800 Woodland Rd", "Ellicott City", 2, 0, 0, None),
    ("Cypressmede Park", 39.2848931, -76.8528505, "3100 Fawnwood Dr", "Ellicott City", 2, 0, 2, None),
    ("Meadowbrook Park", 39.2465016, -76.8205989, "5001 Meadowbrook Ln", "Ellicott City", 2, 0, 0, None),
  ],
  "Elkridge and Jessup": [
    ("Rockburn Branch Park, West", 39.2185000, -76.7651000, "6105 Rockburn Branch Park Rd", "Elkridge", 4, 0, 0, "The county doesn't list lights for these courts, but we saw light poles beside them on a 2023 photo. Six lighted pickleball courts are nearby"),
    ("Waterloo Park", 39.1817856, -76.7863939, "6951 Old Waterloo Rd", "Elkridge", 2, 0, 0, "The playground is closed until spring 2027"),
    ("Guilford Park", 39.1549806, -76.8221296, "9900 Guilford Rd", "Jessup", 2, 0, 0, None),
    ("Cedar Villa Heights Park", 39.1717071, -76.7943659, "8361 Lincoln Dr", "Jessup", 1, 0, 0, None),
  ],
  "Laurel and Savage": [
    ("Savage Park", 39.1385903, -76.8292218, "8400 Fair St", "Savage", 4, 4, 0, None),
    ("Hammond Park", 39.1465573, -76.881931, "10700 Glen Hannah Dr", "Laurel", 4, 0, 4, None),
    ("High Ridge Park", 39.1139544, -76.8632578, "10100 Superior Ave", "Laurel", 1, 0, 1, None),
    ("North Laurel Park", 39.1178493, -76.83662, "9411 Whiskey Bottom Rd", "Laurel", 1, 0, 0, "The county's page doesn't say how many courts there are. We counted one on a 2025 photo"),
  ],
  "Western Howard County": [
    ("Western Regional Park", 39.3061891, -77.0239163, "14800 Carrs Mill Rd", "Woodbine", 4, 4, 4, "Also has eight lighted courts just for pickleball"),
    ("Schooley Mill Park", 39.1662623, -76.9575286, "12975 Hall Shop Rd", "Highland", 4, 0, 4, None),
    ("Alpha Ridge Park", 39.3195201, -76.9178856, "11685 Old Frederick Rd", "Marriottsville", 2, 0, 0, "Also has six courts just for pickleball"),
    ("Dayton Oaks Park", 39.2422992, -76.984004, "4691 Ten Oaks Rd", "Dayton", 2, 0, 0, None),
    ("Lisbon Park", 39.3348343, -77.0679673, "15901 Frederick Rd", "Woodbine", 2, 0, 2, None),
    ("Warfield's Pond Park", 39.2765626, -77.0219953, "14523 MacClintock Dr", "Glenwood", 2, 0, 0, None),
  ],
}
OFF = {
  "Columbia Association courts": "Its pages about them refused our reader. Named in the rules",
  "High schools and middle schools": "Not on the county's parks page, and no page found that says when anyone can walk on",
  "Clubs, apartments and homeowner associations": "Not county courts",
  "Troy Park, Huntington Park, Martin Road Park and the other county parks": "No tennis courts on the county's page",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, town, courts, lit, pickle, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "town": town, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
        if lit == courts: r["lights"] = True
        if pickle: r["pickleball"] = pickle
        if note: r["note"] = note
        parks.append(r)

city = {"city": "Howard County", "state": "MD", "gov": "Howard County", "runs": "The county", "checked": "2027-01-01", "parks_word": "places", "indoor_inside": True,
  "groups": list(ROWS), "locality": {a: "Howard County" for a in ROWS},
  "words": {"title": "Public tennis courts in Howard County, Maryland: map and lights",
    "desc": "{courts} public tennis courts at {parks} places in Howard County, Maryland, including Columbia, Ellicott City, Elkridge and Laurel. Which have lights, and the rules. Checked {date}.",
    "lead": "{courts} public courts at {parks} places in Howard County parks. Blandair, Centennial West, Savage and Western Regional have lights.",
    "sub": "You don't need a reservation. Courts are first come, first served unless a lesson or tournament is on.",
    "indoor_head": "Indoor tennis in the county", "indoor": "These aren't in county parks, but you can pay to play at all three without being a member."},
  "book": {"url": PARKS, "text": "See the county's parks page", "phone": "410-313-4700", "more": [["Rentals", RENT]]},
  "rules": [
    ["Getting a court", "Walk on. The county says its tennis courts are first come, first served, except during scheduled lessons or tournaments. We found no fee for playing."],
    ["Hours", "Parks are open from sunrise to sunset, unless a permit allows something later."],
    ["Lights", "Four places have lights on every court: Blandair's East Area, Centennial's West Area, Savage and Western Regional. We couldn't find what time the lights go off, so call 410-313-4700 before you plan a late match. The office is open Monday to Friday, 8 to 5."],
    ["Centennial Park", "The courts are in three parts of the park, and each has its own entrance. The lighted ones are in the West Area, off Centennial Lane, and photos show light poles around all five. The South Area, off Clarksville Pike, has the boat dock but no tennis courts."],
    ["Pickleball", "19 of the tennis courts, at seven parks, also have pickleball lines. Blandair, Rockburn Branch, Western Regional, Alpha Ridge and Atholton have courts just for pickleball too. Those aren't in our count."],
    ["In the parks", "No smoking in any county park. Keep dogs on a leash."],
    ["Not in our count", "This page covers the county's own parks. The Columbia Association has its own courts in Columbia, but we couldn't open its pages about them, so they aren't here. Courts at schools, clubs and apartments aren't here either."]],
  "sources": [["Parks, Playgrounds & Trails", PARKS], ["park rentals", RENT]],
  "source_from": "Howard County Recreation & Parks",
  "source_note": "Court counts and lights come from the county's parks page. We checked every place on aerial photos from 2023 and 2025.",
  "labels": [["Columbia", 39.2080, -76.8620], ["Ellicott City", 39.2680, -76.8300], ["Elkridge", 39.2010, -76.7420], ["Savage", 39.1390, -76.8090], ["Highland", 39.1830, -76.9700], ["Glenwood", 39.2900, -77.0500]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(r.get("pickleball", 0) for r in parks), sum(1 for r in parks if r.get("pickleball")))
assert got == (60, 23, 18, 4, 19, 7), got
(HERE / "md-howard-county.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
