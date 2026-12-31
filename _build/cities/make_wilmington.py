"""Wilmington, North Carolina public courts -> _build/cities/nc-wilmington.json, which build_city_pages.py reads.
Which parks: the city's tennis page and park pages, and the two New Hanover County parks inside the city with tennis courts.
Counts and pickleball lines: aerial photos from June 2025. Prices and hours: the city's tennis page, the county's newsletters and its park pages.
All read Dec 30, 2026. School, university, club and community courts are left out.
Run: python3 -I _build/cities/make_wilmington.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
CITY = "https://www.wilmingtonnc.gov/Connect-With-Us/Department-Directory/Parks-Recreation/"
AG = CITY + "Facilities/Althea-Gibson-Tennis-Complex"
NEWS = "https://content.govdelivery.com/accounts/NCNEWHAN/bulletins/"
GOOD = "https://goodlifewilmington.com/outdoor-activities/2026/7/21/get-outside-new-hanover-county-parks-every-resident-should-know/382"
HARD, CLAY = "Hard courts", "Clay courts"

# name, lat, lon, address, zip, courts, lit, pickleball lines on, note, page, phone
ROWS = {
 HARD: [
  ("Althea Gibson Tennis Complex", 34.221317, -77.9025561, "3405 Park Ave", "28403", 24, 24, 0, "In Empie Park. Walk up and play for free, or pay to reserve a court. There's a clubhouse with a lounge and snack counter. No pickleball lines", AG, "910-341-4631"),
  ("Robert Strange Park", 34.2317526, -77.9384287, "401 S. 8th St", "28401", 6, 6, 3, "Next to the MLK Community Center, just south of downtown. The three courts without pickleball lines are the south ones", CITY + "Parks-Trails/Robert-Strange-Park", None),
  ("Legion Sports Complex", 34.2030744, -77.9389345, "2131 Carolina Beach Rd", "28401", 4, 4, 4, "Beside Legion Stadium", CITY + "Facilities/Legion-Sports-Complex", None),
  ("Long Leaf Park", 34.2078829, -77.8811831, "314 Pine Grove Dr", "28409", 4, 4, 0, "A county park, open 8 a.m. to 10 p.m. The county said in January 2026 that the courts had just been resurfaced. No pickleball lines", None, None),
  ("Maides Park", 34.2501512, -77.9017301, "1101 Manly Ave", "28405", 2, 0, 2, "No lights. At the Davis Community Center", CITY + "Parks-Trails/Maides-Park", None),
 ],
 CLAY: [
  ("Echo Farms Park", 34.1679591, -77.9237636, "4112 Echo Farms Blvd", "28412", 5, 5, 0, "A county park with a tennis clubhouse and restrooms. Reserve for $5 an hour if you live in New Hanover County, $8 if you don't. Five more clay courts are being built", None, "910-798-7730"),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, z, c, lit, pb, note, page, phone in rows:
        p = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "zip": z, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "note": note}
        if page: p["url"] = page
        if phone: p["phone"] = phone
        if lit: p["lights"] = True
        if pb: p["pickleball"] = pb
        parks.append(p)

city = {
  "city": "Wilmington", "state": "NC", "gov": "the City of Wilmington", "checked": "2026-12-30",
  "parks_word": "parks",
  "groups": list(ROWS), "locality": {g: "Wilmington" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Wilmington, North Carolina: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} parks in Wilmington, North Carolina: 40 hard courts and 5 clay, which have lights, what a reservation costs and where you can just walk on. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Wilmington, North Carolina. 40 are hard courts and five are clay, and every park except Maides has lights.",
    "sub": "More than half of them are at the Althea Gibson Tennis Complex, where you can walk up and play for free. Reserving a court there costs $4 or $8 an hour.",
  },
  "book": {"url": AG, "text": "Althea Gibson Tennis Complex", "phone": "910-341-4631"},
  "rules": [
    ["Playing for free", "At Althea Gibson you can walk up to an open court and play at no charge. We didn't find a fee for the courts at Robert Strange, Legion, Long Leaf or Maides either."],
    ["Reserving at Althea Gibson", "It's $4 for 60 minutes if you live in New Hanover County and $8 if you don't. Call 910-341-4631, or use the link on the city's page."],
    ["Hours at Althea Gibson", "The courts are open from sunrise to 11 p.m. From November through February the clubhouse is open Monday to Thursday 9 to 6, Friday 8:30 to noon and Saturday 9 to 2:30, and it's closed on Sunday."],
    ["Clay courts", "At Echo Farms Park you reserve a court, but you can walk in if one is free. It's $5 an hour for county residents and $8 for everyone else. Call 910-798-7730."],
    ["Hours at Echo Farms", "Monday to Thursday 8 a.m. to 8 p.m., Friday and Saturday 8 to 6, and Sunday 9 to 4. Call ahead, since hours can change with the season."],
    ["New clay courts", "Work on five more clay courts at Echo Farms started in the summer of 2026. The county expected it to take about six months. We'll add them when they open."],
    ["Long Leaf Park", "Leagues can reserve courts 1 to 3. Court 4 is always first come, first served."],
    ["Free sessions", "Althea Gibson has free drop-in doubles from 9 to 10:30 a.m.: senior men on Monday, Wednesday and Friday, senior women on Tuesday and Thursday. Wheelchair tennis is Friday from 10 to 11:30 a.m., and adaptive tennis is Thursday from 4:30 to 6 p.m., September through May. All are free, and you don't have to sign up."],
    ["Pickleball lines", "Legion and Maides have them on every court, and Robert Strange on three of its six. For tennis lines only, go to Althea Gibson, Long Leaf or Echo Farms."],
    ["Greenfield Park", "The city's tennis page still lists two tennis courts here, but the park's own page lists only pickleball, and pickleball courts are all we see on a photo from June 2025."],
    ["Near the city", "Two more county parks have nine courts each with lights: Ogden Park to the northeast and Veterans Park to the south. Wrightsville Beach Park has three courts."],
    ["Indoor tennis", "We looked for an indoor court in or near Wilmington that's open to the public and didn't find one."],
  ],
  "sources": [
    ["City of Wilmington: Althea Gibson Tennis Complex and other city courts", AG],
    ["City of Wilmington: Robert Strange Park", CITY + "Parks-Trails/Robert-Strange-Park"],
    ["City of Wilmington: Legion Sports Complex", CITY + "Facilities/Legion-Sports-Complex"],
    ["City of Wilmington: Greenfield Park", CITY + "Parks-Trails/Greenfield-Park"],
    ["New Hanover County: Echo Farms Park prices and lights, 2020", NEWS + "2a78585"],
    ["New Hanover County: five new clay courts, July 2026", NEWS + "41dba77"],
    ["New Hanover County: resurfaced courts, January 2026", NEWS + "4024877"],
    ["The Good Life Wilmington: county parks and their hours, July 2026", GOOD],
  ],
  "source_from": "the city and the county",
  "source_note": "Most park pages don't say how many courts there are or which have pickleball lines, so we checked both on aerial photos from June 2025. The hours at Echo Farms, the league rule at Long Leaf and the lights at Ogden and Veterans come from New Hanover County's park pages.",
  "sources_differ": ["Greenfield Park: 2 tennis courts on the city's tennis page; pickleball only on the park's own page and on the June 2025 photo"],
  "labels": [
    ["Downtown", 34.2395, -77.9365],
    ["UNCW", 34.2290, -77.8720],
    ["Mayfaire", 34.2395, -77.8290],
    ["Pine Valley", 34.1870, -77.9010],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "UNCW courts": "Students, staff and their guests only",
    "High school courts": "Nothing official found about public play",
    "Greenfield Park": "Pickleball only on the June 2025 photo",
    "Country Club of Landfall, Cape Fear Country Club, Pine Valley Country Club, The Club at Midtown": "Members only",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert tot == (45, 6, 43, 9), tot
assert sum(r["courts"] for r in parks if r["area"] == HARD) == 40
(HERE / "nc-wilmington.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("nc-wilmington.json", tot)
