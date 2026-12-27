"""City of Jacksonville tennis courts -> _build/cities/fl-jacksonville.json, which build_city_pages.py reads.
Places, addresses, prices, hours: the city's own park pages and tennis pages (read December 27, 2026).
Courts were counted by eye on aerial photos from January to March 2026. The count differs from the city's at Clanzel T. Brown (city 9), Southside (city 11), Crystal Springs (city 4) and Emmett Reed (city 2).
Lights: the city names only a few lighted courts, so a park is marked when light poles show at the courts on photos from 2026 or January 2023.
Five parks have courts the city's page doesn't name: Alberts Field, Home Gardens, Westside, Woodstock (nothing on tennis) and Wiley Road (tennis only in its history); the courts were seen on the photos.
Left out: school grounds the city doesn't share, private clubs, Jacksonville Beach, Atlantic Beach and Neptune Beach.
Run: python3 -I _build/cities/make_jacksonville.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
JAX = "https://www.jacksonville.gov/departments/parks-and-recreation/jaxparks/"
CITY, PARK = JAX + "athletics/tennis", JAX + "all-parks/"
SOUTHSIDE, BOONE, FAMILY = CITY + "/southside-tennis-complex", CITY + "/boone-park-tennis-complex", CITY + "/baymeadows-fort-family-tennis-complex"
COURTRULES = "https://www.jacksonville.gov/getmedia/cb13bf85-4a82-4371-9c73-9359af4432ee/TENNIS-COURT-REGULATIONS-2025-26-doc.pdf"
PARKRULES = "https://www.jacksonville.gov/getContentAsset/2902e55d-e188-476b-82f7-7a408d0cd0e8/135b97c9-84fa-4e82-b956-0fbccec4aa1f/ALL-PARK-RULES.pdf?language=en"
RESERVE = "https://fljacksonweb.myvscloud.com/"
NORTH, WEST, EAST, SOUTH = "Northside", "Westside and Riverside", "Arlington and the east side", "Southside and Mandarin"
SILENT = "The city's park page doesn't mention these tennis courts. We saw them on aerial photos"
SCHOOL = "The city shares this park with the school, so check the sign for hours"

# name, lat, lon, address, courts, courts with light poles, courts with pickleball lines, note, page, phone
ROWS = {NORTH: [
  ("Clanzel T. Brown Park", 30.36860, -81.68176, "4575 Moncrief Road", 7, 7, 0, "City tennis center. There are pickleball courts too", PARK + "clanzel-t-brown-park", "904-255-6837"),
  ("Emmett Reed Park", 30.34355, -81.67051, "1093 West 6th Street", 3, 3, 0, None, PARK + "emmett-reed-park-and-community-center"),
  ("Henry J. Klutho Park", 30.34185, -81.66099, "204 West 3rd Street", 2, 2, 0, None, PARK + "henry-j-klutho-park"),
  ("James Fields Park", 30.36249, -81.74439, "3327 Lane Avenue", 2, 2, 0, None, PARK + "james-fields-park"),
  ("Dinsmore Playground", 30.42765, -81.76713, "10632 Old Kings Road", 1, 1, 0, None, PARK + "dinsmore-playground"),
  ("Marion Park", 30.39681, -81.67152, "840 Marion Cir", 1, 0, 0, "There is a pickleball court too", PARK + "marion-park"),
  ("Ray Greene Park", 30.43019, -81.68043, "2149 Leonid Road", 2, 0, 0, "The lines looked faded on a January 2026 photo", PARK + "ray-greene-park"),
  ("San Mateo Elementary Park", 30.43812, -81.62935, "600 Baisden Road", 2, 2, 1, SCHOOL, PARK + "san-mateo-elementary-park"),
  ("Black Hammock Island Park", 30.51921, -81.48064, "15770 Sawpit Road", 1, 0, 0, "Two smaller courts are beside it", PARK + "black-hammock-island-park"),
  ("Yancey Park", 30.40523, -81.70387, "9027 Wilton Ave.", 2, 2, 0, None, PARK + "yancey-park"),
  ("Catherine Hester McNair Park", 30.35833, -81.66266, "561 W. 25th Street", 2, 2, 0, None, PARK + "catherine-hester-mcnair-park"),
  ("Charles Boobie Clark Park", 30.39908, -81.72867, "8793 Sibbald Road", 2, 2, 0, None, PARK + "charles-boobie-clark-park-and-pool"),
  ("Home Gardens Park", 30.38998, -81.74736, "6367 Mockingbird Road", 2, 0, 0, SILENT, PARK + "home-gardens-park"),
  ("Oceanway Park", 30.45874, -81.63162, "12215 Sago Avenue", 2, 2, 0, "At the Oceanway Community Center", PARK + "oceanway-community-center,-park-and-pool"),
  ("Tallulah Park", 30.38668, -81.65902, "382 Tallulah Ave.", 2, 2, 2, None, PARK + "tallulah-park"),
  ("Singleton Park", 30.38164, -81.72646, "7000 Richardson Road", 2, 2, 0, None, PARK + "singleton-park"),
  ("J. Gardner Nip Sams Memorial Park", 30.37959, -81.73393, "6602 Richardson Road", 2, 2, 0, None, PARK + "j-gardner-nip-sams-memorial-park"),
], WEST: [
  ("Boone Park", 30.29831, -81.71161, "3700 Park Street", 15, 15, 0, "City tennis center with 14 clay courts and 1 hard court. The hard court has singles lines only. There are pickleball courts too", BOONE, "904-255-6919"),
  ("Cecil Field/Lake Fretwell Park", 30.22627, -81.88683, "13531 Lake Newman Drive", 6, 6, 0, "The courts looked worn on the newest aerial photo", PARK + "cecil-field"),
  ("Crystal Springs Road Park", 30.30276, -81.82635, "10151 Crystal Springs Road", 3, 3, 0, "There are pickleball courts too", PARK + "crystal-springs-road-park-julian-barrs-community-center"),
  ("John Stockton Elementary School Park", 30.26134, -81.70354, "4827 Carlisle Road", 2, 2, 0, None, PARK + "john-stockton-elementary-school-park"),
  ("Venetia Elementary School Park", 30.24512, -81.69510, "4300 Timuquana Road", 2, 0, 0, SCHOOL + ". The courts looked worn in March 2026", PARK + "venetia-elementary-school-park"),
  ("Thomas Jefferson Park", 30.32681, -81.78941, "320 Jackson Avenue", 2, 2, 2, None, PARK + "thomas-jefferson-park"),
  ("Wiley Road Playground", 30.27904, -81.75695, "2150 Lane Avenue", 2, 2, 0, "The city's page only talks about pickleball here now. We saw two tennis courts on aerial photos", PARK + "wiley-road-playground"),
  ("Woodstock Park", 30.33125, -81.71532, "2839 West Beaver Street", 2, 2, 0, SILENT, PARK + "woodstock-park-edith-b-ford-community-center"),
  ("Westside Park", 30.33908, -81.69605, "1061 Line Street", 2, 0, 0, SILENT, PARK + "westside-park"),
  ("J.S. Johnson Park", 30.32528, -81.67522, "1112 Jackson Street", 1, 0, 0, "A smaller court is beside it", PARK + "j-s-johnson-park"),
], EAST: [
  ("Arlingwood Park", 30.33838, -81.56006, "1503 Mill Creek Road", 2, 2, 0, None, PARK + "arlingwood-park"),
  ("Bruce Park", 30.33448, -81.59080, "6549 Arlington Road", 2, 2, 0, None, PARK + "bruce-park"),
  ("Fort Caroline Club", 30.37546, -81.58612, "4131 Ferber Road", 1, 0, 0, "City-owned and open to the public", PARK + "fort-caroline-club"),
  ("Warrington Park", 30.32212, -81.57237, "325 N. Bowlan Street", 2, 0, 0, "Closed at sundown. The city lists pickleball here too", PARK + "warrington-park"),
  ("Blue Cypress Park", 30.37696, -81.60849, "4012 University Blvd. North", 2, 0, 0, None, PARK + "blue-cypress-park,-community-center-golf-course"),
  ("Victory Park", 30.36725, -81.59361, "3781 University Club Blvd.", 2, 0, 0, "The courts looked old and worn in January 2026, and we could only see a net on one", PARK + "victory-park"),
  ("Alimacani Elementary School Park", 30.31309, -81.44633, "2051 S. San Pablo Road", 2, 0, 0, SCHOOL, PARK + "alimacani-elementary-school-park"),
  ("Huffman Boulevard Park", 30.29726, -81.50369, "2775 Huffman Blvd.", 2, 0, 0, None, PARK + "huffman-boulevard-park"),
  ("Isle of Palms Park", 30.27792, -81.43492, "3780 Eunice Road", 2, 0, 2, None, PARK + "isle-of-palms-park"),
  ("Leonard Abess Park", 30.32245, -81.47494, "12743 Leonard Abess Blvd", 2, 0, 0, None, PARK + "leonard-abess-park"),
], SOUTH: [
  ("Southside Tennis Complex", 30.31000, -81.65396, "1539 Hendricks Ave.", 10, 10, 0, "City tennis center with 6 clay and 4 hard courts, and 8 pickleball courts. $2.50 for an hour and a half", SOUTHSIDE, "904-255-6870"),
  ("Fort Family Regional Park", 30.22434, -81.50688, "8000 Baymeadows Road East", 7, 7, 0, "City tennis center with 6 clay courts and 1 hard court, and 4 pickleball courts. $2.50 for an hour and a half", FAMILY, "904-255-4214"),
  ("Burnett Park", 30.17659, -81.61709, "3740 Burnett Park Road", 4, 4, 0, None, PARK + "burnett-park"),
  ("Glynlea Park", 30.30470, -81.58605, "6801 Altama Road", 1, 1, 0, "There are pickleball courts too", PARK + "glynlea-park"),
  ("Victoria Park", 30.27087, -81.59836, "6335 Barnes Road South", 1, 0, 1, None, PARK + "victoria-park"),
  ("Tommy Hazouri Sr. Park", 30.13864, -81.63692, "14780 Mandarin Road", 2, 0, 1, "Used to be called Mandarin Park", PARK + "tommy-hazouri-sr-park"),
  ("Alberts Field", 30.15118, -81.65396, "12073 Brady Road", 2, 2, 1, "The city's page only names pickleball here. We saw two tennis courts on aerial photos", PARK + "alberts-field"),
]}
ROWS[WEST].insert(3, ("Argyle Forest Park", 30.19149, -81.75683, "8533 Acanthus Drive", 1, 1, 0, "There are pickleball courts too", PARK + "argyle-forest-park"))
WALL = {"Boone Park", "Southside Tennis Complex"}
OFF = {"Whitehouse Park": "the city lists 2 lighted courts, but a batting cage stands on one and no net shows on the other", "Johnnie Walker Park": "a center for rentals", "Garden City Elementary Park": "school grounds, no tennis on the city's page",
  "Panama Park": "the courts are gone", "Garden City Park": "demolished", "Florida C. Dwight, Henry T. Jones, Robert F. Kennedy": "no tennis court on the photos", "Ringhaver Park": "pickleball only", "Sunny Acres, Terrace": "basketball only"}

parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pickle, note, page, *more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": page}
        if lit == courts: r["lights"] = True
        if name in WALL: r["backboard"] = True
        if pickle: r["pickleball"] = pickle
        if note: r["note"] = note
        if more: r["phone"] = more[0]
        parks.append(r)

city = {"city": "Jacksonville", "state": "FL", "gov": "the City of Jacksonville", "checked": "2026-12-27", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {a: "Jacksonville" for a in ROWS},
  "words": {"title": "Public tennis courts in Jacksonville: map, lights, prices",
    "desc": "{courts} public tennis courts at {parks} city parks in Jacksonville, FL: where they are, which have light poles, and what the city tennis centers cost. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks, and 28 of the parks have light poles at the courts.",
    "sub": "The city runs four tennis centers. Southside and Fort Family charge $2.50 for an hour and a half."},
  "book": {"url": CITY, "text": "City tennis page", "more": [["Southside", SOUTHSIDE], ["Boone Park", BOONE], ["Fort Family", FAMILY], ["Annual passes", RESERVE]]},
  "rules": [
    ["Tennis centers", "The city has staff at four places: Southside, Boone Park, Fort Family and Clanzel T. Brown. Southside and Fort Family are open to the public around league play, and you can reserve or walk up."],
    ["Price", "Southside and Fort Family charge $2.50 for an hour and a half. The Boone Park page doesn't give a daily price. An annual pass runs from October 1 to September 30 and costs $100 for an adult, $75 from age 60, $24 under 18 and $175 for a family. We found no price for the other parks on the city's site."],
    ["Reserving", "At the tennis centers you can book two days before you play, for an hour and a half. At least two players have to be there, and the court is held for 15 minutes. You need tennis shoes on the clay courts."],
    ["Hours", "Southside, Boone Park and Fort Family are open Monday to Friday from 9 a.m. to 9 p.m., with a break from noon to 3 p.m. for maintenance, and on weekends from 8 a.m. to 6 p.m. City parks are open from sunrise to sunset unless a sign says something else."],
    ["Lights", "The city's pages only name lighted tennis courts at some parks. We marked a park when we saw light poles at the courts on aerial photos from 2026 or 2023. We can't tell from a photo if they work, so ask before you plan a late match."],
    ["Not counted here", "Private clubs, most school courts, and courts in Jacksonville Beach, Atlantic Beach and Neptune Beach. We left out Whitehouse Park too. The city lists two courts there, but on aerial photos a batting cage stands on one and we couldn't see a net on the other."]],
  "sources": [["The city's tennis page", CITY], ["its park pages", JAX + "all-parks"], ["Southside", SOUTHSIDE], ["Boone Park", BOONE], ["Fort Family", FAMILY], ["the court rules", COURTRULES], ["the park rules", PARKRULES]],
  "source_note": "We counted the courts on aerial photos from January to March 2026. At four parks the city gives another number: 9 at Clanzel T. Brown, 11 at Southside, 4 at Crystal Springs and 2 at Emmett Reed. The city says it has more than 150 public courts in all. We could only confirm the ones on this page.",
  "labels": [["Downtown", 30.3301, -81.6591], ["Airport", 30.4938, -81.6930], ["Riverside", 30.3122, -81.6843], ["Arlington", 30.3358, -81.6029], ["Mandarin", 30.1508, -81.6474], ["Baymeadows", 30.2157, -81.5468], ["Oceanway", 30.4669, -81.6323], ["Cecil Airport", 30.2174, -81.8801], ["Ortega", 30.2705, -81.7082], ["Dinsmore", 30.4061, -81.7446], ["Black Hammock Island", 30.5022, -81.4759], ["Argyle Forest", 30.1939, -81.7548], ["Fort Caroline", 30.3869, -81.5007], ["Regency", 30.3256, -81.5523]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); names = {r["name"].split(",")[0] for r in parks}
got = (courts, len(names), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]))
assert got == (121, 45, 45, 92, 28), got
(HERE / "fl-jacksonville.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(names), "places", courts, "courts", got[4], "with light poles", got[3], "lit", {a: sum(x[4] for x in v) for a, v in ROWS.items()})
