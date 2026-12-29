"""Corpus Christi public courts -> _build/cities/tx-corpus-christi.json, which build_city_pages.py reads.
Places, addresses, court counts and lights: the City of Corpus Christi's tennis page, park rules and news. Prices: the fee list in
the city's 2024 lease for its two tennis centers. Booking steps and hours: the two centers' own sites. Counts were compared with
aerial photos from March 2025 to April 2026 and, for Commodore Park, satellite pictures from September to December 2026.
Parker Park: the city's page says three tennis courts, the photo shows two, so we count two. Pins are ours. All read Dec 29, 2026.
School courts, private clubs, apartments and resorts are left out.
Run: python3 -I _build/cities/make_corpuschristi.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.corpuschristitx.gov/"
P = C + "department-directory/parks-and-recreation/parks-and-facilities/"
L = "https://legistar.granicus.com/CorpusChristi/attachments/"
TENNIS, PICKLE, RULES = P + "tennis-centers/", P + "pickleball-courts/", P + "find-a-park/park-rules/"
COMMODORE = C + "news/posts/city-of-corpus-christi-announces-completion-of-major-improvements-at-commodore-park/"
HEBNEWS = C + "news/posts/council-approves-contract-for-heb-park-and-heb-tennis-center-parking-lot-improvements/"
LEASE = L + "e32cf81f-cbe6-4963-a41e-36feb0cd9211.pdf"
MEMO = L + "9c397014-a99e-4176-8d4e-7ddb1d190ba8.docx"
HEB, HEBBOOK = "https://www.hebtenniscentercc.com/", "https://www.hebtenniscentercc.com/court-reserve"
KRUSE, KRUSEBOOK = "https://www.alkrusetenniscenter.com/", "https://www.alkrusetenniscenter.com/general-4"

CENTERS, PARKS = "City tennis centers", "Courts at city parks"
# name, lat, lon, address, courts, courts with lights, walk-on only, note, page, phone, booking page
ROWS = {
  CENTERS: [
    ("H-E-B Tennis Center", 27.7652582, -97.4129993, "1520 Shely St", 22, 22, 0, "Open Monday to Friday 9 a.m. to 10 p.m. and weekends 9 a.m. to 6 p.m. Hours can change with the weather and on holidays. The covered courts here are for pickleball and aren't counted", HEB, "361-826-1710", HEBBOOK),
    ("Al Kruse Tennis Center", 27.7871164, -97.4000698, "502 King St", 7, 7, 0, "One of the seven is a narrow singles court. Open Monday to Friday 9 a.m. to 10 p.m. and weekends 9 a.m. to 6 p.m. Pickleball has its own ten courts here", KRUSE, "361-885-6972", KRUSEBOOK),
  ],
  PARKS: [
    ("Commodore Park", 27.62148, -97.22658, "14202 Commodores Dr", 2, 0, 0, "New courts on North Padre Island, opened in November 2026, with four pickleball courts beside them. The city says the park has evening lighting, but not whether it covers the courts", COMMODORE, None, None),
    ("Parker Park", 27.6633043, -97.2862867, "654 Graham Rd", 2, 2, 2, "The city planned to close the courts for resurfacing from September 28 to October 19, 2026. We found no notice that they're open again, so call 361-826-7529 first", TENNIS, None, None),
    ("St. Andrews Park", 27.6982993, -97.3856974, "5902 St Andrews Dr", 2, 1, 2, "The courts are at the west end of the park, right on St. Andrews Drive. The city says the concrete handball court beside them is often used as a practice wall", TENNIS, None, None),
    ("Pebble Park", 27.7179724, -97.4239403, "5922 Hill Crest Dr", 1, 1, 1, "The court is on the Crest Pebble Drive side of the park. The paint was worn on a photo from February 2026", TENNIS, None, None),
  ],
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, walkon, note, page, phone, book in rows:
        r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": walkon, "area": area, "note": note, "url": page}
        if lit:
            r["lights"] = True
        if phone:
            r["phone"] = phone
        if book:
            r["book"] = book
        parks.append(r)

city = {
  "city": "Corpus Christi", "state": "TX", "gov": "City of Corpus Christi", "checked": "2026-12-29",
  "parks_word": "places",
  "groups": list(ROWS), "locality": {g: "Corpus Christi" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Corpus Christi, Texas: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} places in Corpus Christi, Texas: which have lights, what the two city tennis centers charge and how to book. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Corpus Christi, Texas. Five of those places have lights.",
    "sub": "The city's fee list for its two tennis centers is $3 per player for an hour and a half. You can't reserve the courts at the city parks.",
  },
  "book": {
    "url": TENNIS, "text": "The city's tennis page",
    "more": [["Book at H-E-B Tennis Center", HEBBOOK], ["Book at Al Kruse Tennis Center", KRUSEBOOK], ["City fee list (PDF, last pages)", LEASE]],
  },
  "rules": [
    ["Booking at the tennis centers", "Both centers take bookings online. Make an account, choose \"Non Permit Holder\", which is free, then pick a court and a time. You pay at the center."],
    ["Prices", "The fee list in the city's 2024 lease for the centers is $3 per player for an hour and a half on an outdoor court. An adult annual pass is $300. A raise to $4 was proposed in early 2026, and we found no council vote on it through mid-December. The centers' own sites don't show a court price, so ask when you book."],
    ["City parks", "The city says its open-play courts can't be reserved. City parks are open 6 a.m. to 10 p.m. every day. For questions, call 361-826-7529 (826-PLAY)."],
    ["Pickleball", "The city lists pickleball courts at both tennis centers and at four neighborhood parks: Aquarius, Billish, Parker and St. Andrews. Aquarius and Billish have no tennis court."],
  ],
  "sources": [
    ["City of Corpus Christi: tennis centers and courts", TENNIS],
    ["City of Corpus Christi: pickleball courts", PICKLE],
    ["City of Corpus Christi: park rules and hours", RULES],
    ["City of Corpus Christi: Commodore Park improvements, November 2026", COMMODORE],
    ["City of Corpus Christi: H-E-B Tennis Center parking lot, March 2025", HEBNEWS],
    ["City of Corpus Christi: 2024 tennis center lease with the fee list (PDF)", LEASE],
    ["City of Corpus Christi: council memo on the proposed fees, March 2026 (Word file)", MEMO],
    ["H-E-B Tennis Center: hours", HEB],
    ["Al Kruse Tennis Center: hours", KRUSE],
    ["H-E-B Tennis Center: how to book", HEBBOOK],
    ["Al Kruse Tennis Center: how to book", KRUSEBOOK],
  ],
  "source_from": "the city and its two tennis centers",
  "source_note": "We compared the counts with aerial photos from March 2025 to April 2026, and with satellite pictures through December 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Parker Park: the city's page says three tennis courts with lights. On a photo from March 2025 we see two tennis courts, and pickleball courts where a third would be, so we count two. The courts were due to be resurfaced after that photo.",
    "Commodore Park: the city's November 2026 news says two tennis courts. Its tennis page doesn't list the park yet.",
  ],
  "labels": [
    ["Calallen", 27.8600, -97.6250],
    ["Southside", 27.6700, -97.3650],
    ["Padre Island", 27.6000, -97.2200],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Aquarius Park": "Pickleball only; no tennis court on photos from 2024 and 2025",
    "Billish Park": "Pickleball only; no tennis court on photos from 2024 and 2025",
    "School and college courts": "Not on the city's list of public courts",
    "Club, resort and apartment courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (36, 6, 33), tot
assert sum(1 for r in parks if r["lit"]) == 5
(HERE / "tx-corpus-christi.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("tx-corpus-christi.json", tot)
