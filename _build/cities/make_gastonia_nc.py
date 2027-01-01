"""Gastonia, North Carolina public courts -> _build/cities/nc-gastonia.json, which build_city_pages.py reads. Three city parks, all with lights.
Sources, read Jan 1, 2027: the city's tennis page (names the three parks, free), its pages for Bradley Center, Ferguson Park, Phillips Center and T. Jeffers Center, its FY2027 adopted fee schedule (court reservations $2 / $3 an hour), and its FY2026 budget book (28 tennis courts in all).
Counts: counted by eye on June and October 2025 aerial photos: 8, 8 and 4. The Ferguson page says four; the photos show two sets of four with nets up, and the county tourism site says eight.
Lights: the city's pages say lighted at all three, and poles stand around all 20 courts in the photos.
Left off: Ashbrook High School (8) and Hunter Huss High School: not on the city's tennis page. T. Jeffers is all pickleball now.
Re-check: the lights-off time, the fee schedule each July, and whether the city fixes the Ferguson count.
Pins are ours (on the courts). Run: python3 -I _build/cities/make_gastonia_nc.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://www.gastonianc.gov/"
TEN = G + "tennis.html"
BRAD = G + "bradley-center-park.html"
FERG = G + "ferguson-park.html"
PHIL = G + "phillips-center-park.html"
FEES = G + "media/attachments/2026/08/19/fy27-adopted-fee-schedule---ada-approved.pdf"

# name, lat, lon, address, zip, courts, lit, pickleball, phone, page, note
ROWS = [
  ("Bradley Center and Park", 35.2813799, -81.1615917, "1200 N Modena St", "28054", 8, 8, 0, None, BRAD, "Two sets of four courts. City league matches are played here from March to October. The park also has a playground and an 18-hole disc golf course"),
  ("Ferguson Park", 35.24045, -81.17815, "1401 Golf Course Dr", "28054", 8, 8, 0, "704-866-6836", FERG, "Two sets of four courts beside the parking lot. The city's page for this park says four, but all eight show in 2025 aerial photos, with nets up. The blue paint had faded on most of them. The park has restrooms and a playground"),
  ("Phillips Center and Park", 35.2319622, -81.2126742, "2031 Echo Ln", "28052", 4, 4, 1, "704-866-6851", PHIL, "Four courts in a row. The park also has a walking track and a playground"),
]
parks = []
for n, la, lo, ad, z, c, lit, pb, ph, page, note in ROWS:
    r = {"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": 0, "url": page, "note": note}
    if pb: r["pickleball"] = pb
    if ph: r["phone"] = ph
    parks.append(r)

city = {"city": "Gastonia", "state": "NC", "gov": "the City of Gastonia", "checked": "2027-01-01", "parks_word": "parks",
  "words": {"title": "Public tennis courts in Gastonia, North Carolina: map and lights",
    "desc": "{courts} free public tennis courts at {parks} city parks in Gastonia, North Carolina: where they are, which have lights, and what it costs to reserve one. Checked {date}.",
    "lead": "{courts} public courts at {parks} city parks in Gastonia, North Carolina. All of them have lights.",
    "sub": "The courts are free to use. You can also pay to reserve one: $2 an hour if you live in the city, $3 if you don't.",
    "lit_head": "Courts with lights", "day_head": "Courts without lights"},
  "book": {"url": TEN, "text": "The city's tennis page", "phone": "704-866-6839",
    "more": [["City fee list, with court reservations (PDF)", FEES]]},
  "rules": [
    ["Free to play", "The city says its tennis courts are open to the public at no charge at Bradley Center, Ferguson Park and Phillips Center."],
    ["Reserving a court", "The city's fee list for 2026-27 has tennis courts at $2 an hour for city residents and $3 for everyone else. We found no online booking, so call the parks office at 704-866-6839 to ask."],
    ["Lights", "All three parks have court lights. We couldn't find what time they go on or off, so call before you plan a night match."],
    ["Park hours", "The parks are open from dawn to dusk every day. The city says lighted facilities run separately from that, when they're scheduled."],
    ["Leagues", "The city hosts men's and women's leagues at Bradley Center from March to October, so some courts there may be busy. The Gastonia Tennis Association runs leagues there too. The city's Bradley Center page links to the group."],
    ["Pickleball", "T. Jeffers Center has 15 outdoor pickleball courts with lights and no tennis courts. At Phillips, one of the four tennis courts has pickleball lines painted on it."],
    ["School courts", "Ashbrook High School has eight courts. They aren't on the city's tennis page, and we couldn't find when the public can use them, so they aren't in our count."]],
  "sources": [["tennis page", TEN], ["2026-27 fee list", FEES], ["Bradley Center", BRAD], ["Ferguson Park", FERG], ["Phillips Center", PHIL]],
  "source_note": "We counted the courts on aerial photos from June and October 2025. At Ferguson Park we counted eight, where the city's page says four.",
  "labels": [["I-85", 35.27837, -81.22488], ["US 321", 35.26191, -81.18708], ["Franklin Blvd", 35.25765, -81.24732], ["Garrison Blvd", 35.25284, -81.15614], ["Union Rd", 35.21248, -81.1655]],
  "parks": parks, "schools": [],
  "left_off": {"Ashbrook High School, 2222 S New Hope Rd": "Eight courts with light poles; a 2005 city plan said the city built them and the public could play, but the city's tennis page doesn't list them now", "Hunter Huss High School": "Same 2005 plan, six courts; not on the city's tennis page", "T. Jeffers Center": "Its tennis courts became 15 pickleball courts in 2023", "Lineberger Park": "On our app's list with one; the October 2025 photo shows a basketball court", "Courts by the golf course near 35.210, -81.150": "A private club"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert got == (20, 3, 20), got
(HERE / "nc-gastonia.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks,", got[2], "lit")
