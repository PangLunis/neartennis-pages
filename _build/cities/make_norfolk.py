"""Norfolk public courts -> _build/cities/va-norfolk.json, which build_city_pages.py reads.
Places and addresses: the City of Norfolk's tennis list, park, pickleball and project pages and its FY 2027-2031 capital plan.
Courts were counted by eye on federal aerial photos from June 20, 2025, and checked on satellite pictures through December 2026.
Pins are ours. All read Dec 28, 2026. School courts are here because the city's own tennis list names them.
University courts, private clubs and courts in housing communities are left out.
Run: python3 -I _build/cities/make_norfolk.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
N = "https://www.norfolk.gov/"
TENNIS, PICKLE, PARKS = N + "6238/Tennis", N + "5925/Pickleball", N + "5423/Parks"
MAURY, FITNESS = N + "6623/Project-Overview", N + "6500/Enhanced-Norfolk-Fitness-Wellness-Center"
PLAN = N + "DocumentCenter/View/113999/14-Capital-Improvement-Plan"
D = N + "Facilities/Facility/Details/"

# name, lat, lon, address, courts, courts with lights, tennis courts with pickleball lines, note, page
ROWS = {
 "City parks and centers": [
  ("Fergus Reid Tennis Courts", 36.8683033, -76.3085358, "911 Orapax St", 8, 0, 2, "Three blue courts and five older, worn ones", None),
  ("Northside Park", 36.928527, -76.2536887, "8400 Tidewater Dr", 7, 0, 0, "Six courts in pairs and one on its own. The city's list says six. Light poles stand beside the courts", D + "Northside-Park-38"),
  ("Lakewood Park", 36.8902058, -76.265354, "1612 Willow Wood Dr", 3, 0, 0, "Rebuilt in 2025. The city's list still shows the nine old courts", D + "Lakewood-Park-37"),
  ("Tarrallton Park", 36.9265104, -76.2219482, "2100 Tarrallton Dr", 3, 0, 0, "First come, first served. Worn in June 2025, and satellite pictures show a new blue surface since fall 2026", D + "Tarrallton-Park-40"),
  ("Lafayette Park", 36.8805773, -76.2805479, "3500 Granby St", 2, 2, 2, "Park hours are dawn to dusk", D + "Lafayette-Park-36"),
  ("Berkley Park", 36.8283413, -76.2768779, "706 Walker Ave", 1, 0, 0, None, None),
  ("Huntersville Community Center", 36.8600852, -76.2743707, "830 Goff St", 1, 0, 0, "Three pickleball courts sit beside it", None),
 ],
 "School courts on the city's list": [
  ("Lake Taylor High School", 36.8699538, -76.1968926, "1384 Kempsville Rd", 6, 6, 0, "Rebuilt in 2025, with two pickleball courts beside them. The courts are at the east end of the school grounds", None),
  ("Booker T. Washington High School", 36.8537634, -76.2678023, "1111 Park Ave", 6, 0, 0, None, None),
  ("Granby High School", 36.9076416, -76.2783055, "7101 Granby St", 6, 0, 0, "Light poles stand along the courts", None),
  ("Norview High School", 36.898918, -76.2405938, "6501 Chesapeake Blvd", 6, 0, 0, "Light poles stand on both sides of the courts", None),
  ("Academy for Discovery at Lakewood", 36.882414, -76.263717, "1701 Alsace Ave", 6, 0, 0, None, None),
  ("Azalea Gardens Middle School", 36.910716, -76.2123821, "7721 Azalea Garden Rd", 6, 0, 0, "Worn, with lines that were hard to see in June 2025. The city plans to improve these courts", None),
  ("William H. Ruffner Academy", 36.8461717, -76.2756897, "610 May Ave", 6, 0, 0, "Very worn in June 2025, with weeds on the courts", None),
  ("James Blair Middle School", 36.8696241, -76.2956472, "730 Spotswood Ave", 4, 0, 0, None, None),
  ("Larrymore Elementary School", 36.9110301, -76.2215754, "7600 Halprin Dr", 3, 0, 0, "The city's list says four. We saw three, plus a small fenced practice space", None),
  ("Little Creek Elementary School", 36.9177916, -76.2089545, "7901 Nancy Dr", 1, 0, 0, "Worn in June 2025", None),
 ],
}
parks = []
for group, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pickle, note, page in rows:
        r = {"name": name, "area": group, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
             "reserve": 0, "walkon": 0}
        if lit:
            r["lights"] = True
        if note:
            r["note"] = note
        if pickle:
            r["pickleball"] = pickle
        if page:
            r["url"] = page
        parks.append(r)

city = {
  "city": "Norfolk", "state": "VA", "gov": "City of Norfolk", "checked": "2026-12-28",
  "parks_word": "parks, centers and schools",
  "groups": list(ROWS), "locality": {g: "Norfolk" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Norfolk, Virginia: map, lights and closed courts",
    "desc": "{courts} public tennis courts at {parks} parks, centers and schools in Norfolk, Virginia: where they are, which look worn, which are closed or being rebuilt, and indoor courts nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts in Norfolk, Virginia: 25 at seven city parks and centers, and 50 at ten schools on the city's own tennis list.",
    "sub": "Several places have been rebuilt or closed since the city made its list, so we counted from newer photos. We found no fee and no way to reserve a court on the city's website.",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Centers in and around Norfolk where non-members can play. The two in the city both let anyone book a court.",
  },
  "indoor_miles": 15,
  "book": {"url": TENNIS, "text": "City's list of tennis courts", "phone": "757-823-4291",
           "more": [["Pickleball courts", PICKLE], ["City parks", PARKS]]},
  "rules": [
    ["Getting a court", "The city's tennis page gives places and addresses, but no hours, price or way to reserve. For Tarrallton Park the city says it's first come, first served. The parks office is at 757-823-4291."],
    ["School courts", "Norfolk Public Schools manages these. The city's capital plan calls the courts on school property public, but the city's tennis page gives no public hours. Don't count on them during school or team practice."],
    ["Lights", "The city's project list said Lake Taylor High's rebuilt courts would get lights, and new poles were up in 2025. A city council member's news post says Lafayette Park's courts have lights. In June 2025 we also saw light poles at Northside Park, Granby High and Norview High. We don't know when any of them are on."],
    ["Closed or being rebuilt", "Barraud Park: the city's list says closed for renovation. A reopening ceremony set for September 26, 2026 was postponed during flooding, and we couldn't confirm a new date. Maury High: courts removed for a new school, due in late 2028 with six new ones. Larchmont Elementary: satellite pictures from fall 2026 show the old courts torn up and new ones being built. Norfolk Fitness and Wellness Center: closed, with four tennis courts planned in a new building due in fall 2027."],
    ["On the city's list but not counted", "Norview Middle's courts were rebuilt in 2025 on a shorter slab, and we haven't seen how many there are now. At Northside Middle and Rosemont Middle we saw no playable tennis courts in June 2025."],
    ["Next in line", "The city's capital plan says Azalea Gardens Middle School and Tarrallton Park are the next courts due for improvements."],
  ],
  "sources": [
    ["City of Norfolk: tennis courts", TENNIS],
    ["City of Norfolk: pickleball courts", PICKLE],
    ["City of Norfolk: parks", PARKS],
    ["City of Norfolk: capital improvement plan, 2027 to 2031 (PDF)", PLAN],
    ["City of Norfolk: new Maury High School", MAURY],
    ["City of Norfolk: new fitness and wellness center", FITNESS],
    ["WHRO: Barraud Park's reopening, September 24, 2026", "https://www.whro.org/local-government/2026-09-24/after-three-years-norfolks-historic-barraud-park-to-reopen-with-multi-million-dollar-renovation"],
  ],
  "source_from": "these public pages",
  "source_note": "We counted courts on federal aerial photos from June 20, 2025. Lakewood Park was a building site that day, so its three courts come from a city council member's February 2025 news post on the plan and from satellite pictures through December 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Lakewood Park: the city's tennis page lists 9 courts; they were torn out in 2025 and the plan was 3 tennis courts, 3 pickleball courts and 1 multi-use court.",
    "Northside Park: the city's tennis page lists 6 courts; the June 20, 2025 photo shows 7.",
    "Larrymore Elementary: the city's tennis page lists 4 courts; the June 20, 2025 photo shows 3 and a small practice space.",
    "Maury High: the city's tennis page lists 8 courts; its project page says they were removed.",
    "Norview Middle: the city's tennis page lists 6 courts; the slab was rebuilt about 17 metres shorter in 2025.",
    "Lake Taylor High's lights: from the city's parks project list as archived in March 2025; that page is no longer online.",
  ],
  "labels": [
    ["Naval Station Norfolk", 36.94167, -76.29734],
    ["Ocean View", 36.95006, -76.24652],
    ["Military Circle", 36.8552, -76.20915],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Barraud Park": "Closed for renovation on the city's tennis page; reopening not confirmed",
    "Maury High School": "Courts removed for the new school",
    "Larchmont Elementary School": "Being rebuilt; opening not confirmed",
    "Norview Middle School": "Rebuilt in 2025; new number of courts not seen",
    "Northside Middle School": "No tennis courts seen on the June 20, 2025 photo",
    "Rosemont Middle School": "Broken slab without lines on the June 20, 2025 photo",
    "Norfolk Fitness and Wellness Center": "Closed March 28, 2025 and torn down",
    "Ocean View Elementary School": "Two worn courts on the photo, but not on the city's tennis list",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (75, 17, 8), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [25, 50]
(HERE / "va-norfolk.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("va-norfolk.json", tot)
