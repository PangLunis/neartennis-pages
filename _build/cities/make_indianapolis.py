"""Indianapolis, Indiana public courts -> _build/cities/in-indianapolis.json, which build_city_pages.py reads.
Places and addresses: Indy Parks' own park pages. Courts were counted by eye on the city's aerial photos from spring 2026,
and checked on photos from spring and August 2025. Pins are ours. All read Dec 30, 2026.
Schools, private clubs and apartment courts are left out.
Run: python3 -I _build/cities/make_indianapolis.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://parks.indy.gov/"
LIST, RULES, REC = P + "parks/?_sport_experience=tennis", P + "rentals-permits-parkrules/", P + "rec/"
PROJ = P + "about-us/park-projects-and-plans/"
SAHM = P + "mayor-hogsett-and-indy-parks-announce-the-reopening-of-sahm-park-and-upcoming-completion-of-remaining-lilly-endowment-grant-projects/"
NEWS = "https://indyandynielsen.substack.com/p/eastside-round-up-june-2026"
BIG, MID, CALL = "Parks with six or more courts", "Parks with two to four courts", "Worn courts: call before you go"
def pg(slug): return P + "parks/" + slug + "/"

# name, lat, lon, address, courts, courts with lights, note, page
ROWS = {
 BIG: [
  ("Riverside Park", 39.80752, -86.19448, "2420 Riverside E Dr", 12, 0, "In good shape, with nets up, in spring 2026. The city's tennis list leaves these courts out", pg("riverside-regional-park")),
  ("Garfield Park", 39.73081, -86.1403, "2345 Pagoda Dr", 8, 0, "In good shape. Two of the eight are narrow, singles-width courts with pickleball lines", pg("garfield-park")),
  ("Ellenberger Park", 39.77622, -86.07569, "5301 E St Clair St", 6, 6, "New lights and a new surface in 2026. Before that work, two of the six were singles-width and pickleball lines were painted on all of them", pg("ellenberger-park")),
  ("Broad Ripple Park", 39.87302, -86.12864, "1500 Broad Ripple Ave", 6, 0, "Clear lines and nets up. Four have extra lines for pickleball or youth tennis", pg("broad-ripple-park")),
  ("Tarkington Park", 39.828, -86.15774, "45 W 40th St", 6, 0, "New courts, with four pickleball courts beside them. In December 2026 the city said they were open. The park's own page still says closed for repairs, so call first", pg("tarkington-park")),
 ],
 MID: [
  ("Jake Greene Park", 39.7909, -86.0261, "1700 N Franklin Rd", 4, 0, "Clear lines and nets up", pg("jake-greene-park")),
  ("Brookside Park", 39.78993, -86.11001, "3500 Brookside Pkwy S Dr", 4, 0, "Extra lines for pickleball or youth tennis", pg("brookside-park")),
  ("Frederick Douglass Park", 39.80462, -86.13166, "1616 E 25th St", 4, 0, "Clear lines and nets up, beside the playground", pg("frederick-douglass-park")),
  ("Krannert Park", 39.75729, -86.26582, "605 S High School Rd", 4, 0, "Clear lines and nets up. The park around them was being rebuilt in 2026", pg("krannert-park")),
  ("Sahm Park", 39.91573, -86.05762, "6801 E 91st St", 4, 0, "Some wear. The city says these courts will be improved in 2027, so they may close for a while", pg("sahm-park")),
  ("Christian Park", 39.7606, -86.0965, "4125 English Ave", 3, 0, "Clear lines and nets up", pg("christian-park")),
  ("Dan Wakefield Park", 39.86533, -86.14736, "6051 N Broadway St", 2, 0, "Extra lines for pickleball or youth tennis", pg("dan-wakefield-park")),
 ],
 CALL: [
  ("Perry Park", 39.65115, -86.15517, "451 E Stop 11 Rd", 4, 0, "Nets up, but the lines were clear on only one court", pg("perry-park")),
  ("Grassy Creek Regional Park", 39.81341, -85.98098, "10510 E 30th St", 4, 0, "Badly cracked, with no nets that we could see. The park page lists these courts for rent by the hour: $7 for adult games, $5 for youth", pg("grassy-creek-regional-park")),
  ("Oscar Charleston Park", 39.80901, -86.11538, "2800 E 30th St", 3, 0, "Worn, with one net that we could see", pg("oscar-charleston-park")),
  ("Rhodius Park", 39.75474, -86.19481, "1720 W Wilkins St", 3, 0, "Faded lines, but the nets were up and people were playing", pg("rhodius-park")),
  ("Lt Jr Grd Graham Edward Martin Park", 39.78795, -86.17214, "1302 Fall Creek Pkwy E Dr", 2, 0, "Nets up, but no lines that we could see. Work on this park runs until late 2027", pg("lt-jr-grd-graham-edward-martin-park-2")),
  ("Juan Solomon Park", 39.86776, -86.18768, "6100 Grandview Dr", 2, 0, "Very faded lines, with nets up", pg("juan-solomon-park")),
  ("Watkins Park", 39.7998, -86.17044, "2360 Dr M L King Jr St", 2, 0, "Faded lines, with one net that we could see", pg("watkins-park")),
 ],
}
parks = []
for group, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, note, page in rows:
        r = {"name": name, "area": group, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
             "reserve": 0, "walkon": 0, "note": note, "url": page}
        if lit:
            r["lights"] = True
        parks.append(r)

city = {
  "city": "Indianapolis", "state": "IN", "gov": "Indy Parks", "checked": "2026-12-30",
  "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "Indianapolis" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Indianapolis, Indiana: map, lights and indoor clubs",
    "desc": "{courts} public tennis courts at {parks} city parks in Indianapolis, Indiana: where they are, which have lights, which look worn, how to rent one, and indoor courts nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Indianapolis, Indiana. Riverside Park has the most, with twelve. The six at Ellenberger Park got new lights in 2026. Twenty courts at seven parks looked worn enough to call about first.",
    "sub": "We found no fee for walking on, and several park pages say there's no entrance fee. To rent a court, call 317-327-7275.",
    "indoor_head": "Indoor clubs nearby",
    "indoor": "Anyone can book at the USTA Midwest Tennis Center on the north side, and the University of Indianapolis Tennis Center sells court time by the day. The two Indianapolis Racquet Clubs take guests for an extra fee.",
  },
  "indoor_miles": 12,
  "book": {"url": RULES, "text": "Rentals and park rules", "phone": "317-327-7275",
           "more": [["City's tennis list", LIST], ["Rec, the new booking system", REC], ["Park projects", PROJ]]},
  "rules": [
    ["Renting a court", "Indy Parks rents courts by phone, at a staffed park, or through the park center. It is moving to a new system called Rec for 2027. You need a new account there, and services move over one at a time. We didn't find tennis courts to book online yet."],
    ["Hours", "City parks are open from dawn to dusk."],
    ["Lights", "Ellenberger Park's courts got new lights in 2026, according to a city council member's newsletter. We don't know what hours they're on. We also saw light poles at Riverside's four north courts, Jake Greene, Oscar Charleston and Rhodius, but found nothing from the city that says they're switched on. Plan on daylight."],
    ["Closed for a rebuild", "Robey Park, 2800 S Bridgeport Rd: work on its courts, shelter and trails began in fall 2026, so we don't count its three tennis courts."],
    ["No tennis now", "The city's site still mentions tennis at Chapel Hill, Dubarry, Gardner, Sandorf, James Foster Gaines, Roselawn and Rev Mozel Sanders parks. On photos from spring 2026 we saw no tennis court at any of them, only basketball, pickleball or futsal."],
    ["More work ahead", "Indy Parks planned to improve 60 basketball and tennis or pickleball courts at 26 parks in summer 2026, and 40 more in 2027. A court can close for a while, so call if you're driving far."],
    ["Dogs and alcohol", "Dogs must be on a leash under 20 feet. Alcohol needs a permit."],
  ],
  "sources": [
    ["City parks with tennis", LIST],
    ["Rentals, permits and park rules", RULES],
    ["Rec, the new booking system", REC],
    ["Park projects and plans", PROJ],
    ["Sahm Park reopening and courts for 2027", SAHM],
    ["Council member's newsletter, June 2026: Ellenberger's courts and lights", NEWS],
  ],
  "source_from": "Indy Parks",
  "source_note": "We counted courts on the city's aerial photos from spring 2026 and checked them against photos from 2025.",
  "sources_differ": [
    "Riverside Park: twelve courts on the spring 2026 photo; the city's tennis list leaves the park out.",
    "Grassy Creek Regional Park: four courts on the photo and rental prices on the park page; the city's tennis list leaves the park out.",
    "Tarkington Park: the park page (September 2026) says the new courts are closed for repairs to lines and cracks; the projects page (December 2026) says they are open.",
    "Tarkington Park: OpenStreetMap says lighted; only path lamps, no court lights, on the spring 2026 photo.",
    "Garfield Park: the city's older parks map says lighted; no light poles seen on the spring 2026 photo.",
    "Chapel Hill, Dubarry, Gardner, Sandorf and James Foster Gaines parks: the park pages mention tennis courts; none on the spring 2026 photo.",
    "Roselawn and Rev Mozel Sanders parks: in the city's tennis list, but their pages don't mention tennis; none on the spring 2026 photo.",
  ],
  "labels": [
    ["Downtown", 39.7684, -86.1581],
    ["Broad Ripple", 39.8685, -86.1417],
    ["Irvington", 39.7703, -86.0733],
    ["Castleton", 39.9070, -86.0520],
    ["Southport", 39.6650, -86.1278],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Robey Park": "Three courts; rebuilding began in fall 2026",
    "Raymond Park": "Five courts on school grounds; the city's page doesn't mention tennis",
    "Gustafson Park": "Courts removed (spring 2026 photo)",
    "The Riviera Club": "Six courts seen; member-owned club",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (83, 19, 6), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [38, 25, 20]
(HERE / "in-indianapolis.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("in-indianapolis.json", tot)
