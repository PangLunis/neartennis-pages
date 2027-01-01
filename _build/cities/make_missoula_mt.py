"""Missoula, Montana public courts -> _build/cities/mt-missoula.json, which build_city_pages.py reads. Seven city parks.
Sources, read Jan 1, 2027: the city's park inventory (31 tennis courts at eight parks), its park pages, its park rules, its 2026 fee schedule and 2027 fee list, and the University of Montana's outdoor courts page.
Counts: counted by eye on October 2025 aerial photos. They match the city's inventory at seven parks. Skyview (1 on the inventory) is a basketball court with no tennis lines on the photo, so it's left out: 30 at seven.
Lights: no city page mentions tennis lights and none show on the September and October 2025 photos. Kiwanis has one pole beside the courts that we can't identify.
Winter: the city takes the nets down at Fort Missoula on November 15.
Left off: the University of Montana's one tennis court (a campus court), private house courts, the Missoula Country Club.
Re-check: February 2027 (city tennis classes in the Spring Recreation Guide) and April 2027 (nets back at Fort Missoula).
Pins are ours (on the courts). Run: python3 -I _build/cities/make_missoula_mt.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
M = "https://www.missoula.gov/"
FAC = M + "Facilities/Facility/Details/"
TENNIS = M + "1154/Tennis"
FMRP = M + "179/Fort-Missoula-Regional-Park"
RULES = M + "289/Park-Rules-Alcohol-in-Parks"
FEES = M + "227/Sports-Facility-Reservations-Fees"
FEE27 = M + "DocumentCenter/View/82636/Master-Fees-Summary-Memo_Fees-Only-2027"
INV = M + "DocumentCenter/View/76001/Appendix-A---Park-Inventory-Web"
PICKLE = M + "1239/Pickleball"
UM = "https://www.umt.edu/crec/roc/"
USTA = "https://playtennis.usta.com/ustamontana0/Coaching/Summary/ce0b8e1d-61d5-4c0d-8ee1-82bd6f22b16e"
CITY_TEL = "406-721-7275"

# name, lat, lon, address, zip, courts, pickleball, phone, page, note
ROWS = [
  ("Playfair Park", 46.8437684, -114.0090875, "3001 Bancroft St", "59801", 12, 2, CITY_TEL, FAC + "Playfair-38", "Three rows of four, rebuilt in 2023. Schools often have the courts on weekdays from 3 to 7 p.m. in March, April and May"),
  ("Fort Missoula Regional Park", 46.844917, -114.051974, "3219 Fort Missoula Rd", "59804", 8, 8, "406-552-6684", FMRP, "Closed for the winter. The city takes the nets down on November 15"),
  ("Pineview Park", 46.8922274, -113.9704205, "1010 Pineview Dr", "59802", 3, 0, CITY_TEL, FAC + "Pineview-37", "Beside Rattlesnake Elementary School. Always first come, first served"),
  ("Bonner Park", 46.8556561, -113.9936804, "1600 Ronald Ave", "59801", 2, 0, CITY_TEL, FAC + "4", "In the University District, behind Paxson Elementary School. Always first come, first served"),
  ("Kiwanis Park", 46.8676015, -113.9912915, "350 Kiwanis St", "59802", 2, 0, CITY_TEL, FAC + "Kiwanis-24", "Just north of the river. Schools often have the courts on weekdays from 3 to 7 p.m. in March, April and May"),
  ("Gregory Park", 46.8713645, -113.9810215, "707 Van Buren St", "59802", 2, 0, CITY_TEL, FAC + "Fort-Missoula-Regional-Park-15", "The park also has a basketball court and a playground"),
  ("Marilyn Park", 46.8161711, -114.0611159, "6000 Linda Vista Blvd", "59803", 1, 0, CITY_TEL, FAC + "Marilyn-50", "One court with basketball hoops at both ends, so you may be sharing it"),
]
parks = []
for n, la, lo, ad, z, c, pb, tel, page, note in ROWS:
    r = {"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": 0, "lights": False, "reserve": 0, "walkon": 0, "phone": tel, "url": page, "note": note}
    if pb: r["pickleball"] = pb
    parks.append(r)

city = {"city": "Missoula", "state": "MT", "gov": "the City of Missoula", "checked": "2027-01-01", "parks_word": "parks",
  "words": {"title": "Public tennis courts in Missoula, Montana: map, hours and indoor tennis",
    "desc": "{courts} public tennis courts at {parks} city parks in Missoula, Montana: how many each park has, when schools use them, what closes in winter, and where to play indoors. Checked {date}.",
    "lead": "{courts} public courts at {parks} city parks in Missoula, Montana. Playfair Park has 12 and Fort Missoula Regional Park has eight.",
    "sub": "Fort Missoula's nets are down for the winter. For indoor tennis, PEAK Racquet Club sells a day pass to non-members.",
    "day_head": "City park courts",
    "indoor_head": "Indoor tennis in Missoula", "indoor": "PEAK Racquet Club has five indoor courts. Its tennis memberships are full, with a waitlist, but anyone can buy a day pass."},
  "book": {"url": TENNIS, "text": "The city's tennis page", "phone": CITY_TEL,
    "more": [["Park rules and hours", RULES], ["Court rental prices", FEES]]},
  "rules": [
    ["Just show up", "You can't reserve a court for ordinary play at Playfair, Kiwanis, Pineview or Bonner. The city says Playfair, Pineview and Bonner are first come, first served. We found no charge for ordinary play at any of the seven parks."],
    ["Spring afternoons", "Schools often reserve Playfair and Kiwanis from 3 to 7 p.m., Monday to Friday, in March, April and May. Try Pineview, Bonner or Gregory then, because the city doesn't rent those courts out."],
    ["Winter", "At Fort Missoula the city takes the tennis nets down on November 15. Its page for the pickleball courts there says they'll be back in spring 2027. We couldn't find anything about winter at the other parks, so call " + CITY_TEL + " first."],
    ["Hours", "City parks are open from 6 a.m. to 11 p.m. daily, unless a sign says something else. Fort Missoula Regional Park is open from dawn to 11 p.m. daily."],
    ["Lights", "We didn't see lights around these courts in aerial photos from fall 2025, and the city's pages don't mention any. Kiwanis Park has one pole beside its courts, and we couldn't tell if it's a light."],
    ["Lessons and groups", "Renting a court at Fort Missoula, Playfair or Kiwanis costs $8.25 an hour in 2027, or $13.75 for a business. To ask, call 406-552-6793."],
    ["Classes", "The city has no tennis classes right now. It says to check back in February for its spring guide."],
    ["Social tennis", "In 2026 USTA Montana ran social tennis for adults at Playfair Park on Thursday evenings, from June into the fall. It cost $6 each time. We haven't seen dates for 2027."],
    ["Pickleball", "All eight tennis courts at Fort Missoula and two at Playfair also have pickleball lines. Fort Missoula has six more courts just for pickleball."],
    ["Skyview Park", "The city's park list has a tennis court here too, but the October 2025 photos show a basketball court with no tennis lines. We don't count it."],
    ["University of Montana", "The university has one tennis court at its Memorial Row Outdoor Courts, for students and visitors. It isn't a city court, so we don't count it."]],
  "sources": [["tennis page", TENNIS], ["park inventory (PDF)", INV], ["park rules and hours", RULES], ["Fort Missoula Regional Park", FMRP], ["court rentals", FEES], ["2027 fee list (PDF)", FEE27], ["pickleball page", PICKLE],
    ["PEAK Racquet Club: tennis", "https://peakmissoula.com/racquet-club/tennis/"], ["USTA Montana: social tennis at Playfair", USTA], ["University of Montana: outdoor courts", UM]],
  "source_from": "the City of Missoula, PEAK Racquet Club, USTA Montana and the University of Montana",
  "source_note": "The city's park inventory lists 31 tennis courts. We counted them on aerial photos from October 2025 and found 30, because Skyview Park's court is for basketball.",
  "labels": [["I-90", 46.87934, -113.99182], ["US 93", 46.89062, -114.03921], ["Russell St", 46.8598, -114.01864], ["Rattlesnake Dr", 46.89973, -113.96171], ["South Ave", 46.84882, -114.02872]],
  "parks": parks, "schools": [],
  "left_off": {"Skyview Park, 5550 Skyview Dr": "On the city's inventory with one tennis court; basketball and pickleball-size lines only on the October 2025 photo", "University of Montana, Memorial Row Outdoor Courts": "One tennis court on campus", "Missoula Country Club": "Members, just outside the city", "Private house courts": "Private"}}
got = (sum(r["courts"] for r in parks), len({r["name"].split(",")[0] for r in parks}), sum(r["lit"] for r in parks))
assert got == (30, 7, 0), got
(HERE / "mt-missoula.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks,", got[2], "lit")
