"""Coral Springs, Florida public courts -> _build/cities/fl-coral-springs.json, which build_city_pages.py reads.
The city's parks directory tags 17 entries (16 places) "Tennis Courts". Only the Tennis Center, Cypress Park Tennis and the Turtle Run project page give a count; the other parks were counted by eye on aerial photos from January 29, 2024. Pins are ours (some map pins on the city's pages point at another park). All pages read Dec 31, 2026.
Not found on the photos: tennis at Betti Stradling Park (its two fenced courts are basketball), Lions Park, and the Sportsplex park itself (four basketball courts; the Tennis Center is on the same grounds). The city's directory still tags all three, so they are in left_off and in a rule line.
Turtle Run Park: its tennis courts are at Forest Glen Middle School next door, rebuilt by April 2026 as three tennis and six pickleball courts, which is newer than the photo.
Lights: the city says so for the Tennis Center and Cypress; Mullins and North Community: light poles on the photos. No poles seen at the other parks' courts.
Zip codes are the city's own. On the census map Turtle Run, Jaycee and Volunteer are in 33067 and Eagle Ridge is in 33071; the city's pages say 33065.
Re-check: the Tennis Center's prices each October (the city's budget year); Turtle Run's hours.
Run: python3 -I _build/cities/make_coral_springs_fl.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.coralsprings.gov/"
P = C + "Parks-Directory/"
TEN = C + "Government/Departments/Parks-and-Recreation/Sports-Aquatics-Fitness/Tennis-and-Pickleball"
TC, CYP, MEM = P + "Tennis-Center", P + "Cypress-Park-Tennis", TEN + "/Tennis-Membership-Packages"
FIND, TURTLE = TEN + "/Find-a-Tennis-Court", C + "Residents/Work-Around-Town/Completed-Projects/Turtle-Run-Park-Enhancements"
PAID, FREE = "City tennis center", "City parks"

# name, lat, lon, address, zip, courts, lights, courts that also have pickleball lines, note, page, more
ROWS = {
PAID: [
  ("Tennis Center", 26.26186, -80.29235, "2575 Sportsplex Dr", "33065", 16, True, 0, "12 clay courts and 4 hard courts. Visitors pay $7.23 each before 5 p.m. or $10.04 after, and call to reserve on the day they play", TC, {"phone": "954-344-1840"}),
], FREE: [
  ("Cypress Park Tennis", 26.2461, -80.2702, "1300 Coral Springs Dr", "33071", 8, True, 0, "Inside Cypress Hammock Park. Open play every day from 8 a.m. to 10 p.m., but city programs and permitted events go first", CYP, {"phone": "954-345-2100"}),
  ("Turtle Run Park", 26.28469, -80.21289, "6400 Wiles Rd", "33065", 3, False, 0, "The courts are at Forest Glen Middle School next to the park, and the work on them finished in April 2026. Open to everyone 5 p.m. to sunset on weekdays and 8 a.m. to sunset on weekends", P + "Turtle-Run-Park", {}),
  ("Mullins Park", 26.26381, -80.26060, "10000 Ben Geiger Dr", "33065", 2, True, 2, None, P + "Mullins-Park", {}),
  ("North Community Park", 26.29897, -80.26315, "5601 Coral Springs Dr", "33076", 2, True, 2, None, P + "North-Community-Park", {}),
  ("Poinciana Park", 26.28387, -80.24495, "8850 NW 44th Ct", "33065", 2, False, 0, None, P + "Poinciana-Park", {}),
  ("Veterans Park", 26.25933, -80.23940, "8601 Royal Palm Blvd", "33065", 2, False, 0, None, P + "Veterans-Park", {}),
  ("Dede Gilmore Memorial Park", 26.25762, -80.26171, "10201 NW 19th St", "33071", 1, False, 0, None, P + "Dede-Gilmore-Memorial-Park", {}),
  ("Eagle Ridge Park", 26.25763, -80.28100, "11650 NW 20th Dr", "33065", 1, False, 0, None, P + "Eagle-Ridge-Park", {}),
  ("Forest Hills Park", 26.26052, -80.23705, "2500 Forest Hills Blvd", "33065", 1, False, 0, None, P + "Forest-Hills-Park", {}),
  ("Jaycee Park", 26.28910, -80.23654, "4800 Riverside Dr", "33065", 1, False, 0, None, P + "Jaycee-Park", {}),
  ("Village Green Park", 26.27477, -80.24130, "8610 NW 38th Dr", "33065", 1, False, 0, None, P + "Village-Green-Park", {}),
  ("Volunteer Park", 26.29343, -80.20985, "6101 NW 66th Ter", "33065", 1, False, 0, None, P + "Volunteer-Park", {}),
]}
OFF = {
  "Betti Stradling Park, Lions Park, Sportsplex Park": "The city's directory lists tennis there, but the January 2024 aerial photo shows only basketball courts. The Tennis Center is on the Sportsplex grounds",
  "Coral Springs Middle, Ramblewood Middle, Coral Springs High": "School courts. We found no official word that anyone can walk on",
  "Apartments, condos and home courts": "Private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, lights, lines, note, url, more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": courts if lights else 0, "lights": lights, "reserve": 0, "walkon": 0, "url": url}
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r | more)

city = {"city": "Coral Springs", "state": "FL", "gov": "the City of Coral Springs", "checked": "2026-12-31", "parks_word": "places",
  "groups": list(ROWS), "locality": {a: "Coral Springs" for a in ROWS},
  "words": {"title": "Public tennis courts in Coral Springs, Florida: map, lights, prices",
    "desc": "{courts} public tennis courts at {parks} places in Coral Springs, Florida: 12 clay and 4 hard courts at the city's Tennis Center and 25 courts in city parks. Checked {date}.",
    "lead": "{courts} public tennis courts at {parks} places in Coral Springs, Florida, all outdoors. 28 of them have lights and 12 are clay.",
    "sub": "16 are at the city's Tennis Center, where anyone can play for $7.23 to $10.04 a person. The other 25 are park courts."},
  "book": {"url": TC, "text": "The Tennis Center", "phone": "954-344-1840", "more": [["Cypress Park Tennis", CYP], ["The city's list of tennis parks", FIND]]},
  "rules": [
    ["Playing at the Tennis Center", "You don't need to be a member. Visitors reserve on the day they play by calling 954-344-1840, and a court is yours for an hour and a half. Before 5 p.m. it's $7.23 for adults and $5.79 for juniors. After 5 p.m. it's $10.04 and $7.23. All of those prices are per person. A pass for 10 visits is $62.57 for daytime or $90.56 for after 5 p.m."],
    ["Tennis Center hours", "Monday to Thursday 8 a.m. to 10 p.m., Friday 8 a.m. to 7 p.m., and Saturday and Sunday 8 a.m. to 3 p.m. Tournaments, events and holidays can change that."],
    ["Joining the Tennis Center", "Members don't pay court fees and can reserve up to two days ahead. A year is $535.14 for an adult, $230.45 for a junior or $765.62 for a family of up to four, plus 7% sales tax. You can also join for three or six months."],
    ["Cypress Park Tennis", "Eight hard courts with lights, open every day from 8 a.m. to 10 p.m. The city's page says open play is available but doesn't mention a price. For questions, call 954-345-2100."],
    ["Park hours", "Mullins, North Community and Forest Hills parks close their courts at 10 p.m. The smaller parks and Veterans Park are open from 8 a.m. to sunset. All city parks close at sunset on holidays. The parks office is 954-345-2200."],
    ["Turtle Run Park", "The city and the school district turned six old courts at Forest Glen Middle School into three tennis courts and six pickleball courts. They're for the school during school hours."],
    ["Lights", "The city says all courts at the Tennis Center and Cypress Park have lights. At Mullins and North Community parks we saw light poles by the courts on aerial photos. We didn't see any at the other parks."],
    ["Pickleball", "The Tennis Center has four pickleball courts. A court is $12.65 before 5 p.m. and $19.02 after, for up to four players. The tennis courts at Mullins and North Community parks have pickleball lines too."],
    ["Parks we left out", "The city's list also has tennis at Betti Stradling Park, Lions Park and the Sportsplex. On the January 2024 aerial photo we only found basketball courts there. The Tennis Center is on the Sportsplex grounds."],
    ["School courts", "We left out the courts at Coral Springs High, Coral Springs Middle and Ramblewood Middle. We found no official word that anyone can walk on."]],
  "sources": [["Tennis Center", TC], ["Tennis Center memberships", MEM], ["Cypress Park Tennis", CYP], ["city list of tennis parks", FIND], ["Turtle Run Park project", TURTLE]],
  "source_from": "the City of Coral Springs",
  "source_note": "Each park has its own city page, linked in its row. The city only gives court counts for the Tennis Center, Cypress Park and Turtle Run, so we counted the rest on aerial photos from January 2024.",
  "labels": [["Wiles Rd", 26.2870, -80.2490], ["Sample Rd", 26.2725, -80.2560], ["Atlantic Blvd", 26.2405, -80.2560]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["courts"] for r in parks if r["area"] == FREE), len(ROWS[FREE]), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (41, 13, 25, 12, 28, 4), got
(HERE / "fl-coral-springs.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
