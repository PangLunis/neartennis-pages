"""Springfield, Missouri public courts -> _build/cities/mo-springfield.json, which build_city_pages.py reads.
Places, addresses, hours and prices: the Springfield-Greene County Park Board's tennis, facility and fee pages, and its April 2026 fee list.
Courts were counted by eye on aerial photos from February 7, 2026. Pins are ours. All read Dec 28, 2026.
School courts, private clubs, neighborhood associations and apartment courts are left out.
Run: python3 -I _build/cities/make_springfield.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
B = "https://www.parkboard.org/"
F = B + "Facilities/Facility/Details/"
TENNIS, OUT, FEES, LIST = B + "292/Cooper-Tennis-Complex", B + "545/Outdoor-Tennis-Facilities", B + "293/Membership-Fees", B + "DocumentCenter/View/610"

# name, lat, lon, address, courts, courts with lights, pickleball lines on, note, page, phone
ROWS = [
  ("Cooper Tennis Complex", 37.2197, -93.2487, "2331 E Pythian St", 17, 17, 0, "The count includes the 2,500-seat stadium court. There are 12 indoor courts too. Open 7 a.m. to 10 p.m. Monday to Friday, 8 a.m. to 9 p.m. Saturday and Sunday", TENNIS, "417-837-5800"),
  ("Gillenwaters Tennis Complex", 37.14802, -93.29229, "3635 S Jefferson Ave", 8, 8, 0, "The park board's page says 12 courts. We counted 8 on a February 2026 photo", F + "Gillenwaters-Tennis-Complex-42", None),
  ("Perry Tennis Courts", 37.18859, -93.27738, "S National Ave and E Bennett St", 6, 6, 0, "On the east side of Phelps Grove Park", F + "Perry-Tennis-Courts-119", None),
  ("Doling Park", 37.24627, -93.28875, "301 E Talmage St", 2, 0, 0, "The paint looked faded on a February 2026 photo", F + "Doling-Park-32", None),
  ("Grant Beach Park", 37.2231, -93.30095, "1401 N Grant Ave", 4, 0, 0, "Two pairs of courts", F + "Grant-Beach-Park-44", None),
  ("Jenny Lincoln Park", 37.2004, -93.2915, "300 E Harrison St", 1, 0, 0, "The net was up on a February 2026 photo, but we couldn't make out any lines", F + "Jenny-Lincoln-Park-49", None),
  ("Nichols Park", 37.2171, -93.31662, "1900 W Nichols St", 2, 0, 1, None, F + "Nichols-Park-69", None),
  ("Phelps Grove Park", 37.19099, -93.28382, "950 E Bennett St", 2, 0, 0, "These two are on the west side of the park. The six Perry courts are on the east side", F + "Phelps-Grove-Park-77", None),
  ("Silver Springs Park", 37.22067, -93.27837, "1100 N Hampton Ave", 2, 0, 0, "The surface looked patched on a February 2026 photo", F + "Silver-Springs-Park-87", None),
  ("Smith Park", 37.22536, -93.26752, "1536 E Division St", 2, 0, 0, "We could see cracks on a February 2026 photo", F + "Smith-Park-88", None),
  ("Tom Watkins Park", 37.239, -93.32004, "2100 W High St", 2, 0, 0, None, F + "Tom-Watkins-Park-94", None),
  ("Washington Park", 37.22839, -93.28287, "1600 N Summit Ave", 1, 0, 0, None, F + "Washington-Park-101", None),
  ("Westport Park", 37.20542, -93.34241, "3157 W Mount Vernon St", 2, 0, 2, None, F + "Westport-Park-104", None),
  ("Zagonyi Park", 37.20413, -93.32097, "W Mount Vernon St and S Park Ave", 2, 0, 2, None, F + "Zagonyi-Park-109", None),
]
parks = []
for name, lat, lon, address, courts, lit, pickle, note, page, phone in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
         "reserve": 0, "walkon": 0, "url": page}
    if note:
        r["note"] = note
    if pickle:
        r["pickleball"] = pickle
    if phone:
        r["phone"] = phone
    parks.append(r)

city = {
  "city": "Springfield", "state": "MO", "gov": "Springfield-Greene County Park Board", "checked": "2026-12-28",
  "parks_word": "city parks and centers",
  "words": {
    "title": "Public tennis courts in Springfield, Missouri: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} parks and centers in Springfield, Missouri: where they are, which have lights, and what it costs to play. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks and centers in Springfield, Missouri.",
    "sub": "Three places have lights: Cooper Tennis Complex, Gillenwaters and Perry. Cooper charges people without a pass for its outdoor courts. We found no fee for the other parks.",
    "lit_head": "Courts with lights",
    "day_head": "Courts without confirmed lights",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Cooper Tennis Complex has 12 indoor courts that people without a pass can use for a fee.",
  },
  "book": {
    "url": FEES, "text": "Prices at Cooper Tennis Complex", "phone": "417-837-5800",
    "more": [["The park board's list of outdoor tennis courts", OUT]],
  },
  "rules": [
    ["Outdoor courts at Cooper", "The center's fee page says $8 an hour for a court if you don't have a pass, and free if you do. The park board's April 2026 fee list says $12, plus a $15 guest fee for each person. Ask which one applies when you call."],
    ["Passes at Cooper", "A pass costs $473 for one person, $646 for a family, $394 for a senior and $263 for a young person."],
    ["Neighborhood parks", "We found no fee, no court hours and no way to reserve a court on the park board's pages. Its reservation site lists only pavilions."],
    ["Lights", "The park board says the courts at Cooper, Gillenwaters and Perry are lighted. We saw light poles by some of the other courts on aerial photos, but its pages don't say if they light the tennis courts."],
    ["Lafayette Park", "It has one court that we left out of the count. The park board's plan for the park has a rebuilt tennis and pickleball court, with the work set for 2026 and 2027."],
    ["Courts that are gone", "The park board's pages still list a tennis court at Ewing, Glenwood and Meador parks. On February 2026 photos the courts at Ewing and Glenwood were gone, and Meador has 12 pickleball courts."],
  ],
  "sources": [
    ["outdoor tennis courts", OUT],
    ["Cooper Tennis Complex", TENNIS],
    ["passes and court fees at Cooper", FEES],
    ["fee list from April 2026 (PDF)", LIST],
    ["Lafayette Park plan", B + "855/Lafayette-Park-Master-Plan"],
    ["parks and facilities", B + "Facilities"],
    ["online reservations", "https://anc.apm.activecommunities.com/parkboardspringfieldmo/reservation/landing"],
  ],
  "runs": "The park board",
  "source_from": "the Springfield-Greene County Park Board",
  "source_note": "We counted courts on aerial photos from February 7, 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Gillenwaters: the park board says 12 lighted courts; an older aerial photo and the February 7, 2026 one both show 8.",
    "Cooper's outdoor price: $8 per court per hour on the fee page, which has the current pass prices; $12 (range $10 to $15) plus the guest fee in the fee list marked 'Proposed for FY2026-27', dated April 17, 2026.",
    "Perry Tennis Courts: the facility page's street address is about somewhere else; its text and the tennis page both say National and Bennett, and that is where the six courts are.",
  ],
  "labels": [["Airport", 37.24298, -93.38891], ["Bass Pro Shops", 37.1798, -93.2971]],
  "parks": parks, "schools": [],
  "left_off": {
    "Lafayette Park": "One court on the February 7, 2026 photo; not on the park board's tennis page; to be rebuilt 2026-2027",
    "Ewing Sports Complex": "Court gone on the February 7, 2026 photo",
    "Glenwood Park": "Court removed on the February 7, 2026 photo",
    "Meador Park": "12 pickleball courts, no tennis court",
    "Fassnight Park": "Handball wall courts, no tennis court",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (53, 14, 31), tot
(HERE / "mo-springfield.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("mo-springfield.json", tot)
