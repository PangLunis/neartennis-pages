"""Denver Parks and Recreation courts -> _build/cities/co-denver.json, which build_city_pages.py reads.
Courts, lights, drop-in and permit courts, closures: the city's 2027 tennis court list (PDF, updated November 25, 2026). Rules and light hours: its fields and courts page and park amenities page.
Fee: its park permit fee sheet. Addresses: its 2023 venue list and its 2026 vending location list, checked with the Census geocoder. Gates Tennis Center: its own site.
Courts were counted by eye on aerial photos from September to November 2025. Pins are ours. All read Dec 26, 2026.
School courts, college courts and private courts inside the outline are left out. The city's court map layer isn't used.
Run: python3 -I _build/cities/make_denver.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
B = "https://www.denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Parks-Recreation"
F = "https://www.denvergov.org/files/assets/public/v/1/parks-and-recreation/documents/rentals-amp-permits"
COURTS, AMEN, PROJ = B + "/Park-Permits/Athletic-Fields-Courts", B + "/Urban-Parks-Trails/Park-Amenities", B + "/Planning-Design-Construction-Community-Engagement/Park-Facility-Projects"
LIST, FEES, CLOSED = F + "/athletics-amp-fields/tenniscourtinventory.pdf", F + "/athletics-amp-fields/parkpermitfees.pdf", F + "/2027_parkclosures.pdf"
RESERVE = "https://anc.apm.activecommunities.com/denver/reservation/landing/search?locale=en-US&eventTypeIds=24"
GATES, GBOOK = "https://www.gatestenniscenter.info/", "https://app.courtreserve.com/Online/Portal/Index/16863"
YEAR, SEAS = "Lights all year", "Lights March to October"

# name, lat, lon, address, courts, lights, drop-in courts, courts to reserve, note
ROWS = [
  ("42nd and Lisbon", 39.77295, -104.74553, "E 42nd Ave and N Lisbon St", 2, 0, 1, 1, None),
  ("Bear Valley Park", 39.6611, -105.07615, None, 6, YEAR, 1, 5, "By W Dartmouth Ave"),
  ("Berkeley Lake Park", 39.78095, -105.04614, "4601 W 46th Ave", 8, YEAR, 1, 7, "2 small courts for kids too"),
  ("Bible Park", 39.66517, -104.90395, "6802 E Yale Ave", 4, YEAR, 1, 3, None),
  ("City Park", 39.74925, -104.95734, "1700 N York St", 14, YEAR, 1, 13, None),
  ("Congress Park", 39.73067, -104.95537, "850 N Josephine St", 8, 0, 1, 7, "One city page lists lights here, but its 2027 court list says no"),
  ("Crestmoor Park", 39.71387, -104.91484, "99 S Monaco Street Pkwy", 4, 0, 1, 3, None),
  ("Eisenhower Park", 39.6597, -104.93929, "4300 E Dartmouth Ave", 3, 0, 1, 2, None),
  ("Garland Park", 39.69447, -104.91359, "6300 E Mississippi Ave", 4, SEAS, 1, 3, None),
  ("Gates Tennis Center", 39.7139, -104.94864, "3300 E Bayaud Ave", 14, 0, 0, 0, "In Pulaski Park. $8 an hour for a court. Reserve up to 5 days ahead online, or 1 day ahead by phone or in person"),
  ("Godsman Park", 39.69051, -105.01478, "1400 S Zuni St", 1, 0, 1, 0, "The city lists 2, we see 1 on our photo"),
  ("Green Valley Ranch East Park", 39.77769, -104.7502, "4455 N Jebel St", 2, 0, 1, 1, None),
  ("Greenway Park", 39.7481, -104.89794, None, 4, SEAS, 1, 3, None),
  ("Huston Lake Park", 39.70085, -105.01755, "850 S Bryant St", 3, 0, 1, 2, None),
  ("Lindsley Park", 39.73443, -104.93337, "4601 E Hale Pkwy", 4, SEAS, 1, 3, "Closes September 4, 2027 for about a year"),
  ("Lowry Sports Complex", 39.71689, -104.89283, "8200 E Sports Blvd", 4, SEAS, 1, 3, None),
  ("Mestizo-Curtis Park", 39.76246, -104.97646, "3000 Curtis St", 1, 0, 1, 0, None),
  ("Montclair Park", 39.73531, -104.90908, "6820 E 12th Ave", 1, 0, 1, 0, None),
  ("Northfield Athletic Complex", 39.79792, -104.87957, "9550 E 56th Ave", 6, SEAS, 1, 5, None),
  ("Observatory Park", 39.67596, -104.95249, "2100 S Fillmore St", 4, 0, 1, 3, "The city has the south half of this park, where the courts are, closed for new grass through July 2027. Its court list doesn't show the courts closed, so check first"),
  ("Parkfield Lake Park", 39.79383, -104.80623, "15555 E 53rd Ave", 2, YEAR, 1, 1, None),
  ("Rosamond Park", 39.63901, -104.89444, "8051 E Quincy Ave", 4, SEAS, 1, 3, "New courts on our November 2025 photo"),
  ("Schafer Park", 39.76904, -104.95622, "3724 N Columbine St", 1, 0, 1, 0, None),
  ("Skyland Park", 39.76514, -104.92185, "3334 N Holly St", 3, 0, 1, 2, None),
  ("Sloan's Lake Park South", 39.74431, -105.04118, None, 4, 0, 1, 3, "South side of the lake"),
  ("Southwest Auto Park", 39.6317, -105.09135, "8301 W Union Ave", 2, 0, 1, 1, "Closes September 4, 2027 for about a year"),
  ("Washington Park Central", 39.69837, -104.97262, "701 S Franklin St", 3, YEAR, 3, 0, "The city planned to rebuild these in 2026, so check first"),
  ("Washington Park South", 39.6936, -104.97077, "701 S Franklin St", 7, YEAR, 0, 7, "By E Louisiana Ave"),
]
OFF = {"La Alma/Lincoln Park": "closed until March 2029 on the 2027 court list", "Sloan's Lake Park North": "being rebuilt, closed through August 30, 2027",
  "Rocky Mountain Lake Park": "old courts gone on the September 2025 photo, the city's project page says new ones are due in spring 2027",
  "Montbello Central Park": "old courts gone on the November 2025 photo; the 2027 list shows 4 courts, but nothing says they're finished",
  "Barnum Park": "the 2027 list says 2 drop-in courts, the September 2025 photo shows none"}

parks = []
for name, lat, lon, address, courts, lights, drop, permit, note in ROWS:
    assert drop + permit in (0, courts), name
    r = {"name": name, "lat": lat, "lon": lon, "courts": courts, "lit": courts if lights else 0, "reserve": permit, "walkon": drop}
    if address: r["address"] = address
    n = ". ".join(x for x in (lights, note) if x)
    if n: r["note"] = n
    if name == "Gates Tennis Center": r.update(url=GATES, book=GBOOK, phone="303-355-4461")
    parks.append(r)

city = {"city": "Denver", "state": "CO", "gov": "Denver Parks and Recreation", "checked": "2026-12-26", "parks_word": "city parks", "indoor_miles": 14,
  "words": {"title": "Public tennis courts in Denver: map, lights, how to reserve",
    "desc": "{courts} public tennis courts in {parks} Denver, CO parks: which have lights, which you can reserve and what it costs, and which are closed for rebuilding. Checked {date}.",
    "lead": "{courts} public outdoor courts in {parks} city parks, and 13 of the parks have lights.", "sub": "From mid-March to late October you can reserve most of them for $7.50 an hour. In winter the park courts are drop-in only.",
    "lit_head": "Courts with lights", "day_head": "Courts with no lights listed",
    "indoor_head": "Indoor tennis centers nearby", "indoor": "Places near Denver where you can play indoors without being a member. Some charge non-members an extra fee, so check the price first."},
  "book": {"url": RESERVE, "text": "Reserve a court", "phone": "720-913-0700", "more": [["City courts page", COURTS], ["2027 court list (PDF)", LIST]]},
  "rules": [
    ["Drop-in play", "The city says one drop-in court stays open for drop-in users at all times. At Washington Park that's the central courts, because all 7 south courts can be reserved. From late October to mid-March every park court is drop-in only."],
    ["Reserving", "Ask for a court online with the city. Its permit office has to approve the request, so don't leave it to the last minute. Permits are for tennis practice, league and pickup games, and lessons. For spring 2027 the public can start asking on February 23, for summer on April 6 and for fall on July 7, each at 8 am."],
    ["Price", "A reserved park court is $7.50 an hour. Gates Tennis Center runs its own bookings, and a court there is $8 an hour."],
    ["Lights", "At most lighted parks the lights work from March to October, until 11 pm. At Bear Valley, Berkeley Lake, Bible, City Park, Parkfield Lake and Washington Park they work all year, from 4 to 9 pm in winter."],
    ["Closed or being rebuilt", "La Alma/Lincoln Park is closed until March 2029, and the north courts at Sloan's Lake through August 30, 2027. At Rocky Mountain Lake and Montbello Central the old courts were gone on our fall 2025 photos and we couldn't confirm the new ones are open. We don't count any of these."],
    ["Pickleball", "The city doesn't allow pickleball on its tennis courts. It has separate pickleball courts, and those are drop-in only."]],
  "sources": [["The city's 2027 tennis court list", LIST], ["its fields and courts page", COURTS], ["its park amenities page", AMEN], ["its permit fee sheet", FEES], ["its 2027 park closures list", CLOSED], ["its park project pages", PROJ], ["Gates Tennis Center", GATES]],
  "source_note": "Lights, drop-in courts and courts to reserve are from the city's 2027 list, updated November 25, 2026. We counted the courts on aerial photos from September to November 2025.",
  "sources_differ": ["Congress Park: the amenities page lists lights, the 2027 court list says no", "Godsman Park: the city lists 2 courts, its 2022 map and the 2025 photo show 1", "Observatory Park: closures list says the south half is closed August 2026 to July 2027, the later court list shows no closure"],
  "labels": [["Downtown", 39.7450, -104.9950], ["Highland", 39.7650, -105.0170], ["Central Park", 39.7620, -104.8800], ["Montbello", 39.7850, -104.8350], ["Green Valley Ranch", 39.7850, -104.7650], ["Cherry Creek", 39.7190, -104.9500], ["Lowry", 39.7230, -104.8980], ["University Hills", 39.6680, -104.9350], ["Harvey Park", 39.6720, -105.0400], ["Marston", 39.6230, -105.0650], ["Hampden South", 39.6450, -104.9080]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (123, 28, 13), (courts, len(parks), lit)
(HERE / "co-denver.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit", sum(r["reserve"] for r in parks), "to reserve", sum(r["walkon"] for r in parks), "drop-in")
