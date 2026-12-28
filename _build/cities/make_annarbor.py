"""Ann Arbor public courts -> _build/cities/mi-ann-arbor.json, which build_city_pages.py reads.
Parks, addresses, hours and rules: the City of Ann Arbor's tennis page, pickleball page, park rentals page and its page for each park. All read Dec 28, 2026.
Courts, nets and pickleball lines were looked at by eye on aerial photos from April 7, 2026. Pins are ours.
Run: python3 -I _build/cities/make_annarbor.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
CITY = "https://www.a2gov.org/"
TENNIS = CITY + "parks-and-recreation/activities/tennis/"
PARK = CITY + "parks-and-recreation/parks-and-places/"
TWO, ONE, CALL = "Parks with two or three courts", "Parks with one court", "Call before you go"

# group: name, page, lat, lon, address, courts, courts with pickleball lines, note
ROWS = {
  TWO: [
    ("Buhr Park", "buhr-park/", 42.24587, -83.71164, "2751 Packard Rd", 3, 0, "The city's list says two courts, but we counted three in April 2026"),
    ("Burns Park", "burns-park/", 42.26528, -83.72749, "1300 Baldwin Ave", 3, 0, "Two pickleball courts are beside the tennis courts"),
    ("West Park", "west-park/", 42.28247, -83.75521, "215 Chapin St", 3, 0, "Five parking spaces are next to the courts, off Huron Street"),
    ("Clinton Park", "clinton-park/", 42.24039, -83.72031, "3300 Stone School Rd", 2, 0, None),
    ("Sugarbush Park", "sugarbush-park/", 42.31481, -83.69763, "3050 Green Rd", 2, 0, "Reach the courts from Rumsey or Yellowstone, where there is street parking"),
    ("Windemere Park", "windemere-park/", 42.29034, -83.68673, "3725 Windemere Dr", 2, 0, None),
    ("Woodbury Park", "woodbury-park/", 42.25686, -83.73076, "1400 Astor Ave", 2, 0, None),
  ],
  ONE: [
    ("Allmendinger Park", "allmendinger-park/", 42.26798, -83.75499, "655 Pauline Blvd", 1, 1, None),
    ("Cranbrook Park", "cranbrook-park/", 42.24921, -83.75367, "2700 S Main St", 1, 0, "The surface looked worn in April 2026"),
    ("Hunt Park", "hunt-park/", 42.29101, -83.7515, "1035 Daniel St", 1, 1, None),
    ("Leslie Park", "leslie-park/", 42.30969, -83.72608, "2900 Leslie Park Cir", 1, 0, "The city's tennis list says two courts, but its page for the park says one, and we counted one. Six pickleball courts are at the park too"),
    ("Northside Park", "northside-park-and-community-center/", 42.29837, -83.7348, "809 Taylor St", 1, 0, None),
    ("Sylvan Park", "sylvan-park/", 42.25211, -83.68671, "3670 Margaret Dr", 1, 1, None),
  ],
  CALL: [
    ("Veterans Memorial Park", "veterans-memorial-park/", 42.28202, -83.77677, "2150 Jackson Ave", 3, 1, "A tornado damaged this park on April 15, 2026. We couldn't confirm that the tennis courts are open again, so call 734-794-6230 first"),
  ],
}
parks = []
for group, rows in ROWS.items():
    for name, page, lat, lon, address, courts, pickle, note in rows:
        r = {"name": name, "area": group, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": 0,
             "reserve": 0, "walkon": 0 if group == CALL else courts, "url": PARK + page}
        if pickle: r["pickleball"] = pickle
        if note: r["note"] = note
        parks.append(r)

city = {
  "city": "Ann Arbor", "state": "MI", "gov": "City of Ann Arbor", "checked": "2026-12-28",
  "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "Ann Arbor" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Ann Arbor, Michigan: map and park list",
    "desc": "{courts} public tennis courts at {parks} city parks in Ann Arbor, Michigan: where they are, which to call about first, and which are being rebuilt. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks. Call first about the three at Veterans Memorial Park, which a tornado damaged in April 2026.",
    "sub": "You can't reserve one: the city says its parks office doesn't reserve game courts. We found no fee on the city's website.",
    "indoor_head": "Indoor clubs nearby",
    "indoor": "Anyone can book a court at Huron Valley Tennis Club. The other two take non-members only for lessons and programs, or for one league.",
  },
  "book": {"url": TENNIS, "text": "City's list of tennis parks", "phone": "734-794-6230"},
  "rules": [
    ["Getting a court", "Just show up, except at Veterans Memorial Park, where you should call first. The city says it doesn't reserve game courts. Its tennis page doesn't mention a fee. Parks and Recreation is at 734-794-6230."],
    ["Veterans Memorial Park", "A tornado hit the park on April 15, 2026. In June the city said some areas were still closed for repairs. We found nothing that says the tennis courts have reopened."],
    ["Being rebuilt", "South Maple Park's two courts aren't in our count. The city is moving the tennis courts to the south end of the park and adding four pickleball courts. It expected to open them in fall 2026, but a satellite picture from December 12 still showed no painted courts there."],
    ["Hours", "The city's parks with courts are open from 6 a.m. to midnight. Sylvan Park closes at 10 p.m."],
    ["Lights", "The city's pages don't say which tennis courts have lights. In April 2026, before the tornado, tall light poles stood beside the courts at Veterans Memorial Park."],
    ["Nets", "Every court we counted had a net up on aerial photos from April 7, 2026, eight days before the tornado."],
    ["Lessons", "The city doesn't allow private tennis lessons on its courts."],
    ["No tennis court", "The city's list also names Arbor Oaks Park. Its page for that park names only a basketball court, and that's all we saw there."],
  ],
  "sources": [
    ["City of Ann Arbor: tennis", TENNIS],
    ["City of Ann Arbor: pickleball", CITY + "parks-and-recreation/activities/pickleball/"],
    ["City of Ann Arbor: park rentals", CITY + "parks-and-recreation/park-rentals/"],
    ["City of Ann Arbor: June 2026 news on Veterans Memorial Park", CITY + "news/posts/ann-arbor-prepares-to-announce-veterans-memorial-park-pool-reopening-and-bicentennial-park-splash-pad-grand-opening/"],
    ["City of Ann Arbor: South Maple Park improvements", "https://engage.a2gov.org/south-maple-park-improvements"],
  ],
  "source_note": "Hours and addresses come from the city's page for each park. We counted the courts and nets on aerial photos from April 7, 2026. Contains modified Copernicus Sentinel data 2026.",
  "labels": [["Downtown", 42.28045, -83.7486], ["North Campus", 42.29039, -83.7163], ["Nichols Arboretum", 42.27908, -83.72238], ["Briarwood Mall", 42.24037, -83.74669]],
  "parks": parks, "schools": [],
  "left_off": {
    "South Maple Park": "Being rebuilt; no painted courts on the satellite picture from December 12, 2026",
    "Arbor Oaks Park": "Basketball court only, on the city's page for the park and on the April 2026 photo",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks))
assert tot == (26, 14), tot
(HERE / "mi-ann-arbor.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("mi-ann-arbor.json", tot)
