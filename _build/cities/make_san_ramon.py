"""San Ramon (California) public courts -> _build/cities/ca-san-ramon.json, which build_city_pages.py reads.
Courts, lights and addresses: the city's tennis page, plus Sunrise Ridge Park from its own park page. The counts match aerial photos from March 5, 2026.
Fee: the city's 2026-27 fee schedule. Lessons and team times: the city's October 2026 court schedules. All read Dec 31, 2026. Pins are ours.
Homeowners', apartment and golf community courts are left out.
Run: python3 -I _build/cities/make_san_ramon.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.sanramon.ca.gov/"
D = S + "our_city/departments_and_divisions/parks_community_services/"
TENNIS = D + "sports_fitness/tennis"
PICKLE = D + "sports_fitness/pickleball"
PARKS = D + "parks_facilities/parks"
FEES = S + "our_city/fee_resolution"
ONE = S + "cms/One.aspx?portalId=10826130&pageId="
BOOK = "https://www.sanramonrecguide.com"

# name, lat, lon, address, courts, courts with lights, note, page
ROWS = [
  ("Dougherty Valley High School", 37.7677119, -121.9053689, "10550 Albion Rd", 8, 8, "Closed to the public while school is in session. In October the school team practiced here on weekday afternoons, and lessons used courts 1 to 4 in the evening and on weekends", PARKS + "/dougherty_valley_high_school_tennis_courts"),
  ("California High School", 37.7487576, -121.9474923, "9900 Broadmoor Dr", 6, 3, "Closed to the public while school is in session. In October the school team had all six courts on weekday afternoons from 4 p.m. on", PARKS + "/california_high_school_tennis_courts_track"),
  ("Athan Downs", 37.7499257, -121.9552518, "Montevideo Dr and Davona Dr", 4, 4, "In October lessons used courts 1 and 2 every afternoon. None were listed on courts 3 and 4", PARKS + "/athan_downs"),
  ("Central Park", 37.7673645, -121.9547918, "12501 Alcosta Blvd", 2, 2, "Four pickleball courts are here too. In October lessons used one tennis court every day but Sunday", PARKS + "/central_park"),
  ("Rancho San Ramon Community Park", 37.7482677, -121.9193961, "1998 Rancho Park Loop Rd", 2, 2, "In October lessons used court 2 on weekday afternoons and on Sunday mornings. None were listed on court 1", PARKS + "/rancho_san_ramon_community_park"),
  ("Coyote Crossing", 37.7771592, -121.9420693, "3495 Rosincress Dr", 1, 0, None, PARKS + "/coyote_crossing"),
  ("Souyen Park", 37.7636267, -121.9079979, "1548 Watermill Rd", 1, 0, None, ONE + "11693251"),
  ("Sunrise Ridge Park", 37.7774765, -121.9924092, "7500 Faria Preserve Pkwy", 1, 0, "The city doesn't say whether this court has lights", ONE + "20570331"),
  ("Valley View Park", 37.7760488, -121.9183458, "Monarch Rd and Star Jasmine Dr", 1, 0, None, ONE + "11693272"),
]
parks = []
for name, lat, lon, address, courts, lit, note, page in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": page}
    if lit: r["lights"] = True
    if note: r["note"] = note
    parks.append(r)

city = {
  "city": "San Ramon", "state": "CA", "gov": "City of San Ramon", "checked": "2026-12-31", "parks_word": "places",
  "words": {
    "title": "Public tennis courts in San Ramon, California: map, lights and reservations",
    "desc": "{courts} public tennis courts at {parks} places in San Ramon, California, 19 of them with lights. Where they are, when lessons and school teams use them, and how residents reserve one. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in San Ramon, California, and 19 of them have lights. More than half are at the two high schools, which are closed to the public while school is in session.",
    "sub": "People who live in San Ramon can reserve a court at five of these places for $10. Lessons and school teams use the bigger ones most weekday afternoons.",
    "lit_head": "Courts with lights",
    "day_head": "Courts without lights",
  },
  "book": {
    "url": BOOK, "text": "Reserve a court (San Ramon residents)", "phone": "925-973-3200",
    "more": [["The city's tennis page and court schedules", TENNIS], ["All San Ramon parks", PARKS]],
  },
  "rules": [
    ["Hours", "City parks are open from dawn until dusk. Courts with lights are open until 10 p.m. when the lights are on, or by reservation."],
    ["High school courts", "California High School and Dougherty Valley High School are closed to the public while school is in session."],
    ["Can I reserve a court?", "Yes, if you live in San Ramon. It costs $10 for 90 minutes, online, 48 hours ahead, and one reservation a day. You can do it for Athan Downs, Central Park, Rancho San Ramon and the two high schools. The city's page doesn't offer it to people from other towns."],
    ["Lessons and team practice", "The city posts court schedules for the five bigger places on its tennis page. On December 31 the newest ones were still October's, so call 925-973-3200 if you want to be sure about a weekday afternoon."],
    ["Coaching", "Only the city's own programs may give paid lessons on city courts."],
    ["Pickleball", "Central Park has four pickleball courts with no reservations, open from dawn until 10 p.m."],
    ["Indoor tennis", "We don't know of any indoor tennis courts in or near San Ramon."],
    ["Private courts", "Several neighborhoods and apartment complexes have their own courts for the people who live there, so we don't count those."],
    ["Questions", "Call the San Ramon Community Center at 925-973-3200 about tennis, or 925-973-3333 about the parks."],
  ],
  "sources": [
    ["City of San Ramon: tennis courts, October 2026 schedules and reservations", TENNIS],
    ["City of San Ramon: parks and hours", PARKS],
    ["City of San Ramon: fee schedule for 2026-27", FEES],
    ["City of San Ramon: pickleball", PICKLE],
    ["City of San Ramon: California High School courts", PARKS + "/california_high_school_tennis_courts_track"],
    ["City of San Ramon: Dougherty Valley High School courts", PARKS + "/dougherty_valley_high_school_tennis_courts"],
    ["City of San Ramon: Sunrise Ridge Park", ONE + "20570331"],
  ],
  "source_note": "We checked every court count on aerial photos from March 2026. The city's tennis page leaves out the court at Sunrise Ridge Park, which is on that park's own page.",
  "sources_differ": [],
  "labels": [
    ["Bishop Ranch", 37.7655, -121.9700],
    ["Dougherty Valley", 37.7560, -121.9080],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Canyon Lakes, The Bridges, Country View and other neighborhood or apartment courts": "Residents",
    "Diablo Vista Park and the Crow Canyon courts": "Outside the city limits",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (26, 9, 19), tot
(HERE / "ca-san-ramon.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ca-san-ramon.json", tot)
