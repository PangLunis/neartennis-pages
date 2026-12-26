"""Charlotte's county park courts -> _build/cities/nc-charlotte.json, which build_city_pages.py reads.
Mecklenburg County runs the parks. Which courts can be reserved comes from its court page, addresses from its park layer, the closure note from its reservation page.
Courts were counted by eye on aerial photos, most from March 6, 2026. Pins are ours. All read Dec 26, 2026.
Run: python3 -I _build/cities/make_charlotte.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
COUNTY = "https://parkandrec.mecknc.gov/Activities/tennis-pickleball-volleyball"
BOOK = "https://anc.apm.activecommunities.com/mecklenburgparks/reservation/landing/quick?locale=en-US"
RES, OPEN = "Parks where you can reserve", "First come, first served"

# name, lat, lon, address, courts, courts you can reserve, note
ROWS = {RES: [
  ("Alexander Street Park", 35.22661, -80.82663, "739 E 12th St", 6, 4, None),
  ("Colonel Francis J. Beatty Park", 35.06448, -80.73221, "4330 Weddington Rd", 3, 2, "Courts 1 to 3 are for pickleball, 4 to 6 for tennis"),
  ("Freedom Park, courts 1 to 6", 35.19537, -80.83902, "2435 Cumberland Ave", 6, 6, "You can reserve all 6. Closed for resurfacing when we checked on Dec 26, 2026"),
  ("Freedom Park, courts 7 to 10", 35.19490, -80.84370, "2435 Cumberland Ave", 4, 0, "Next to 6 pickleball courts"),
  ("Hornets Nest Park", 35.31914, -80.87411, "6301 Beatties Ford Rd", 12, 8, None),
  ("Jeff Adams Tennis Center", 35.17247, -80.90494, "1520 W Tyvola Rd", 13, 8, "Walk on at courts 1 to 4 and 13"),
  ("Latta Park", 35.21199, -80.85229, "601 E Park Ave", 6, 4, "Also lined for pickleball"),
  ("Mason Wallace Park", 35.16998, -80.75126, "7301 Monroe Rd", 8, 5, None),
  ("Park Road Park", 35.14725, -80.84867, "6215 Park Rd", 12, 8, None),
  ("Sugaw Creek Park", 35.27293, -80.79537, "943 W Sugar Creek Rd", 6, 4, None),
  ("Tuckaseegee Park", 35.24905, -80.90702, "4820 Tuckaseegee Rd", 6, 4, "Also lined for pickleball"),
  ("Veterans Park", 35.21837, -80.80361, "2136 Central Ave", 6, 4, None),
 ], OPEN: [
  ("Abbott Park", 35.21473, -80.87067, "1300 Spruce St", 2, 0, None),
  ("Carmel Road Park", 35.13389, -80.80779, "2365 Carmel Rd", 2, 0, None),
  ("Collins Park", 35.18093, -80.87160, "4525 Collingwood Dr", 1, 0, "The county plans to close the whole park for storm pipe work, then repair the court in 2027"),
  ("Colonial Park", 35.20614, -80.82387, "219 Providence Rd", 2, 0, None),
  ("E.B. Moore Park", 35.18840, -80.85898, "901 Marsh Rd", 2, 0, None),
  ("Edgehill Park", 35.20265, -80.83162, "812 S Edgehill Rd", 1, 0, None),
  ("Enderly Park", 35.24031, -80.88387, "1501 Enderly Rd", 1, 0, "Next to 2 pickleball courts"),
  ("Five Points Park", 35.24662, -80.86053, "200 French St", 2, 0, None),
  ("Frazier Park", 35.23383, -80.85728, "1201 W 4th St Ext", 2, 0, None),
  ("Huntingtowne Farms Park", 35.12940, -80.86365, "2200 Ramblewood Ln", 1, 0, None),
  ("Independence Park", 35.21663, -80.82473, "1631 Park Dr", 1, 0, None),
  ("L.C. Coleman Park", 35.25771, -80.85899, "1501 McDonald St", 1, 0, "Park rebuilt and reopened in October 2026"),
  ("Marion Diehl Park", 35.16242, -80.85697, "2219 Tyvola Rd", 4, 0, "Courts 1 to 4 are open to everyone. The other 9 here are part of Queens University's tennis center"),
  ("Midwood Park", 35.22961, -80.80364, "2100 Wilhelmina Ave", 1, 0, None),
  ("Sedgefield Park", 35.19859, -80.85717, "600 Elmhurst Rd", 1, 0, None),
  ("Shamrock Park", 35.23445, -80.78354, "2545 Jeff St", 1, 0, None),
  ("Sheffield Park", 35.20599, -80.76880, "1311 Tarrington Ave", 1, 0, None),
  ("Unity Park", 35.25488, -80.75354, "6401 Kelsey Dr", 2, 0, None),
 ]}
OFF = {"Coulwood": "4 courts behind Coulwood Middle School, about 160 m outside the park's edge on the county's map; no court seen in the park itself",
  "Kilborne, Grayson, Mallard Creek": "no tennis court seen", "Prosperity Park, Cameron South, Allyson": "neighborhood associations' own courts",
  "Marion Diehl, courts 5 to 13": "Queens University; the county lists only 1 to 4 as open play", "Huntersville, Cornelius, Davidson, Mint Hill, Matthews": "outside the city"}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, where, n, res, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": where, "courts": n, "lit": 0, "reserve": res, "walkon": n - res}
        if area == OPEN: r["reserve"] = r["walkon"] = 0     # the heading already says it
        if res == n: r["reserve"] = r["walkon"] = 0     # "All by reservation" would be wrong: they're open when nobody has booked
        if note: r["note"] = note
        parks.append(r)
city = {"city": "Charlotte", "state": "NC", "gov": "Mecklenburg County or the City of Charlotte", "checked": "2026-12-26", "parks_word": "county parks", "indoor_miles": 14,
  "groups": list(ROWS), "locality": {a: "Charlotte" for a in ROWS},
  "words": {"title": "Public tennis courts in Charlotte: map, walk-on courts, how to reserve",
    "desc": "{courts} public tennis courts at {parks} parks in Charlotte, NC: where they are, which ones you can reserve and which are first come, first served. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} county parks.", "sub": "Walk on at any of them when a court is free. At 11 parks you can also reserve ahead for a small fee.",
    "indoor": "The closest indoor courts we know of that non-members can play on. You need a day or guest pass.", "indoor_head": "Indoor club nearby"},
  "book": {"url": BOOK, "text": "Reserve a county court", "more": [["County court page", COUNTY], ["Court closures calendar", "https://apm.activecommunities.com/mecklenburgparks/ActiveNet_Calendar?defaultCalendarId=3"]]},
  "rules": [
    ["Walk on", "Every park here has courts you can just walk onto. The ones you can reserve are open for play too, unless someone has booked them."],
    ["Reserve", "Book online from 7 days to 1 hour ahead, for up to two hours a day. The county charges a small fee, but its court page doesn't say how much."],
    ["Not for lessons", "Online reservations are for playing for fun, not for lessons, leagues or tournaments. The county's region offices handle those."],
    ["Lights", "The county's court page doesn't say which courts have lights, so this page doesn't either. Most of its parks are open in daylight only."],
    ["Clay courts", "Charlotte Tennis on Sharon Lakes Rd rents outdoor clay and hard courts to non-members online."]],
  "sources": [["Mecklenburg County's court page", COUNTY], ["its reservation page", BOOK], ["its park map data", "https://www.arcgis.com/home/item.html?id=8007ae9329eb476eb17e8337ac149de7"]],
  "source_from": "the county", "runs": "The county",
  "source_note": "The county doesn't publish how many courts every park has, so we counted them on aerial photos, most from March 2026.",
  "labels": [["Uptown", 35.2271, -80.8431], ["University City", 35.3080, -80.7400], ["Ballantyne", 35.0540, -80.8450], ["SouthPark", 35.1520, -80.8270], ["Steele Creek", 35.1050, -80.9750], ["NoDa", 35.2480, -80.8060], ["Northlake", 35.3500, -80.8550], ["East Charlotte", 35.2080, -80.7300], ["Airport", 35.2140, -80.9470]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); names = {r["name"].split(",")[0] for r in parks}; res = [x for x in ROWS[RES] if x[5]]
assert (courts, len(names), len(parks)) == (116, 29, 30), (courts, len(names), len(parks))
assert len({x[0].split(",")[0] for x in res}) == 11 and sum(x[5] for x in ROWS[RES]) == 57
(HERE / "nc-charlotte.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(names), "parks", len(parks), "rows", courts, "courts", sum(x[5] for x in ROWS[RES]), "to reserve")
