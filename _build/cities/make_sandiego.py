"""City of San Diego tennis courts -> _build/cities/ca-san-diego.json, which build_city_pages.py reads.
Places, addresses, phones, lights: the city's own tennis page (31 places). Barnes Tennis Center, on city land, comes from its own site.
Visitor fees and booking rules: the sites of the tennis clubs that run the bigger places. Pickleball: the city's list of August 29, 2026.
Courts were counted by eye on aerial photos from April 2026. Two counts differ from the owner's: Pacific Beach Tennis Club (city 7, club and photo 8), Barnes (center 25, photo 23).
Hourglass: the city's tennis page says 14440 Black Mountain Rd, its pickleball list says 10440; the Census finds the courts' street at 10440.
The city's own GIS layers are not used. School courts (except Canyon Hills, which the city lists), private clubs and other cities' courts are left out.
Run: python3 -I _build/cities/make_sandiego.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
CITY = "https://www.sandiego.gov/park-and-recreation/activities/sports/tenniscourts"
REC = "https://www.sandiego.gov/park-and-recreation/centers/recctr/"
PBALL = "https://www.sandiego.gov/sites/default/files/pballlocations.pdf"
FUTSAL = "https://www.sandiego.gov/sites/default/files/2025-04/2025-04-30-city-of-san-diego-opens-new-sports-courts-in-mountain-view.pdf"
BALBOA, BARNES, ROBB = "https://www.balboatennis.com/", "https://www.barnestenniscenter.com/courtrentals", "https://www.peninsulatennis.org/court-reserve"
MURRAY, LAJOLLA, MLK = "https://www.lakemurraytennisclub.com/about.html", "https://www.ljtc.org/general-membership", "https://www.mvsra.com/new-membership"
PB, CARMEL, TIERRA, POINT = "https://www.pbtennis.com/", "https://www.carmelvalleytennis.net/", "https://www.tierrasantatennisclub.net/", "https://pointlomacabrillotennis.org/"
NORTH, BEACH, CLAIR, MID, EAST, SOUTH = "North City", "Beaches, La Jolla and Point Loma", "Clairemont and Linda Vista", "Balboa Park and Mid-City", "Tierrasanta, Serra Mesa and Lake Murray", "Southeast and San Ysidro"
DARK = "No lights"

# name, lat, lon, address, courts, courts with lights, courts with pickleball lines, note, page, phone, booking link
ROWS = {NORTH: [
  ("Canyonside Community Park", 32.94295, -117.13157, "12350 Black Mountain Rd", 12, 12, 0, "Call to ask about playing as a visitor", REC + "canyonside", "858-538-8131"),
  ("Carmel Valley Community Park", 32.94916, -117.23273, "3777 Townsgate Dr", 4, 4, 0, "$5 a person per hour, at least $10 an hour. Visitors can book up to 3 days ahead", REC + "carmelvalley", "858-504-4181", CARMEL),
  ("Hourglass Park", 32.90699, -117.11990, "10440 Black Mountain Rd", 8, 8, 0, "Beside Miramar College", REC + "hourglass", "858-538-8153"),
  ("Jerabek Park", 32.91008, -117.08330, "10060 Avenida Magnifica", 2, 0, 0, DARK, None, "858-538-8085"),
  ("Rancho Bernardo Community Park", 33.04769, -117.07692, "18402 W Bernardo Dr", 6, 6, 0, None, REC + "rancho", "858-538-8129"),
  ("Standley Park", 32.85042, -117.21080, "3585 Governor Dr", 6, 6, 0, "Home of the University City Racquet Club. Call to ask about playing as a visitor", REC + "standley", "858-552-1652"),
], BEACH: [
  ("Barnes Tennis Center", 32.75387, -117.23523, "4490 W Point Loma Blvd", 23, 23, 0, "21 hard and 2 clay courts. Visitors are welcome and reserve in the Barnes app. The center lists 25 courts, we count 23 from the air", BARNES, "619-221-9000"),
  ("Cabrillo Recreation Center", 32.72152, -117.23297, "3051 Cañon St", 2, 0, 1, DARK + ". The club that runs them keeps them locked, so call first", REC + "cabrillo", "619-531-1534"),
  ("La Jolla Tennis Courts", 32.84255, -117.27758, "7632 Draper Ave", 9, 5, 0, "$10 a person for visitors. Call or text the pro shop to book", LAJOLLA, "858-454-4434"),
  ("Pacific Beach Recreation Center", 32.80126, -117.24437, "1405 Diamond St", 2, 2, 2, "The east court is set aside for pickleball on weekdays from 3:30 pm and Sundays from 1 pm", REC + "pacificb", "858-581-9927"),
  ("Pacific Beach Tennis Club", 32.80040, -117.21969, "2639 Grand Ave", 8, 8, 0, "At Bob McEvoy Fields. $10 a day for visitors. The city lists 7 courts, the club has 8", PB, "858-273-9177"),
  ("Point Loma Park", 32.72406, -117.24332, "1049 Catalina Blvd", 4, 0, 0, DARK + ". The club that runs them says visitors can play when no members are waiting", POINT, "619-531-1534"),
  ("Robb Athletic Field", 32.75513, -117.23926, "2525 Bacon St", 12, 12, 0, "Run by the Peninsula Tennis Club. Visitors check in at the front desk and pay a day fee when a court is open", REC + "robb", "619-226-3407"),
  ("Santa Clara Recreation Center", 32.78383, -117.24930, "1008 Santa Clara Pl", 1, 1, 0, None, REC + "santaclara", "858-581-9928"),
], CLAIR: [
  ("Cadman Recreation Center", 32.82059, -117.21556, "4680 Avati Dr", 1, 0, 0, DARK + ". Shares its slab with basketball, and the lines looked faded in April 2026", REC + "cadman", "858-581-9929"),
  ("Gershwin Park", 32.83478, -117.21083, "3508 Conrad Ave", 1, 0, 0, DARK, None, "858-581-9926"),
  ("Linda Vista Recreation Center", 32.79282, -117.17041, "7064 Levant St", 4, 4, 0, "The city lists pickleball here too", REC + "lindavista", "858-573-1392"),
  ("North Clairemont Recreation Center", 32.83216, -117.19687, "4421 Bannock Ave", 1, 1, 1, "The city lists daytime pickleball here most days", REC + "nclairemont", "858-581-9926"),
  ("South Clairemont Recreation Center", 32.80638, -117.19990, "3605 Clairemont Dr", 1, 1, 0, None, REC + "sclairemont", "858-581-9924"),
], MID: [
  ("City Heights Recreation Center", 32.74653, -117.10049, "4380 Landis St", 4, 4, 0, "Open Monday to Saturday", REC + "cityhts", "619-641-6125"),
  ("Colina del Sol Park", 32.75274, -117.08101, "5319 Orange Ave", 6, 6, 1, None, REC + "colina", "619-235-1144"),
  ("Morley Field", 32.73944, -117.14080, "2221 Morley Field Dr", 25, 25, 0, "Home of the Balboa Tennis Club. Day pass $10, seniors $8, juniors $6. Call to ask for an open court", REC + "morley", "619-295-9278"),
  ("North Park Recreation Center", 32.75059, -117.13423, "4044 Idaho St", 3, 3, 1, "Court 3 is used for pickleball every day", REC + "northpark", "619-235-1152"),
  ("Pioneer Park", 32.75019, -117.17710, "1500 Washington Pl", 2, 0, 0, DARK, None, "619-235-1100"),
], EAST: [
  ("Canyon Hills High School", 32.82437, -117.10583, "5156 Santo Rd", 6, 6, 0, "On the city's list: weekdays after school until 9 pm, weekends from dawn to 9 pm. Used to be Serra High", None, "858-573-1393"),
  ("Lake Murray Park", 32.79005, -117.04953, "7003 Murray Park Dr", 10, 10, 0, "Run by the Lake Murray Tennis Club. $10 a day for visitors, paid when you get your court", MURRAY, "619-469-3232"),
  ("Murray Ridge Park", 32.79001, -117.14601, "8651 Celestine Ave", 1, 0, 0, DARK + ". The city lists pickleball here too", None, "858-573-1408"),
  ("Tierrasanta Recreation Center", 32.83107, -117.08807, "11220 Clairemont Mesa Blvd", 4, 4, 0, "The tennis club's visitor hours are weekdays 3 to 7 pm and Saturdays 9 am to 1 pm", REC + "tierrasanta", "858-278-3009"),
], SOUTH: [
  ("Emerald Hills Park", 32.72192, -117.07272, "Bethune Ct and Kelton Rd", 2, 2, 0, None, None, "619-527-3411"),
  ("Encanto Park", 32.71549, -117.05639, "6508 Wunderlin Ave", 2, 2, 0, None, REC + "encanto", "619-527-3411"),
  ("Martin Luther King Jr. Recreation Center", 32.69902, -117.06207, "6401 Skyline Dr", 7, 7, 0, "Home of the Mountain View Sports & Racquet Club. Day pass $10", REC + "dr-mlk-jr", "619-527-3415"),
  ("San Ysidro Recreation Center", 32.55363, -117.04439, "125 E Park Ave", 2, 2, 0, "The city says its activity center nearby is closed for maintenance, so call before you go", REC + "colonel", "619-424-0472"),
]}
OFF = {"Mountain View Park": "its two tennis courts became futsal courts in 2025", "Montgomery-Waller Park": "no tennis courts there now",
  "Del Cero Park, La Jolla Village Park, Pacific Isle and other neighborhood courts": "not on the city's tennis list", "Tidelands Park": "in Coronado"}

parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pickle, note, page, *more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
        if page: r["url"] = page
        if lit == courts: r["lights"] = True
        if pickle: r["pickleball"] = pickle
        if note: r["note"] = note
        if more: r["phone"] = more[0]
        if len(more) > 1: r["book"] = more[1]
        parks.append(r)

city = {"city": "San Diego", "state": "CA", "gov": "the City of San Diego", "checked": "2026-12-27", "parks_word": "city parks and tennis centers",
  "groups": list(ROWS), "locality": {a: "San Diego" for a in ROWS},
  "words": {"title": "Public tennis courts in San Diego: map, lights, visitor fees",
    "desc": "{courts} public tennis courts at {parks} city parks and tennis centers in San Diego, CA: where they are, which have lights, and what a visitor pays. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and tennis centers.",
    "sub": "Tennis clubs run many of the bigger places. Most of them take visitors, often for $10 a day."},
  "book": {"url": CITY, "text": "City tennis page", "more": [["Morley Field", BALBOA], ["Barnes", BARNES], ["Robb Field", ROBB], ["La Jolla", LAJOLLA], ["Lake Murray", MURRAY]]},
  "rules": [
    ["Clubs", "Many of the bigger places are city courts run by a tennis club. Members get first pick of the times. Most take visitors too, but each club has its own rules, so check its site or call first."],
    ["Price", "Visitors pay $10 a day at Morley Field, Lake Murray, Pacific Beach Tennis Club and Martin Luther King Jr., and $10 a person at La Jolla. Morley Field has lower prices for seniors, military and juniors. Carmel Valley is $5 a person per hour, with a $10 minimum. Robb Field charges a day fee, and Barnes takes reservations from visitors, but neither page says how much. The city's tennis page doesn't give prices for the other parks."],
    ["Reserving", "Barnes takes reservations in its own app, and you need to cancel more than 24 hours ahead. At Carmel Valley visitors can book up to 3 days ahead. At La Jolla, call or text the pro shop. At Morley Field, reserving ahead is a member benefit, so call to ask for an open court."],
    ["Hours", "The city lists hours for each place, but at Morley Field, Martin Luther King Jr., North Park and City Heights another page gives different ones. Call before an evening or weekend game."],
    ["Lights", "The city lists courts as lighted or not, and that is what we show. The La Jolla club says 5 of its 9 courts have lights. At Barnes we saw lights along the courts on an aerial photo."],
    ["Pickleball", "Some of the smaller places share their courts with pickleball at set times. The city's pickleball list has the days and hours."],
    ["Not counted here", "Private clubs, most school courts, and courts in Coronado, La Mesa, Chula Vista and other nearby cities. The two courts at Mountain View Park are futsal courts now."]],
  "source_from": "the city and the tennis clubs",
  "sources": [["The city's tennis page", CITY], ["its pickleball list", PBALL], ["its news about Mountain View Park", FUTSAL], ["the Balboa Tennis Club", BALBOA], ["Barnes Tennis Center", BARNES], ["the Peninsula Tennis Club", ROBB], ["the Lake Murray club", MURRAY], ["the La Jolla club", LAJOLLA], ["the Mountain View club", MLK], ["Pacific Beach Tennis Club", PB], ["Carmel Valley Tennis", CARMEL], ["the Tierrasanta club", TIERRA], ["the Point Loma/Cabrillo club", POINT]],
  "source_note": "We counted the courts on aerial photos from April 2026. The counts match the city's list everywhere except Pacific Beach Tennis Club, where the city says 7 and the club and the photo say 8. Barnes isn't on the city's list. It says it has 25 tennis courts, and we count 23.",
  "labels": [["Downtown", 32.7089, -117.1643], ["Airport", 32.7334, -117.1922], ["La Jolla", 32.8402, -117.2741], ["Pacific Beach", 32.7978, -117.2403], ["Point Loma", 32.7265, -117.2445], ["Rancho Bernardo", 33.0228, -117.0744], ["Mira Mesa", 32.9156, -117.1439], ["San Ysidro", 32.5520, -117.0431], ["Clairemont", 32.8195, -117.1822], ["Tierrasanta", 32.8292, -117.1036], ["Skyline", 32.7027, -117.0306], ["Carmel Valley", 32.9434, -117.2140], ["Rancho Peñasquitos", 32.9577, -117.1285], ["City Heights", 32.7497, -117.1010]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); names = {r["name"].split(",")[0] for r in parks}
assert (courts, len(names), len(parks), sum(r["lit"] for r in parks)) == (181, 32, 32, 164), (courts, len(names), len(parks), sum(r["lit"] for r in parks))
(HERE / "ca-san-diego.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(names), "places", courts, "courts", sum(1 for r in parks if r["lit"]), "with lights", sum(r["lit"] for r in parks), "lit", {a: sum(x[4] for x in v) for a, v in ROWS.items()})
