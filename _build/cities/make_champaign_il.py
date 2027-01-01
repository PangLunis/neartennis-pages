"""Champaign, Illinois public courts -> _build/cities/il-champaign.json, which build_city_pages.py reads. Seven Champaign Park District parks.
Sources, read Jan 1, 2027: the park district's tennis court list and park pages, its park rules (Ordinance 687, updated Feb 2025), its tennis programs page, the Dodds Tennis Center page, and its board packets (Nov 12, 2025: court prices; Oct 14, 2026: court count; July 22 and Nov 2026: Eisner Park plans).
Counts: our own, by eye, on photos from Sept 14 and Oct 30, 2025 (Hessel and Spalding also on Nov 15, 2023).
Lights: the ordinance names Lindsay, Hessel and Spalding tennis. The district's own yearly count is 16 lit and 8 unlit outdoor courts, and ours is 18 and 8.
Hessel: resurfacing was budgeted for 2025-26 ($130,000). Whether its pickleball lines came back isn't known, so none are listed.
Left off: University of Illinois courts, Parkland College (its courts are gone on the Oct 2025 photo), country club and apartment courts.
Re-check: Eisner Park's court (the district may use the space for something else) and the Dodds prices each September.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_champaign_il.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://champaignparks.org/"
P = S + "places/"
LIST, RULES, PROGRAMS, DODDS = P + "tags/tennis/", S + "park-regulations/", S + "athletics/tennis/", P + "dodds-tennis-center/"
ORD = S + "wp-content/uploads/2025/07/Ordinance-687-Park-Rules-Regulations-Updated-2.2025.pdf"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, page, note
ROWS = [
  ("Lindsay Tennis Center", 40.10255, -88.28412, "2214 Sangamon Dr", "61821", 8, 8, 0, "lindsay-tennis-center", "In Centennial Park. The park district's summer leagues, classes and drop-in workouts are here"),
  ("Spalding Park", 40.1241851, -88.2522965, "900 Harris Ave", "61820", 6, 6, 0, "spalding-park", "School teams use these courts too"),
  ("Hessel Park", 40.1003056, -88.2514219, "1400 Grandview Dr", "61820", 4, 4, 0, "hessel-park", "Six separate pickleball courts are next to them. Summer classes are held here"),
  ("Morrissey Park", 40.0853493, -88.264788, "1209 Harrington Dr", "61821", 4, 0, 2, "morrissey-park", None),
  ("Clark Park", 40.1076229, -88.2621702, "900 S McKinley Ave", "61821", 2, 0, 1, "clark-park", "Two courts end to end, with trees close by"),
  ("Eisner Park", 40.1176194, -88.2683915, "1301 W Church St", "61821", 1, 0, 0, "eisner-park", "An older artificial grass court. The park district may turn the space into something else, so check before you drive over"),
  ("Sunset Ridge Park", 40.1322766, -88.3127297, "4102 Boulder Ridge Dr", "61822", 1, 0, 1, "sunset-ridge-park", None),
]
parks = []
for name, lat, lon, address, z, courts, lit, lines, page, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "lights": bool(lit), "reserve": 0, "walkon": 0, "url": P + page + "/"}
    if lines: r["pickleball"] = lines
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Champaign", "state": "IL", "gov": "the Champaign Park District", "checked": "2027-01-01", "parks_word": "parks",
  "words": {"title": "Public tennis courts in Champaign, Illinois: map, lights and indoor courts",
    "desc": "{courts} public tennis courts at {parks} parks in Champaign, Illinois: which have lights, how late they're open, and where to play indoors in winter. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Champaign, Illinois. Eighteen of them have lights, at three parks.",
    "sub": "The courts with lights stay open until 11 p.m. In winter, anyone can rent an indoor court at the park district's Dodds Tennis Center.",
    "lit_head": "Courts with lights", "day_head": "Courts without lights",
    "indoor_head": "Indoor tennis in Champaign and Urbana",
    "indoor": "You don't need a membership at either one. Dodds belongs to the park district and is open from September to May. Atkins belongs to the University of Illinois, so its teams come first."},
  "indoor_miles": 7, "indoor_pages": [["Illinois", "/indoor-tennis/illinois/"]],
  "book": {"url": LIST, "text": "The park district's tennis courts", "phone": "217-398-2550",
    "more": [["Book an indoor court at Dodds", "https://app.amilia.com/store/en/champaignparks/shop/facilitybookings"]]},
  "rules": [
    ["Getting a court", "We found no booking page or fee for the outdoor courts. Leagues, classes and school teams use some of them, so have a second park in mind."],
    ["Hours and lights", "Lindsay, Hessel and Spalding are open until 11 p.m. because they have lights. The other courts close when it gets dark. We found no posted rule for turning the lights on."],
    ["Dodds Tennis Center", "Six indoor courts. In the 2025-26 season a court was $28 an hour on weekends and on weekdays until 5:30 p.m., and $30 on weekday evenings. You can book up to a week ahead. We haven't found newer prices, so call 217-352-6044 to check."],
    ["When Dodds is closed", "It closes for the summer, and on New Year's Day, Martin Luther King Jr. Day, Thanksgiving, the day after Thanksgiving, Christmas Eve and Christmas Day."],
    ["Lessons and leagues", "The park district has classes, leagues and drop-in workouts for kids and adults. They're at Dodds from September to May, and outdoors in summer."],
    ["Park rules", "Keep dogs on a leash. Alcohol isn't allowed in the parks."],
    ["College courts", "The University of Illinois has outdoor courts too, but we couldn't confirm that the public can use them, so they aren't counted here."]],
  "sources": [["Champaign Park District: parks with tennis courts", LIST], ["Champaign Park District: park hours and lighted courts (PDF)", ORD], ["Champaign Park District: park rules", RULES],
    ["Champaign Park District: tennis classes and leagues", PROGRAMS], ["Champaign Park District: Dodds Tennis Center", DODDS]],
  "source_from": "these public pages",
  "source_note": "We counted every court on aerial photos from fall 2025. The park district's own count is 16 outdoor courts with lights and 8 without. We count 18 with lights, because its rules list Lindsay, Hessel and Spalding as lighted and we see 18 courts there. The Dodds prices are from the park district's November 2025 board meeting.",
  "labels": [["Downtown", 40.11723, -88.24528], ["Campus", 40.1085, -88.2370]],
  "parks": parks, "schools": [],
  "left_off": {"University of Illinois Outdoor Center Playfields": "6 courts, public use not confirmed", "Parkland College": "Courts gone on the Oct 2025 photo", "Champaign Country Club, apartments": "Private"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(r.get("pickleball", 0) for r in parks))
assert got == (26, 7, 18, 3, 4), got
(HERE / "il-champaign.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks,", got[2], "lit")
