"""San Antonio parks and tennis centers -> _build/cities/tx-san-antonio.json, which build_city_pages.py reads.
Parks, addresses and lights: each park's own page on sa.gov and the city's tennis page (Monterrey, Garza, Kennedy and Woodlawn Lake pages print the pool's address first; the row has the park's). School district centers: the North East and Northside districts' own pages. County parks: bexar.org.
Courts and pickleball lines were counted by eye on aerial photos dated November 25 and December 6, 2025. New Territories lost a tennis court to pickleball in mid-2026 (the city's project page), so it has 1. Light poles were seen at Denver Heights and Woodlawn Lake, where the city's page says nothing about lights. Pins are ours. All read Dec 31, 2026.
Re-check: MacArthur's renovated courts on the next aerial photo; North East's new competition courts (2025 bond); Alamo Heights public hours; Windsor, Southside Lions, Martin Luther King and Pickwell still on the city's tennis list.
Run: python3 -I _build/cities/make_san_antonio.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SA = "https://www.sa.gov/Directory/Departments/Parks"
TENNIS, PARK, MCFARLIN = SA + "/Programs-Classes/Sports/Tennis", SA + "/Parks-Facilities/Parks/Directory/", SA + "/Parks-Facilities/Buildings-Centers/McFarlin-Tennis-Center"
NORTHEAST = "https://www.neisd.net/Departments/Athletics--Physical-Education/Athletics/Tennis-Center/"
NELIGHTS = "https://www.neisd.net/subsites/Construction-Management--Engineering/Bonds/By-Facility/Athletic-Facilities/North-East-Tennis-Center-Bond-Projects/index.html"
NORTHSIDE = "https://www.nisd.net/o/athletics/page/tennis-programs"
MACARTHUR, PLETZ, RODRIGUEZ = "https://www.bexar.org/3651/MacArthur-Park", "https://www.bexar.org/3652/Pletz-Park", "https://www.bexar.org/3658/Rodriguez-Park"
CENTERS, NORTH, WEST, EAST, SOUTH = "Tennis centers", "North side", "West side", "East side", "South side"
Y, N = True, False      # lights: the park's or center's own page, or light poles seen at the courts

# name, lat, lon, address, courts, lights, tennis courts that also have pickleball lines, note
ROWS = {
CENTERS: [
  ("McFarlin Tennis Center", 29.448245, -98.500583, "1503 San Pedro Ave, in San Pedro Springs Park", 22, Y, 0, "City center. Reserve by phone. $4 to $10 an hour per person, free on Tuesdays"),
  ("North East Tennis Center", 29.549337, -98.465305, "12002 Jones Maltsberger Rd", 18, Y, 0, "School district center. $4 for adults, $2 for students"),
  ("Annemarie Tennis Center", 29.454487, -98.625065, "7001 Culebra Rd", 18, Y, 0, "School district center. 6 small courts for kids and 2 backboards too"),
  ("Fairchild Park", 29.423112, -98.468582, "1214 E Crockett St", 10, Y, 0, "18 pickleball courts too. Events can take over the courts"),
], NORTH: [
  ("MacArthur Park", 29.516775, -98.443807, "1611 NE Loop 410", 2, N, 0, "County park. The county planned to finish redoing the courts in January 2026"),
  ("Blossom Park", 29.578404, -98.466201, "15015 Heimer Rd", 2, N, 2, None),
  ("New Territories Park", 29.517968, -98.671876, "9023 Bowen Dr", 1, Y, 0, "2 pickleball courts next to it"),
  ("Oak Haven Park", 29.594469, -98.458458, "2215 Rest Haven Dr", 1, Y, 1, "Lights go off at 9 each night"),
], WEST: [
  ("Kennedy Park", 29.394615, -98.554495, "3101 Roselawn Rd", 9, Y, 0, None),
  ("Woodlawn Lake Park", 29.45341, -98.534414, "1103 Cincinnati Ave", 4, Y, 0, "The Joe V. Alderete, Jr. Tennis Courts, at the northwest end of the lake"),
  ("Garza Park", 29.454025, -98.600369, "1450 Mira Vista", 2, Y, 2, None),
  ("Monterrey Park", 29.43395, -98.57794, "5909 W Commerce St", 2, N, 0, "8 pickleball courts next to them"),
  ("Escobar Park", 29.413991, -98.528245, "1400 S Zarzamora St", 1, N, 0, None),
  ("Las Palmas Park", 29.418775, -98.547759, "503 Castroville Rd", 1, N, 0, "Surface looked badly worn"),
  ("Rosedale Park", 29.437424, -98.54999, "303 Dartmouth St", 1, Y, 0, None),
], EAST: [
  ("Highland Park", 29.399074, -98.454867, "901 Rigsby Ave", 6, Y, 0, "Cracks in the surface"),
  ("Copernicus Park", 29.414722, -98.39434, "5003 Lord Rd", 2, Y, 0, None),
  ("Denver Heights Park", 29.405419, -98.463887, "300 Porter St", 2, Y, 0, None),
  ("Pittman-Sullivan Park", 29.413523, -98.462211, "1101 Iowa St, behind the YMCA", 2, N, 2, None),
  ("Dafoste Park", 29.419058, -98.428782, "210 Da Foste Ave", 1, Y, 0, None),
  ("Pletz Park", 29.442324, -98.428042, "3831 Belgium Ln", 1, N, 0, "County park. 2 pickleball courts next to it"),
], SOUTH: [
  ("Collins Garden Park", 29.398673, -98.518047, "1525 Nogalitos St", 2, N, 0, "Two single courts at opposite ends of the park, 0.4 miles apart"),
  ("Villa Coronado Park", 29.314892, -98.469946, "11030 Ruidosa St", 2, Y, 0, None),
  ("Forge Park", 29.362853, -98.53961, "1900 W Pyron Ave", 1, Y, 0, None),
  ("Mattox Park", 29.293207, -98.476743, "1222 Mission Grande", 1, N, 0, None),
  ("Normoyle Park", 29.38167, -98.53959, "700 Culberson Ave", 1, N, 0, None),
  ("Palo Alto Terrace Park", 29.32103, -98.55721, "9700 Celeste Dr", 1, Y, 0, "Surface looked worn"),
  ("Royalgate Park", 29.372733, -98.610211, "5900 Royalgate Dr", 1, Y, 0, "Surface looked worn"),
  ("Tejeda Park", 29.37993, -98.509385, "541 Division Ave", 1, Y, 0, "6 pickleball courts next to it"),
]}

# the name of the park's page on sa.gov, where it isn't the park's name with dashes; None = not a city park
PAGE = {"McFarlin Tennis Center": MCFARLIN, "Palo Alto Terrace Park": PARK + "Palo-Alto-Terrace", "North East Tennis Center": None, "Annemarie Tennis Center": None, "MacArthur Park": None, "Pletz Park": None}
DESK = {"McFarlin Tennis Center": "210-207-5357", "Fairchild Park": "210-226-6912", "North East Tennis Center": "210-491-6108", "Annemarie Tennis Center": "210-397-7592", "MacArthur Park": "210-335-7275", "Pletz Park": "210-335-7275"}
OFF = {
  "Southside Lions, Martin Luther King, Windsor and Pickwell parks": "City pages list tennis, no tennis court on the photos",
  "Rodriguez Park (county)": "4 badly worn courts, no nets on the November 2025 photos",
  "Alamo Heights Tennis Center": "No current word on public hours",
  "Northside Tennis Center": "In Helotes, outside the city",
  "Schools, colleges, clubs, apartments and homes": "No word on public hours, or private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lights, lines, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0}
        if lights: r["lights"] = True
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        if name in DESK: r["phone"] = DESK[name]
        page = PAGE.get(name, PARK + name.replace(" ", "-"))
        if page: r["url"] = page
        parks.append(r)

city = {"city": "San Antonio", "state": "TX", "gov": "the City of San Antonio", "checked": "2026-12-31", "parks_word": "parks and tennis centers", "indoor_miles": 14,
  "groups": list(ROWS), "locality": {a: "San Antonio" for a in ROWS},
  "words": {"title": "Public tennis courts in San Antonio: map, lights, prices",
    "desc": "{courts} public tennis courts at {parks} parks and tennis centers in San Antonio, TX: where they are, which have lights, what they cost and how to reserve. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks and tennis centers.", "sub": "Most city park courts are first come, first served, and we found no fee for them. You need a reservation at McFarlin.",
    "indoor_head": "Indoor tennis nearby"},
  "book": {"url": MCFARLIN, "text": "McFarlin hours and prices", "phone": "210-207-5357", "more": [["North East Tennis Center", NORTHEAST], ["Annemarie Tennis Center", NORTHSIDE], ["City tennis page", TENNIS]]},
  "rules": [
    ["Reserving", "You need a reservation at McFarlin, the city's tennis center. Call 210-207-5357. Most other city courts are first come, first served. North East Tennis Center takes reservations at 210-491-6108."],
    ["McFarlin prices", "Prices are per person, per hour. San Antonio residents ages 18 to 49 pay $7 before 5 p.m. and $8 after. Students and people 50 and older pay $4 and $5. If you live outside the city, add $2. Tuesdays are free community open play, all day."],
    ["Hours", "City parks are open from 5 a.m. to 11 p.m., and Woodlawn Lake until midnight. McFarlin is open from 8 to noon and 3 to 8 Monday through Thursday, and from 8 to 1 Friday through Sunday."],
    ["North East Tennis Center", "This one belongs to the North East school district. Adults pay $4 and students $2. It's open from 8 a.m. to 9:30 p.m. Monday through Thursday, until 9 on Friday, from 8 to 5 on Saturday and from 1 to 5 on Sunday. It closes on school holidays."],
    ["Annemarie Tennis Center", "This one belongs to the Northside school district. The courts are open to the public from 9 a.m. to 9 p.m. Monday through Saturday. They're closed on Sunday, except during scheduled events. The district's page doesn't show a price, so call 210-397-7592 first."],
    ["Just outside the city", "Northside Tennis Center, at 12045 Leslie Rd in Helotes, is Annemarie's twin: 18 lighted courts and the same public hours. The number is 210-398-1800. Its courts aren't in our count."],
    ["County parks", "MacArthur and Pletz are Bexar County parks. From November through March they're open from 9 a.m. to 6 p.m. From April through October, MacArthur stays open until 9 p.m. and Pletz until 8. They close on Thanksgiving, Christmas and New Year's Day. The county's Rodriguez Park has four more courts, but they were badly worn and had no nets on the photos, so we left them out."],
    ["Lights", "Most of this comes from the city's park pages and the school districts. The city says the courts at Collins Garden, Escobar, Las Palmas, Monterrey, Normoyle and Pittman-Sullivan have no lights. The city doesn't say whether the courts at Denver Heights and Woodlawn Lake have lights, but we could see light poles there on aerial photos. We haven't checked that every light works."],
    ["Pickleball lines", "Some courts have pickleball lines painted on a tennis court, and the list says which. Someone may be playing pickleball there when you arrive."],
    ["Not there anymore", "The city's site still lists tennis at Martin Luther King, Pickwell, Southside Lions and Windsor parks. We found no tennis court at any of them on recent photos."],
    ["Call first", "Alamo Heights Tennis Center, at 705 Trafalgar Rd, has 12 courts and belongs to the Alamo Heights school district. We couldn't find its current public hours, so call 210-366-3155 before you go. Its courts aren't in our count."]],
  "sources": [["The city's tennis page", TENNIS], ["McFarlin Tennis Center", MCFARLIN], ["Fairchild Park", PARK + "Fairchild-Park"], ["North East Tennis Center", NORTHEAST], ["its lights", NELIGHTS], ["the Northside school district's tennis centers", NORTHSIDE], ["MacArthur Park", MACARTHUR], ["Pletz Park", PLETZ], ["Rodriguez Park", RODRIGUEZ]],
  "source_from": "the city, Bexar County and two school districts",
  "source_note": "The city says it has more than 140 public tennis courts but doesn't list them. We counted 79 at its parks on aerial photos from November and December 2025.",
  "labels": [["Downtown", 29.4170, -98.4900], ["Alamo Heights", 29.4849, -98.4658], ["Stone Oak", 29.6450, -98.4600], ["Medical Center", 29.5080, -98.5750], ["Airport", 29.5330, -98.4690], ["Lackland", 29.3850, -98.6200], ["Brooks", 29.3450, -98.4400], ["Alamo Ranch", 29.4900, -98.7300], ["Mission San José", 29.3620, -98.4790]],
  "parks": parks, "schools": [], "left_off": OFF}
own = [r for r in parks if "url" in r]
assert (sum(r["courts"] for r in parks), len({r["name"] for r in parks}), len(parks), sum(r["lit"] for r in parks)) == (118, 29, 29, 103), (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert (sum(r["courts"] for r in own), len(own)) == (79, 25), (sum(r["courts"] for r in own), len(own))
(HERE / "tx-san-antonio.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(sum(r["courts"] for r in parks), "courts,", len(parks), "places")
