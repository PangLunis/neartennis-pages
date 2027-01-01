"""Maple Grove, Minnesota public courts -> _build/cities/mn-maple-grove.json, which build_city_pages.py reads.
Counts and which courts share pickleball lines: the city's Pickleball/Tennis page, checked against its 2024 court table and against aerial photos from April 16 and 21, 2026 (every place matches). All pages read Dec 31, 2026.
Teal Lake: the city's page says two shared courts and one tennis court, under construction. The April 2026 photo shows two finished tennis courts, one with pickleball lines, so we count two and one.
Elm Creek Elementary: the page says under construction; the photo shows one finished tennis court and two pickleball courts.
Lights: the city says nothing about lights on any tennis court and we couldn't confirm any, so none are claimed.
Woodcrest: the city's park page says ZIP 55311; the court is in 55369 by map point. Pins are ours (the middle of the courts).
Re-check summer 2027: Gleason Fields (court work and the Miracle League field), Weaver Lake Park (master plan, court work), Woodcrest and Goldenrod Marsh (court work planned for 2026), whether the city's page still says under construction.
Run: python3 -I _build/cities/make_maple_grove_mn.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.maplegrovemn.gov/"
F = S + "Facilities/Facility/Details/"
COURTS = S + "373/Pickleball"
HOURS = S + "547/Park-regulations-and-safety-tips"
TABLE = S + "AgendaCenter/ViewFile/Item/6635?fileID=23036"
TENNIS, BOTH = "Tennis only", "Some or all courts have pickleball lines too"

# name, lat, lon, address, zip, courts, courts that also have pickleball lines, city page, note
ROWS = {
TENNIS: [
  ("Maple Grove Senior High", 45.1345284, -93.4614615, "9800 Fernbrook Ln N", "55369", 8, 0, "Maple-Grove-Senior-High-99", "The most courts in one place"),
  ("Donahue North Park", 45.0769144, -93.4568484, "6632 Annapolis Ln N", "55311", 2, 0, "Donahue-North-Park-77", "Restrooms"),
  ("Fish Lake Woods Park", 45.0909324, -93.4553452, "7510 Berkshire Way", "55311", 2, 0, "Fish-Lake-Woods-Park-83", None),
  ("Forestview Ponds Park", 45.1327032, -93.4322421, "9742 Hemlock Ln N", "55369", 2, 0, "Forestview-Ponds-Park-84", None),
  ("Kerber Park", 45.118704, -93.4516275, "9095 Elm Creek Blvd N", "55369", 2, 0, "Kerber-Park-92", "Restrooms"),
  ("Scott/Jonquil Meadows Park", 45.1177606, -93.4317468, "12010 90th Ave N", "55369", 2, 0, "ScottJonquil-Meadows-Park-43", None),
  ("Elm Creek Elementary", 45.131163, -93.4091459, "9820 Revere Ln N", "55369", 1, 0, "Elm-Creek-Elementary-81", "Two pickleball courts next to it. Restrooms"),
  ("Hemlock Ponds Park", 45.0856117, -93.4343114, "7224 Willow Rd N", "55369", 1, 0, "Hemlock-Ponds-Park-88", None),
], BOTH: [
  ("Maple Grove Middle School", 45.0817703, -93.4257881, "7000 Hemlock Ln N", "55369", 5, 5, "Maple-Grove-Middle-School-98", "Restrooms"),
  ("Weaver Lake Park (upper)", 45.104072, -93.5003884, "17270 82nd Ave N", "55311", 4, 4, "Weaver-Lake-Park-Upper-51", "Up on 82nd Avenue, not down at the beach"),
  ("Basswood Park", 45.0735765, -93.4750137, "15234 Bass Lake Rd", "55311", 2, 2, "Basswood-Park-70", None),
  ("Boundary Creek Park", 45.1468874, -93.4133257, "10122 104th Ave N", "55369", 2, 1, "Boundary-Creek-Park-72", "Restrooms"),
  ("Cedar Island Elementary", 45.0774287, -93.4330915, "6777 Hemlock Ln N", "55369", 2, 2, "Cedar-Island-Elementary-42", "Restrooms"),
  ("Gleason Fields", 45.0748812, -93.5195513, "18815 67th Ave N", "55311", 2, 1, "Gleason-Fields-45", "Two more courts here are just for pickleball. Restrooms"),
  ("Rush Creek Elementary", 45.1137267, -93.5157732, "8801 County Road 101", "55311", 2, 1, "Rush-Creek-Elementary-50", None),
  ("Teal Lake Park", 45.1281618, -93.4418026, "9598 Rosewood Ln N", "55369", 2, 1, "Teal-Lake-Park-48", "New surface in the April 2026 photo"),
  ("Goldenrod Marsh Park", 45.0962688, -93.4695294, "7777 W Fish Lake Rd", "55311", 1, 1, "Goldenrod-Marsh-Park-86", None),
  ("Woodcrest Park", 45.0784889, -93.404926, "6800 Magda Dr", "55369", 1, 1, "Woodcrest-Park-74", None),
]}
OFF = {
  "Osseo Senior High School": "8 courts, on the city's 2019 park map but not on its current court list; no word on public hours",
  "Court beside a townhouse pool near Hemlock Ln and 65th Ave N": "1 court, looks private",
  "Lakeview Knolls and Central Park": "Pickleball only",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, lines, slug, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": 0, "lights": False, "reserve": 0, "walkon": 0, "url": F + slug}
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r)

city = {"city": "Maple Grove", "state": "MN", "gov": "the City of Maple Grove", "checked": "2026-12-31", "parks_word": "parks and schools",
  "groups": list(ROWS), "locality": {a: "Maple Grove" for a in ROWS},
  "words": {"title": "Public tennis courts in Maple Grove, Minnesota: map and pickleball lines",
    "desc": "{courts} public tennis courts at {parks} parks and schools in Maple Grove, Minnesota: which are for tennis only, which share pickleball lines, and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks and schools in Maple Grove, Minnesota. 24 of them have tennis lines only, and 19 have pickleball lines too.",
    "sub": "We found no city page for reserving a tennis court and no court fee, so plan to walk on when a court is free. Parks are open from 6 a.m. to 11 p.m.",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "We don't know of an indoor tennis club in Maple Grove itself. These are in nearby cities, and some have rules for guests."},
  "indoor_pages": [["Minnesota", "/indoor-tennis/minnesota/"]],
  "book": {"url": COURTS, "text": "The city's list of courts", "phone": "763-494-6500"},
  "rules": [
    ["Walking on", "The city's pages don't show a way to reserve a tennis court or a fee for one. To ask, call Parks and Recreation at 763-494-6500."],
    ["Hours", "City parks are open from 6 a.m. to 11 p.m."],
    ["Lights", "The city doesn't say whether any tennis court has lights, and we couldn't confirm any. Plan to play in daylight."],
    ["Courts at schools", "Five of these places are at schools: Maple Grove Senior High, Maple Grove Middle School, and Cedar Island, Elm Creek and Rush Creek elementary schools. The city lists their courts with its own but doesn't say when teams or classes use them, so have another park in mind on school days."],
    ["Tennis only near homes", "The city turned the shared courts at Fish Lake Woods, Donahue North, Kerber, Forestview Ponds, Hemlock Ponds and Scott/Jonquil Meadows back to tennis only because they're close to homes. You may still see faint pickleball lines on some of them."],
    ["Just for pickleball", "If you want pickleball, the city has courts just for it: 18 at Lakeview Knolls, four at Central Park, two at Gleason Fields and two at Elm Creek Elementary."],
    ["Lessons", "Nobody may use the courts to make money. That includes paid private and group lessons."],
    ["New courts", "On December 31, 2026 the city's page still said the courts at Teal Lake Park and Elm Creek Elementary were under construction. Both looked finished in a photo from April 2026."],
    ["Osseo Senior High", "This school is inside Maple Grove and has eight courts. They were on the city's 2019 park map but aren't on its current list, so we left them out."]],
  "sources": [["pickleball and tennis courts", COURTS], ["court table (PDF, 2024)", TABLE], ["park hours and rules", HOURS], ["Maple Grove Senior High", F + "Maple-Grove-Senior-High-99"], ["Weaver Lake Park (upper)", F + "Weaver-Lake-Park-Upper-51"]],
  "source_from": "the City of Maple Grove",
  "source_note": "We also counted every court on aerial photos from April 2026.",
  "sources_differ": [
    "Teal Lake Park: the city's page lists three courts, two of them shared with pickleball; the April 2026 photo shows two tennis courts, one with pickleball lines, and the city's 2024 table also says two.",
    "Woodcrest Park: the city's page gives ZIP code 55311, but the court is in 55369."],
  "labels": [["Bass Lake Rd", 45.0838, -93.4900], ["Weaver Lake Rd", 45.1027, -93.4800], ["Co Rd 81", 45.1440, -93.4700], ["Hemlock Ln N", 45.1002, -93.4240], ["93rd Ave N", 45.1234, -93.4830]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (43, 18, 0, 19), got
(HERE / "mn-maple-grove.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
