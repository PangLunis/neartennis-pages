"""Bend, Oregon courts anyone can use -> _build/cities/or-bend.json, which build_city_pages.py reads.
Four places: three park-district parks (free, first come first served) and Central Oregon Community College (term pass open to the community).
Counts, hours and prices: the park district's park pages and rules and the college's own pages, all read Dec 30, 2026.
Counts and pins checked on aerial photos of September 23, 2025. Neither source mentions lights, so the page says to plan on daylight.
High school, club, neighborhood and apartment courts are left out.
Run: python3 -I _build/cities/make_bend.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
BP = "https://www.bendparksandrec.org/"
JUN, SUM, SYL = (BP + "park/" + p + "/" for p in ("juniper-park", "summit-park", "sylvan-park"))
RENT, PB = BP + "facility-rental/", BP + "parks-trails/pickleball/"
ADULT, YOUTH = BP + "activities/sports/adult-sports/", BP + "activities/sports/youth-sports/"
CO = "https://cocc.edu/departments/sports/"
PLAY, RATE, HRS = CO + "open-play-and-events.aspx", CO + "rates.aspx", CO + "mazama-gym-schedule.aspx"
ACB = "https://www.athleticclubofbend.com/tennis"
FREE, PASS = "Free park courts", "College courts, with a term pass"

parks = [
  {"name": "Juniper Park", "area": FREE, "lat": 44.0569041, "lon": -121.2948759, "address": "800 NE 6th St", "zip": "97701", "courts": 4, "lit": 0,
   "reserve": 0, "walkon": 4, "note": "Next to Juniper Swim & Fitness Center, with a parking lot and a restroom that's open all year", "url": JUN},
  {"name": "Summit Park", "area": FREE, "lat": 44.075074, "lon": -121.3274528, "address": "1150 NW Promontory Dr", "zip": "97703", "courts": 2, "lit": 0,
   "reserve": 0, "walkon": 2, "note": "On Awbrey Butte, renovated in 2016. There's a parking lot, and a restroom from spring to fall", "url": SUM},
  {"name": "Sylvan Park", "area": FREE, "lat": 44.0795705, "lon": -121.3341346, "address": "2996 NW Three Sisters Dr", "zip": "97703", "courts": 2, "lit": 0,
   "reserve": 0, "walkon": 2, "note": "At the top of Awbrey Butte, joined to Summit Park by an unpaved trail. Street parking, and a restroom from spring to fall", "url": SYL},
  {"name": "Central Oregon Community College", "area": PASS, "lat": 44.0705308, "lon": -121.3495652, "address": "2600 NW College Way", "zip": "97703", "courts": 4, "lit": 0,
   "reserve": 0, "walkon": 0, "note": "Beside Mazama Gym. Open to the community with a $130 term pass, when classes don't have the courts. Pickleball is played here too", "url": PLAY, "phone": "541-383-7700"},
]

city = {
  "city": "Bend", "state": "OR", "gov": "the Bend Park and Recreation District", "runs": "The park district", "checked": "2026-12-30",
  "parks_word": "places",
  "groups": [FREE, PASS], "locality": {FREE: "Bend", PASS: "Bend"},
  "words": {
    "title": "Tennis courts in Bend, Oregon: map, free courts, hours and prices",
    "desc": "Where anyone can play tennis in Bend, Oregon: {courts} outdoor courts at {parks} places, which ones are free, when they're open and what the college's pass costs. Checked {date}.",
    "lead": "{courts} outdoor courts at {parks} places in Bend, Oregon that anyone can use. Eight of them are free, at three parks, and you don't need to book.",
    "sub": "Juniper Park has the most free courts, with four. The other four are at Central Oregon Community College, where people from the community can buy a pass for the term.",
  },
  "book": {"url": BP + "parks-trails/tennis/", "text": "Bend Park and Recreation District", "phone": "541-389-7275",
           "more": [["Central Oregon Community College passes", RATE]]},
  "rules": [
    ["The free courts", "The courts at the three parks are first come, first served. The park district's partner programs may have them at times."],
    ["Juniper Park from April to October", "The park district lists these four courts among the sports facilities it rents out from April 1 to October 31, so a group may have them."],
    ["Park hours", "The three parks are open 5 am to 10 pm."],
    ["Lights", "Neither the park district nor the college mentions lights on these courts, so plan on playing by daylight."],
    ["The college's pass", "Register, sign the waiver and pick up a sticker at the Boyle Education Center each term. The community price is $130, and it goes down as the term goes on: four weeks in, it's $91."],
    ["The college's hours", "From January 4 to March 19, 2027 the hours are Monday to Friday 7 am to 8 pm, Saturday 10 am to 1 pm and Sunday 5 to 8 pm, with January 18 closed. Classes come first, and times can change."],
    ["Lessons", "The park district offers tennis lessons for adults, and for kids aged 6 to 14 from April to June."],
    ["Indoor tennis", "We didn't find an indoor court in Bend that's open to everyone. The Athletic Club of Bend has seven, for its tennis members. Kids aged 5 to 17 who aren't members can join its clinics."],
    ["Pickleball", "Pine Nursery Park has 24 pickleball courts. Ponderosa Park and Quail Park have pickleball too."],
    ["High school courts", "We didn't find a page that says when the public can use them, so they aren't on this map."],
  ],
  "sources": [
    ["Bend Park and Recreation District: Juniper Park", JUN],
    ["Bend Park and Recreation District: Summit Park", SUM],
    ["Bend Park and Recreation District: Sylvan Park", SYL],
    ["Bend Park and Recreation District: rentals", RENT],
    ["Bend Park and Recreation District: adult sports", ADULT],
    ["Bend Park and Recreation District: youth sports", YOUTH],
    ["Bend Park and Recreation District: pickleball", PB],
    ["Central Oregon Community College: open play", PLAY],
    ["Central Oregon Community College: rates", RATE],
    ["Central Oregon Community College: hours", HRS],
    ["Athletic Club of Bend: tennis", ACB],
  ],
  "source_from": "the park district and the college",
  "source_note": "We checked the number of courts at each place on aerial photos from September 2025.",
  "sources_differ": [],
  "labels": [
    ["Downtown", 44.0560, -121.3190],
    ["Awbrey Butte", 44.0895, -121.3400],
    ["Southeast Bend", 44.0270, -121.2790],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Summit, Bend Senior, Mountain View and Caldera high schools": "No page found about public use",
    "Athletic Club of Bend, Broken Top Club, Bend Golf Club": "Private clubs",
    "Awbrey Glen, City View, Mountain High, North Rim, River Canyon Estates, Rivers Edge Village, Sunrise Village": "For the people living there",
    "One court near NW Skyline Ranch Rd": "Owner unknown",
    "Apartment courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks))
assert tot == (12, 4), tot
(HERE / "or-bend.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("or-bend.json", tot)
