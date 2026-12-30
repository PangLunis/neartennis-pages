"""Alexandria (Virginia) public courts -> _build/cities/va-alexandria.json, which build_city_pages.py reads.

Counts: the city's outdoor ball courts page (page updated July 15, 2026), checked court by court on aerial photos from
February 26 and August 9, 2025, and on Sentinel-2 satellite pictures through November 10, 2026.
Lights are the city's words (Montgomery Park, Potomac Yard Park, Lee Center). Price: the parks department's FY 2027 fee schedule.
Hooff's Run Park is closed for a culvert project, so its court is named but not counted. Pins are ours. All read December 30, 2026.
Run: python3 -I _build/cities/make_alexandria.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
C = "https://www.alexandriava.gov/"
COURTS = C + "parks/outdoor-ball-courts"
LOC = C + "parks/location/"
REC = C + "recreation-centers/"
FEES = C + "sites/default/files/2026-06/RPCAFY2027FeeSchedule.pdf"
BRIDGE = C + "public-works/bridge-inspections-and-maintenance"
HOOFF = C + "news-tes/2026-06-24/hooffs-run-culvert-maintenance-and-park-improvements-phase-ii-work-begins-july"
IMPROVE = C + "parks/project/outdoor-ball-court-improvements"
SIMPSON = C + "parks/project/eugene-simpson-athletic-diamond-fields-renovation-plan"
ACCESS = C + "sites/default/files/2025-05/simpsonparkclosureaccessplan.pdf"
UPDATE24 = C + "sites/default/files/2024-06/multiuse_hard_surface_court_maintenance_update.pdf"
SEPT = C + "sites/default/files/2026-10/PRC_CombinedReport_9.17.26.pdf"
LIT, DAY = "Parks with lights", "Other city courts"
POLES = "Light poles show on a February 2025 photo, but the city's list doesn't mention lights"

# name, lat, lon, address, courts, courts with lights, note, page
ROWS = {
  LIT: [
    ("Montgomery Park", 38.81392, -77.04106, "901 N Royal St", 4, 4, "The city repaired the courts in summer 2026. The park page lists sunrise to sunset as its hours", LOC + "montgomery-park"),
    ("Potomac Yard Park", 38.82461, -77.04742, "2501 Potomac Ave", 2, 2, "Courts stay lit and open until 10 p.m. Also lined for four pickleball courts", LOC + "potomac-yard-park"),
    ("Lee Center", 38.79676, -77.05295, "1108 Jefferson St", 2, 2, "The city put in new LED lights in 2023. Also lined for four pickleball courts", REC + "lee-center"),
  ],
  DAY: [
    ("Chinquapin Park", 38.82255, -77.08275, "3210 King St", 4, 0, "Open dawn to dusk. The city also lists five pickleball courts here", LOC + "chinquapin-park"),
    ("Armistead Boothe Park", 38.80508, -77.12757, "520 Cameron Station Blvd", 2, 0, POLES + ". The city also lists four pickleball courts here", LOC + "armistead-boothe-park"),
    ("Carlyle Dog Park & Tennis Courts", 38.80402, -77.06723, "450 Andrews Ln", 2, 0, "Open 5 a.m. to 10 p.m. as a park. The two courts just east of these aren't on city land", LOC + "carlyle-dog-park-tennis-courts"),
    ("Chambliss Park", 38.83482, -77.12791, "2505 N Chambliss St", 2, 0, "Also lined for four pickleball courts. The city plans a full rebuild of the courts in summer 2027", LOC + "chambliss-park"),
    ("Eugene Simpson Stadium Park", 38.82252, -77.05254, "426 E Monroe Ave", 2, 0, "The ball fields are being rebuilt until summer 2027, and the city's plan keeps these courts open. " + POLES + ". Also lined for four pickleball courts", LOC + "eugene-simpson-stadium-park"),
    ("Fort Ward Museum & Historic Site", 38.83066, -77.10544, "4301 W Braddock Rd", 2, 0, None, COURTS),
    ("William Ramsay Recreation Center", 38.82660, -77.13020, "5650 Sanger Ave", 2, 0, POLES + ". The courts have pickleball and futsal lines too", REC + "william-ramsay-recreation-center"),
    ("Minnie Howard Aquatics Facility", 38.82809, -77.09617, "3795 W Braddock Rd", 1, 0, "Beside one pickleball court. The city says to park in the Minnie Howard Campus lot and walk along the Braddock Rd sidewalk", C + "aquatics/minnie-howard-aquatics-facility"),
    ("Mount Vernon Recreation Center", 38.82961, -77.05984, "2701 Commonwealth Ave", 1, 0, "Repaired in summer 2026. The city lists one pickleball court here too", REC + "mount-vernon-recreation-center"),
    ("Powhatan Park", 38.81723, -77.04887, "1010 Douglas St", 1, 0, "Shared with futsal, so it has both sets of lines", LOC + "powhatan-park"),
  ],
}

parks = []
for area, rows in ROWS.items():
  for name, lat, lon, address, courts, lit, note, page in rows:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0,
         "area": area, "url": page}
    if note: r["note"] = note
    if lit: r["lights"] = True
    parks.append(r)

city = {
  "city": "Alexandria", "state": "VA", "gov": "City of Alexandria", "checked": "2026-12-30", "parks_word": "places",
  "groups": list(ROWS), "locality": {g: "Alexandria" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Alexandria, Virginia: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} places in Alexandria, Virginia: where they are, which have lights, what a reservation costs, and indoor tennis nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Alexandria, Virginia. The city lists lights at three of those places.",
    "sub": "Reserving a tennis court costs $10 an hour for Alexandria residents and $15 for everyone else. You can reserve online up to seven days ahead.",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "None of these are inside Alexandria. Three are in Washington, DC, and two are in Falls Church and Arlington. At the Arlington YMCA you can only play as a member's guest.",
  },
  "indoor_miles": 9, "indoor_pages": [["Virginia", "/indoor-tennis/virginia/"], ["Washington, DC", "/indoor-tennis/washington-dc/"]],
  "book": {"url": COURTS, "text": "Reserve on the city's court page", "phone": "703-746-5402", "more": [["Fee list (PDF)", FEES], ["Court repairs", IMPROVE]]},
  "rules": [
    ["Reserving a court", "Use the \"Reserve a Court\" button on the city's outdoor courts page. For questions, call 703-746-5402. The hourly prices are from the parks department's fee list that took effect July 1, 2026."],
    ["When people are waiting", "Singles players get one hour, doubles players an hour and a half, and anyone practicing alone 20 minutes. The same limits apply to pickleball."],
    ["Hours", "The city says its courts are open from sunrise to sunset unless a sign says otherwise. At Potomac Yard Park the courts stay lit and open until 10 p.m."],
    ["Shared with pickleball", "Several of these courts have lines for both games, as their rows say. The city's court rules allow only tennis and pickleball."],
    ["Closed for now", "The court at Hooff's Run Park, 1 E Oak St, closed in July 2026 while the city works on the culvert there. The city expects to finish in spring 2027, depending on the weather, so we left it out of the count."],
    ["Lessons", "The city can set courts aside for its own classes, camps and tournaments. Only instructors it has authorized can teach on them."],
    ["Where the lists differ", "The city's list shows two tennis courts at Hooff's Run Park. We saw one on aerial photos taken before the work began."],
  ],
  "sources": [
    ["Outdoor ball courts", COURTS],
    ["Sports and court reservations", C + "rpca/sports"],
    ["Parks and recreation fees from July 2026 (PDF)", FEES],
    ["Outdoor court improvements", IMPROVE],
    ["Hooff's Run culvert and park work", HOOFF],
    ["Bridge and culvert maintenance", BRIDGE],
    ["Simpson Park field renovation", SIMPSON],
    ["Simpson Park access plan, May 2025 (PDF)", ACCESS],
    ["Court maintenance update, May 2024 (PDF)", UPDATE24],
    ["Park and Recreation Commission report, September 2026 (PDF)", SEPT],
  ],
  "source_from": "the City of Alexandria",
  "source_note": "Each place's own page is linked in its row. We compared every count with aerial photos from February and August 2025 and looked again on satellite pictures through November 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": ["Hooff's Run Park: city list 2, photos 1", "Carlyle: 4 courts in a row, the city's page and parcel map cover the west 2"],
  "labels": [["Old Town", 38.8060, -77.0465], ["Del Ray", 38.8262, -77.0625], ["Beverley Hills", 38.8389, -77.0723]],
  "parks": parks, "schools": [],
  "left_off": {
    "Hooff's Run Park": "1 court, closed since July 2026 for the culvert project; put back when the city reopens it (expected spring 2027)",
    "Alexandria City High School, George Washington and George Mason schools": "school courts that aren't on the city's list",
    "Cameron Run Regional Park": "pickleball only on the city's list",
    "East pair at Carlyle, Potomac Greens and other condo courts": "private land",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (27, 13, 8), tot
(HERE / "va-alexandria.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("va-alexandria.json", tot)
