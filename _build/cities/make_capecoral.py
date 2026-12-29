"""Cape Coral (Florida) public courts -> _build/cities/fl-cape-coral.json, which build_city_pages.py reads.
Courts, lights, hours and "no charge" at the city's parks: the City of Cape Coral's parks and sports page and each park's own page.
The Courts Cape Coral (city center run by an operator): its own site. Kurt Donaldson Community Park (Lee County) and Sands Park's
two tennis courts: counted on an aerial photo from December 31, 2025. Pins are ours. All read Dec 29, 2026.
School courts, private clubs and condo courts are left out.
Run: python3 -I _build/cities/make_capecoral.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.capecoral.gov/departments/parks_recreation/"
LIST = C + "athletics/park_sports_games.php"
P = C + "parks_facilities/"
TC = "https://playthecourtscapecoral.com/"
BREEZE = "https://www.capecoralbreeze.com/news/local-news/2025/11/21/cape-council-oks-contract-to-put-tennis-courts-at-veterans-park/"

CENTER, LIT, DAY = "The Courts Cape Coral", "Parks with lights", "Daytime courts"
# name, lat, lon, address, courts, courts with lights, tennis courts with pickleball lines, note, page, phone
ROWS = {
  CENTER: [
    ("The Courts Cape Coral", 26.64212, -81.98045, "420 SW 2nd Ave", 12, 12, 0, "A city center with pickleball too. $10 a person per day if you aren't a member. Open Monday to Saturday 7 a.m. to 9 p.m. and Sunday 8 a.m. to 8 p.m. You need to create an account before you play", TC, "239-574-0808"),
  ],
  LIT: [
    ("Kurt Donaldson Community Park", 26.65481, -81.92377, "180 Hunter Blvd", 5, 5, 0, "A Lee County park. We counted the courts and saw light poles on a December 2025 photo. The courts also have lines for 60-foot youth tennis", None, None),
    ("Camelot Park", 26.55281, -82.00981, "1718 SW 52nd Ter", 2, 2, 2, "First come, first served. Open until 9 p.m. every day", P + "camelot_park.php", None),
    ("Jim Jeffers Park", 26.64576, -82.0322, "2817 SW 3rd Ln", 2, 2, 2, "First come, first served. Open until 9 p.m. every day", P + "jim_jeffers_park.php", None),
    ("Joe Stonis Park", 26.64243, -82.04621, "3444 Ceitus Pkwy", 2, 2, 2, "First come, first served. Open until 9 p.m. every day", P + "joe_stonis_park.php", None),
  ],
  DAY: [
    ("Sands Park", 26.56981, -82.02965, "2718 SW 43rd Ter", 2, 0, 0, "Two tennis courts beside four pickleball courts. The city's court list names only the pickleball courts here, but the park's own page says tennis and the December 2025 photo shows both courts with nets", P + "sands_park.php", None),
    ("Burton Memorial Park", 26.65901, -81.94362, "1502 NE 3rd Ter", 1, 0, 0, "One asphalt court without lights. First come, first served", P + "burton_memorial_park.php", None),
  ],
}
parks = []
for area, rows in ROWS.items():
  for name, lat, lon, address, courts, lit, pb, note, page, phone in rows:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "area": area, "note": note}
    if page: r["url"] = page
    if phone: r["phone"] = phone
    if lit: r["lights"] = True
    if pb: r["pickleball"] = pb
    parks.append(r)

city = {
  "city": "Cape Coral", "state": "FL", "gov": "City of Cape Coral", "checked": "2026-12-29", "parks_word": "places",
  "groups": list(ROWS), "locality": {g: "Cape Coral" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Cape Coral, Florida: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} places in Cape Coral, Florida: where they are, which have lights, and what it costs to play at The Courts. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Cape Coral, Florida. Five of those places have lights.",
    "sub": "The city says there is no charge to play on its park courts. The Courts Cape Coral charges $10 a person per day if you aren't a member.",
  },
  "book": {
    "url": TC + "memberships/", "text": "The Courts: prices and accounts", "phone": "239-574-0808",
    "more": [["The city's list of park courts", LIST]],
  },
  "rules": [
    ["City park courts", "The city says its tennis courts at Camelot, Jim Jeffers, Joe Stonis and Burton Memorial parks are first come, first served, at no charge. It asks you to keep your time short when others are waiting."],
    ["Hours at the city parks", "Courts without lights are open from sunrise to sunset. The courts with lights at Camelot, Jim Jeffers and Joe Stonis stay open until 9 p.m. every day."],
    ["Shared with pickleball", "The two tennis courts at Camelot, Jim Jeffers and Joe Stonis can also be used as four pickleball courts, so a tennis court may already be taken by pickleball players."],
    ["Playing at The Courts", "Courts there are reserved through the center. If you aren't a member, create a non-member account first. You don't have to buy a membership. The day rate is $10 a person."],
    ["Memberships at The Courts", "For one person: $35 a month, $90 for three months or $250 a year. A couple pays $350 a year and a family $500. A player under 18 pays $100 a year. People who live outside Cape Coral pay $25 more on a yearly membership."],
    ["Open play at The Courts", "Tennis open play is on Monday, Wednesday and Friday from 7 to 9:30 a.m. and on Sunday from 8 to 10 a.m. It costs $10 to $20."],
    ["Early February 2027", "The Courts hosts a professional pickleball tournament from February 1 to 7, 2027. Ask the center whether you can play tennis that week."],
    ["New courts at Veterans Park", "In November 2025 the city council approved a contract for tennis courts with lights at Veterans Park, 4140 Coronado Parkway. Satellite pictures from late 2026 show new paving there, but the park's page didn't list tennis yet when we checked, so we haven't counted them."],
    ["The old Yacht Club courts", "The tennis courts at the Yacht Club are gone. Satellite pictures have shown bare ground there since spring 2026."],
  ],
  "sources": [
    ["City of Cape Coral: park sports and games", LIST],
    ["City of Cape Coral: Camelot Park", P + "camelot_park.php"],
    ["City of Cape Coral: Jim Jeffers Park", P + "jim_jeffers_park.php"],
    ["City of Cape Coral: Joe Stonis Park", P + "joe_stonis_park.php"],
    ["City of Cape Coral: Burton Memorial Park", P + "burton_memorial_park.php"],
    ["City of Cape Coral: Sands Park", P + "sands_park.php"],
    ["City of Cape Coral: Veterans Park", P + "veterans_park.php"],
    ["The Courts Cape Coral: memberships and day rate", TC + "memberships/"],
    ["The Courts Cape Coral: about", TC + "about/"],
    ["The Courts Cape Coral: tennis open play", TC + "tennis-open-play/"],
    ["Cape Coral Breeze: Veterans Park, November 2025", BREEZE],
  ],
  "source_from": "these public pages",
  "source_note": "We counted the courts on an aerial photo from December 31, 2025, and looked again on satellite pictures through December 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Sands Park: the city's court list names only four pickleball courts, the park's own page also says tennis, the photo shows two tennis courts",
  ],
  "labels": [
    ["South Cape", 26.5640, -81.9560],
    ["Northwest Cape", 26.7100, -82.0400],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Veterans Park": "Two tennis courts approved in November 2025; not listed as open on the city's page on Dec 29, 2026",
    "Yacht Club Community Park": "Courts gone on satellite pictures since spring 2026",
    "Judd Community Park": "A Lee County park outside the city limits",
    "School courts": "Not on the city's list of public courts",
    "Club and condo courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (26, 7, 23), tot
assert sum(1 for r in parks if r["lit"]) == 5
(HERE / "fl-cape-coral.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("fl-cape-coral.json", tot)
