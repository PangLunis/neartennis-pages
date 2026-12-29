"""Cincinnati public courts -> _build/cities/oh-cincinnati.json, which build_city_pages.py reads.
Places, addresses and court counts: the Cincinnati Recreation Commission's tennis court list; Cincinnati Parks for Sawyer Point.
Prices: the commission's 2026 fees and charges. Lunken's rules: the tennis center's own site.
Lights at Lunken and Pleasant Ridge, pickleball lines and court points: March 2026 aerial photos. All read Dec 29, 2026.
School, university, club and private courts are left out.
Run: python3 -I _build/cities/make_cincinnati.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.cincinnati-oh.gov/"
LIST = C + "crc/find-a-facility/sports-field-or-court/tennis-court/"
FEES = C + "crc/about/fees-and-charges1/"
ATH = C + "crc/programs/athletics/"
RULES = C + "sites/crc/assets/PDFs/2025--Field-Permit-Rules-and-Regulations-updated-(2).docx"
LUNKEN = "https://lindnertenniscenter.com/"
SAWYER = C + "cincyparks/news/sawyer-point-pickleball-tennis-complex-opens-with-a-slam/"
SAWYER_GROUP = "https://www.pbatsp.com/"
WITHROW = "https://cincinnatiopen.com/news/cincinnati-open-and-great-american-insurance-group-refurbish-community-tennis-courts-at-withrow-high-school/"
LISC = "https://www.lisc.org/our-stories/story/the-dicks-sporting-goods-foundation-and-lisc-award-17-million-to-upgrade-under-resourced-community-sporting-spaces-in-20-cities-and-towns/"

LIT, DAY = "Courts with lights", "More city courts"
# name, lat, lon, address, courts, lit, tennis courts with pickleball lines, note, link, phone
ROWS = {
  LIT: [
    ("Lunken Playfield (Lindner Family Tennis Center)", 39.1162039, -84.4108571, "4750 Playfield Ln", 16, 16, 0, "Eight hard courts and eight clay. Without a season pass, each player pays $5 to $15 a visit. Call ahead for a court. Clay is usually open late April to late October", LUNKEN, "513-321-1772"),
    ("Pleasant Ridge Recreation Center", 39.1799192, -84.429301, "5915 Ridge Ave", 5, 5, 5, None, None, None),
    ("Sawyer Point", 39.1025623, -84.4968633, "815 E Pete Rose Way", 3, 3, 0, "Beside 18 pickleball courts, with lines for six more on the tennis courts. The pickleball group that runs the complex says court access is free, 8 a.m. to 10 p.m. daily, March to November", SAWYER_GROUP, None),
  ],
  DAY: [
    ("Avondale Recreation Area", 39.141874, -84.4885481, "870 Blair Ave", 1, 0, 0, "Two pickleball courts beside it", None, None),
    ("Bond Hill Recreation Area", 39.1747836, -84.4701954, "1580 Yarmouth Ave", 3, 0, 3, "Two light poles stand between the courts and the parking lot. We couldn't tell if they light the courts", None, None),
    ("College Hill Recreation Area", 39.1938976, -84.5500341, "5660 Belmont Ave", 2, 0, 0, None, None, None),
    ("East Hyde Park Commons", 39.1409149, -84.4216814, "3357 Erie Ave", 3, 0, 0, None, None, None),
    ("Losantiville Recreation Area", 39.1286035, -84.5007703, "2501 Reading Rd", 7, 0, 3, None, None, None),
    ("Madisonville Recreation Center", 39.1658161, -84.3965007, "5320 Stewart Rd", 2, 0, 2, None, None, None),
    ("Mt. Airy Recreation Area", 39.1985505, -84.5755805, "2639 Kipling Ave", 4, 0, 0, "Repaved and painted around September 2026, satellite pictures show. The grant plan included pickleball lines, so there may be some now", None, None),
    ("Mt. Echo Recreation Area", 39.0955922, -84.56856, "383 Elberon Ave", 6, 0, 6, None, None, None),
    ("Mt. Washington Recreation Center", 39.0854585, -84.3843958, "1715 Beacon St", 2, 0, 0, None, None, None),
    ("North Avondale Recreation Center", 39.1544343, -84.4908992, "617 Clinton Springs Ave", 1, 0, 1, "Two pickleball courts beside it", None, None),
    ("Oakley Recreation Center", 39.14801, -84.42535, "3900 Paxton Ave", 2, 0, 1, "Pickleball courts beside them", None, None),
    ("Oskamp Recreation Area", 39.1349107, -84.6106459, "5652 Glenway Ave", 2, 0, 0, "Two pickleball courts beside them", None, None),
    ("Ryan Sports Complex", 39.1471124, -84.5875381, "2856 Fischer Pl", 5, 0, 5, "The courts are about 0.3 miles east of this address", None, None),
    ("Spring Grove Village Recreation Area", 39.1781242, -84.5143363, "600 Hand Ave", 2, 0, 0, "Worn on a March 2026 aerial photo, with nets up", None, None),
    ("Wayne Recreation Area", 39.1544665, -84.5507841, "3757 Beekman St", 2, 0, 2, None, None, None),
    ("Withrow Recreation Area", 39.1445559, -84.4515052, "2248 Madison Rd", 8, 0, 0, "Six of the eight were resurfaced in 2026", None, None),
  ],
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pb, note, url, phone in rows:
        r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "area": area}
        if pb:
            r["pickleball"] = pb
        if note:
            r["note"] = note
        if url:
            r["url"] = url
        if phone:
            r["phone"] = phone
        if lit:
            r["lights"] = True
        parks.append(r)

city = {
  "city": "Cincinnati", "state": "OH", "gov": "City of Cincinnati", "checked": "2026-12-29",
  "parks_word": "city parks", "indoor_miles": 11,
  "groups": list(ROWS), "locality": {g: "Cincinnati" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Cincinnati, Ohio: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks in Cincinnati, Ohio: which have lights, what a court costs, how to reserve one and indoor clubs nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and recreation areas in Cincinnati, Ohio. Three of those places have lights.",
    "sub": "Lunken Playfield is the big one, with eight hard courts, eight clay courts and prices per player.",
    "indoor_head": "Indoor clubs nearby",
    "indoor": "At these clubs the courts are mostly for members, but each has something for non-members: a trial pass at Western, match play at Eastern Hills, and adult classes at Eastern Hills, Camargo and Queen City.",
  },
  "book": {
    "url": ATH, "text": "City athletics office: court permits", "phone": "513-961-1584",
    "more": [["2026 fees and charges (PDF)", FEES], ["Lunken's tennis center", LUNKEN]],
  },
  "rules": [
    ["Turning up to play", "We found no city rule about playing without a permit. The city's 2025 permit rules say its recreation property is open to the public, and that a permit holder has to show the permit at the court if asked."],
    ["Reserving a court", "The city's athletics office gives out court permits. Its rules say you can ask in person at 617 Clinton Springs Ave, or by fax, email or mail. The 2026 price is $8 an hour per court for adults, and $5 for junior and senior high schools."],
    ["Lunken prices", "Per player in 2026: hard courts $10 for singles or $5 for doubles, clay $15 for singles or $10 for doubles. The city lists that for an hour and a half, and the center's own page gives doubles up to two hours. A season pass, May through October, is $240 for an adult, $140 for a junior and $340 for a family."],
    ["Lunken seasons", "The tennis center says its clay courts usually open in late April and close in late October. The hard courts stay open all year, weather permitting."],
    ["Lights", "The city doesn't list lights court by court. Cincinnati Parks says Sawyer Point has LED lights. At Lunken and Pleasant Ridge we saw court lights on March 2026 aerial photos, so we can't say whether they all work."],
    ["Where the lists differ", "The city's tennis list also names Dunham Recreation Center, without a number of courts, and we saw no tennis court there on a March 2026 photo. LeBlond Recreation Center has an outdoor court for several sports with tennis lines, but it isn't on the city's tennis list."],
  ],
  "sources": [
    ["Cincinnati Recreation Commission: tennis courts", LIST],
    ["Cincinnati Recreation Commission: 2026 fees and charges (PDF)", FEES],
    ["Cincinnati Recreation Commission: field and court permit rules, 2025 (Word file)", RULES],
    ["Lindner Family Tennis Center at Lunken Playfield", LUNKEN],
    ["Cincinnati Parks: Sawyer Point pickleball and tennis complex", SAWYER],
    ["Pickleball at Sawyer Point: court hours", SAWYER_GROUP],
    ["Cincinnati Open: courts resurfaced at Withrow, 2026", WITHROW],
    ["LISC: the 2024 grant for the Mt. Airy courts", LISC],
  ],
  "source_from": "these public pages",
  "source_note": "We compared the counts with aerial photos from March 2026, and with satellite pictures from 2025 and 2026. Contains modified Copernicus Sentinel data 2026.",
  "labels": [
    ["Downtown", 39.1080, -84.5180],
    ["Price Hill", 39.1150, -84.5780],
    ["Hyde Park", 39.1290, -84.4400],
    ["Northside", 39.1640, -84.5370],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Dunham Recreation Center": "On the city's list without a number; no tennis court on a March 2026 photo",
    "LeBlond Recreation Center": "One outdoor court for several sports, not on the city's tennis list",
    "Hollister Recreation Area": "Ruined court, not on the city's list",
    "Coy Park": "Two worn courts without nets, not on the city's list",
    "Lang Recreation Area (Kennedy Heights)": "Closed after a sinkhole; WCPO reported plans for pickleball courts there",
    "School, university, club and private courts": "Not on the city's list",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (76, 19, 24), tot
assert sum(1 for r in parks if r["lit"]) == 3
(HERE / "oh-cincinnati.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(tot)
