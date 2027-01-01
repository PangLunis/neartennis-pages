"""Frederick, Maryland public courts -> _build/cities/md-frederick.json, which build_city_pages.py reads. Six city parks.
Sources, read Jan 1, 2027: the city's tennis page, its court and field rental page, its Baker Park court schedule page, its Amber Meadows park page, and a May 2023 city parks update on the city's business blog.
Counts: the city's table says 21 courts at seven parks. Every court was checked by eye on the state's aerial photos (2023-2025 set). Two rows differ, and the photos win:
  Overlook Park: the table says two. The 2020-22 photo shows two; the newest shows one tennis court and three separate pickleball courts.
  Hillcrest Park: the table says one. The 2017-19 photo shows it; the 2020-22 and 2023-25 photos show the same pad painted as a children's play track. Left off.
Lights: the city's table. The photos show poles at the same courts.
Pickleball lines: the city's note and the photos agree (Amber Meadows, Max Kehne, Monarch Ridge, Wetherburne).
Left off: Monocacy Village Park (six pickleball courts, no tennis), high schools, Hood College, Frederick Community College, neighborhood and apartment courts.
Re-check in spring 2027: the city's table, the Baker Park calendars, rental prices.
Pins are ours (on the courts). Run: python3 -I _build/cities/make_frederick_md.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.cityoffrederickmd.gov/"
TENNIS, RENT, SCHED = C + "675/Tennis-Court-Information", C + "1095/Athletic-FieldCourt-Rentals", C + "977/Court-Schedule"
AMBER = C + "Facilities/Facility/Details/Amber-Meadows-Park-75"
BLOG = "https://www.businessinfrederickblog.com/businessinfrederick/2023/5/2/updates-from-city-parks-amp-recreation"

# name, lat, lon, address, zip, courts, lit, park page, courts that also have pickleball lines, note
ROWS = [
  ("Baker Park, Fleming Avenue", 39.4157198, -77.4215262, "500 Fleming Ave", "21701", 6, 6, None, 0, "The most courts in one spot. Groups reserve them at times, so look at the city's calendar first"),
  ("Baker Park, West 2nd Street", 39.416783, -77.417759, "West 2nd St", "21701", 5, 5, None, 0, "A short walk from the Fleming Avenue courts. These have their own calendar of group times"),
  ("Amber Meadows Park", 39.4491941, -77.4114329, "201 Amber Dr", "21702", 2, 2, AMBER, 2, "The park is open from dawn to 10 p.m., with street parking, a playground and a basketball court with lights"),
  ("Max Kehne Park", 39.4260715, -77.4206709, "1100 W 7th St", "21701", 2, 2, None, 2, None),
  ("Overlook Park", 39.40641, -77.44052, "501 Coralberry Ct", "21703", 1, 1, None, 0, "The city's table still says two. The newest aerial photo shows one tennis court, with three pickleball courts beside it"),
  ("Wetherburne Park", 39.4584642, -77.4521259, "2285 Wetherburne Way", "21702", 2, 0, None, 2, None),
  ("Monarch Ridge Park", 39.4095392, -77.4657079, "607 Swallowtail Dr", "21703", 1, 0, None, 1, "Next to a basketball court and a playground"),
]
parks = []
for n, la, lo, ad, z, c, lit, page, lines, note in ROWS:
    r = {"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": 0}
    if page: r["url"] = page
    if lines: r["pickleball"] = lines
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Frederick", "state": "MD", "gov": "the City of Frederick", "checked": "2027-01-01", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Frederick, Maryland: map, lights, rules",
    "desc": "{courts} public tennis courts at {parks} city parks in Frederick, Maryland: where they are, which have lights, how long you can play, and what a reservation costs. Checked {date}.",
    "lead": "{courts} public courts at {parks} city parks in Frederick, Maryland. Baker Park alone has 11, all with lights.",
    "sub": "Courts are first come, first served. At Baker Park, groups reserve some times, and the city posts a calendar you can check first.",
    "lit_head": "Courts with lights", "day_head": "Daytime courts",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "West Winds in New Market rents indoor courts by the hour to people who aren't members. Tennis Frederick has drills and round robins anyone can join, but you need a membership to rent a court."},
  "indoor_pages": [["Maryland", "/indoor-tennis/maryland/"]],
  "book": {"url": TENNIS, "text": "The city's tennis page", "phone": "301-600-1492",
    "more": [["Baker Park court calendars", SCHED], ["Rental prices", RENT]]},
  "rules": [
    ["Getting a court", "Walk on. Courts are first come, first served, unless a group has a permit for that time."],
    ["When people are waiting", "Keep your turn to an hour and a half."],
    ["Baker Park calendars", "The city posts one calendar for the Fleming Avenue courts and one for West 2nd Street. They show when groups have the courts."],
    ["Reserving a court", "Each court costs $10 for a block of time if you live in the city, or $20 if you don't. The blocks are 6 a.m. to noon, noon to 4 p.m., and 4 to 10 p.m. Ask at least 7 days ahead."],
    ["What a reservation takes", "You need an online account with the city. Its rental page also asks for a 20% deposit by Visa or MasterCard, a certificate of insurance and a list of contacts for your group. Questions? Call 301-600-1492."],
    ["Lights", "The city lists lights at Baker Park, Amber Meadows, Max Kehne and Overlook. Its tennis page doesn't say when they go off. The last block you can reserve ends at 10 p.m., and Amber Meadows closes then."],
    ["Lessons", "Teaching for pay isn't allowed on the city's courts."],
    ["On the court", "Wear tennis shoes. No pets, bikes, skateboards, roller skates or hockey."],
    ["Pickleball", "Amber Meadows, Max Kehne, Monarch Ridge and Wetherburne have pickleball lines on their tennis courts. For courts that are only for pickleball, go to Monocacy Village Park, which has six, or Overlook Park, which has three."],
    ["School and college courts", "Frederick's high schools, Hood College and Frederick Community College have courts too. We couldn't find a page that says when the public can use them, so they aren't in our count."]],
  "sources": [["Tennis courts and rules", TENNIS], ["court rental prices", RENT], ["Baker Park court calendars", SCHED], ["Amber Meadows Park", AMBER], ["city parks update, May 2023", BLOG]],
  "source_from": "the City of Frederick",
  "source_note": "We counted every court on the state's newest aerial photos, taken between 2023 and 2025. The city's table says 21 courts at seven parks. It lists two at Overlook Park, where the photo shows one, and one at Hillcrest Park, where the old tennis court is now painted as a children's play track.",
  "labels": [["US-15", 39.47752, -77.39744], ["Rosemont Ave", 39.43609, -77.43668], ["I-70", 39.39871, -77.43149]],
  "parks": parks, "schools": [],
  "left_off": {"Hillcrest Park": "In the city's table, but the court is painted as a children's play track on photos since 2020-22", "Monocacy Village Park": "Six pickleball courts, no tennis", "Frederick, Gov. Thomas Johnson and other public schools": "No page says when the public can use them", "Hood College": "7 courts, public use not confirmed", "Frederick Community College": "6 courts, public use not confirmed", "Dearbought, Worman's Mill and other neighborhood courts": "Private"}}
got = (sum(r["courts"] for r in parks), len({r["name"].split(",")[0] for r in parks}), sum(r["lit"] for r in parks))
assert got == (19, 6, 16), got
(HERE / "md-frederick.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks,", got[2], "lit")
