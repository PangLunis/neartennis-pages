"""Oklahoma City parks -> _build/cities/ok-oklahoma-city.json, which build_city_pages.py reads.
Counts: the city's park master plan for MAPS 4 (January 2025, every neighborhood and community park, 105 in all) lists tennis courts at 13 parks. The four big parks outside that plan (Will Rogers, Earlywine, Lincoln, Overholser) were counted on photos; the first two match their tennis centers' own pages.
Every court was checked by eye on aerial photos dated December 9 to 11, 2025. Pins are ours. All pages read Dec 31, 2026.
South Rotary Park's 3 courts are in ruins with no nets (plan and photo), so they aren't counted. Lights: poles seen on the photos at Will Rogers, Earlywine and Pitts only; Earlywine's page says its 12 courts are lighted.
Re-check in 2027: MAPS 4 work at Pitts, Macklanburg and North Rotary (first phase), the 2 new courts at Booker T. Washington Park, then Sellers, McCracken, Reed, South Rotary, Goodholm. Earlywine's winter hours.
Run: python3 -I _build/cities/make_oklahoma_city.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
OKC = "https://www.okc.gov/"
PARKS, LOCATIONS = OKC + "Community-Recreation/OKC-Parks", OKC + "Community-Recreation/OKC-Parks/Park-Locations"
PLAN = OKC + "files/assets/city/v/1/maps/maps-4/parks-master-plan-compressed.pdf"
PHASE1 = OKC + "News-articles/City-Council-approves-final-plans-for-first-phase-of-MAPS-4-Neighborhood-and-Community-Parks"
BTW = OKC + "News-articles/City-Council-approves-final-plans-for-MAPS-4-Booker-T.-Washington-Park-improvements"
OTC, EARLY = "https://www.okctenniscenter.com/", "https://playtennis.usta.com/earlywinetennis"
SF, HT = "https://sfflc.com/rent-the-facility/", "https://hiddentrailsokc.com/tennis-memberships/"
BETHANY = "https://www.cityofbethany.org/departments/public_works/parks/index.php"
CENTERS, NORTH, MIDDLE, SOUTH, PAID = "City tennis centers", "North side", "East and west", "South side", "Other places anyone can pay to play"
Y, N = True, False      # lights: poles seen on the December 2025 photos
W = {"backboard": True}  # the plan lists a practice wall

# name, lat, lon, address, courts, lights, note, more
ROWS = {
CENTERS: [
  ("OKC Tennis Center at Will Rogers Park", 35.505487, -97.5819003, "3400 N Portland Ave", 24, Y, "Plus 6 indoor courts and 6 small courts for kids", {"book": OTC, "phone": "405-946-2739"}),
  ("Earlywine Tennis Center", 35.3494092, -97.5702464, "3101 SW 119th St", 12, Y, "Winter hours: noon to 8 p.m. daily, when it feels like 40 degrees or warmer", {"phone": "405-691-5430"}),
], NORTH: [
  ("Goodholm Park", 35.4961703, -97.516514, "2701 N Robinson Ave", 5, N, None, W),
  ("Memorial Park", 35.5062765, -97.5326541, "1152 NW 36th St", 4, N, None, {}),
  ("Hefner Park", 35.5461308, -97.5726016, "3301 NW Grand Blvd", 2, N, None, W),
  ("Louis A. Macklanburg Park", 35.5877953, -97.5532482, "2234 NW 117th St", 2, N, None, {}),
  ("North Oklahoma City Rotary Park", 35.5281139, -97.5894433, "5708 N Tulsa Ave", 2, N, None, {}),
  ("Belle Isle Park", 35.5349086, -97.5605532, "2701 NW 62nd St", 1, N, None, W),
], MIDDLE: [
  ("Riley Leroy Pitts Park", 35.4889101, -97.4874292, "1920 N Kate Ave", 2, Y, None, {}),
  ("Overholser Park", 35.4853214, -97.6640016, "2402 E Overholser Dr", 2, N, None, {}),
  ("Jack W. Cornett Park", 35.4998329, -97.6146804, "3001 N Grove Ave", 1, N, None, W),
  ("Lincoln Park", 35.5189903, -97.4761167, "4712 N Martin Luther King Ave", 1, N, None, {}),
  ("Reed Park", 35.4820257, -97.5677773, "1217 N May Ave", 1, N, "Major cracks, says the city's 2025 park plan", {}),
], SOUTH: [
  ("E.M. Sellers Park", 35.3825749, -97.557795, "8301 S Villa Ave", 3, N, "Major cracks, says the city's 2025 park plan", {}),
  ("McCracken Park", 35.400435, -97.5020367, "410 SE 64th St", 2, N, None, {}),
  ("Mackleman Park", 35.4101493, -97.4305648, "5501 Mackleman Dr", 1, N, "The lines are faint", {}),
], PAID: [
  ("Santa Fe Family Life Center", 35.535271, -97.5117873, "6300 N Santa Fe Ave", 1, N, "$25 an hour, or $35 after 4 p.m. on weekdays and all weekend", {"phone": "405-840-1817"}),
  ("Hidden Trails Country Club", 35.4000027, -97.5538355, "6501 S Country Club Dr", 3, N, "Guests pay $10 each for up to 2 hours", {"phone": "405-685-7751"}),
]}
OFF = {
  "South Rotary Park": "Its 3 old courts are badly worn and have no nets. The city plans to take them out",
  "Booker T. Washington Park": "2 tennis courts are planned. Work was due to start in December 2026",
  "Governor's Mansion": "One court, inside the grounds",
  "Ripper Park": "In Bethany, just outside the city",
  "Schools, clubs, apartments and homes": "No word on public hours, or private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lights, note, more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0}
        if lights: r["lights"] = True
        if note: r["note"] = note
        parks.append(r | more)

city = {"city": "Oklahoma City", "state": "OK", "gov": "the City of Oklahoma City", "checked": "2026-12-31", "parks_word": "parks and tennis centers", "indoor_miles": 16,
  "groups": list(ROWS), "locality": {a: "Oklahoma City" for a in ROWS},
  "words": {"title": "Public tennis courts in Oklahoma City: map, lights, prices",
    "desc": "{courts} outdoor tennis courts at {parks} places in Oklahoma City: where they are, which have lights and which are worn out. Checked {date}.",
    "lead": "{courts} outdoor courts anyone can play on in Oklahoma City: 65 at 16 city parks and tennis centers, and 4 at two places that charge by the hour or by the visit.",
    "sub": "More than half of the city's courts are at two tennis centers, with 24 at Will Rogers Park and 12 at Earlywine Park.",
    "indoor_head": "Indoor tennis nearby", "indoor": "Places in and around Oklahoma City where non-members can play indoors."},
  "book": {"url": OTC, "text": "Reserve at the OKC Tennis Center", "phone": "405-946-2739", "more": [["Earlywine Tennis Center", EARLY], ["City parks", PARKS]]},
  "rules": [
    ["Tennis centers", "You can reserve an indoor or outdoor court at the OKC Tennis Center online, after you make a Court Reserve account. It's open from 8 a.m. to 10 p.m. Monday to Thursday and 8 a.m. to 8 p.m. Friday to Sunday. We couldn't find court prices online for it or for Earlywine, so call first."],
    ["Park hours", "City parks are open from 5 a.m. to 11 p.m."],
    ["Lights", "On aerial photos from December 2025 we saw light poles at both tennis centers and at Riley Leroy Pitts Park. We didn't see any at the other city parks. We haven't checked that every light works."],
    ["Court condition", "In its January 2025 park plan the city graded its neighborhood courts from A to F. Pitts got an A and Memorial a B. Macklanburg, Mackleman and North Rotary got a C. Belle Isle, Cornett, Goodholm, Hefner and McCracken got a D. Reed and Sellers got an F."],
    ["Work ahead", "The city is fixing up all of its neighborhood parks through a program called MAPS 4. Pitts, Macklanburg and North Rotary are in the first group, and that work was due to start in fall 2026, so a court there could be closed. The plan would also give Sellers new courts, and swap the courts at McCracken and Reed for multi-use ones. Final designs can change."],
    ["Practice walls", "The city's plan lists a wall to hit against at Goodholm, Belle Isle, Hefner and Cornett parks."],
    ["Santa Fe Family Life Center", "Its courts are first come, first served unless someone has rented them. To rent one, call 405-840-1817 and pay when you book. You need to cancel 48 hours ahead to get your money back."],
    ["Hidden Trails", "Guests can book up to 3 days ahead with a free Court Reserve account."],
    ["Just outside the city", "Ripper Park in Bethany, 7800 NW 30th St, is about a mile and a half east of Overholser Park. We counted 11 tennis courts with nets and 4 pickleball courts there on an aerial photo from December 2025. They look worn, and Bethany's website doesn't list the tennis courts or any hours for them, so call Bethany Public Works first at 405-789-6285. They aren't in our count."]],
  "sources": [["park master plan (large PDF)", PLAN], ["city parks and hours", PARKS], ["park addresses", LOCATIONS], ["first MAPS 4 parks", PHASE1], ["Booker T. Washington Park plans", BTW], ["OKC Tennis Center", OTC], ["Earlywine Tennis Center", EARLY], ["Santa Fe Family Life Center", SF], ["Hidden Trails", HT], ["Bethany parks", BETHANY]],
  "source_from": "the City of Oklahoma City, its tennis centers and the two pay-to-play places",
  "source_note": "We counted the courts on aerial photos from December 2025. The city's plan lists tennis at 13 neighborhood and community parks, and our count matches it at every one. We left out South Rotary Park, where the courts have no nets.",
  "labels": [["Downtown", 35.4676, -97.5164], ["Capitol Hill", 35.4330, -97.5200], ["Airport", 35.3950, -97.6050], ["Lake Hefner", 35.5650, -97.6000], ["Lake Overholser", 35.5080, -97.6900], ["Tinker", 35.4200, -97.3950]],
  "parks": parks, "schools": [], "left_off": OFF}
own = [r for r in parks if r["area"] != PAID]
assert (sum(r["courts"] for r in own), len(own), sum(r["lit"] for r in own)) == (65, 16, 38), (sum(r["courts"] for r in own), len(own), sum(r["lit"] for r in own))
assert (sum(r["courts"] for r in parks), len({r["name"] for r in parks}), sum(1 for r in parks if r.get("backboard"))) == (69, 18, 4)
(HERE / "ok-oklahoma-city.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(sum(r["courts"] for r in parks), "courts,", len(parks), "places")
