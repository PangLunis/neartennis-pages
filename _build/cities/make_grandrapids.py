"""Grand Rapids public courts -> _build/cities/mi-grand-rapids.json, which build_city_pages.py reads.
Parks and hours: the City of Grand Rapids' parks finder and its page for each park. All read Dec 28, 2026.
Courts, nets, light poles and pickleball lines were looked at by eye on aerial photos from April 24, 2025. Pins are ours.
Run: python3 -I _build/cities/make_grandrapids.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
CITY = "https://www.grandrapidsmi.gov/"
FINDER = CITY + "parks-and-facilities"
PAGE = FINDER + "/details/?facilityId=TNT-COG-00000345-"

# name, page id, lat, lon, address, courts, lit, courts with pickleball lines, note
ROWS = [
  ("Aberdeen Park", "05302AEF-F877-4BD1-A34D-4E70838FD0ED", 43.00469, -85.6488, "2230 Eastern Ave NE", 6, 1, 0, "Two sets of three courts with light poles between them. The city's page doesn't mention lights"),
  ("Ottawa Hills Park", "FD5D93B5-6D2C-49F2-8AF8-03A9C0794D55", 42.9255, -85.6297, "2060 Oakfield Ave SE", 6, 0, 0, "On the Ottawa Hills High School grounds. The school district restored these courts in 2024"),
  ("Martin Luther King Park", "8259E79F-0EC9-4ABC-B808-4D597DAB7F40", 42.9465, -85.6386, "1200 MLK Jr St SE", 5, 0, 0, "No nets were up in April 2025"),
  ("MacKay-Jaycees Park", "8EF20797-3BC2-40B8-A2CC-0037AB8E7206", 42.91584, -85.634, "2401 Kalamazoo Ave SE", 4, 0, 0, "One court had no net in April 2025"),
  ("Wilcox Park", "496D703F-75CC-414E-84FA-C0554B5E58B3", 42.95975, -85.63124, "1561 Robinson Rd SE", 4, 0, 1, "Three courts together and a fourth just north, which had no net in April 2025"),
  ("Mulick Park", "CDCC5629-FEAA-46F9-B57A-64ED2A0AFDC5", 42.93301, -85.6286, "1632 Sylvan Ave SE", 3, 0, 0, "One court had no net in April 2025"),
  ("Plaster Creek Family Park", "1164A6E0-6945-4ECF-A449-7B401CBE5F90", 42.92212, -85.67445, "2401 Buchanan Ave SW", 3, 0, 0, None),
  ("Richmond Park", "3D255D21-D465-4F3F-9A39-581E6BF37F05", 42.99606, -85.69433, "963 Richmond St NW", 3, 0, 0, None),
  ("Alger Park", "A47C0B5A-14CC-4A6C-91B5-480C604DA018", 42.92101, -85.6448, "921 Alger St SE", 2, 0, 0, "On the Alger Middle School grounds. One court had no net in April 2025"),
  ("Gerald R. Ford Academic Center", "DB66BB9C-646F-4D5F-8041-A78FA464B11F", 42.9478, -85.66075, "851 Madison Ave SE", 2, 0, 0, "A city park that shares its grounds with a school. No nets were up in April 2025"),
  ("Briggs Park", "7ED40454-4CE6-4ACF-8A12-1EE9D13759CB", 42.99772, -85.66004, "350 Knapp St NE", 1, 0, 0, None),
  ("Cherry Park", "52EAE3F9-D04A-4E8F-92EC-AE985A0603BE", 42.95985, -85.65035, "725 Cherry St SE", 1, 0, 1, None),
]
parks = []
for name, pid, lat, lon, address, courts, lit, pickle, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lit else 0,
         "reserve": 0, "walkon": 0, "url": PAGE + pid}
    if pickle: r["pickleball"] = pickle
    if note: r["note"] = note
    parks.append(r)

city = {
  "city": "Grand Rapids", "state": "MI", "gov": "City of Grand Rapids", "checked": "2026-12-28",
  "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in Grand Rapids, Michigan: map, nets and lights",
    "desc": "{courts} public tennis courts at {parks} parks in Grand Rapids, Michigan: where they are, which had nets up, and which park has light poles. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks. Tall light poles stand between the six courts at Aberdeen Park.",
    "sub": "We found no fee and no way to reserve a tennis court on the city's website. For anything else, call Parks and Recreation at 616-456-3696.",
    "lit_head": "Courts with light poles",
    "day_head": "Courts without listed lights",
    "indoor_head": "Indoor clubs nearby",
    "indoor": "Two clubs just outside the city where non-members can play in some way: walk on when a court is free, or join a drop-in class.",
  },
  "indoor_miles": 12,
  "book": {"url": FINDER + "?activities=tennis", "text": "City's list of tennis parks", "phone": "616-456-3696"},
  "rules": [
    ["Getting a court", "The city's website lists these parks for tennis but doesn't say how to reserve a tennis court or what one costs. Parks and Recreation is at 616-456-3696."],
    ["Nets", "On aerial photos from April 24, 2025, 11 of the 40 courts had no net: all five at Martin Luther King Park, both at Gerald R. Ford Academic Center, and one each at Alger, MacKay-Jaycees, Mulick and Wilcox parks. Some may have gone up since."],
    ["Hours", "The city posts hours for four of the parks: 9 a.m. to 9 p.m. at Aberdeen, and 10 a.m. to 9 p.m. at Alger, Cherry and Gerald R. Ford Academic Center."],
    ["Lights", "The city doesn't say which courts have lights. We saw tall light poles between the courts at Aberdeen Park."],
    ["Also open to the public", "Union High School has eight courts, restored in 2024. WGVU News reported that they are open to the public. The city doesn't list them, so they aren't in our count."],
    ["No longer tennis", "The city still lists Belknap, Fuller and Garfield parks for tennis. On the April 2025 photos, Belknap had only pickleball courts, Fuller had plain asphalt with basketball hoops, and the lines and nets at Garfield were gone."],
    ["Summer tennis for kids", "West Michigan Community Tennis ran summer programs in 2026 at Aberdeen Park, Martin Luther King Park, Ottawa Hills and Union High School. It says to watch for summer 2027 registration."],
  ],
  "sources": [
    ["City of Grand Rapids: parks and facilities", FINDER],
    ["Grand Rapids Public Schools: Ottawa Hills courts", "https://grps.org/pub/stories/print/1475"],
    ["WGVU News: Union High School courts", "https://www.wgvunews.org/news/2024-06-24/grps-opens-restored-union-high-school-tennis-courts-to-community"],
    ["West Michigan Community Tennis: youth programs", "https://wmctennis.com/courtconnections/njtl-programs/"],
  ],
  "source_from": "these public pages",
  "source_note": "Hours come from the city's page for each park. We counted the courts, nets and light poles on aerial photos from April 2025.",
  "labels": [["Downtown", 42.96224, -85.67159], ["John Ball Zoo", 42.96371, -85.70467], ["Calvin University", 42.93176, -85.58035]],
  "parks": parks, "schools": [],
  "left_off": {
    "Belknap Park": "Pickleball courts only on the April 2025 photo",
    "Fuller Park": "Plain asphalt with basketball hoops on the April 2025 photo",
    "Garfield Park": "Lines and nets gone on the April 2025 photo; satellite pictures from July and September 2026 show no new paint",
    "Sweet Street Park": "Three courts with nets on the April 2025 photo, but the city's page for the park names only basketball",
    "Union High School": "School courts, not on the city's list; named in the rules",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (40, 12, 6), tot
(HERE / "mi-grand-rapids.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("mi-grand-rapids.json", tot)
