"""Dayton, Ohio public courts -> _build/cities/oh-dayton.json, which build_city_pages.py reads.
Places and counts: the city's 2023 parks plan and its facility pages, corrected with aerial photos from March 24, 2026 (we count what is
there now). Addresses: the city's facility pages, and its 2023 list of park sites for four parks. Prices: the city's rental form.
Pins are ours. All read Dec 30, 2026. School, university, club and private courts are left out.
Run: python3 -I _build/cities/make_dayton.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://www.daytonohio.gov/"
PARK, DOC = G + "Facilities/Facility/Details/", G + "DocumentCenter/View/"
PLAN = DOC + "16014/2023-Dayton-Recreation-5-Year-Strategic-Plan-and-Parks-Needs-Assessment"
RENT, GUIDE, ADA = DOC + "1434/Sports-Facility-Rental-Agreement-Form", DOC + "9513/Winter-2026-Program-Guide", DOC + "13774"
KFC = G + "1312/Kettering-Field-Sports-Complex"
LIGHTS, NORTH, SOUTH = "Courts with lights", "More courts in North Dayton", "East and South Dayton"

# name, lat, lon, address, courts, lit, note, page
ROWS = {
 LIGHTS: [
  ("Jim Nichols Tennis Center", 39.7854619, -84.2019894, "2424 Ridge Ave", 9, 9, "Three hard courts, free and first come, first served, and six clay courts to rent at $20 an hour. The center's listed hours are weekdays 4 to 9 pm, June to October. The hard courts also have pickleball lines", ""),
 ],
 NORTH: [
  ("Princeton Park", 39.7712825, -84.2294729, "1600 Princeton Dr", 2, 0, "By the Northwest Recreation Center. Tennis lines only", ""),
  ("McKinley Park", 39.7657217, -84.1999273, "Forest Ave and Riverview Ave", 2, 0, "Near the Dayton Art Institute. The surface looked worn on the photo, and one court also has pickleball lines. Two more courts here are only for pickleball", ""),
  ("Sandalwood Park", 39.7935863, -84.2185781, "Sandalwood Dr and Kurtz Ave", 2, 0, "Faded, with no nets up on the March 2026 photo. The city rated these courts poor in 2023. Try another park first", PARK + "32"),
  ("Stuart Patterson Park", 39.7809283, -84.168633, "238 Baltimore St", 1, 0, "One court with a net. A second one is marked beside it, without a net on the photo", ""),
 ],
 SOUTH: [
  ("Bomberger Park", 39.757068, -84.1750885, "1306 E Fifth St", 3, 0, "Nets were up on the photo. Lines and goals for another sport cover part of two courts", ""),
  ("Walnut Hills Park", 39.740881, -84.1606684, "2361 Wayne Ave", 2, 0, "Beside three volleyball courts. One tennis court also has pickleball lines", PARK + "33"),
  ("Belmont Park", 39.7322089, -84.1378002, "957 Lynhurst Ave", 2, 0, "Nets were up on the photo. Extra pickleball lines", PARK + "12"),
  ("Burns-Jackson Park", 39.7522953, -84.1811317, "552 Buckeye St", 1, 0, "One court, with its net up on the photo", PARK + "16"),
  ("Jane Newcom Park", 39.716789, -84.156716, "1198 Tudor Rd", 1, 0, "Rebuilt as one tennis court and two fenced pickleball courts. It had net posts but no lines yet on the March 2026 photo", PARK + "24"),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, c, lit, note, url in rows:
        r = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "note": note}
        if url: r["url"] = url
        if lit: r["lights"] = True
        parks.append(r)

city = {
  "city": "Dayton", "state": "OH", "gov": "the City of Dayton", "checked": "2026-12-30",
  "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "Dayton" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Dayton, Ohio: map, lights, clay courts and prices",
    "desc": "{courts} public tennis courts at {parks} city parks in Dayton, Ohio: where they are, which are free, what the clay courts cost, which have lights, and indoor tennis nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Dayton, Ohio. Jim Nichols Tennis Center has nine of them, with lights: three free hard courts and six clay courts to rent. The other parks have one to three each.",
    "sub": "Questions: Jim Nichols Tennis Center, 937-333-3085, or the city's recreation office, 937-333-8400.",
    "indoor_head": "Indoor tennis near Dayton",
    "indoor": "None of these rents a court to just anyone, as far as we could find. Kettering Tennis Center and Quail Run take non-members in their beginner classes, and the Wright-Patterson club is for people with base access.",
  },
  "indoor_miles": 11,
  "indoor_pages": [["Ohio", "/indoor-tennis/ohio/"]],
  "book": {"url": RENT, "text": "Rental form for the clay courts (PDF)", "phone": "937-333-8400",
           "more": [["Winter program guide, 2026-27 (PDF)", GUIDE]]},
  "rules": [
    ["What it costs", "The three hard courts at Jim Nichols are free. We found no fee at the other nine parks. A clay court is $20 an hour, and a ball machine is $8 for half an hour or $12 an hour. The form says prices can change without notice."],
    ["Clay season", "The city's winter guide gives Jim Nichols' hours as weekdays 4 to 9 pm, June to October. Call 937-333-3085 before you go."],
    ["Lights", "Jim Nichols has them, at $15 an hour for each set of three courts. We found nothing from the city about lights at the other parks, so plan on daylight there."],
    ["Being built", "The city's plan for Kettering Field, 502 E Helena St, includes new tennis and pickleball courts. It expected to finish by November 2026, but we found no word that they're open, so they aren't counted here."],
    ["Pickleball", "McKinley Park has two courts just for pickleball, and Jane Newcom Park has two new ones. The recreation centers also have drop-in pickleball indoors, with a pass."],
    ["Where the lists differ", "The city's 2023 plan adds up to 28 courts. It counts two at Highview Hills Park, where we saw broken pavement and no nets in March 2026, and two at Jane Newcom, where there's now one."],
    ["Dogs", "Dogs must be on a leash in all city parks."],
  ],
  "sources": [
    ["City parks plan, 2023 (PDF)", PLAN],
    ["Sports facility rental form (PDF)", RENT],
    ["Winter program guide, 2026-27 (PDF)", GUIDE],
    ["City facilities", G + "Facilities"],
    ["Kettering Field Sports Complex", KFC],
    ["City accessibility plan, 2023 (PDF): park addresses", ADA],
  ],
  "source_from": "the City of Dayton",
  "source_note": "We counted the courts on aerial photos from March 24, 2026.",
  "sources_differ": [
    "City parks plan 2023: 28 courts at 11 parks. Highview Hills (2) is broken up; Jane Newcom has 1 now, not 2.",
    "Claridge Park is a skatepark now; the tennis courts at Nordale Park were taken out.",
  ],
  "labels": [
    ["Downtown", 39.7600, -84.1920],
    ["Old North Dayton", 39.7745, -84.1560],
    ["Belmont", 39.7245, -84.1440],
    ["Westwood", 39.7530, -84.2380],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Highview Hills Park": "Broken pavement and no nets in March 2026; the 2023 plan counts two courts",
    "Kettering Field Sports Complex": "New courts being built; look again in spring 2027",
    "Claridge Park": "Skatepark now",
    "Hickorydale Park": "Broken up, no net",
    "School and university courts": "Nothing official about public play",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (25, 10, 9), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [9, 7, 9]
(HERE / "oh-dayton.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("oh-dayton.json", tot)
