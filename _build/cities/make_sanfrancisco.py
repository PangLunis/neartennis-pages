"""San Francisco's own court facts -> _build/cities/ca-san-francisco.json, which build_city_pages.py reads.
The counts, lights and booking come from the city's tennis court directory (recpark.sf.gov/1446), read Dec 26, 2026. The map points come from the city's
open data (data.sfgov.org/d/38b7-6db3, public domain) and the addresses from its facilities list (data.sfgov.org/d/ib5c-xgwu) or the park's own page.
Every count was checked by eye on aerial photos from March and May 2026. The directory gives lights as yes or no for a park, never for a court.
Run: python3 -I _build/cities/make_sanfrancisco.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent; SRC = HERE / "src"
table = json.loads((SRC / "sanfrancisco-table.json").read_text()); pins = {p["name"]: p for p in json.loads((SRC / "sanfrancisco-parks.json").read_text())}

# name in the directory: (name on the page, name in the map data when it differs, address)
P = {"Alamo Square": ("Alamo Square", "", "1081 Fulton St"), "Alice Chalmers": ("Alice Chalmers Playground", "", "670 Brunswick St"), "Alice Marble": ("Alice Marble Tennis Courts", "", "1200 Greenwich St"),
     "Alta Plaza": ("Alta Plaza Park", "", "2501 Jackson St"), "Aptos": ("Aptos Playground", "", "139 Aptos Ave"), "Argonne": ("Argonne Playground", "", "455 18th Ave"), "Balboa": ("Balboa Park", "", "51 Havelock St"),
     "Buena Vista": ("Buena Vista Park", "", "1293 Haight St"), "Cabrillo": ("Cabrillo Playground", "", "851 38th Ave"), "Cayuga": ("Cayuga Playground", "", "301 Naglee Ave"),
     "Coronado": ("Jose Coronado Playground", "", "2498 Folsom St"), "Crocker Amazon": ("Crocker Amazon Playground", "", "799 Moscow St"), "Dolores": ("Dolores Park", "Mission Dolores Park", "646 Dolores St"),
     "Douglass": ("Douglass Playground", "", "1098 Douglass St"), "DuPont": ("DuPont Tennis Courts", "", "336 31st Ave"), "Eureka Valley": ("Eureka Valley Rec Center", "", "100 Collingwood St"),
     "Excelsior": ("Excelsior Playground", "", "579 Madrid St"), "Fulton": ("Fulton Playground", "", "855 27th Ave"), "George Christopher": ("George Christopher Playground", "", "5210 Diamond Heights Blvd"),
     "Glen Canyon": ("Glen Canyon Park", "", "70 Elk St"), "Golden Gate Heights": ("Golden Gate Heights Park", "", "2041 12th Ave"),
     "Goldman Tennis Center": ("Goldman Tennis Center", "Golden Gate Park - Section 7", "Golden Gate Park, Nancy Pelosi Dr and Bowling Green Dr"), "Grattan": ("Grattan Playground", "", "1180 Stanyan St"),
     "Hamilton": ("Hamilton Rec Center", "", "1900 Geary Blvd"), "Hayes Valley": ("Hayes Valley Playground", "", "689 Hayes St"), "Helen Wills": ("Helen Wills Playground", "", "1401 Broadway"),
     "Holly Park": ("Holly Park", "", "Holly Park Circle"), "J. P. Murphy": ("J.P. Murphy Playground", "", "1960 9th Ave"), "Jackson": ("Jackson Playground", "", "1645 17th St"),
     "James Rolph Jr.": ("James Rolph Jr. Playground", "", "1451 Hampshire St"), "Joe DiMaggio": ("Joe DiMaggio Playground", "", "651 Lombard St"), "Junipero Serra": ("Junipero Serra Playground", "", "300 Stonecrest Dr"),
     "Lafayette": ("Lafayette Park", "", "2101 Washington St"), "Laurel Hill": ("Laurel Hill Playground", "", "251 Euclid Ave"), "Margaret S. Hayward": ("Margaret S. Hayward Playground", "Margaret S.Hayward Playground", "1016 Laguna St"),
     "McCoppin Square": ("McCoppin Square", "", "2354 24th Ave"), "McLaren": ("John McLaren Park", "", "Mansell St and John F Shelley Dr"), "Merced Heights": ("Merced Heights Playground", "", "801 Shields St"),
     "Minnie & Lovie Ward": ("Minnie and Lovie Ward Rec Center", "Minnie and Lovie Rec Center", "650 Capitol Ave"), "Miraloma": ("Miraloma Playground", "", "25 Omar Way"), "Mission": ("Mission Playground", "", "3555 19th St"),
     "Mission Creek Park": ("Mission Creek Park", "", "451 Berry St"), "Moscone": ("Moscone Rec Center", "", "1800 Chestnut St"), "Mountain Lake": ("Mountain Lake Park", "", "1 11th Ave"),
     "Noe Valley": ("Noe Valley Courts", "", "780 Douglass St"), "Palega": ("Palega Rec Center", "Palega Playground", "500 Felton St"), "Parkside Square": ("Parkside Square", "", "2680 28th Ave"),
     "Peixotto (15th St)": ("Peixotto Playground", "", "2475 15th St"), "Potrero Hill": ("Potrero Hill Rec Center", "", "801 Arkansas St"), "Presidio Wall": ("Presidio Wall Playground", "", "3550 Pacific Ave"),
     "Richmond": ("Richmond Playground", "", "149 18th Ave"), "Rochambeau": ("Rochambeau Playground", "", "250 25th Ave"), "Rossi": ("Rossi Playground", "Angelo J. Rossi Playground", "600 Arguello Blvd"),
     "Silver Terrace": ("Silver Terrace Playground", "", "1700 Silver Ave"), "South Sunset": ("South Sunset Playground", "", "2601 40th Ave"), "St. Mary's": ("St. Mary's Rec Center", "", "95 Justin Dr"),
     "States Street (Flint St)": ("States Street Playground", "", "122 States St"), "Stern Grove": ("Stern Grove", "Sigmund Stern Recreation Grove", "2899 19th Ave"), "Sunnyside": ("Sunnyside Playground", "", "233 Melrose Ave"),
     "Sunset": ("Sunset Rec Center", "", "2201 Lawton St"), "Upper Noe": ("Upper Noe Rec Center", "", "295 Day St"), "West Portal": ("West Portal Playground", "", "131 Lenox Way"), "West Sunset": ("West Sunset Playground", "", "3223 Ortega St"),
     "Youngblood Coleman": ("Youngblood-Coleman Playground", "", "1398 Hudson Ave")}
# courts with a star in the directory: they open at noon, two days ahead (the others at 8 a.m., seven days ahead)
STAR = {"Alice Marble": 1, "Balboa": 1, "Crocker Amazon": 1, "Dolores": 1, "DuPont": 1, "Fulton": 1, "Hamilton": 1, "J. P. Murphy": 1, "Jackson": 1, "Lafayette": 1, "Minnie & Lovie Ward": 1, "Miraloma": 1, "Moscone": 1,
        "Mountain Lake": 1, "Parkside Square": 1, "Potrero Hill": 1, "Presidio Wall": 1, "Richmond": 1, "Upper Noe": 1, "McLaren": 2}
OFF = {"Louis Sutter Playground": "six pickleball courts and a basketball court on the 2026 photo, no tennis court; not in the city's tennis directory", "Willie \"Woo Woo\" Wong Playground": "the court is too short for tennis (about 18 by 10 m)",
       "Ella Hill Hutch Community Center": "three tennis courts seen from the air, but the city's tennis directory doesn't list them"}
out, differ = [], []
assert set(P) == {t["name"] for t in table} and set(STAR) <= set(P)
for t in table:
    name, pin, address = P[t["name"]]; p = pins[pin or name]; n = t["courts"]; assert t["reservable"] + t["walkup"] == n and bool(t["book"]) == (t["reservable"] > 0), name
    r = {"name": name, "lat": round(p["lat"], 5), "lon": round(p["lon"], 5), "address": address, "courts": n, "lit": n if t["lights"] else 0, "reserve": t["reservable"], "walkon": t["walkup"]}
    s = STAR.get(t["name"])
    if s: assert s <= t["reservable"]; r["note"] = "Opens at noon, 2 days ahead" if n == 1 else f"{'One opens' if s == 1 else 'Two open'} at noon, 2 days ahead"
    if name == "Goldman Tennis Center": r["note"] = "Its own prices and booking, see above"
    if name == "Alice Marble Tennis Courts": r["backboard"] = True     # "a practice wall" on the park's own page
    if t["book"]: r["book"] = t["book"]
    r["url"] = t["page"]
    if p["courts"] != n: differ.append(f"{name}: the directory says {n} courts, the map data {p['courts']}; the 2026 photo shows {n}")
    out.append(r)
walk, res = sum(r["walkon"] for r in out), sum(r["reserve"] for r in out)
city = {"city": "San Francisco", "state": "CA", "checked": "2026-12-26", "parks_word": "city parks",
  "book": {"url": "https://www.rec.us/sfrecpark"}, "price": "$5 an hour", "indoor_miles": 14,
  "words": {"sub": f"{walk} are walk-on. The other {res} take reservations, most for $5 an hour.", "lit_head": "Courts at parks with lights", "day_head": "Courts at parks without lights"},
  "rules": [
    ["Walk on", "First come, first served. If people are waiting, play one set, or rally for 30 minutes, then give up the court. A reserved court is open to anyone when nobody has shown up after 15 minutes."],
    ["Reserve", "$5 an hour for each court. Most courts open at 8 a.m., seven days ahead. The ones marked below open at noon, two days ahead. You can book one court a day and three a week."],
    ["On the day", "Bring your confirmation and an ID with the same name. Be there within 15 minutes or you lose the court. No refunds, but you get a $3 an hour credit if you cancel early enough, and full credit when it rains across the city."],
    ["Goldman Tennis Center", "16 lighted courts in Golden Gate Park, open 7 a.m. to 10 p.m. every day. Residents pay $10 or $12 an hour and everyone else $16 or $20. Book on its own site or call (415) 581-2540."],
    ["Lights", "The city lists lights for a park, not for each court, so one of the courts there may be dark."]],
  "sources": [["San Francisco Recreation and Parks, tennis court directory", "https://recpark.sf.gov/1446/Tennis-Court-Directory"], ["how to book", "https://recpark.sf.gov/1188/How-to-Book-a-Tennis-or-Pickleball-Court"],
              ["walk-up rules", "https://recpark.sf.gov/1887/Walk-Up-Tennis-Court-Rules"], ["booking terms", "https://recpark.sf.gov/1853/Tennis-and-Pickleball-Terms-and-Conditio"],
              ["Goldman Tennis Center", "https://www.lifetimeactivities.com/san-francisco/"], ["DataSF map data", "https://data.sfgov.org/d/38b7-6db3"]],
  "gov": "the City and County of San Francisco",
  "labels": [["Downtown", 37.7900, -122.4010], ["Marina", 37.8045, -122.4370], ["Richmond", 37.7795, -122.4830], ["Sunset", 37.7530, -122.4960], ["Mission", 37.7590, -122.4150], ["Excelsior", 37.7230, -122.4290], ["Bayview", 37.7300, -122.3890]],
  "parks": sorted(out, key=lambda r: r["name"]), "left_off": OFF, "sources_differ": differ}
(HERE / "ca-san-francisco.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
courts = sum(r["courts"] for r in out); assert (len(out), courts, res, walk, sum(r["lit"] > 0 for r in out)) == (64, 139, 86, 53, 24)
print(len(out), "parks", courts, "courts,", res, "to reserve,", walk, "walk-on; parks with lights", sum(r["lit"] > 0 for r in out)); print("\n".join(differ))
