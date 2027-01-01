"""Billings, Montana public courts -> _build/cities/mt-billings.json, which build_city_pages.py reads.
Places: every park on the city's tennis tag page, then all 23 courts our own list had in Billings, each looked at on photos.
Counts: aerial photos from August 2025 (half of South Park's from March 2026), by eye. The city's 2017 master plan counted 25, before some became pickleball courts.
Lights: the city says Central Park has lights, and the photos show light poles there and around Pioneer's three north courts. No poles at the other courts.
Left out: North and Lillis parks. The city still tags them for tennis, but the photos show only pickleball courts.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_billings_mt.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
B = "https://www.billingsparks.org/"
LOC = B + "location/"
TAG = B + "feature/tennis-courts/"
RULES = B + "resources/policies-permits/park-rules-regulations/"
CAMPS = B + "program/adult-pickleball-bootcamps/"
TIE = B + "program/tennis-is-elementary/"
BIGSKY = "https://www.bigskyracquetclub.com/"
RESURF = "https://www.ktvq.com/news/local-news/tennis-courts-in-pioneer-park-in-billings-undergoing-summer-resurfacing"
INDOOR = "https://www.ktvq.com/news/local-news/billings-tennis-association-planning-indoor-facility-at-amend-park"

# name, lat, lon, address, zip, courts, lit, note, page
ROWS = [
  ("Pioneer Park", 45.78755, -108.52360, "3rd St W and Parkhill Dr", "59102", 9, 3, "Six courts rebuilt in 2024, plus three older ones just north of them. Only the north three have lights", "pioneer/"),
  ("Central Park", 45.77128, -108.53898, "8th St W and Central Ave", "59101", 3, 3, "Four pickleball courts right beside them", "central/"),
  ("Castle Rock Park", 45.82570, -108.50130, "W Wicks Ln and Nutter Blvd", "59105", 4, 0, "The largest community park in the Billings Heights", "castle-rock/"),
  ("Rose Park", 45.78590, -108.57129, "21st St W and Ave C", "59102", 4, 0, "All four showed cracks on the August 2025 photo", "rose/"),
  ("South Park", 45.77397, -108.50097, "6th Ave S and S 30th St", "59101", 1, 0, "Shares its pavement with the basketball courts", "south/"),
]
parks = []
for n, la, lo, ad, z, c, lit, note, page in ROWS:
    r = {"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "url": LOC + page}
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Billings", "state": "MT", "gov": "the City of Billings", "checked": "2027-01-01", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Billings, Montana: map, lights, hours",
    "desc": "{courts} tennis courts at {parks} city parks in Billings, Montana: where they are, how many courts each has, which have lights, when parks are open and where to play indoors. Checked {date}.",
    "lead": "{courts} outdoor courts at {parks} city parks in Billings, Montana. Pioneer Park has the most, with nine. Six courts have lights: three at Pioneer and three at Central Park.",
    "sub": "City parks are open from 5 a.m. to 10 p.m. every day."},
  "book": {"url": TAG, "text": "City tennis page", "phone": "406-657-8371", "more": [["Park rules and hours", RULES]]},
  "rules": [
    ["Hours", "City parks are open from 5 a.m. to 10 p.m. every day, according to the city's park rules."],
    ["Lights", "The city says Central Park has lights. At Pioneer Park we saw light poles around the three north courts on the August 2025 photos, but none around the six south courts. We found nothing about how late they stay on, so call 406-657-8371 before you plan a night match."],
    ["Just want to play?", "Courts are first come, first served unless someone has reserved them, according to Central Park's page. The only ones we saw for rent there were the pickleball courts, at $10 an hour."],
    ["Court rules", "The city's rules say the tennis courts are for tennis, not skateboarding or in-line skating. Alcohol in a park needs a permit."],
    ["Pickleball", "Lillis Park has six pickleball courts, and Central and North parks have four each. Some of the tennis courts have pickleball lines too, so you may be sharing."],
    ["Indoor tennis", "Big Sky Pickleball & Tennis Club at 934 Lewis Ave has two indoor tennis courts. Membership is $95 a month for one person, $136 for a couple or $160 for a family. Its site doesn't say whether non-members can play tennis, so call 406-839-2896 first."],
    ["More indoor courts?", "The Billings Tennis Association is raising money for a center at Amend Park, with six indoor and four outdoor courts. There was no building date yet when KTVQ reported on it in February 2026."],
    ["Kids", "The city and USTA Montana run Tennis Is Elementary, an after-school program held in elementary schools around Billings."],
    ["No tennis court there", "The city's site still lists tennis at North and Lillis parks, but the August 2025 photos show only pickleball courts. We don't count them."],
    ["School and college courts", "West High has six courts, and Skyview High and Montana State University Billings have four each. We found nothing official about public play on them, so they aren't counted here."]],
  "sources": [["City of Billings: parks with tennis courts", TAG], ["City of Billings: park rules and hours", RULES], ["City of Billings: pickleball boot camps (lights at Central Park)", CAMPS],
    ["City of Billings: Tennis Is Elementary", TIE], ["Big Sky Pickleball & Tennis Club", BIGSKY], ["KTVQ: new courts at Pioneer Park, June 2024", RESURF], ["KTVQ: indoor tennis plan for Amend Park, February 2026", INDOOR]],
  "source_from": "these public pages",
  "source_note": "We also counted every court on aerial photos taken between August 2025 and March 2026.",
  "labels": [["Rimrock Rd", 45.7987, -108.5679], ["Grand Ave", 45.7841, -108.6001], ["Central Ave", 45.7697, -108.5853], ["King Ave W", 45.7551, -108.6005], ["Main St", 45.8066, -108.4747], ["Shiloh Rd", 45.7901, -108.6176]],
  "parks": parks, "schools": [],
  "left_off": {"North Park and Lillis Park": "Tagged for tennis on the city's site; the August 2025 photos show only pickleball courts (four and six)",
    "West High School (6), Skyview High School (4), Montana State University Billings (4)": "We found no page that says the public may just walk on",
    "Big Sky Pickleball & Tennis Club, Yellowstone Country Club": "Private clubs"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert got == (21, 5, 6), got
(HERE / "mt-billings.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places,", got[2], "with lights")
