"""Baltimore public courts -> _build/cities/md-baltimore.json, which build_city_pages.py reads.
Which parks have tennis, addresses and court numbers: Baltimore City Recreation and Parks' own court and park map layers (courts last edited December 22, 2025), its pages, fee sheet and booking site.
Courts were counted, and nets and light poles looked for, by eye on the State of Maryland's 2025 aerial photos. Pins come from the city's court shapes. All read Dec 27, 2026.
School courts, college courts and private clubs are left out.
Run: python3 -I _build/cities/make_baltimore.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
B = "https://www.baltimorecity.gov/"
PARK = B + "bcrp/our-work/parks-trails/"
RULES = B + "bcrp/baltimore-city-parks-and-trails"
PERMIT = B + "bcrp/permit-requests"
FAQ = B + "bcrp/permit-faq"
CENTERS = B + "bcrp/baltimore-city-recreation-centers/north-recreation-centers"
FEES = "https://s3.amazonaws.com/baltimorecity.gov.if-us-east-1/s3fs-public/2026-07/special_event_general_park_permit_fees.pdf"
BOOK = "https://secure.rec1.com/MD/baltimore-md/catalog/index?filter=dGFiJTVCMTM0ODYlNUQ9MSZzZWFyY2g9JnRhZ3MlNUI1ODMzJTVEPTEmcmVudGFsJTVCZnJvbSU1RD0mcmVudGFsJTVCdG8lNUQ9"
FINDER = "https://baltimore.maps.arcgis.com/apps/webappviewer/index.html?id=90ddc7e4e3254fbca4c40cf27ca340c9"

# name, lat, lon, address, courts, courts with lights, pickleball lines on, note, city page
ROWS = [
  ("Burdick Park", 39.356114, -76.543548, "6300 Walther Ave", 1, 0, 0, "The city's list has 1 tennis court and 2 pickleball courts here. The 2025 photos still showed 2 worn tennis courts", None),
  ("Caroline & Hoffman Park", 39.30619, -76.598478, "1351 N Eden St", 2, 0, 2, None, None),
  ("Chinquapin Run Park", 39.366636, -76.599226, "6000 Chinquapin Pkwy", 1, 0, 0, None, PARK + "chinquapin"),
  ("Clifton Park", 39.321428, -76.585416, "2801 Harford Rd", 11, 11, 5, "Hard courts, though the city's page still says clay", PARK + "clifton-park"),
  ("Druid Hill Park (by Druid Lake)", 39.31997, -76.63363, "900 Druid Park Lake Dr", 10, 10, 0, "One long row beside Lake Drive", PARK + "druid-hill"),
  ("Druid Hill Park (Shop Road)", 39.3222, -76.6391, None, 6, 1, 0, "About a third of a mile west of the lake courts. The court with the grandstand is the one with light poles. 2 separate pickleball courts", PARK + "druid-hill"),
  ("Edgewood/Lyndhurst Park", 39.29684, -76.678096, "835 Allendale St", 2, 0, 0, None, None),
  ("Gwynns Falls/Leakin Park (Eagle Drive)", 39.308055, -76.700433, "4921 Windsor Mill Rd", 4, 0, 2, None, None),
  ("Gwynns Falls/Leakin Park (North Avenue)", 39.307822, -76.67532, None, 4, 0, 0, "South side of W North Ave, near Walbrook High School", None),
  ("Herring Run Recreation Center", 39.32143, -76.545514, "5001 Sinclair Ln", 5, 0, 0, "Only 1 of the 5 courts had a net on the 2025 photos, and 2 are cracked", None),
  ("Irvin Luckman Park", 39.359607, -76.679603, "2809 Glen Ave", 2, 0, 0, None, None),
  ("Jack Paulsen Park", 39.34133, -76.674054, "4700 Reisterstown Rd", 2, 0, 0, "Also called Lucille Park. Worn courts. The south one had no net on the 2025 photos", None),
  ("Keyes Park", 39.36868, -76.537714, "3401 Taylor Ave", 2, 0, 0, None, None),
  ("Latrobe Park", 39.267722, -76.591811, "1529 E Fort Ave", 3, 3, 1, None, None),
  ("Patterson Park", 39.290754, -76.576383, "200 S Linwood Ave", 5, 0, 2, "Courts 1 to 5. The city lists 3 more, but marks courts 6 and 8 out of service, and 7 and 8 had no nets on the 2025 photos", B + "patterson-park"),
  ("Robert C. Marshall Park", 39.300677, -76.629288, "1201 Pennsylvania Ave", 2, 0, 0, None, None),
  ("Solo Gibbs Park", 39.27909, -76.618576, "1044 Leadenhall St", 1, 0, 1, None, None),
]
parks = []
for name, lat, lon, address, courts, lit, pb, note, url in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
    if pb: r["pickleball"] = pb
    if note: r["note"] = note
    if url: r["url"] = url
    parks.append(r)

city = {"city": "Baltimore", "state": "MD", "gov": "City of Baltimore", "checked": "2026-12-27", "parks_word": "places", "indoor_miles": 17,
  "words": {"title": "Public tennis courts in Baltimore, MD: map and lights",
    "desc": "{courts} public tennis courts at {parks} places in Baltimore, Maryland: where they are, which have lights, how to rent one, and indoor courts nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places.",
    "sub": "The biggest are Druid Hill Park, with 16 courts in two spots, and Clifton Park, with 11 lighted courts. The city's fee sheet says $15 an hour to rent a court.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights",
    "indoor": "The closest indoor courts we know of that non-members can play on. Four rent courts by the hour and add a guest fee. Orchard, in Towson, has lessons and clinics.", "indoor_head": "Indoor clubs nearby"},
  "book": {"url": BOOK, "text": "Ask to rent a court", "phone": "410-396-7070", "more": [["The city's 2026 fee sheet (PDF)", FEES], ["Permits office", PERMIT]]},
  "rules": [
    ["Renting a court", "You need an account on the city's booking site. It lists tennis courts at Clifton, Druid Hill, Gwynns Falls/Leakin, Latrobe and Patterson parks. Ask 14 to 180 days ahead. Fees are due 21 days before your date, so ask earlier than that if you can. Staff review each request, and the city asks for ID and liability insurance."],
    ["Price", "The city's 2026 fee sheet says $15 an hour, or $25 for tournaments, plus a $10 application fee. It also lists a $30 an hour lighting fee after sunset. The booking site showed $7 an hour at the two parks we opened on December 27, so check the total before you pay."],
    ["Playing without a rental", "The city says its parks are open to the public and that permit holders have priority. We didn't find a page that says how drop-in tennis works or what it costs, if anything."],
    ["Hours", "The city says parks are closed from sunset to sunrise, except for permitted activities and lighted courts and fields."],
    ["Lights", "We saw light poles on air photos at Clifton, Latrobe and Druid Hill. We don't know how late the lights stay on, or whether every light works."],
    ["Listed, but no court to play on", "The booking site also lists courts at Betty Hyatt, Bocek, Joseph E. Lee and Reedbird parks. We saw no usable tennis court at any of them on the 2025 air photos."]],
  "sources": [["The city's map of its parks and courts", FINDER], ["its park rules", RULES], ["its fee sheet", FEES], ["its booking site", BOOK], ["its permit questions page", FAQ], ["its recreation center list", CENTERS]],
  "source_note": "We counted the courts on the State of Maryland's aerial photos from 2025, so a court changed since then may differ.",
  "sources_differ": ["The city's homepage says 59 tennis courts and 16 striped for both; its court layer (December 22, 2025) has 79 shapes, some out of service or without tennis. We count 63 at places where a tennis court shows on the 2025 photos",
    "Price: the fee sheet of July 6, 2026 says $15 an hour (non-tournament); the booking site showed $7 an hour at Betty Hyatt and Bocek for December 27, 2026",
    "Patterson Park: the city's page says 10 courts, its court layer 8 (two not in service, two also marked futsal or volleyball); we count courts 1 to 5",
    "Burdick Park: the court layer has 1 tennis and 2 pickleball courts; the 2025 photo shows 2 worn tennis courts",
    "Clifton Park: the city's page says clay; the photos show hard courts"],
  "labels": [["Hampden", 39.3309401, -76.6349686], ["Mount Washington", 39.3611178, -76.6632385], ["Downtown", 39.2911657, -76.6140149], ["Cherry Hill", 39.2490751, -76.6270197], ["Curtis Bay", 39.2252188, -76.5900312]],
  "parks": parks, "schools": [],
  "left_off": {"Betty Hyatt Park": "on the booking site, but the pad is worn and set up for futsal on the 2025 photos",
    "Bocek Park": "broken slab with no net; the city marks it out of service",
    "Farring Baybrook Park": "faded court with no net; the city marks it out of service",
    "Joseph E. Lee Park": "on the booking site, but only ball fields show on the 2025 photos",
    "Reedbird Park": "on the booking site, but no tennis court shows on the 2025 photos",
    "Hilton Park": "a building site on the 2025 photos",
    "North Harford Park": "the old courts are two basketball courts now",
    "Violetville Park": "no usable court on the 2025 photos",
    "Wilbur H. Waters Park": "no usable court on the 2025 photos"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit, sum(r["lit"] for r in parks)) == (63, 17, 4, 25), (courts, len(parks), lit)
(HERE / "md-baltimore.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
