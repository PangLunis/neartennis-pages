"""Tuscaloosa, Alabama courts anyone can use -> _build/cities/al-tuscaloosa.json, which build_city_pages.py reads.
Two places: the city's tennis center (day fee) and the University of Alabama's recreation courts (monthly membership open to the community).
Counts, prices and hours: the center's own page, the city's news of November 16, 2026 and the university recreation pages, all read Dec 30, 2026.
Pins: aerial photo of January 30, 2024. No source says how many of the center's 30 courts have lights, so the page doesn't give a number.
School, club, apartment and backyard courts are left out.
Run: python3 -I _build/cities/make_tuscaloosa.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
TTC = "https://tennis.tcpara.org/"
NEWS = "https://www.tuscaloosa.com/posts/2026/11/16/city-of-tuscaloosa-holds-ribbon-cutting-for-tuscaloosa-tennis-center-expansion"
UREC, UMEM, UHRS = ("https://urec.sl.ua.edu/" + p for p in ("facilities/courts/", "visit/membership/", "about/hours-of-operation/"))
PB = "https://www.tcpara.org/athletics/pickleball"
DAY, MONTH = "Pay by the day", "Join by the month"

parks = [
  {"name": "Tuscaloosa Tennis Center", "area": DAY, "lat": 33.20998, "lon": -87.51018, "address": "715 21st Ave E", "zip": "35404", "courts": 30, "lit": 30, "lights": True,
   "reserve": 0, "walkon": 0, "note": "18 hard and 12 clay courts, next to Jaycee Park. Twenty of them opened in November 2026. A $15 guest fee covers the whole day", "url": TTC, "phone": "205-331-0211"},
  {"name": "Parker-Haun Tennis Complex", "area": MONTH, "lat": 33.21011, "lon": -87.53059, "address": "550 Peter Bryce Blvd", "courts": 12, "lit": 12, "lights": True,
   "reserve": 0, "walkon": 0, "pickleball": 6, "note": "The University of Alabama's recreation courts. People who aren't at the university can join for $60 a month", "url": UREC, "phone": "205-348-5140"},
]

city = {
  "city": "Tuscaloosa", "state": "AL", "gov": "the City of Tuscaloosa", "checked": "2026-12-30",
  "parks_word": "places",
  "groups": [DAY, MONTH], "locality": {DAY: "Tuscaloosa", MONTH: "Tuscaloosa"},
  "words": {
    "title": "Tennis courts in Tuscaloosa, Alabama: map, prices, hours and indoor courts",
    "desc": "Where anyone can play tennis in Tuscaloosa, Alabama: {courts} outdoor courts at {parks} places, 3 indoor courts, what they cost and when they're open. Checked {date}.",
    "lead": "{courts} outdoor courts at {parks} places in Tuscaloosa, Alabama that anyone can use. The city's tennis center has 30 of them, and you can play there all day for $15.",
    "sub": "The center added 20 courts in November 2026 and has three indoor courts too. The other 12 are the University of Alabama's recreation courts, which take members from outside the university.",
    "indoor_head": "Indoor clubs in Tuscaloosa",
    "indoor": "The three indoor courts are at the tennis center. You pay by the hour, on top of the $15 guest fee.",
  },
  "book": {"url": TTC, "text": "Tuscaloosa Tennis Center", "phone": "205-331-0211",
           "more": [["University of Alabama recreation membership", UMEM]]},
  "rules": [
    ["Playing for a day", "You don't need a membership at the Tuscaloosa Tennis Center. The $15 guest fee is per player and gives you the outdoor courts for the day."],
    ["Reserving", "If you aren't a member, you can reserve up to 24 hours ahead with a credit card. Book from the center's website or call 205-331-0211."],
    ["Opening hours", "The tennis center is open Monday to Thursday 7 am to 9 pm, Friday 7 am to 8 pm, Saturday 8 am to 5 pm and Sunday noon to 6 pm."],
    ["Monthly membership at the center", "$74 for an adult, $66.50 from age 62, $45 for ages 19 to 24 and $30 for 18 and under. The outdoor courts are included."],
    ["The university's courts", "Community membership is $60 a month with no contract, from age 16. The courts are open 7 am to 10:30 pm on weekdays and from 7:30 am on weekends. Parking on campus needs a permit on weekdays from 7 am to 6 pm."],
    ["Indoor courts", "$16 an hour on weekdays from 7 to 9 am and noon to 3 pm, and on Saturday after noon. All other times are $24. Cancel at least 6 hours ahead or you pay for the court."],
    ["Lights", "Both places are open after dark and have lights. We didn't find how many of the tennis center's courts have them, so ask when you book an evening."],
    ["Bowers Park and Kentuck Park", "The park authority's website still lists tennis at both. Bowers Park's courts are for pickleball now, and Kentuck Park's courts were gone on aerial photos from July and December 2025."],
    ["Free courts", "We didn't find a free public tennis court in the city that's still there, or a school that says the public can use its courts."],
  ],
  "sources": [
    ["Tuscaloosa Tennis Center", TTC],
    ["City of Tuscaloosa: tennis center expansion, November 2026", NEWS],
    ["University of Alabama: recreation courts", UREC],
    ["University of Alabama: recreation membership", UMEM],
    ["University of Alabama: recreation hours", UHRS],
    ["PARA: pickleball at Bowers Park", PB],
  ],
  "source_from": "the tennis center, the city and the university",
  "source_note": "The tennis center's prices are the ones it has charged since February 1, 2026.",
  "sources_differ": [],
  "labels": [
    ["Downtown", 33.2062, -87.5640],
    ["Alberta", 33.1990, -87.4980],
    ["Lake Tuscaloosa", 33.2700, -87.5030],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Bowers Park, Kentuck Park (Northport)": "No tennis courts any more",
    "University of Alabama varsity courts, Stillman College, high schools": "Nothing official found about public play",
    "Tuskaloosa Racquet Club, The Westerfield Club, Indian Hills Country Club": "Private clubs",
    "Two courts beside a ball field near Reese Phifer Avenue": "Owner unknown",
    "Apartment and backyard courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks))
assert tot == (42, 2), tot
(HERE / "al-tuscaloosa.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("al-tuscaloosa.json", tot)
