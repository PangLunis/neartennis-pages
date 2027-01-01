"""Appleton, Wisconsin public courts -> _build/cities/wi-appleton.json, which build_city_pages.py reads.
Counts: the city's Athletic Facilities rental policy (2023) lists 15 tennis courts at 8 parks. Aerial photos from November 5 and 13, 2025 show the same 15.
Pickleball lines: the policy's pickleball list and the park pages; Colony Oaks from the November 5, 2025 photo (the city doesn't mention lines there).
Lights: the city's park pages for Erb Park ("lighted tennis courts") and Linwood Park ("Tennis Courts with lights"). All pages read Dec 31, 2026.
Plamann Park (Outagamie County, inside the city) is left out: the old courts are gone. The new court's building spec asks for tennis lines and a tennis net, but the
county's own pages only mention pickleball and basketball. Re-check spring 2027.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_appleton_wi.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://parks.appletonwi.gov/"
P = S + "business_detail_T12_R%d.php"
RENT = S + "parks_trails/rentals/athletic_fields_courts.php"
POLICY = S + "Documents/Parks%20and%20Trails/Rentals/Athletic%20Fields%20and%20Courts/2023-Athletic-Facilities-Policy-FINAL.pdf"
RULES = S + "Documents/Parks%20and%20Trails/Park%20Rules/Park%20Rules%20Updated%2010.17.pdf"
COUNTY = "https://www.outagamie.gov/News-articles/ParksMosquito-Hill/Summer-Adventures-Await-at-Outagamie-County-Parks"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, city page number, note
ROWS = [
  ("Erb Park", 44.2788987, -88.4040461, "1800 N Morrison St", "54911", 4, 4, 0, 9, "The most courts in one place. Restrooms"),
  ("Linwood Park", 44.2643142, -88.4315614, "401 N Douglas St", "54914", 1, 1, 1, 16, "Restrooms"),
  ("Pierce Park", 44.2540616, -88.4212711, "1035 W Prospect Ave", "54914", 3, 0, 0, 22, "Restrooms"),
  ("Einstein Park", 44.2933225, -88.400916, "3200 N Durkee St", "54911", 2, 0, 2, 8, "Between three schools, so it can be busy on school days. Restrooms"),
  ("Summit Park", 44.2838075, -88.423096, "2423 N Summit St", "54914", 2, 0, 2, 26, "Portable toilet from May through September"),
  ("Colony Oaks Park", 44.2686315, -88.3608215, "801 N Briarcliff Dr", "54915", 1, 0, 1, 5, "Restrooms"),
  ("Green Meadows Park", 44.2321668, -88.3898452, "65 Pheasant Ct", "54915", 1, 0, 1, 10, "Court updated in 2022. Restrooms"),
  ("Highview Park", 44.3055018, -88.4057121, "110 E Wayfarer Ln", "54913", 1, 0, 1, 11, "Restrooms"),
]
parks = []
for name, lat, lon, address, z, courts, lit, lines, n, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": P % n, "note": note}
    if lit: r["lights"] = True
    if lines: r["pickleball"] = lines
    parks.append(r)

city = {"city": "Appleton", "state": "WI", "gov": "the City of Appleton", "checked": "2026-12-31", "parks_word": "parks",
  "words": {"title": "Public tennis courts in Appleton, Wisconsin: map, lights and pickleball lines",
    "desc": "{courts} public tennis courts at {parks} parks in Appleton, Wisconsin: which have lights, which share pickleball lines, what renting one costs and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Appleton, Wisconsin. Five of them have lights: all four at Erb Park and the one at Linwood Park.",
    "sub": "The seven courts at Erb Park and Pierce Park have tennis lines only. The other eight have pickleball lines too.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Fox Cities Racquet Club is in Appleton. If you aren't a member you can play there up to three times a year. The Oshkosh YMCA's tennis center is about 14 miles southwest and rents courts to non-members."},
  "indoor_miles": 16, "indoor_pages": [["Wisconsin", "/indoor-tennis/wisconsin/"]],
  "book": {"url": RENT, "text": "How to rent a court", "phone": "920-832-5905"},
  "rules": [
    ["Renting a court", "You can rent a court up to 12 months ahead, by email or in person at 1819 Witzke Blvd. The city's 2023 price list says $10 an hour for each court, or $5 for non-profit groups. For questions call 920-832-5905."],
    ["Walking on", "We didn't find a fee for playing on a court nobody has rented."],
    ["Hours", "City parks are open every day from 5 a.m. to 11 p.m. Park restrooms are open from May 1 to October 1. We didn't find out when the court lights go off."],
    ["Tennis and pickleball only", "The city doesn't allow anything else on its tennis courts, such as skateboarding, biking or soccer."],
    ["Just for pickleball", "Telulah Park has eight pickleball courts and Lundgaard Park has two with lights. Neither park has tennis."],
    ["Plamann Park", "The old tennis courts at this county park are gone. A new court was built there in 2026, but the county only calls it pickleball and basketball, so we haven't counted it."],
    ["School and college courts", "We found nothing official about public play on the courts at Appleton's high schools or Lawrence University, so they aren't on this page."],
    ["Members only", "The Valley Tennis Center at the Ogden YMCA in Neenah has indoor courts too, but you need its tennis membership or add-on to use them."]],
  "sources": [["how to rent a court", RENT], ["rental rules, court list and prices (PDF, 2023)", POLICY], ["park hours and rules (PDF)", RULES], ["Erb Park", P % 9], ["Linwood Park", P % 16], ["Outagamie County: Plamann Park news, June 2026", COUNTY]],
  "source_from": "the City of Appleton and Outagamie County",
  "source_note": "We also counted every court on aerial photos from November 2025.",
  "sources_differ": ["Colony Oaks Park: the city doesn't mention pickleball lines; the November 2025 photo shows them.",
    "Plamann Park: the building plans for the new court ask for tennis lines and a tennis net; the county's news only mentions pickleball and basketball."],
  "labels": [["College Ave", 44.2618, -88.4060], ["Wisconsin Ave", 44.2730, -88.3850], ["Northland Ave", 44.2873, -88.3804], ["Calumet St", 44.2441, -88.3800], ["Edgewood Dr", 44.3163, -88.3700]],
  "parks": parks, "schools": [],
  "left_off": {"Plamann Park": "County park inside the city; old courts gone, the new court isn't called a tennis court by the county",
    "Appleton North, East and West high schools, Fox Valley Lutheran, Xavier": "No word on public use",
    "Lawrence University": "6 courts, the college teams' home; no word on public use",
    "Telulah Park and Lundgaard Park": "Pickleball only"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (15, 8, 5, 8), got
(HERE / "wi-appleton.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
