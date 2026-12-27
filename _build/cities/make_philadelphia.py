"""Philadelphia Parks & Recreation courts -> _build/cities/pa-philadelphia.json, which build_city_pages.py reads.
Names come from the city's park finder pages and street addresses from its published list of rec centers and playgrounds (exhibit to executive order 4-22, July 2024).
Permit fees: the city's 2024 athletic fee schedule. Hours: its park regulations of August 2023. Closed centers: the city's own page for each place.
Courts were counted by eye on the newest aerial photos (Nov 15, 2024 to Aug 4, 2025, by place) and checked against the state's sharper winter photos from 2021-2023. Pins are ours. All read Dec 26, 2026.
Run: python3 -I _build/cities/make_philadelphia.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SITE = "https://www.phila.gov"
FINDER = SITE + "/parks-rec-finder/"
PERMIT = SITE + "/services/permits-violations-licenses/apply-for-a-permit/event-permits/events-in-a-city-park-field-or-rec-center/reserve-a-parks-recreation-facility/"
FEES = SITE + "/media/20240213112044/Athletic-Fee-Schedule-2024.pdf"
RULES = SITE + "/media/20240228151106/Parks-and-Recreation-regulations-update-202308.pdf"
ADDR = SITE + "/media/20240702154500/2024.07.02-Updated-Ex-A-for-EO-No-4-22.pdf"
CENTER, WEST, NORTH, NW, NE = "Center City and South", "West and Southwest", "North", "Northwest", "Northeast"
P = "Also lined for pickleball"
WORN, FADED = "Surface looked worn in 2025", "Lines looked faded in 2025"

# name, lat, lon, address, courts, note
ROWS = {CENTER: [
  ("Barry Playground", 39.91609, -75.17847, "2838 S 18th St", 2, None),
  ("FDR Park", 39.90411, -75.17568, "3500 S Broad St", 10, "Open 6 am to 6 pm in winter, to 9 pm from April"),
  ("FDR Park, south courts", 39.89844, -75.18514, "3500 S Broad St", 5, "Farther into the park, by the wetland"),
  ("Hawthorne Cultural Center", 39.9383, -75.16375, "1200 Carpenter St", 1, None),
  ("Markward Playground", 39.94807, -75.1828, "400 S Taney St", 2, "In Schuylkill River Park"),
  ("Seger Recreation Center", 39.94351, -75.15906, "1020 Lombard St", 2, None),
  ("Wharton Square", 39.93538, -75.18376, "1300 S 23rd St", 2, None),
], WEST: [
  ("Chamounix Tennis Courts", 39.99931, -75.20142, "3601 Chamounix Dr", 12, "In West Fairmount Park. A few courts looked cracked in 2025"),
  ("Cobbs Creek Park", 39.95048, -75.2499, "700 Cobbs Creek Pkwy", 3, None),
  ("Eastwick Regional Playground", 39.90477, -75.25058, "7899 Mercury Pl", 2, P),
  ("Garden Court Tennis Courts", 39.95315, -75.21657, "4710 Spruce St", 2, "Free and open to anyone, says the neighborhood group that looks after them"),
  ("J. Finnegan Playground", 39.91417, -75.23202, "6801 Grovers Ave", 5, WORN),
  ("Kingsessing Recreation Center", 39.94247, -75.21835, "4901 Kingsessing Ave", 2, "Reopened in May 2026 after a renovation"),
  ("Lee Cultural Center", 39.96096, -75.21074, "4372 Haverford Ave", 2, None),
  ("Parkside Evans", 39.98397, -75.22638, "5271 Parkside Ave", 9, None),
  ("Rose Recreation Center", 39.97361, -75.2606, "1225 N 75th St", 2, None),
  ("West Mill Creek", 39.9693, -75.22506, "5100 Westminster Ave", 2, None),
], NORTH: [
  ("East Fairmount Park, 33rd Street courts", 39.99076, -75.18808, "N 33rd St", 10, None),
  ("East Poplar Playground", 39.96737, -75.15111, "800 N 8th St", 2, None),
  ("East Poplar Playground, ball field court", 39.96831, -75.1502, "800 N 8th St", 1, "Across the street, by the ball field"),
  ("Hunting Park", 40.01484, -75.14178, "1101 W Hunting Park Ave", 6, None),
  ("Morris Estate Cultural Center", 40.05031, -75.14685, "1610 Chelten Ave", 1, None),
  ("Penrose Playground", 39.98592, -75.15154, "1101 W Susquehanna Ave", 2, None),
  ("Reyburn Park", 39.99487, -75.1654, "1950 W Lehigh Ave", 2, WORN),
  ("Sturgis Playground", 40.04951, -75.12419, "6420 N 2nd St", 3, WORN),
], NW: [
  ("Allens Lane Art Center", 40.05153, -75.20275, "651 W Allens Ln", 4, "Open 6 am to 9 pm"),
  ("Awbury Park & Recreation Center", 40.05276, -75.16387, "6101 Ardleigh St", 6, "Open 6 am to 9 pm"),
  ("Fernhill Park", 40.02066, -75.16868, "4600 Morris St", 3, None),
  ("Finley Playground", 40.06424, -75.16965, "1006 E Hortter St", 4, None),
  ("Houston Playground", 40.06993, -75.23182, "994 Sequoia Rd", 2, None),
  ("McDevitt Recreation Center", 40.00899, -75.18701, "3580 Scotts Ln", 2, WORN),
  ("Pleasant Playground", 40.0571, -75.18277, "305 Slocum St", 4, None),
  ("Water Tower Recreation Center", 40.07485, -75.2003, "267 E Hartwell Ln", 4, "6 separate pickleball courts"),
], NE: [
  ("Bridesburg Recreation Center", 39.99947, -75.06861, "4625 Richmond St", 2, FADED),
  ("Disston Park", 40.01882, -75.0487, "6447 Keystone St", 3, FADED),
  ("Fox Chase Recreation Center", 40.07431, -75.08147, "7901 Ridgeway St", 3, "Separate pickleball courts"),
  ("Hayes Playground", 40.09148, -75.02154, "9949 President St", 2, None),
  ("Jardel Memorial Field", 40.05676, -75.07685, "1400 Cottman Ave", 4, P),
  ("Junod Playground", 40.10355, -74.96964, "12770 Dunks Ferry Rd", 4, "Surface looked cracked in 2025"),
  ("Lackman Playground", 40.1001, -75.03328, "1165 Bartlett St", 2, "One is also lined for pickleball"),
  ("Max Myers Playground", 40.03893, -75.07128, "1805 Hellerman St", 4, "Surface looked very worn in 2025"),
  ("Mitchell Playground", 40.06858, -74.99193, "3694 Chesterfield Rd", 2, None),
  ("Palmer Playground", 40.09502, -74.98899, "2972 Comly Rd", 4, None),
  ("Pelbano Playground", 40.06182, -75.05142, "2138 Solly Ave", 1, None),
  ("Picariello Playground", 40.08001, -74.98874, "10815 Calera Rd", 2, None),
  ("Russo Playground", 40.02903, -75.03378, "7301 Torresdale Ave", 3, None),
  ("Tacony Creek Park", 40.03377, -75.11018, "Garland St", 2, "Open 6 am to 9 pm"),
  ("Torresdale Recreation Center", 40.05926, -74.99797, "9501 Leon St", 3, None),
  ("Wissinoming Park", 40.02516, -75.07, "5801 Frankford Ave", 2, None),
]}
CLOSED = "city's site says closed to the public, Dec 2026"
OFF = {"Cherashore Playground": CLOSED, "Simons Recreation Center": CLOSED, "Vogt Playground": CLOSED, "Waterview Recreation Center": CLOSED,
  "F.J. Myers Recreation Center": CLOSED + " (renovation)", "Olney Recreation Center": CLOSED + " (renovation)", "Lawncrest Recreation Center": CLOSED + " (heating); no courts left on the 2025 photo",
  "Boyle Recreation Center": "2 courts, but the lines can hardly be seen on the 2025 photo", "Fisher Park": "no lines left on the 2025 photo", "Dendy Recreation Center": "no lines left on the 2025 photo",
  "Stenton Park": "no lines left on the 2025 photo", "Weccacoe Playground": "no lines left on the 2025 photo", "Pepper": "one of four courts left on the 2025 photo, the rest repainted",
  "McArdle, Northwood Park and Gorgas Park": "lines almost gone on the 2025 photo", "Ernie Field and the courts on Locust Ave": "owner not found",
  "Schools and colleges": "Penn, Drexel, Saul High School and others: not city park courts"}

parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": 0, "reserve": 0, "walkon": 0}
        if name.startswith(("East Fairmount Park", "Tacony Creek")): del r["address"]     # the city gives no street address for these
        if note == P: r["pickleball"] = courts
        elif note: r["note"] = note
        parks.append(r)

city = {"city": "Philadelphia", "state": "PA", "gov": "the City of Philadelphia", "checked": "2026-12-26", "parks_word": "city parks", "indoor_miles": 13,
  "groups": list(ROWS), "locality": {a: "Philadelphia" for a in ROWS},
  "words": {"title": "Public tennis courts in Philadelphia: map, how to reserve, indoor courts",
    "desc": "{courts} public tennis courts at {parks} city parks, playgrounds and rec centers in Philadelphia, PA: where they are, how to reserve one and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks, playgrounds and rec centers.", "sub": "Groups need a city permit to reserve a court.",
    "indoor": "The closest indoor courts we know of that non-members can play on. Most rent courts by the hour. A few want a membership first or only take you in a class.", "indoor_head": "Indoor tennis centers nearby"},
  "book": {"url": PERMIT, "text": "Reserve a court for a group", "phone": "215-683-3600", "more": [["Permit fees (PDF)", FEES], ["Find a park or rec center", FINDER]]},
  "rules": [
    ["Reserving", "The city says you need a permit to reserve one of its facilities for a group. Its 2024 fee list has a tennis court at $25 for two hours for adult groups."],
    ["Walking on", "The city's pages don't spell out rules for playing without a permit. A group with a permit has the court to itself, so look for a sign or call first."],
    ["Hours", "Rec centers and playgrounds close at 10 pm and most parks at 1 am. A few parks have their own hours, shown in the list."],
    ["Lights", "The city doesn't say which courts have lights, so this page doesn't either."],
    ["Closed now", "The city's site lists Cherashore, F.J. Myers, Olney, Simons, Vogt and Waterview as closed to the public, so their courts aren't counted here."],
    ["Worn courts", "Some city courts are in rough shape. The list says so where the surface or lines looked bad on aerial photos taken between November 2024 and August 2025."]],
  "sources": [["The city's park and rec center finder", FINDER], ["its permit page", PERMIT], ["its 2024 fees", FEES], ["its park rules", RULES], ["its address list", ADDR], ["the Garden Court group's page", "https://www.gardencourtca.org/tennis"]],
  "source_from": "the city and one neighborhood group",
  "source_note": "The city's pages don't say how many courts each park has, so we counted them on aerial photos taken between November 2024 and August 2025.",
  "labels": [["Center City", 39.9526, -75.1652], ["South Philly", 39.9250, -75.1600], ["University City", 39.9510, -75.1960], ["Germantown", 40.0300, -75.1620], ["Chestnut Hill", 40.0760, -75.2080], ["Roxborough", 40.0400, -75.2330], ["Fishtown", 39.9720, -75.1290], ["Fox Chase", 40.0760, -75.0800], ["Far Northeast", 40.1030, -74.9900], ["Airport", 39.8750, -75.2430]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); names = {r["name"].split(",")[0] for r in parks}
assert (courts, len(names), len(parks)) == (164, 47, 49), (courts, len(names), len(parks))
(HERE / "pa-philadelphia.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(names), "parks", len(parks), "rows", courts, "courts", {a: sum(x[4] for x in v) for a, v in ROWS.items()})
