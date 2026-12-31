"""Jackson, Mississippi public courts -> _build/cities/ms-jackson.json, which build_city_pages.py reads.
Which parks: the places with tennis in the city's own park table (jacksonms.gov), plus Lake Hico Park, where the table names no
tennis but the photo shows two courts with nets. Counts, pins and the state of the courts: aerial photos from January 1, 2026.
Lights: the city's table and, for the two tennis centers, the visitor bureau. All read Dec 30, 2026.
School, club, apartment and backyard courts are left out.
Run: python3 -I _build/cities/make_jackson.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
CITY = "https://jacksonms.gov/visit-jackson/city-parks/"
VJ = "https://www.visitjackson.com/directory/"
PB, DV, USTA = "https://tennis.ms/", VJ + "dorothy-vest-tennis-center/", "https://playtennis.usta.com/dorothyvesttenniscenter"
GOOD, WORN = "Courts in good shape", "Worn courts, so look before you go"

# name, lat, lon, address, zip, courts, lit, note, page, phone
ROWS = {
 GOOD: [
  ("Parham Bridges Park", 32.36602, -90.14396, "5055 Old Canton Rd", "39211", 12, 12, "A tennis center with a pro shop and courts to rent. Pickleball has its own courts here", PB, "601-956-1105"),
  ("Dorothy Vest Tennis Center, Battlefield Park", 32.28801, -90.19996, "771 W Porter St", "39204", 11, 11, "Six blue hard courts and five clay courts. A sixth clay court had no lines or net on the photo", DV, "601-960-1388"),
  ("Lake Hico Park", 32.36836, -90.19345, "4851 Watkins Dr", "39206", 2, 0, "Two courts with nets by Watkins Drive. The park also has a playground, restrooms and a walking trail", None, None),
 ],
 WORN: [
  ("Tennis Center South", 32.26736, -90.24863, "1517 W McDowell Rd", "39204", 14, 14, "The best of this group. The three pairs of courts closest to McDowell Road had nets, but at least two of the four pairs behind them didn't", None, None),
  ("Grove Park", 32.35177, -90.20577, "4126 Parkway Ave", "39213", 6, 6, "Grass was growing in the cracks, and we couldn't see any nets", None, None),
  ("Legion Complex", 32.32108, -90.24213, "4500 South Dr", "39209", 6, 6, "Cracked and faded, and we couldn't make out any nets", None, None),
  ("Sykes Park", 32.25138, -90.23860, "520 Sykes Rd", "39212", 4, 4, "Two pairs of cracked courts. We could see only one net", None, None),
  ("Westside Park", 32.30930, -90.27939, "1450 Wiggins Rd", "39209", 2, 2, "The city's list still says four courts, but there are two, with faded paint and no nets that we could see", None, None),
  ("Presidential Hills Park", 32.36399, -90.26497, "900 Flag Chapel Rd", "39209", 2, 0, "The city itself says these courts are in poor condition", None, None),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, z, c, lit, note, page, phone in rows:
        p = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "zip": z, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "note": note}
        if page: p["url"] = page
        if phone: p["phone"] = phone
        if lit: p["lights"] = True
        parks.append(p)

city = {
  "city": "Jackson", "state": "MS", "gov": "the City of Jackson", "checked": "2026-12-30",
  "parks_word": "parks",
  "groups": list(ROWS), "locality": {g: "Jackson" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Jackson, Mississippi: map, lights and court condition",
    "desc": "{courts} public tennis courts at {parks} parks in Jackson, Mississippi: where they are, which have lights, which are in good shape and which are worn. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Jackson, Mississippi. Start with Parham Bridges in the north or Dorothy Vest near downtown, which have the best courts.",
    "sub": "Most of the other park courts looked badly worn on aerial photos from January 2026, so we list them separately. Dorothy Vest also has clay courts, the only public ones in the state according to the center.",
  },
  "book": {"url": PB, "text": "Parham Bridges Tennis Center", "phone": "601-956-1105",
           "more": [["Dorothy Vest Tennis Center", DV]]},
  "rules": [
    ["Renting a court", "Parham Bridges is open to everyone and rents out courts. We found no price or online booking there or at Dorothy Vest, so call first: 601-956-1105 for Parham Bridges and 601-960-1388 for Dorothy Vest."],
    ["Opening hours", "The visitor bureau gives 8 am to 7 pm on weekdays for Dorothy Vest and nothing for the weekend. We didn't find hours for Parham Bridges or for the other parks."],
    ["Lights", "The city or the visitor bureau lists lights at every park here except Lake Hico and Presidential Hills. They don't say if the lights still work, so don't count on them at the worn courts."],
    ["Worn courts", "We looked at every park on aerial photos from January 1, 2026. Courts can be repaired or get worse after a photo is taken, so bring a backup plan if you try one of these."],
    ["Lessons and events", "Parham Bridges has lessons for kids from age 4 and for adults, plus drills, leagues and social mixers. Dorothy Vest has teaching pros too."],
    ["Pickleball", "Parham Bridges has separate pickleball courts, open for play every day."],
    ["Indoor tennis", "We didn't find an indoor court in Jackson that's open to the public. River Hills Club has indoor courts, but it's for members."],
  ],
  "sources": [
    ["City of Jackson: city parks", CITY],
    ["Parham Bridges Tennis Center", PB],
    ["Visit Jackson: Dorothy Vest Tennis Center", DV],
    ["Dorothy Vest Tennis Center", USTA],
    ["Visit Jackson: Parham Bridges Park", "https://www.visitjackson.com/blog/parham-bridges-park-transformation/"],
  ],
  "source_from": "the city and the tennis centers",
  "source_note": "We counted the courts on aerial photos from January 1, 2026, because the city's list has no date and doesn't match what's there now. The city lists 15 courts at Parham Bridges, where the center now says twelve, and four at Westside, where we see two.",
  "sources_differ": [],
  "labels": [
    ["Downtown", 32.3015, -90.1800],
    ["Fondren", 32.3380, -90.1720],
    ["South Jackson", 32.2400, -90.2100],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Wingfield High School, Chastain and Whitten middle schools, Timberlawn Elementary": "Courts without nets, too worn to play",
    "Jackson State, Millsaps, Tougaloo, Peeples and Cardozo middle schools, Jackson Prep": "Nothing official found about public play",
    "River Hills Club, The Country Club of Jackson": "Members only",
    "Apartment and backyard courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (59, 9, 55), tot
(HERE / "ms-jackson.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ms-jackson.json", tot)
