"""Chapel Hill, North Carolina public courts -> _build/cities/nc-chapel-hill.json, which build_city_pages.py reads. Four town parks and the middle school courts the town lists as open after hours.
Sources, read Jan 1, 2027: the town's Tennis & Pickleball page (last changed Dec 22, 2026), its park pages, its December 2026 court schedules, its fee schedule, its rental page and its Dec 3, 2026 news on non-resident fees.
Counts: our own, by eye, on photos from Feb 14, 2025, for Ephesus, Hargraves, Oakwood and Phillips. They match the town. Cedar Falls was being rebuilt in that photo, so its six are the town's count (its December schedule also numbers courts up to 6).
Lights: the town says every place has them except Oakwood. On Dec 22, 2026 it said the new lights at Cedar Falls weren't working as they should.
Left off: Southern Community Park (pickleball lines only), East Chapel Hill High School and the university's courts (public use not confirmed), private clubs, apartments and neighborhoods. Chapel Hill High School is outside the town line.
Re-check: the Cedar Falls lights and the Ephesus pickleball times (January 2027 schedule), and the rental prices from April 1, 2027.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_chapel_hill_nc.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.chapelhillnc.gov/"
E = S + "Events-and-Activities/"
P = E + "Find-a-Park-or-Greenway/Parks/"
PLAY, RENT = E + "Recreation/Recreation-Facilities/Tennis-Pickleball", E + "Recreation/Recreation-Facilities/Rent-a-Facility"
FEES = S + "Town-Government/Departments-and-Offices/Parks-and-Recreation/Parks-and-Recreation-Fee-Schedule"
NEWS = S + "News/Parks-and-Recreation-Non-Resident-Fee-Changes"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, park page, note
ROWS = [
  ("Cedar Falls Park", 35.9579862, -79.0327253, "501 Weaver Dairy Rd", "27514", 6, 6, 0, "Cedar-Falls-Park", "Six new courts, open dawn to 11 p.m. On December 22 the town said the new lights weren't working as they should, so check before a night game"),
  ("Ephesus Park", 35.9343497, -79.014478, "1501 Ephesus Church Rd", "27517", 4, 4, 2, "Ephesus-Park", "Next to Ephesus Elementary School. Tennis goes first on the two shared courts, but some hours on the schedule are set aside for pickleball"),
  ("Phillips Middle School", 35.935781, -79.048419, "606 N Estes Dr", "27514", 4, 4, 0, None, "Open to the public 4 to 11 p.m. Monday to Thursday and dawn to 11 p.m. on weekends. Push a button to turn on the lights"),
  ("Hargraves Community Park", 35.9121188, -79.063791, "216 N Roberson St", "27516", 3, 3, 0, "Hargraves-Community-Park", "Open dawn to 10 p.m. The courts also have shorter lines for kids"),
  ("Oakwood Park", 35.910876, -79.021448, "20 Oakwood Dr", "27517", 1, 0, 0, "Oakwood-Park", "The court is across the street from the playground"),
]
parks = []
for name, lat, lon, address, z, courts, lit, lines, page, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "lights": bool(lit), "reserve": 0, "walkon": 0}
    if page: r["url"] = P + page
    if lines: r["pickleball"] = lines
    r["note"] = note
    parks.append(r)

city = {"city": "Chapel Hill", "state": "NC", "gov": "the Town of Chapel Hill", "checked": "2027-01-01", "parks_word": "places",
  "words": {"title": "Public tennis courts in Chapel Hill, North Carolina: map, lights and hours",
    "desc": "{courts} public tennis courts at {parks} places in Chapel Hill, North Carolina: which have lights, when they're open, and how to rent one. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Chapel Hill, North Carolina: four town parks and a middle school. 17 of the courts have lights.",
    "sub": "You can walk on to any court that isn't reserved. The six courts at Cedar Falls Park are open again after being rebuilt.",
    "lit_head": "Courts with lights", "day_head": "Courts without lights",
    "indoor_head": "Indoor tennis near Chapel Hill",
    "indoor": "We didn't find a public indoor tennis center in Chapel Hill. This private club in Carrboro, the next town over, lets non-members book an indoor court."},
  "indoor_pages": [["North Carolina", "/indoor-tennis/north-carolina/"]],
  "book": {"url": PLAY, "text": "The town's tennis and pickleball page", "phone": "919-968-2784",
    "more": [["Rent a court", RENT]]},
  "rules": [
    ["Getting a court", "Courts are first come, first served when nobody has reserved them. We found no charge for walking on. A reserved time always comes first."],
    ["Check the schedule", "The town's tennis page links to a schedule for each of the four parks. Leagues and lessons have some evenings and weekend hours."],
    ["Renting a court", "An hour costs $10 for Chapel Hill residents and $16 for everyone else, plus $5 for lights. Ask at least two weeks ahead on the town's rental page, or call 919-968-2734. There is also a $100 deposit."],
    ["Orange County residents", "If you live in the county but outside Chapel Hill, you pay the $16 price starting April 1, 2027."],
    ["Hours", "Parks open at dawn. Oakwood closes at dusk, Hargraves at 10 p.m. and Cedar Falls at 11 p.m. The town's pages give two closing times for Ephesus, 10 and 11 p.m."],
    ["Pickleball at Ephesus Park", "Courts 3 and 4 have lines for both sports, and tennis goes first there. But from December 21 to 31 the schedule gave pickleball priority on the tennis courts for part of every day. Look at the schedule before you go. There are also six courts just for pickleball."],
    ["Phillips Middle School", "These four courts can't be reserved. They're open to the public outside school hours. The town doesn't give any hours for Friday."],
    ["Other courts", "East Chapel Hill High School and the university have courts too. We couldn't confirm that the public can use them, so they aren't counted here."]],
  "sources": [["Town of Chapel Hill: tennis and pickleball", PLAY], ["Town of Chapel Hill: Cedar Falls Park", P + "Cedar-Falls-Park"], ["Town of Chapel Hill: parks fees", FEES], ["Town of Chapel Hill: renting a court", RENT], ["Town of Chapel Hill: non-resident fee changes", NEWS]],
  "source_from": "the town's public pages",
  "source_note": "We also counted the courts on aerial photos from February 2025. Cedar Falls was still being rebuilt then, so its six courts are the town's count.",
  "labels": [["Weaver Dairy Rd", 35.96411, -79.04504], ["E Franklin St", 35.91533, -79.04992], ["Estes Dr", 35.92764, -79.03014], ["Mason Farm Rd", 35.89908, -79.05031]],
  "parks": parks, "schools": [],
  "left_off": {"Southern Community Park": "Pickleball lines only", "East Chapel Hill High School": "6 courts, public use not confirmed", "University of North Carolina": "Campus courts and Cone-Kenfield Tennis Center, public use not confirmed", "Chapel Hill High School": "Outside the town line, public use not confirmed", "Chapel Hill Country Club, apartments and neighborhoods": "Private"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(r.get("pickleball", 0) for r in parks))
assert got == (18, 5, 17, 4, 2), got
(HERE / "nc-chapel-hill.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places,", got[2], "lit")
