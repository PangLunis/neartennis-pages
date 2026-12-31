"""Tucson, Arizona courts -> _build/cities/az-tucson.json, which build_city_pages.py reads.
Counts, lights, prices: the city's Sports Unit page, park pages, Tucson Delivers project sheets (Nov 24, 2026) and school yard list, plus Reffkin Tennis Center, which runs the three tennis centers for the city. The Tucson Jewish Community Center: its racquet, reservation, hours and guest pass pages.
Courts were counted by eye on aerial photos from December 2025. Jacobs Park was being rebuilt then, so its count is the city's. Pins are ours. All read Dec 31, 2026.
The Sports Unit page has older numbers: Randolph 25 (the center and the photo: 23), Himmel 8 (now 6 plus 6 pickleball), Jacobs 2 (now 1 plus futsal), Palo Verde 2 (now pickleball).
Re-check: Mission Manor reopening, James Thomas and Kennedy resurfacing (not scheduled yet), Jacobs on a new photo, Rolling Hills lights, Fort Lowell hours, prices on Jan 1, 2028, the J's guest pass price.
Run: python3 -I _build/cities/make_tucson.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
REC = "https://www.tucsonaz.gov/Departments/Parks-and-Recreation/"
SPORTS, LIST = REC + "Sports-Unit", REC + "Parks"
SHEETS = "https://www.tucsonaz.gov/files/sharedassets/public/living-and-working/parks-and-recreation/documents/"
REFF = "https://reffkintenniscenter.com/"
RATES = REFF + "rates-and-hours/"
JACOBS = "https://content.govdelivery.com/accounts/AZTUCSON/bulletins/42d1cfb"
ROBSON = "https://rec.arizona.edu/hours-locations/locations/robson-tennis-center"
UAREC = "https://rec.arizona.edu/membership/affiliates-alumni-community-families-retirees-membership"
JCC = "https://tucsonjcc.org/"
JRES, JJOIN, JHOURS, JRACQ = JCC + "programs-events/sports-racquet-sports/court-reservations/", JCC + "join/", JCC + "jcc-facility-hours/", JCC + "programs-events/racquet-sports/"
CENTERS, PARKS, SCHOOL, PAID = "City tennis centers", "City parks", "School courts open after hours", "Another place to play"
Y, N = True, False

# name, lat, lon, address, courts, lights, note, the city page's name, phone
ROWS = {
CENTERS: [
  ("Reffkin Tennis Center", 32.22048, -110.91095, "50 S Alvernon Way", 23, Y, "In Randolph Park. It has separate pickleball courts too", "/Randolph-Park", "520-791-4896"),
  ("Fort Lowell Tennis Center", 32.2600, -110.8718, "2900 N Craycroft Rd", 8, Y, "In Fort Lowell Park", "/Fort-Lowell-Park", "520-448-8690"),
  ("Himmel Tennis Center", 32.23428, -110.93412, "1000 N Tucson Blvd", 6, Y, "In Himmel Park, with 6 separate pickleball courts", "/Himmel-Park", "520-449-5580"),
], PARKS: [
  ("Stefan Gollob Park", 32.21517, -110.83102, "395 S Prudence Rd", 4, Y, None, "/Stefan-Gollob-Park", None),
  ("James Thomas Park", 32.18580, -110.93115, "3200 S Forgeus Ave", 2, Y, "Surface looked worn and patched in December 2025", "/James-Thomas-Park", None),
  ("John F. Kennedy Park", 32.17951, -111.00560, "3700 S Mission Rd", 2, N, "Surface looked worn in December 2025", "/John-F.-Kennedy-Park", None),
  ("Rolling Hills Park", 32.19815, -110.80372, "8820 E 29th St", 2, N, "Separate pickleball courts too", "/Rolling-Hills-Park", None),
  ("Jacobs Park", 32.26722, -110.98971, "3300 N Fairview Ave", 1, Y, "The park reopened in October 2026 after a rebuild", "/Jacobs-Park", None),
], SCHOOL: [
  ("Catalina High School", 32.24388, -110.91712, "3645 E Pima St", 10, N, "Free after school hours and on weekends. Check the sign for hours", "", None),
], PAID: [
  ("Tucson Jewish Community Center", 32.27284, -110.91133, "3800 E River Rd", 6, Y, "Called the Sarver Tennis Center. $15 day pass for guests 16 and over", None, "520-299-3000"),
]}
OFF = {
  "Mission Manor Park": "2 courts, closed until the city resurfaces them (Tucson Delivers, Prop 407)",
  "Palo Verde Park": "Its tennis courts are pickleball courts now; the Sports Unit page still lists 2",
  "Robson Tennis Center (University of Arizona)": "6 recreation courts, first come first served; the page doesn't say who may play. Campus Recreation sells memberships to the community",
  "Utterback Middle School": "On the city's school yard list, but a December 2025 photo shows a bare slab with no tennis lines",
  "Tucson Racquet and Fitness Club": "Members' club; no guest fee found on its site",
  "Other schools, colleges, apartments, resorts and homes": "No word on public hours, or private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lights, note, page, phone in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0}
        if page is None: r["book"] = JRES
        else: r["url"] = LIST + page
        if lights: r["lights"] = True
        if note: r["note"] = note
        if phone: r["phone"] = phone
        parks.append(r)

city = {"city": "Tucson", "state": "AZ", "gov": "the City of Tucson", "checked": "2026-12-31", "parks_word": "places",
  "groups": list(ROWS), "locality": {a: "Tucson" for a in ROWS},
  "words": {"title": "Public tennis courts in Tucson, Arizona: map, lights and what they cost",
    "desc": "{courts} public tennis courts at {parks} places in Tucson, AZ: where they are, which have lights, what the city's tennis centers cost and how to reserve. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Tucson, Arizona. The city's three tennis centers have 37 of them, all with lights, and an adult pays $4 to $7.50 for 90 minutes. Another 21 are free: 11 in five city parks and 10 at a high school. The Tucson Jewish Community Center has the last six, and guests can buy a day pass.",
    "sub": "Reffkin Tennis Center is the biggest, with 23 courts. To reserve there, call 520-791-4896."},
  "book": {"url": RATES, "text": "Tennis center prices and hours", "phone": "520-791-4896", "more": [["City list of courts", SPORTS], ["City parks and school yards", LIST]]},
  "rules": [
    ["What it costs", "At the three tennis centers you pay per person for 90 minutes. Adults who live in Tucson pay $4 by day and $6 in the evening. Other adults pay $5.50 and $7.50. From August through May, evening prices start at 4:30 p.m."],
    ["Juniors, seniors and military", "Players under 18 pay $2 by day and $4 in the evening. Players 60 and over and the military pay $3 and $5. If they don't live in Tucson, it's 50 cents more."],
    ["Monthly day pass", "A pass for daytime tennis costs $40 a month for adults, $30 for players 60 and over and the military, and $20 for players under 18. It's $5 more if you don't live in Tucson."],
    ["Reserving a court", "The tennis centers take reservations by phone, up to two days ahead: Reffkin 520-791-4896, Himmel 520-449-5580, Fort Lowell 520-448-8690. The city parks are first come, first served."],
    ["Tennis center hours", "Reffkin is open every day from 8 a.m. to 9 p.m. from October through March, and from 7 a.m. to 9 p.m. from April through September. Himmel's courts are open from 7 a.m. to 9 p.m. from April through September. From October through March its pro shop opens from 8 to 11 a.m. every day, and again at 5 p.m., until 9 p.m. on weekdays and 8 p.m. on weekends. We didn't find hours for Fort Lowell, so call first."],
    ["Park hours", "The five city parks are open from 6 a.m. to 10:30 p.m."],
    ["Catalina High School", "The city lists it with the school yards people can use after school hours and on weekends. On weekends, holidays and school breaks, the usual hours are 6 a.m. to sunset. They can vary, so check the sign at the school."],
    ["Tucson Jewish Community Center", "Its six courts are open to the public. A guest pass is $15 a visit for ages 16 and over, $10 for ages 11 to 15 and $5 for ages 2 to 10. It covers the tennis center. Members reserve courts for free, so ask if guests pay extra for a court. You can ask for a court online up to 72 hours ahead, for 90 minutes at most. For early the next morning, call 520-299-3000. The tennis center closes at 9 p.m. Monday through Thursday and at 6 p.m. Friday through Sunday. It opens at 6:30 a.m. on weekdays and 7 a.m. on weekends, and an hour earlier from April through October."],
    ["Closed right now", "The two courts at Mission Manor Park are closed until the city resurfaces them, so they aren't counted here."],
    ["Pickleball", "Reffkin, the Jewish Community Center and the Himmel, Jacobs and Rolling Hills parks have separate pickleball courts. At Stefan Gollob and James Thomas parks, we saw pickleball lines on the tennis courts."],
    ["Lights", "The tennis centers say all their courts have lights. The city's plan for Jacobs Park includes a lighted court. At Stefan Gollob and James Thomas parks we saw light poles on a photo. The Jewish Community Center holds tennis classes after dark. We couldn't tell at Rolling Hills or Kennedy. We haven't checked that every light works."],
    ["University of Arizona", "The university's Robson Tennis Center has six recreation courts, first come, first served. Its page doesn't say who can use them, so they aren't counted here. The university sells recreation memberships to people in the community. Ask if you need one before you go."]],
  "sources": [["city list of courts", SPORTS], ["city parks and school yards", LIST], ["tennis center prices and hours", RATES], ["Himmel Park courts", REFF + "himmel-park-2/"], ["Himmel Park project", SHEETS + "himmelpark.pdf"], ["Jacobs Park project", SHEETS + "jacobspark.pdf"], ["Jacobs Park reopening", JACOBS], ["Jewish Community Center racquet sports", JRACQ], ["its court reservations", JRES], ["its guest passes", JJOIN], ["its hours", JHOURS], ["Robson Tennis Center", ROBSON], ["university recreation memberships", UAREC]],
  "source_from": "the City of Tucson, Reffkin Tennis Center and the Tucson Jewish Community Center",
  "source_note": "We counted the courts on aerial photos from November and December 2025. Jacobs Park was being rebuilt then, so its number is the city's. The city's list has older numbers for some parks: 25 courts at Randolph Park, where the tennis center has 23, and 8 at Himmel Park, where two became pickleball courts. It says 2 at Jacobs Park, where one is a futsal court now, and 2 at Palo Verde Park, where they're pickleball courts now.",
  "labels": [["Downtown", 32.2217, -110.9709], ["University", 32.2400, -110.9530], ["South Tucson", 32.1975, -110.9690], ["Airport", 32.1200, -110.9400], ["Rita Ranch", 32.0950, -110.7750], ["East side", 32.2250, -110.8000]],
  "parks": parks, "schools": [], "left_off": OFF}
tot = lambda a: (sum(r["courts"] for r in parks if r["area"] == a), sum(r["lit"] for r in parks if r["area"] == a))
assert (tot(CENTERS), tot(PARKS), tot(SCHOOL), tot(PAID)) == ((37, 37), (11, 7), (10, 0), (6, 6)), [tot(a) for a in ROWS]
assert (sum(r["courts"] for r in parks), len({r["name"] for r in parks})) == (64, 10)
(HERE / "az-tucson.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(sum(r["courts"] for r in parks), "courts,", len(parks), "places")
