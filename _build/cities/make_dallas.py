"""Dallas city parks and tennis centers -> _build/cities/tx-dallas.json, which build_city_pages.py reads.
Parks and addresses: the city's list of parks with tennis and each park's own page (a few street types filled in from the Census geocoder; the city's page for Minkah Park prints 33000 for 3300). Annie L. Stevens and Lake Highlands courts are away from the park's printed address, so the row gives the street they are on.
Centers: the operators' own pages (Impact Activities; Dallas Tennis & Education Academy for Kiest). Shared pickleball courts: the city's pickleball page and the photos.
Courts, light poles and pickleball lines were looked at by eye on aerial photos dated October 19 to 21, 2025. The city publishes no list of lighted neighborhood courts. Pins are ours. All read Dec 31, 2026.
The outline leaves out the strips along Lake Ray Hubbard, the piece by North Lake and other far-off bits, which have no courts.
Re-check: booking and prices after January 4, 2027 (new booking system); who runs Kiest by mid-2027.
Run: python3 -I _build/cities/make_dallas.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
CITY = "https://www.dallasparks.org"
CENTERPAGE, PICKLE, HALL = CITY + "/281/Tennis-Centers", CITY + "/578/Pickleball", CITY + "/365/Make-a-Reservation"
CURFEW = "https://dallascityhall.com/government/meetings/DCH%20Documents/park-board/Park%20Curfew%20Hours%20-%20January%2013,%202022.pdf"
IMPACT = "https://www.impactactivities.com"
FRETZ, LBH, SAMUELL = IMPACT + "/fretz", IMPACT + "/lbhouston", IMPACT + "/samuellgrand"
KIEST = "https://www.kiesttenniscenter.com"
CYPRESS = "https://thecourtsatcypresswaters.com/faq/"
OPEN = "https://www.dallasopen.com/en/tournament/community"
CENTERS, CENTRAL, NORTHEAST, NORTH, SOUTHEAST, WEST, SOUTH = "City tennis centers", "Central and East Dallas", "Lake Highlands and northeast", "North and northwest", "South Dallas and Pleasant Grove", "Oak Cliff and West Dallas", "Far south"
WORN = "Surface or lines looked worn"
Y, N = True, False      # lights: operator's page (centers) or light poles seen at the courts

# name, lat, lon, address, courts, lights, tennis courts that also have pickleball lines, note
ROWS = {CENTERS: [
  ("Samuell Grand Tennis Center", 32.79775, -96.740533, "6220 E Grand Ave", 16, Y, 0, "12 pickleball courts too"),
  ("Kiest Tennis Center", 32.704674, -96.85458, "2324 W Kiest Blvd", 16, Y, 0, "$4 plus tax per person for up to 90 minutes. Reserve by phone a day ahead"),
  ("Fretz Tennis Center", 32.948267, -96.783066, "6998 Belt Line Rd", 12, Y, 0, "12 pickleball courts too"),
  ("L.B. Houston Tennis Center", 32.889181, -96.921033, "11225 Luna Rd", 12, Y, 0, "8 pickleball courts and 2 shared courts too"),
], CENTRAL: [
  ("Cole Park", 32.81271, -96.793665, "4000 Cole Ave", 6, Y, 0, "6 pickleball courts next to them"),
  ("Willis C. Winters Park", 32.804397, -96.752343, "101 S Glasgow Dr", 4, Y, 2, None),
  ("Craddock Park", 32.818667, -96.816651, "4600 Lemmon Ave", 2, Y, 0, None),
  ("Glencoe Park", 32.833212, -96.777203, "5300 Martel Ave", 2, Y, 0, None),
  ("Reverchon Park", 32.800608, -96.809682, "3505 Maple Ave", 2, Y, 0, None),
  ("Ridgewood Park", 32.846613, -96.742562, "6818 Fisher Rd", 2, Y, 1, None),
  ("Tokalon Park", 32.820672, -96.734487, "7100 Tokalon Dr", 2, N, 0, None),
  ("Buckner Park", 32.794447, -96.769681, "4550 Worth St", 1, Y, 0, None),
  ("Cochran Park", 32.817275, -96.781798, "2600 N Henderson Ave", 1, Y, 0, None),
  ("J.W. Ray Park", 32.80065, -96.78839, "2010 N Washington Ave", 1, Y, 0, None),
  ("Tietze Park", 32.823376, -96.761267, "2700 Skillman St", 1, Y, 0, None),
], NORTHEAST: [
  ("Fair Oaks Park", 32.876253, -96.744532, "7621 Fair Oaks Ave", 8, Y, 2, "The other courts here are cracked or under silt, so we don't count them"),
  ("Casa Linda Park", 32.820944, -96.698161, "1500 San Saba Dr", 2, Y, 2, None),
  ("Cotillion Park", 32.843967, -96.65502, "3600 Barnes Bridge Rd", 2, Y, 1, None),
  ("Ferguson Park", 32.815413, -96.681596, "1900 Gross Rd", 2, Y, 0, None),
  ("Hamilton Park", 32.914616, -96.764868, "12225 Willowdell Dr", 2, Y, 0, WORN),
  ("Harry Stone Park", 32.827252, -96.674458, "2403 Millmar Dr", 2, Y, 0, WORN),
  ("Lakeland Hills Park", 32.804501, -96.696947, "2600 St. Francis Ave", 2, N, 0, None),
  ("Lochwood Park", 32.857295, -96.692152, "11000 Lippitt Ave", 2, Y, 1, None),
  ("McCree Park", 32.870436, -96.699982, "9016 Plano Rd", 2, Y, 1, None),
  ("Orbiter Park", 32.898955, -96.761563, "9100 Orbiter Dr", 2, N, 1, None),
  ("St. Francis Park", 32.809746, -96.708286, "2000 St. Francis Ave", 2, Y, 1, None),
  ("Lake Highlands Park", 32.842129, -96.712796, "E Lake Highlands Dr, by White Rock Lake", 1, N, 1, None),
  ("Norbuck Park", 32.854764, -96.716995, "200 N Buckner Blvd", 1, Y, 1, None),
  ("Walne Park", 32.885737, -96.730087, "9344 Church Rd", 1, Y, 0, "4 pickleball courts next to it. This was Lake Highlands North Park"),
], NORTH: [
  ("Churchill Park", 32.91842, -96.782865, "7025 Churchill Way", 5, Y, 0, "4 pickleball courts next to them"),
  ("Royal Park", 32.898452, -96.863695, "3461 Royal Ln", 4, Y, 0, WORN),
  ("Bentwood Park", 33.004298, -96.801808, "6011 Bentwood Trl", 2, Y, 0, None),
  ("Campbell Green Park", 32.977935, -96.788505, "16600 Park Hill Dr", 2, Y, 0, "4 pickleball courts next to them"),
  ("Kiowa Park", 32.961729, -96.795479, "6600 Arapaho Rd", 2, N, 0, None),
  ("Netherland Park", 32.888925, -96.809282, "5600 Dittmar Pl", 2, Y, 1, None),
  ("Northaven Park", 32.903978, -96.848414, "3875 Northaven Rd", 2, Y, 0, None),
  ("Old Renner Park", 32.995126, -96.78782, "6725 Winding Rose Trl", 2, Y, 0, None),
  ("Preston Hollow Park", 32.873089, -96.790332, "6600 Park Ln", 2, N, 0, None),
  ("Rose Haggar Park", 32.99684, -96.8048, "18100 Campbell Rd", 2, Y, 0, None),
  ("Walnut Hill Park", 32.881649, -96.84016, "10011 Midway Rd", 2, Y, 2, None),
  ("Marcus Park", 32.90483, -96.87727, "3003 Northaven Rd", 1, Y, 0, None),
], SOUTHEAST: [
  ("Gateway Park", 32.756409, -96.700784, "2400 N Jim Miller Rd", 3, Y, 0, None),
  ("Exline Park", 32.757241, -96.760401, "2525 Pine St", 2, Y, 1, None),
  ("Fireside Park", 32.69832, -96.67063, "8600 Fireside Dr", 2, Y, 1, None),
  ("J.P. Hawn Park", 32.758944, -96.65867, "2600 N St. Augustine Dr", 2, Y, 0, None),
  ("Juanita J. Craft Park", 32.773386, -96.742064, "4500 Spring Ave", 2, N, 1, None),
  ("Pemberton Hill Park", 32.718219, -96.710038, "6424 Elam Rd", 2, Y, 0, WORN),
  ("Pleasant Oaks Park", 32.752283, -96.672548, "8701 Greenmound Ave", 2, Y, 0, WORN),
  ("Willie Mae Butler Park", 32.761339, -96.736547, "5315 Grovewood St", 2, N, 0, None),
  ("Kleberg-Rylie Park", 32.685687, -96.603003, "1515 Edd Rd", 1, Y, 0, "2 pickleball courts next to it"),
  ("Wheatley Park", 32.764846, -96.758952, "3700 Meyers St", 1, N, 0, None),
], WEST: [
  ("Kiest Park", 32.713841, -96.853141, "3080 S Hampton Rd", 3, Y, 0, "North of the tennis center. 12 small courts for kids and 4 pickleball courts too"),
  ("Annie L. Stevens Park", 32.762641, -96.845019, "Kessler Pkwy, by the Stevens Park golf course", 2, N, 0, None),
  ("Hattie R. Moore Park", 32.78023, -96.838067, "3212 N Winnetka Ave", 2, N, 0, "Resurfaced in January 2026"),
  ("Jaycee Zaragoza Park", 32.779524, -96.909193, "3114 Clymer St", 2, Y, 1, None),
  ("Kidd Springs Park", 32.754203, -96.835244, "700 W Canty St", 2, Y, 1, None),
  ("Nash-Davis Park", 32.78747, -96.854789, "3700 N Hampton Rd", 2, Y, 1, None),
  ("Beckley-Saner Park", 32.71433, -96.825726, "114 W Hobson Ave", 1, Y, 0, None),
  ("Eloise Lundy Park", 32.756755, -96.806769, "1200 Reverend CBT Smith St", 1, Y, 1, None),
  ("Lake Cliff Park", 32.756745, -96.817112, "300 E Colorado Blvd", 1, Y, 0, None),
  ("Martin Weiss Park", 32.732039, -96.877377, "3400 W Clarendon Dr", 1, N, 0, None),
  ("Oak Cliff Founders Park", 32.762466, -96.825233, "1300 N Zang Blvd", 1, N, 1, None),
], SOUTH: [
  ("Glendale Park", 32.679495, -96.794459, "1515 E Ledbetter Dr", 8, Y, 0, WORN),
  ("Beckley Heights Park", 32.666228, -96.831915, "6700 Starkey St", 2, Y, 0, WORN),
  ("Danieldale Park", 32.64715, -96.830835, "540 W Wheatland Rd", 2, Y, 0, WORN),
  ("Fahim J. Minkah Park", 32.682417, -96.76602, "3300 Highland Woods Dr", 2, Y, 0, "This was College Park"),
  ("Hiawatha Williams Park", 32.699362, -96.770228, "2900 Cummings St", 2, Y, 0, "This was Cummings Park"),
  ("J.J. Lemmon Park", 32.669848, -96.749267, "6100 J.J. Lemmon Rd", 2, Y, 0, None),
  ("John C. Phelps Park", 32.722778, -96.773019, "3000 Tips Blvd", 2, Y, 1, None),
  ("Meadow Stone Park", 32.656881, -96.862185, "2700 Meadow Stone Ln", 2, Y, 1, None),
  ("Park in the Woods", 32.641975, -96.953539, "6801 Mountain Creek Pkwy", 2, N, 1, None),
  ("Singing Hills Park", 32.670652, -96.794125, "1919 Crouch Rd", 2, Y, 1, None),
  ("Thurgood Marshall Park", 32.68382, -96.85208, "5150 Mark Trail Way", 2, Y, 1, None),
  ("Tommie M. Allen Park", 32.659404, -96.753772, "7071 Bonnie View Rd", 2, Y, 1, None),
]}

DESK = {"Samuell Grand Tennis Center": ("469-250-7887", SAMUELL), "Fretz Tennis Center": ("469-372-6587", FRETZ), "L.B. Houston Tennis Center": ("972-654-2844", LBH), "Kiest Tennis Center": ("972-213-0435", None)}
OFF = {
  "Everglade, Herndon, Turtle Creek, Westhaven and Wonderview parks": "On the city's tennis list, but no usable tennis court on the October 2025 photos",
  "Garrett, Timberglen, Umphress, Coombs Creek, Doris Berry, Lakewood, Moore and Wahoo parks": "City park pages mention tennis, no tennis court on the October 2025 photos",
  "Schools, colleges, clubs, apartments and homes": "No word on public hours, or private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lights, lines, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0}
        if lights: r["lights"] = True
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        if name in DESK:
            r["phone"] = DESK[name][0]
            if DESK[name][1]: r["book"] = DESK[name][1]
        parks.append(r)

city = {"city": "Dallas", "state": "TX", "gov": "the City of Dallas", "checked": "2026-12-31", "parks_word": "city parks", "indoor_miles": 14,
  "groups": list(ROWS), "locality": {a: "Dallas" for a in ROWS},
  "words": {"title": "Public tennis courts in Dallas: map, lights, how to reserve",
    "desc": "{courts} public tennis courts at {parks} city parks and tennis centers in Dallas, TX: where they are, which have lights and how to reserve one. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and tennis centers.", "sub": "Four city tennis centers take reservations. We found no charge for the neighborhood courts.",
    "indoor_head": "Indoor tennis nearby"},
  "book": {"url": SAMUELL, "text": "Reserve at Samuell Grand", "phone": "469-250-7887", "more": [["Reserve at Fretz", FRETZ], ["Reserve at L.B. Houston", LBH], ["Kiest Tennis Center", KIEST], ["City tennis page", CENTERPAGE]]},
  "rules": [
    ["Reserving", "The four tennis centers take reservations. One company runs Fretz, L.B. Houston and Samuell Grand. You book in its app, or by phone with a card on file. If you aren't a member you can book up to three days ahead, counting today, for up to 90 minutes. For Kiest, call at least a day ahead."],
    ["New from January 4", "Fretz, L.B. Houston and Samuell Grand switch to a new booking app on January 4, 2027. From then on, every reservation needs at least two players, each with their own account."],
    ["Prices", "Kiest charges $4 plus tax per person for up to 90 minutes. The other three centers don't show a guest price on their pages, so ask when you book. Their membership is $25 a month for one person or $54 for a family, plus a joining fee. New memberships are on sale again from January 4."],
    ["Neighborhood parks", "We found no fee for the neighborhood courts, and no page to reserve one. The city's reservations office is at 214-670-8740."],
    ["Hours", "City parks are open from 5 a.m. to 11 p.m. Fretz and L.B. Houston are open from 8 a.m. to 10 p.m. on weekdays, and Samuell Grand until 9. All three close at 8 on weekends. Kiest is open from 9 to 1 and 3 to 9 on weekdays, and 9 to 6 on weekends."],
    ["Lights", "The city doesn't publish a list of neighborhood courts with lights. We marked the ones where we could see light poles on aerial photos. We haven't checked that they all work."],
    ["Pickleball lines", "Some neighborhood courts have pickleball lines painted on a tennis court, and the list says which. Someone may be playing pickleball there when you arrive."],
    ["Worn courts", "The list says so where the surface or lines looked bad on aerial photos from October 2025."],
    ["Not there anymore", "The city's tennis list also names Everglade, Herndon, Turtle Creek, Westhaven and Wonderview parks. We found no usable tennis court at any of them on the October 2025 photos."],
    ["Another place to play", "The Courts at Cypress Waters, at 2300 Olympus Blvd near Coppell, isn't a city park, but anyone can book one of its three tennis courts: $8 an hour per person, two players, up to three days ahead. It's open daily from 7 a.m. to 10 p.m. Its courts aren't in our count."]],
  "sources": [["The city's tennis page", CENTERPAGE], ["its pickleball page", PICKLE], ["its reservations page", HALL], ["its park hours", CURFEW], ["Fretz Tennis Center", FRETZ], ["L.B. Houston Tennis Center", LBH], ["Samuell Grand Tennis Center", SAMUELL], ["Kiest Tennis Center", KIEST], ["the Dallas Open on the new surface at Moore Park", OPEN], ["The Courts at Cypress Waters", CYPRESS]],
  "source_from": "the city, the groups that run its tennis centers, the Dallas Open and The Courts at Cypress Waters",
  "source_note": "The city doesn't say how many courts each park has, so we counted them on aerial photos from October 2025.",
  "labels": [["Downtown", 32.7800, -96.8000], ["White Rock Lake", 32.8300, -96.7230], ["Lake Highlands", 32.8900, -96.7200], ["Preston Hollow", 32.8800, -96.8150], ["Far North Dallas", 32.9850, -96.8000], ["Love Field", 32.8470, -96.8520], ["West Dallas", 32.7780, -96.8800], ["Oak Cliff", 32.7400, -96.8300], ["Fair Park", 32.7790, -96.7600], ["Pleasant Grove", 32.7330, -96.6750], ["Red Bird", 32.6850, -96.8750], ["Kleberg", 32.6920, -96.6150]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); names = {r["name"] for r in parks}; lit = sum(r["lit"] for r in parks)
assert (courts, len(names), len(parks), lit) == (206, 74, 74, 182), (courts, len(names), len(parks), lit)
(HERE / "tx-dallas.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "parks", courts, "courts", sum(1 for r in parks if r["lit"]), "parks with lights", lit, "lit", {a: sum(x[4] for x in v) for a, v in ROWS.items()})
