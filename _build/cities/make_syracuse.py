"""Syracuse, New York public courts -> _build/cities/ny-syracuse.json, which build_city_pages.py reads.
Which parks: the 14 parks whose own page on syr.gov lists tennis courts, less Spirit of Jubilee Park, where no court shows on the 2025 photos.
Counts and the state of the courts: aerial photos from May and June 2025. Pickleball lines and lights: the city's pickleball page.
All read Dec 30, 2026. School, university and apartment courts are left out.
Run: python3 -I _build/cities/make_syracuse.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
LIST = "https://www.syr.gov/Living/Our-Community/Visit-Our-Parks/Visit-Our-Parks"
PARK = LIST + "/"
PB = "https://www.syr.gov/Living/Our-Community/Visit-Our-Parks/Parks-Activities-and-Programs/Pickleball-in-Syracuse"
NEWS = "https://www.syr.gov/News/Parks-News/Parks-2024/2024-08-06-Parks-News"
DR = "https://drumlins.syracuse.edu/club-amenities-membership/tennis/"
SU = "https://experience.syracuse.edu/bewell/about/facilities-and-hours/"
NORTH, EAST, SOUTH = "North side", "East side", "South and west"

# name, lat, lon, address, zip, courts, lit, pickleball lines on, note, page
ROWS = {
 NORTH: [
  ("Schiller Park", 43.06602, -76.13714, "1099 Oak St", "13203", 3, 0, 3, "All three in one row. The slabs next to them aren't tennis courts anymore", "Schiller-Park"),
  ("McChesney Park", 43.07449, -76.14634, "2308 Grant Blvd", "13208", 2, 0, 2, "Next to the Magnarelli community center", "McChesney-Park"),
  ("Lincoln Park", 43.05781, -76.12640, "140 Robinson St", "13203", 1, 0, 1, "A single court between the trees. The paint looked faded on a photo from June 2025", "Lincoln-Park"),
 ],
 EAST: [
  ("Sunnycrest Park", 43.05991, -76.11790, "698 Robinson St", "13206", 6, 0, 0, "The most courts of any city park, next to the running track. There's a group of four and a group of two", "Sunnycrest-Park"),
  ("Barry Park", 43.03020, -76.11722, "600 Broad St", "13210", 2, 0, 2, "Partly shaded by trees", "Barry-Park"),
  ("Homer Wheaton Park", 43.05092, -76.10059, "311 Mountainview Ave", "13224", 2, 0, 2, "These looked in good shape on a photo from May 2025", "Homer-Wheaton-Park"),
  ("Comfort Tyler Park", 43.02267, -76.12956, "1100 Comstock Ave", "13210", 1, 0, 0, "A single court with clear lines. The park also has a playground and a splash pad", "Comfort-Tyler-Park"),
  ("Thornden Park", 43.04231, -76.12776, "201 Ostrom Ave", "13210", 1, 0, 0, "Only one court still has lines. The two beside it have faded away", "Thornden-Park"),
 ],
 SOUTH: [
  ("Upper Onondaga Park", 43.02327, -76.16806, "301 Crossett St", "13207", 4, 0, 2, "Redone in 2024, with four pickleball courts beside them. Two older courts on Arlington Avenue are badly worn", "Onondaga-Park-Upper"),
  ("Meachem Field", 43.00071, -76.14750, "121 W Seneca Tpke", "13205", 3, 3, 3, "The only city park where we found lights on the tennis courts", "Meachem-Field"),
  ("Kirk Park", 43.02729, -76.15375, "300 W Borden Ave", "13205", 3, 0, 0, "Use the three courts at the south end. The six next to them are so worn that the lines are nearly gone", "Kirk-Park"),
  ("Burnet Park", 43.04135, -76.18476, "299 Coleridge Ave", "13204", 2, 0, 2, "On Tipperary Hill. The surface looked worn on a photo from June 2025", "Burnet-Park"),
  ("Wadsworth Park", 43.02639, -76.18167, "1200 Glenwood Ave", "13207", 2, 0, 2, "The park also has a playground and a little league field", "Wadsworth-Park"),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, z, c, lit, pb, note, page in rows:
        p = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "zip": z, "courts": c, "lit": lit, "reserve": 0, "walkon": 0,
             "note": note, "url": PARK + page}
        if lit: p["lights"] = True
        if pb: p["pickleball"] = pb
        parks.append(p)

city = {
  "city": "Syracuse", "state": "NY", "gov": "the City of Syracuse", "checked": "2026-12-30",
  "parks_word": "parks",
  "groups": list(ROWS), "locality": {g: "Syracuse" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Syracuse, New York: map, lights and indoor tennis",
    "desc": "{courts} public tennis courts at {parks} city parks in Syracuse, New York: where they are, which have lights or pickleball lines, and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Syracuse, New York. Sunnycrest Park has the most, with 6, and Meachem Field is the only park where we found lights.",
    "sub": "They're first come, first served. For winter, Drumlins Tennis Club has seven indoor courts, and people who aren't members can book one on the day they play.",
    "indoor_head": "Indoor tennis clubs in Syracuse",
    "indoor": "Drumlins belongs to Syracuse University, but anyone can play. If you aren't a member, call on the day you want to play. A court costs $46 an hour, and the club also lists a $20 guest fee.",
  },
  "book": {"url": LIST, "text": "Syracuse city parks", "phone": "315-473-4330",
           "more": [["Indoor courts at Drumlins", DR + "reserve-a-court/"]]},
  "rules": [
    ["Turning up to play", "The city doesn't take reservations for its courts, so it's first come, first served. If others are waiting, it asks people on the courts with pickleball lines to keep games to an hour."],
    ["Cost", "The city says the courts at Upper Onondaga Park are free. We found no fee for the other parks either."],
    ["Hours", "City parks are open every day from dawn to dusk."],
    ["Lights", "The city says the lights at Meachem Field are there for evening play, but it doesn't say how late they stay on."],
    ["Pickleball lines", "Nine of these parks have tennis courts with pickleball lines too. If you'd rather have a court without them, try Sunnycrest, Kirk or Thornden, or one of the two tennis-only courts at Upper Onondaga."],
    ["Season", "We didn't find dates for when the nets go up in spring or come down in the fall."],
    ["Playing indoors", "Call Drumlins at 315-446-2323 and ask for a same-day reservation. A court costs $46 an hour. The club also lists a $20 guest fee for non-members, so ask what you'll pay in total. A membership is $390 a year for one adult, or $195 for seniors and full-time students, and members can book a week ahead."],
    ["University students", "Full-time undergraduates at Syracuse University and SUNY-ESF can play free at Drumlins with their student ID. They have to call first to reserve."],
    ["University courts", "Syracuse University also has outdoor courts at Skytop and by the Women's Building. They're open from dawn to dusk, but the university doesn't say if people from outside can use them, so we left them out."],
    ["Questions", "Syracuse Parks and Recreation is at 315-473-4330."],
  ],
  "sources": [
    ["City of Syracuse: parks", LIST],
    ["City of Syracuse: pickleball, with the list of lined tennis courts", PB],
    ["City of Syracuse: new courts at Upper Onondaga Park, August 2024", NEWS],
    ["Drumlins Tennis Club: courts", DR],
    ["Drumlins Tennis Club: reservations and prices", DR + "reserve-a-court/"],
    ["Syracuse University: facilities and hours", SU],
    ["Syracuse University: tennis for students", "https://experience.syracuse.edu/bewell/recreation/tennis-and-golf/"],
  ],
  "source_from": "the city and the university",
  "source_note": "Most park pages don't say how many courts there are, so we counted them on aerial photos from May and June 2025. We left out courts where the lines are gone. The city's page for Spirit of Jubilee Park also mentions a tennis court, but we couldn't find one on the photos.",
  "sources_differ": [],
  "labels": [
    ["Downtown", 43.0490, -76.1500],
    ["Eastwood", 43.0660, -76.1010],
    ["The Valley", 42.9905, -76.1480],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Nottingham, Corcoran and Fowler high schools, Lincoln Middle School": "Nothing official found about public play",
    "Syracuse University: Skytop and the Women's Building": "Open dawn to dusk, but the university doesn't say who may play",
    "Upstate University downtown campus": "Nothing official found about public play",
    "Spirit of Jubilee Park": "The city names a tennis court, none shows on the 2025 photos",
    "Skiddy Park, Spencer Park": "The old courts are now a futsal court and a play area",
    "Roesler Park": "Very worn, and the city doesn't list tennis there",
    "Sedgwick Farm Tennis Club": "Members only",
    "Franklin Square": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r.get("pickleball")))
assert tot == (32, 13, 3, 9), tot
(HERE / "ny-syracuse.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ny-syracuse.json", tot)
