"""Schaumburg, Illinois public courts -> _build/cities/il-schaumburg.json, which build_city_pages.py reads.
Which parks: the Schaumburg Park District's parks and facilities directory (parks with "Tennis Court"), plus Abrahamsen Park from its pickleball page.
Counts: aerial photos from March 8 and 9, 2026. Lights: the directory ("Lights" or "No Lights"). All read Dec 31, 2026. School, HOA and apartment courts are left out.
Run: python3 -I _build/cities/make_schaumburg.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SPD = "https://www.parkfun.com/"
DIR = SPD + "parks-facilities-directory"
LIST = SPD + "facilities-list/parks-facilities-full-list"
COURTS = SPD + "parks/tennis-courts"
RENT = SPD + "parks/rental-information"
PB = SPD + "programs-events/athletics/pickleball"
TEN = SPD + "programs-events/athletics/tennis"
STP = SPD + "facilities/schaumburg-tennis-plus"
FEES = SPD + "facilities/schaumburg-tennis-plus-court-fees"

# name, lat, lon, address, zip, courts, lit, note, url
ROWS = [
  ("Atcher Park", 42.0124666, -88.1214357, "730 S Springinsguth Rd", "60193", 2, 2, None, LIST),
  ("Hoover Park", 42.0327166, -88.1177656, "301 N Springinsguth Rd", "60194", 2, 2, "Next to Hoover School", LIST),
  ("Meineke Park", 42.0178152, -88.0736376, "220 E Weathersfield Way", "60193", 2, 2, "The court lights are on only from Memorial Day through Labor Day", COURTS),
  ("Zocher Park", 42.0434746, -88.1006892, "931 N Salem Dr", "60194", 2, 2, "Next to Keller Junior High", LIST),
  ("Eagle Park", 42.0125257, -88.0963412, "621 W Boxwood Dr", "60193", 1, 1, "Next to Aldrin School. The court beside it was turned over to in-line skating", LIST),
  ("Timbercrest Park", 42.0219411, -88.0820549, "120 W Beech Dr", "60193", 1, 1, "One tennis court beside six pickleball courts", LIST),
  ("Abrahamsen Park", 42.0233865, -88.0701794, "230 S Summit Dr", "60193", 2, 0, "The district doesn't say whether these have lights. We saw none on a March 2026 photo", PB),
  ("Belle Park", 42.0222872, -88.1539111, "2661 W Belle Ln", "60193", 2, 0, None, LIST),
  ("Bock Park", 42.0211154, -88.1102307, "1223 W Sharon Ln", "60193", 2, 0, None, LIST),
  ("Connelly Park", 42.0302856, -88.0390192, "64 N Azalea Dr", "60173", 2, 0, None, LIST),
  ("Golf and Knollwood Park", 42.0445323, -88.1366281, "1151 N Knollwood Dr", "60194", 2, 0, None, LIST),
  ("Kingsport East Park", 42.0064772, -88.061077, "750 E Wise Rd", "60193", 2, 0, None, LIST),
  ("Pembroke Park", 42.0196441, -88.1402359, "2410 W Weathersfield Way", "60193", 2, 0, None, LIST),
  ("Roberts Park", 42.00997, -88.0856886, "201 W Hartford Dr", "60193", 2, 0, None, LIST),
  ("Russ Parker Park", 42.0339089, -88.0498551, "301 National Pkwy", "60173", 2, 0, None, LIST),
  ("Sunset Park", 42.0037775, -88.0667166, "1301 Sunset Dr", "60193", 2, 0, "The park closes at sunset", LIST),
  ("Bond Park", 42.0220085, -88.1219341, "1623 W Warwick Ln", "60193", 1, 0, None, LIST),
  ("Brandenburg Park", 42.0358628, -88.1374132, "600 N Knollwood Dr", "60194", 1, 0, "The park closes at sunset. A second court is for in-line skating and had no net on a March 2026 photo", LIST),
  ("Briar Pointe Park", 41.9945428, -88.1227002, "1845 Heron Dr", "60193", 1, 0, None, LIST),
]
parks = []
for n, lat, lon, a, z, c, lit, note, url in ROWS:
    p = {"name": n, "lat": lat, "lon": lon, "address": a, "zip": z, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "url": url}
    if lit: p["lights"] = True
    if note: p["note"] = note
    parks.append(p)

city = {
  "city": "Schaumburg", "state": "IL", "gov": "the Schaumburg Park District", "runs": "The park district", "checked": "2026-12-31",
  "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in Schaumburg, Illinois: map, lights and indoor courts",
    "desc": "{courts} public tennis courts at {parks} parks in Schaumburg, Illinois: which have lights and when they're on, what indoor court time costs, and other indoor clubs nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Schaumburg, Illinois, and 10 of them have lights. They all belong to the Schaumburg Park District, and no park has more than two.",
    "sub": "The lighted courts are at Atcher, Eagle, Hoover, Meineke, Timbercrest and Zocher parks. For winter, the district runs an indoor club with eight courts.",
    "lit_head": "Courts with lights",
    "day_head": "Courts without lights",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Schaumburg Tennis Plus is the park district's own club, and you can use it with a membership or a daily fee. Court time is extra. The others are in nearby towns, some with rules for guests.",
  },
  "indoor_miles": 9.2,
  "indoor_pages": [["Illinois", "/indoor-tennis/illinois/"]],
  "book": {"url": COURTS, "text": "The park district's tennis courts page", "phone": "847-985-2115"},
  "rules": [
    ["Cost and booking", "The park district says its outdoor courts aren't reserved, so just turn up. We didn't find a fee for them. Some courts are used for lessons in summer, and lessons go first."],
    ["Lights and nets", "The lights are on from April 1 through November 15. Meineke Park is different: Memorial Day through Labor Day only. The nets go up around April 1."],
    ["Park hours", "The parks are open 7am to 11pm, except Brandenburg and Sunset, which close at sunset."],
    ["Pickleball", "Most of these courts have pickleball lines too. At 12 parks there's also a device to change the net height, so check the net before you start. Olympic Park and Timbercrest Park have separate pickleball courts."],
    ["Schaumburg Tennis Plus", "From September through May a court is $16 an hour on weekday mornings before 9, $22 in the daytime and $28 on weekday evenings. Weekends are $28 until 3pm, then $22. In summer it's $16 all day. The membership or daily fee is on top. One page says non-members can reserve open courts 24 hours ahead, and another says court booking is for members only, so call 847-884-0678 first."],
    ["School courts", "Schaumburg High School has 12 courts, but we found nothing official about public play there, so we left them out."],
  ],
  "sources": [
    ["Schaumburg Park District: tennis courts", COURTS],
    ["Schaumburg Park District: parks and facilities", LIST],
    ["Schaumburg Park District: park rental information", RENT],
    ["Schaumburg Park District: pickleball", PB],
    ["Schaumburg Park District: tennis programs", TEN],
    ["Schaumburg Tennis Plus", STP],
    ["Schaumburg Tennis Plus: court rates", FEES],
  ],
  "source_from": "the Schaumburg Park District",
  "source_note": "The district says which parks have tennis and which have lights, but not how many courts. We counted those on aerial photos from March 2026. Abrahamsen Park's own entry leaves out tennis, but the district's pickleball page mentions its tennis courts and the photo shows two.",
  "sources_differ": [
    "Abrahamsen Park: no tennis in the district's directory; tennis courts named on its pickleball page; 2 courts with nets on the March 2026 photo. Counted as 2.",
    "Brandenburg Park: 'one tennis court is converted for in-line skating' in the directory; both still have tennis lines on the March 2026 photo but only one has a net. Counted as 1.",
    "Atcher Park: 'S. Springinsguth Lane' for the park and 'S. Springinsguth Road' for the pool at the same address. Road used.",
    "Schaumburg Tennis Plus: 'members only' for court booking on the club page; non-members 24 hours ahead on the tennis page.",
    "Timbercrest Park: 'Tennis Courts' in the directory; 1 tennis and 6 pickleball courts on the photo. Counted as 1.",
  ],
  "labels": [
    ["Woodfield Mall", 42.0468, -88.0377],
    ["Spring Valley", 42.0283, -88.0552],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Schaumburg High School": "Nothing official found about public play",
    "Sheffield Ridge, Walden, Dunbar Lakes, Legend Lane, The XXI and other HOA or apartment courts": "Residents",
    "Einstein Park": "Run by the same district but in Hanover Park",
    "Remington Place and Lakewood": "Courts gone on the March 2026 photo",
    "Pat Shephard Center": "A small court, about 18 m long, at a preschool center",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (33, 19, 10), tot
(HERE / "il-schaumburg.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("il-schaumburg.json", tot)
