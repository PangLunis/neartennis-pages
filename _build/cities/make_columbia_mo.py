"""Columbia, Missouri public courts -> _build/cities/mo-columbia.json, which build_city_pages.py reads. Six city parks and one high school the city lists as open after hours.
Sources, read Jan 1, 2027: the city's list of parks with tennis, its page for each park, its reservation page, its project pages (Cosmo-Bethel, Fairview, Albert-Oakland) and its fall 2026 program guide.
Counts: our own, by eye, on Esri photos from February 22, 2026. They match the city's numbers at all seven places.
Lights: the city says Cosmo and Cosmo-Bethel are lit. Its rental table says courts 9-12 at Cosmo-Bethel aren't, but its facility page says all 12 are, a 2015 project added the last four, and the photo shows poles around all three banks. Hickman: poles with lamps on the photo only.
Left off: Albert-Oakland Park (its tennis court was torn out for pickleball in 2025-26), Battle High School (8 courts, nothing says the public can use them), the university's and Stephens College's courts, clubs and private neighborhoods.
Re-check: the Cosmo-Bethel resurfacing (bids were due June 16, 2026, no dates posted) and the 2027 lesson dates.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_columbia_mo.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.como.gov/"
P = S + "parks/"
LIST, BOOK, LESSONS = S + "park-feature/tennis-courts/", S + "parks-and-recreation/reservable-tennis-courts/", S + "parks-and-recreation/leisure-times-fall-2026/"
BETHEL, WORK, ALBERT = S + "contacts/cosmo-bethel-tennis-courts/", "https://beheard.como.gov/cosmo-bethel-park-tennis-court-improvements", P + "albert-oakland-park/"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, park page, note
ROWS = [
  ("Cosmo-Bethel Park", 38.90356, -92.34219, "4500 Bethel St", "65203", 12, 12, 0, "cosmo-bethel-park", "Three sets of four courts around a small shelter. Resurfacing is planned for all 12 and we found no dates, so call 573-874-7706 before you go"),
  ("Rapp Tennis Courts at Cosmo Park", 38.970997, -92.368284, "1615 Business Loop 70 W", "65202", 8, 8, 0, "columbia-cosmopolitan-recreation-area", "Right by the parking lot on Business Loop 70. Lined for kids 10 and under too"),
  ("Hickman High School", 38.962008, -92.329858, "1104 N Providence Rd", "65203", 6, 6, 0, "hickman-high-school", "Open to the public after school hours, when the school isn't using them"),
  ("Fairview Park", 38.942021, -92.382043, "1001 Fairview Rd", "65203", 4, 0, 0, "fairview-park-school", "In the woods beside Fairview Elementary School. Resurfaced in spring 2025. Two courts have shorter lines for kids"),
  ("Philips Park", 38.901954, -92.291074, "4251 Philips Farm Rd", "65201", 2, 0, 0, "philips-park", "Across the road from the Columbia Sports Fieldhouse, which is the address here. Four pickleball courts are next to them"),
  ("Rock Quarry Park", 38.911017, -92.311217, "2002 Grindstone Pkwy", "65201", 2, 0, 2, "rock-quarry-park", "The courts looked worn, with cracks, on a February 2026 photo"),
  ("Shepard Boulevard Park", 38.936903, -92.295628, "2717 Shepard Blvd", "65201", 2, 0, 2, "shepard-boulevard-park-school", "Shared with Shepard Boulevard Elementary School. City tennis lessons are held here"),
]
parks = []
for name, lat, lon, address, z, courts, lit, lines, page, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "lights": bool(lit), "reserve": 0, "walkon": 0, "url": P + page + "/", "note": note}
    if lines: r["pickleball"] = lines
    if name == "Fairview Park": r["backboard"] = True
    parks.append(r)

city = {"city": "Columbia", "state": "MO", "gov": "the City of Columbia", "checked": "2027-01-01", "parks_word": "places",
  "words": {"title": "Public tennis courts in Columbia, Missouri: map, lights and booking",
    "desc": "{courts} public tennis courts at {parks} places in Columbia, Missouri: which have lights, which you can reserve, what it costs and where the city's lessons are. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Columbia, Missouri. Twenty-six of them have lights, at three places.",
    "sub": "You can reserve a court at Cosmo, Cosmo-Bethel and Fairview for $15 an hour. At the other city parks, it's first come, first served.",
    "lit_head": "Courts with lights", "day_head": "Courts without lights"},
  "book": {"url": BOOK, "text": "Courts you can reserve, and prices", "phone": "573-874-7706",
    "more": [["Courts in St. Louis", "/tennis-courts/missouri/st-louis/"], ["Courts in Kansas City", "/tennis-courts/missouri/kansas-city/"], ["Courts in Springfield", "/tennis-courts/missouri/springfield/"]]},
  "rules": [
    ["Reserving a court", "Call 573-874-7706 to reserve courts 5 to 12 at Cosmo-Bethel, any of the eight at Cosmo Park or the four at Fairview. Courts 1 to 4 at Cosmo-Bethel are reserved through Rock Bridge High School."],
    ["What it costs", "$15 an hour for a court, $60 for a court all day, or $99 for four courts all day."],
    ["If it rains", "The rainout line is 573-874-7663. If rain cancels your reservation, call 573-874-7706 the next business day to move it. Otherwise you don't get your money back."],
    ["Hours", "Cosmo Park is open from 6 a.m. to midnight. The other city parks here are open from 6 a.m. to 11 p.m. We found no posted times for the court lights."],
    ["Work at Cosmo-Bethel", "The city plans to resurface all 12 courts and put new lights on courts 1 to 4. It asked for bids in spring 2026. We found no start or finish date, so check before you drive over."],
    ["Albert-Oakland Park", "The city's page for this park still mentions a tennis court, but it's gone. The area was rebuilt for pickleball in 2025 and 2026."],
    ["Lessons", "The city's group lessons are at Shepard Boulevard Park, for kids 6 and up and adults. The fall 2026 sessions cost $60. We haven't seen the 2027 dates yet."],
    ["Indoor tennis", "We didn't find an indoor court in Columbia that says it's open to the public. The University of Missouri has an indoor tennis center, so ask the university before you go."]],
  "sources": [["City of Columbia: parks with tennis courts", LIST], ["City of Columbia: reservations and prices", BOOK], ["City of Columbia: Cosmo-Bethel courts", BETHEL], ["City of Columbia: Cosmo-Bethel resurfacing plan", WORK],
    ["City of Columbia: Albert-Oakland Park", ALBERT], ["City of Columbia: fall 2026 programs and lessons", LESSONS]],
  "source_from": "these public pages",
  "source_note": "We counted every court on aerial photos from February 2026. The city's price list says courts 9 to 12 at Cosmo-Bethel have no lights, but its page about the courts says all 12 do, and we saw light poles around all of them. At Hickman we saw the lights on the photo, but haven't checked that the public can use them at night.",
  "labels": [["Downtown", 38.95163, -92.3296], ["University of Missouri", 38.9380, -92.3288], ["Columbia Mall", 38.9639, -92.3750]],
  "parks": parks, "schools": [],
  "left_off": {"Albert-Oakland Park": "Tennis court removed for pickleball, 2025-26", "Battle High School": "8 courts, no public-use statement found", "University of Missouri and Stephens College": "College courts", "Country Club of Missouri, swim clubs, neighborhoods": "Private"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(r.get("pickleball", 0) for r in parks))
assert got == (36, 7, 26, 3, 4), got
(HERE / "mo-columbia.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places,", got[2], "lit")
