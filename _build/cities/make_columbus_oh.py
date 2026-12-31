"""Columbus, Ohio parks -> _build/cities/oh-columbus.json, which build_city_pages.py reads. (Columbus, Georgia is make_columbus.py.)
Counts, lights and addresses: Columbus Recreation and Parks' outdoor courts page, its court sheet and each park's own page. New Albany Tennis Center: its own site and New Albany Parks.
Courts were counted by eye on aerial photos dated March 24 or April 8, 2026 (New Albany: June 23, 2025, the summer layout without the bubbles). Pins are ours. All read Dec 31, 2026.
The city says 100 tennis courts at 28 parks; the photos show 96: Goodale 4, not 6 (3 pickleball courts nearby), Tuttle 2, not 4 (a small soccer court is there now). Marion-Franklin: the sheet says no lights, its park page says lighted, and poles are on the photo.
Re-check: the city's sheet for Goodale and Tuttle, New Albany's outdoor season (May 1) and winter prices (fall 2027), the Mock Park trail work (end of 2027), Spring Swing 2027.
Run: python3 -I _build/cities/make_columbus_oh.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
CITY = "https://columbusrecparks.com/"
COURTS, TENNIS, PARK = CITY + "facilities/rentals/sports/outdoor-courts/", CITY + "wellness/athletics/tennis/", CITY + "parks/"
SHEET = "https://docs.google.com/spreadsheets/d/e/2PACX-1vQejU1CCRFUJbTzWxNqveN7ZhUiDfCi1P2OHdRAEixb7-uCzxMZF-9D4rpC6MEMZoKdesHNCt2KN6Za/pubhtml"
NATC, NAPARKS = "https://www.newalbanytenniscenter.com/", "https://naparksohio.org/parks-and-facilities/thompson-park/"
NORTH, DOWNTOWN, EAST, SOUTH, OTHER = "North side", "Downtown and campus", "East side", "South and west", "Another place to play"
Y, N = True, False      # lights: the city's court sheet or the park's page

# name, lat, lon, address, courts, lights, note, the park's page name on columbusrecparks.com
ROWS = {
NORTH: [
  ("Whetstone Park", 40.0413135, -83.0216987, "3923 N High St", 11, Y, None, "whetstone-park-and-columbus-park-of-roses"),
  ("Antrim Park", 40.0787912, -83.0366856, "5800 Olentangy River Rd", 6, Y, None, "antrim-park"),
  ("Woodward Park", 40.0722814, -82.9840186, "5147 Karl Rd", 6, Y, None, "woodward-park"),
  ("Champions Golf Course", 40.0500383, -82.9429765, "3900 Westerville Rd", 6, N, None, "champions-golf-course"),
  ("Casto Park", 40.0822604, -82.9248033, "5487 Cedardale Dr", 4, N, None, "casto-park"),
  ("Carriage Place Park", 40.0688869, -83.0894028, "4900 Sawmill Rd", 2, N, None, "carriage-place-park"),
  ("Cooke Park", 40.0470813, -82.9709644, "3911 Dresden St", 2, N, None, "cooke-park"),
  ("Northcrest Park", 40.0620819, -83.0705182, "5095 Reed Rd", 2, N, None, "northcrest-park"),
  ("Riverside Green Park", 40.0899756, -83.1047876, "6650 Canaan Cir", 2, N, None, "riverside-green-park"),
], DOWNTOWN: [
  ("Schiller Park", 39.9422867, -82.9917717, "1069 Jaeger St", 4, Y, None, "schiller-park"),
  ("Tuttle Park", 40.0083906, -83.0150676, "240 W Oakland Ave", 2, Y, None, "tuttle-park"),
  ("Goodale Park", 39.9760574, -83.0085669, "120 W Goodale St", 4, N, "3 pickleball courts nearby in the park", "goodale-park"),
  ("Beatty Park", 39.9703961, -82.9701131, "247 N Ohio Ave", 2, N, None, "beatty-park"),
  ("Driving Park", 39.9447343, -82.9490181, "1100 Rhoads Ave", 2, N, None, "driving-park"),
  ("Sawyer Park", 39.9756128, -82.973968, "475 N 20th St", 2, N, "Surface looked cracked", "sawyer-park"),
  ("Blackburn Park", 39.9588186, -82.9758765, "263 Carpenter St", 1, N, "Open sunrise to sunset", "blackburn-park"),
  ("Clinton-Como Park", 40.0276489, -83.0229263, "3299 Riverside Dr", 1, N, None, "clinton-como-park"),
], EAST: [
  ("Wolfe Park", 39.9670923, -82.9488508, "105 Park Dr", 8, Y, None, "wolfe-park"),
  ("Linden Park", 40.0183502, -82.9750394, "1254 Briarwood Ave", 2, Y, None, "linden-park"),
  ("Krumm Park", 39.9882499, -82.9241803, "854 Alton Ave", 1, Y, None, "krumm-park"),
  ("Big Walnut Park", 39.9414126, -82.8659096, "5000 E Livingston Ave", 4, N, None, "big-walnut-park"),
  ("Brentnell Park", 39.9957945, -82.9483072, "1280 Brentnell Ave", 2, N, None, "brentnell-park"),
  ("Maloney Park", 40.0008912, -82.9657293, "1701 Joyce Ave", 2, N, None, "maloney-park"),
  ("Mock Park", 40.0134353, -82.9426356, "2520 Mock Rd", 1, N, None, "mock-park"),
], SOUTH: [
  ("Westgate Park", 39.9461395, -83.0821481, "455 S Westgate Ave", 6, Y, None, "westgate-park"),
  ("Marion-Franklin Park", 39.9085642, -82.9679104, "2801 Lockbourne Rd", 5, Y, "3 separate pickleball courts", "marion-franklin-park"),
  ("Scioto Southland Park", 39.8821578, -82.9895177, "3901 Parsons Ave", 4, Y, None, "scioto-southland-park"),
  ("Holton Park", 39.961787, -83.0671619, "303 N Eureka Ave", 2, N, None, "holton-park"),
], OTHER: [
  ("New Albany Tennis Center", 40.0673447, -82.8428684, "5600 Thompson Rd", 5, N, "Free outdoors from May through September. Indoors under bubbles, by the hour, from October through April", None),
]}
OFF = {
  "Lincoln Tower Park (Ohio State)": "Ohio State's recreation site says membership gives access to its outdoor facilities; no public hours found",
  "Albany Crossing Park": "One court on the photo, but the city lists only basketball there",
  "Schools, colleges, clubs, apartments and homes": "No word on public hours, or private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lights, note, page in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0}
        if lights: r["lights"] = True
        if note: r["note"] = note
        if page: r["url"] = PARK + page + "/"
        else: r["phone"] = "614-855-6230"
        parks.append(r)

city = {"city": "Columbus", "state": "OH", "gov": "the City of Columbus", "checked": "2026-12-31", "parks_word": "parks and tennis centers", "indoor_miles": 16,
  "groups": list(ROWS), "locality": {a: "Columbus" for a in ROWS},
  "words": {"title": "Public tennis courts in Columbus, Ohio: map, lights, rules",
    "desc": "{courts} public tennis courts at {parks} places in Columbus, OH: where they are, which have lights and how long you can play when others are waiting. Checked {date}.",
    "lead": "{courts} public outdoor courts in Columbus, Ohio: 96 at 28 city parks and 5 at a tennis center.", "sub": "Eleven of the parks have lights. The most courts are at Whetstone Park, with 11, and Wolfe Park, with 8.",
    "indoor_head": "Indoor tennis nearby", "indoor": "Clubs in and around Columbus where non-members can rent a court or take a class."},
  "book": {"url": COURTS, "text": "City court rules and permits", "phone": "614-645-3337", "more": [["City list of courts", SHEET], ["City tennis programs", TENNIS]]},
  "rules": [
    ["Getting a court", "You don't need a permit to play at a city park. Any court that isn't booked is first come, first served."],
    ["When others are waiting", "The city's limit is 60 minutes for singles and 90 minutes for doubles."],
    ["Booked courts", "Events, leagues and lessons need a city permit, which costs $10 an hour for each facility. The city's outdoor courts page has the request form and a link to its court schedule."],
    ["Hours", "City parks are open from 7 a.m. to 11 p.m., except Blackburn Park, which is open from sunrise to sunset."],
    ["Pickleball lines", "Most of these parks have pickleball lines painted on tennis courts, so you may find pickleball players there. Goodale and Marion-Franklin have separate pickleball courts."],
    ["Leagues and lessons", "The city runs adult leagues in spring, summer and fall. In fall 2026 a team paid $40 for five weeks of open doubles at Woodward Park or Champions. In summer 2026 there was also a beginner clinic at Whetstone Park for ages 8 to 12, at $85 for residents. We didn't see 2027 dates yet."],
    ["New Albany Tennis Center", "From May 1 to September 30 its courts are outdoors, open to everyone, and first come, first served. From October 1 to April 30 they're under bubbles and you rent by the hour, up to 7 days ahead. Non-members pay $48 an hour, or $44 on weekdays from 9 a.m. to 4 p.m. On Fridays from 11 a.m. to 3 p.m. it's $30 through April 30. Call 614-855-6230."],
    ["Lights", "The city's list says ten of these parks have lights. It says Marion-Franklin doesn't, but that park's own page says its courts are lighted, and we saw the poles on a photo from March 2026. We haven't checked that every light works."]],
  "sources": [["outdoor courts", COURTS], ["list of courts", SHEET], ["tennis programs", TENNIS], ["New Albany Tennis Center", NATC], ["New Albany Parks", NAPARKS]],
  "source_from": "the City of Columbus and New Albany Tennis Center",
  "source_note": "We counted the courts on aerial photos, from March and April 2026 for the city parks. The city says it has 100 tennis courts, and we count 96. Goodale Park shows four tennis courts, not six, and Tuttle Park shows two, not four.",
  "labels": [["Downtown", 39.9620, -83.0007], ["Clintonville", 40.0520, -83.0330], ["German Village", 39.9480, -82.9850], ["Hilltop", 39.9565, -83.0800], ["Linden", 40.0270, -82.9620], ["Northland", 40.0850, -82.9700], ["Airport", 39.9980, -82.8870]],
  "parks": parks, "schools": [], "left_off": OFF}
own = [r for r in parks if "url" in r]
assert (sum(r["courts"] for r in own), len(own), sum(r["lit"] for r in own)) == (96, 28, 55), (sum(r["courts"] for r in own), len(own), sum(r["lit"] for r in own))
assert (sum(r["courts"] for r in parks), len({r["name"] for r in parks}), len({r["name"] for r in parks if r["lit"]})) == (101, 29, 11)
(HERE / "oh-columbus.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(sum(r["courts"] for r in parks), "courts,", len(parks), "places")
