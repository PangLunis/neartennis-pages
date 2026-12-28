"""Richmond, VA: writes va-richmond.json for build_city_pages.py.

Area: the city of Richmond. 15 of the 24 places the city's own pages list for tennis.
Names, addresses, hours, how to reserve and the lights at Byrd and Battery: the city's pages.
Courts were counted by eye on aerial photos from February 14 and 26, 2025. The city gives no court counts per park.
All read Dec 28, 2026.
Left out: nine listed places where the photos show no tennis court, school and university courts, private clubs, and
courts in Henrico and Chesterfield counties.
Run: python3 -I _build/cities/make_richmond.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CITY = "https://www.rva.gov/parks-recreation"
ATHLETICS = CITY + "/athletics-division"
FACILITIES = CITY + "/about-department"
FEES = CITY + "/scheduling-events-and-fees"
PROJECTS = "https://www.rva.gov/node/11896"
POLES = "Light poles stand by the court, but the city doesn't say whether they're for tennis"

# name, lat, lon, address, courts, lit, park page, note
ROWS = [
  ("Byrd Park", 37.54742, -77.47932, "600 S Arthur Ashe Blvd", 12, 1, "byrd-park", "The tennis courts stay open after sunset, when the rest of the park closes"),
  ("Battery Park", 37.56685, -77.43982, "2803 Dupont Cir", 10, 1, "battery-park", "Push-button lights. The courts are by Hawthorne Ave and Overbrook Rd. Arthur Ashe learned to play here"),
  ("Westover Community Center", 37.52017, -77.49014, "1301 Jahnke Rd", 7, 0, None, "The narrow pen at the north end is pickleball"),
  ("Mary Munford Playground", 37.56298, -77.50026, "211 Westmoreland St", 4, 0, None, "The surface looked worn in February 2025"),
  ("Reid Community Center", 37.48755, -77.50790, "1301 Whitehead Rd", 4, 0, None, None),
  ("Fisher Community Center", 37.54692, -77.58244, "3701 Garden Rd", 2, 0, None, None),
  ("Fonticello Park", 37.51639, -77.46179, "2813 Bainbridge St", 2, 0, None, "Also called Carter Jones Park. Shorter youth lines are painted inside the courts"),
  ("Forest Hill Park", 37.51895, -77.47473, "4021 Forest Hill Ave", 2, 0, "forest-hill-park", "Pickleball courts next door"),
  ("Ann Hardy Plaza", 37.57490, -77.41652, "3300 1st Ave", 1, 0, None, None),
  ("Bill Robinson Playground", 37.52963, -77.40540, "721 N 35th St", 1, 0, None, POLES + ". Pickleball courts next door"),
  ("Broad Rock Sports Complex", 37.48410, -77.48185, "4825 Old Warwick Rd", 1, 0, None, "Next to six pickleball courts"),
  ("Bryan Park", 37.59419, -77.47050, "4308 Hermitage Rd", 1, 0, None, "Pickleball courts next door"),
  ("Chimborazo Playground", 37.52782, -77.41446, "2900 E Grace St", 1, 0, None, "Shorter youth lines are painted inside the court"),
  ("Hotchkiss Field Community Center", 37.56941, -77.42223, "701 E Brookland Park Blvd", 1, 0, None, POLES + ". Next to six pickleball courts"),
  ("Powhatan Community Center", 37.51578, -77.40535, "5051 Northampton St", 1, 0, None, POLES + ". Pickleball courts next door"),
]
parks = []
for name, lat, lon, address, courts, lit, page, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lit else 0, "reserve": 0, "walkon": 0}
    if page: r["url"] = CITY + "/" + page
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Richmond", "state": "VA", "checked": "2026-12-28", "parks_word": "city parks and centers", "indoor_miles": 16,
  "words": {
    "title": "Public tennis courts in Richmond, VA: map, lights, reservations",
    "desc": "{courts} public tennis courts at {parks} city parks and centers in Richmond, Virginia: where they are, which have lights, how to reserve one for $5 an hour, and an indoor court nearby. Checked {date}.",
    "sub": "To reserve a court, call the city's scheduling office. The city lists $5 a court an hour.",
    "lit_head": "Courts with lights",
    "day_head": "Daylight courts",
    "indoor": "The closest indoor court we know of that anyone can book. It's one court, about 16 miles northwest of downtown.",
    "indoor_head": "Indoor club nearby"},
  "book": {"url": FEES, "text": "Fees and scheduling", "phone": "804-646-0761", "more": [["City tennis list", ATHLETICS], ["All park facilities", FACILITIES]]},
  "rules": [
    ["Reserve", "Call the scheduling office at 804-646-0761. The city lists $5 a court an hour, in prices that took effect July 1, 2024. People who live outside Richmond pay 30% more."],
    ["Permit fee", "The same price list has a $25 permit processing fee for using public grounds, and you don't get it back. Ask whether it applies to your booking."],
    ["Walk on", "The city's pages don't say how walk-on play works or whether anything is charged for it."],
    ["Lights", "The city names lights for tennis at Byrd and Battery, both for \"anytime play\"."],
    ["Hours", "City parks are open from sunrise to sunset. The city says Byrd Park's tennis courts are the exception there."],
    ["Listed, but no court found", "The city's tennis lists also name Abner Clay Park, Gillies Creek Park, Greene Playground, Lucks Field, and the Blackwell, Broad Rock, Thomas B. Smith, Thompson and Whitcomb Court community centers. We saw no tennis court at any of them on the February 2025 photos."]],
  "sources": [["Athletics and tennis list", ATHLETICS], ["Park facilities list", FACILITIES], ["Scheduling and fees", FEES], ["Byrd Park", CITY + "/byrd-park"], ["Battery Park", CITY + "/battery-park"], ["Forest Hill Park", CITY + "/forest-hill-park"], ["Park projects", PROJECTS]],
  "source_note": "The city doesn't say how many courts each park has, so we counted them on aerial photos from February 2025. A court changed since then may differ.",
  "sources_differ": [
    "The city says it maintains 'more than 140' tennis courts, and its inventory says 136. We found 50 at the 24 places it lists.",
    "Byrd Park: the city still writes 600 South Boulevard. The street is now S Arthur Ashe Blvd.",
    "Fees: an older city page (scheduling-events-and-fees-0) has $35 and $50 a court and a $15 permit fee, with the office's former address. We use the page dated July 1, 2024.",
    "Forest Hill, Bill Robinson, Bryan, Powhatan, Broad Rock Sports Complex and Hotchkiss are on the city's pickleball list too. Westover's pickleball pen isn't."],
  "labels": [["Downtown", 37.53882, -77.43356], ["Scott's Addition", 37.56959, -77.47122], ["Belle Isle", 37.52920, -77.45284]],
  "parks": parks, "schools": [],
  "left_off": {
    "Petronius S. Jones Park": "One tennis court beside two pickleball courts on the February 14, 2025 photo, but the city lists the park only for pickleball.",
    "J.L. Francis Community Center": "Two worn courts with faded lines and no nets on the February 14, 2025 photo. Not on the city's tennis lists.",
    "Oak Grove Playground": "A futsal court, not tennis.",
    "Nine listed places": "Abner Clay (basketball only), Blackwell (basketball), Broad Rock Community Center (new school building), Gillies Creek (ball fields), Greene (school building), Lucks Field and Thomas B. Smith (building sites), Thompson (ball fields), Whitcomb Court (bare pad without lines)."}}

courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
got = (courts, len(parks), lit, sum(r["lit"] for r in parks))
assert got == (50, 15, 2, 22), got
(HERE / "va-richmond.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
