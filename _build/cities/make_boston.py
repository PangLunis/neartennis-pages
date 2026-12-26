"""Boston's own court facts -> _build/cities/ma-boston.json, which build_city_pages.py reads.
City courts and pins come from the city's park features (data.boston.gov/dataset/park-features, public domain, updated Dec 20, 2026), addresses from its park directory, state courts
from the 2023 open space plan. Lights are listed only where the city or the operator names tennis lights: mostly the city's replies in its 311 data (data.boston.gov/dataset/311-service-requests).
All read Dec 26, 2026. Every count was checked by eye on aerial photos from March 18, 2025; courts rebuilt since then follow the city's project pages.
Run: python3 -I _build/cities/make_boston.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://www.boston.gov/departments/parks-and-recreation/"

# name, lat, lon, address, courts, tennis lights, note, city page
CITY = [("Billings Field", 42.28190, -71.15548, "369 LaGrange St, West Roxbury", 3, 0, "Being rebuilt: the city still lists this project as under construction", None),
        ("Boston Common", 42.35378, -71.06608, "Charles St near Boylston St, Downtown", 2, 2, "Lights on until 11 p.m. in season", None),
        ("Bynoe Park", 42.32917, -71.07658, "50 Orchard Park St, Roxbury", 1, 0, None, None),
        ("Byrne Playground", 42.30071, -71.0522, "23 Everett St, Dorchester", 1, 0, None, None),
        ("Carter Playground", 42.33954, -71.08428, "709 Columbus Ave, Roxbury", 5, 5, "Northeastern has three of the five on weekday evenings and Saturday afternoons", None),
        ("Cassidy Playground", 42.33426, -71.15312, "379 Chestnut Hill Ave, Brighton", 2, 0, None, None),
        ("Clifford Playground", 42.32568, -71.06943, "160 Norfolk Ave, Roxbury", 2, 0, "Rebuilt in 2026. The city planned to reopen it in September; we couldn't confirm that it has", P + "project/clifford-playground-improvements"),
        ("Dorchester Park", 42.27674, -71.06321, "2180 Dorchester Ave, Dorchester", 2, 0, None, None),
        ("East Boston Memorial Park", 42.37033, -71.0277, "143 Porter St, East Boston", 2, 2, None, None),
        ("English High School Courts", 42.30848, -71.10742, "20 Williams St, Jamaica Plain", 3, 3, "Four pickleball courts next to them", P + "improvements-english-high-school-courts"),
        ("Fallon Field", 42.28743, -71.13626, "910 South St, Roslindale", 1, 0, None, None),
        ("Franklin Park", 42.30031, -71.09993, "Franklin Park, Jamaica Plain", 5, 0, "All five are new in 2026. New lights are in, but not switched on yet", P + "franklin-park-tennis-expansion"),
        ("George Wright Golf Course", 42.2693, -71.13258, "420 West St, Hyde Park", 2, 0, None, None),
        ("Hunt-Almont Park", 42.27487, -71.09692, "40 Almont St, Mattapan", 3, 0, "Plus two short courts for kids", None),
        ("Iacono Playground", 42.23898, -71.13504, "150 Readville St, Hyde Park", 2, 2, None, None),
        ("Madison Park High School Fields", 42.33179, -71.08602, "55 Malcolm X Blvd, Roxbury", 2, 0, None, None),
        ("Malcolm X Park", 42.32066, -71.08896, "150 Martin Luther King Jr Blvd, Roxbury", 2, 2, None, None),
        ("Marcella Playground", 42.32353, -71.09648, "260 Highland St, Roxbury", 1, 0, "The city says there are no lights here", None),
        ("Moakley Park", 42.32791, -71.05056, "1005 Columbia Rd, South Boston", 3, 0, None, None),
        ("Peter Looney Park", 42.37433, -71.0655, "34 Union St, Charlestown", 1, 0, None, None),
        ("Peters Park", 42.34307, -71.06754, "230 Shawmut Ave, South End", 1, 0, "The park has court lights; the city doesn't say if they cover tennis", None),
        ("Porzio Park", 42.36445, -71.02882, "14 Jeffries St, East Boston", 1, 0, None, None),
        ("Ramsay Park", 42.3348, -71.0803, "1917 Washington St, Roxbury", 1, 0, None, None),
        ("Ringer Park", 42.35084, -71.13895, "85 Allston St, Allston", 2, 2, "New lights in 2026", P + "project/ringer-park-improvements"),
        ("Ripley Playground", 42.29971, -71.07617, "25 Ripley Rd, Dorchester", 2, 2, "Lights until 9 p.m. in season. Plus one short court for kids", None),
        ("Rogers Park", 42.34724, -71.15905, "30 Rogers Park Ave, Brighton", 2, 0, None, None),
        ("Ross Playground", 42.26345, -71.11363, "145 Westminster St, Hyde Park", 1, 0, None, None),
        ("Savin Hill Park", 42.31014, -71.04864, "25 Caspian Way, Dorchester", 2, 2, "Lights until 9 p.m. in season", None),
        ("South Street Courts", 42.30795, -71.11508, "52 South St, Jamaica Plain", 2, 2, None, None),
        ("Thetford Evans Playground", 42.28329, -71.07797, "15 Evans St, Dorchester", 1, 0, None, None),
        ("Titus Sparrow Park", 42.34341, -71.0806, "75 W Rutland Sq, South End", 1, 1, "Push-button lights until 9 p.m. in season", None),
        ("Walker Playground", 42.27825, -71.0899, "550 Norfolk St, Mattapan", 1, 0, None, None),
        ("Walsh Playground", 42.27656, -71.07153, "1005 Washington St, Dorchester", 1, 0, "Reopened after a rebuild. The city says only the basketball courts have lights", P + "project/walsh-playground-improvements"),
        ("West Roxbury High School Fields", 42.28257, -71.1759, "1205 VFW Pkwy, West Roxbury", 3, 0, None, None)]
STATE = [("Camp Meigs Playground", 42.23488, -71.13273, "Hyde Park", 2), ("Connell Fields and Hickey Courts", 42.25473, -71.13428, "Stony Brook Reservation, Hyde Park", 3), ("Constitution Beach", 42.38161, -71.01182, "East Boston", 3),
         ("Marine Park", 42.33724, -71.0248, "South Boston", 1), ("Martini Playground", 42.24495, -71.12678, "Hyde Park", 2), ("Moynihan Playground", 42.2442, -71.126, "Hyde Park", 2), ("Monsignor Ryan Park", 42.27028, -71.08535, "Mattapan", 2),
         ("Prince Street Park", 42.36753, -71.05849, "North End", 2), ("Southwest Corridor Park, near Ruggles", 42.33532, -71.09072, "Roxbury", 2), ("Southwest Corridor Park, south of Stony Brook station", 42.31452, -71.10596, "Jamaica Plain", 2),
         ("Tenean Beach", 42.29076, -71.04291, "Dorchester", 2), ("Weider Park", 42.27131, -71.12409, "Hyde Park", 2)]
OFF = {"White Stadium": "two courts inside a stadium that is being rebuilt", "Long Island": "two courts on a harbor island the public can't reach", "Melnea Cass": "the 2023 plan lists four courts; none seen on the March 2025 photo", "Charlesbank": "on the 2023 plan; no tennis court found on the photo",
       "Winthrop Playground": "on the 2023 plan, not in the city's current court data", "Mel Stillman Community Tennis Center": "three courts in Charlestown run on memberships and lessons, closed until April",
       "Charlestown Navy Yard": "two courts; no page found that says who may play", "Riverdale, Harbor Point and other apartment courts": "private"}
out = []
for n, lat, lon, a, c, lit, note, url in CITY:
    r = {"name": n, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0}
    if note: r["note"] = note
    if url: r["url"] = url
    out.append(r)
for n, lat, lon, a, c in STATE: out.append({"name": n, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": 0, "reserve": 0, "walkon": 0, "note": "State park"})
out.append({"name": "Daly Field", "lat": 42.35866, "lon": -71.16781, "address": "10 Nonantum Rd, Brighton", "courts": 6, "lit": 6, "reserve": 0, "walkon": 0, "note": "Simmons University's home courts. The state parks agency, DCR, schedules public use, so ask before you go"})
city = {"city": "Boston", "state": "MA", "checked": "2026-12-26", "parks_word": "city and state parks",
  "book": {"url": P + "parks-sports-and-activities", "text": "Boston Parks sports page", "phone": "617-635-4505"},
  "words": {"title": "Public tennis courts in Boston: map, lights, court rules", "desc": "{courts} outdoor tennis courts at {parks} city and state parks in Boston, MA: where they are, which have lights, when the lights go off and how long you can play. Checked {date}.",
            "lead": "{courts} public outdoor courts at {parks} city and state parks. We could confirm tennis lights at LIT of them.", "sub": "Walk on: we found no way to reserve a city court, and state courts are first come, first served.", "lit_head": "Courts with lights", "day_head": "Courts with no lights listed"},
  "rules": [
    ["City courts", "Walk on. The time limit is one hour. We found no way to reserve one. PlayLocal, the app the city once used for a few parks, lists no Boston courts now."],
    ["State courts", "The state's guide, from 2006, says its courts are free and first come, first served. If people are waiting, play for an hour, then give up the court."],
    ["Lights", "City court lights run from about mid-April to the end of November and stay off in winter. In season they go off at 10 p.m. Boston Common stays lit until 11. Savin Hill, Ripley and Titus Sparrow go dark at 9. At some parks you press a button to turn them on."],
    ["Carter Playground", "Northeastern University has three of the five courts from 6 p.m. Monday to Friday and from 1 to 5 p.m. on Saturday. The two nearest the train tracks stay open to everyone, and on Sunday all five do."],
    ["New or being rebuilt", "Franklin Park has five new courts, open since summer 2026. Ringer and Walsh have reopened. Billings Field is still listed as under construction, so call before you go."]],
  "sources": [["Boston park features data", "https://data.boston.gov/dataset/park-features"], ["Boston's 311 replies about court lights", "https://data.boston.gov/dataset/311-service-requests"], ["Franklin Park tennis", P + "franklin-park-tennis-expansion"],
              ["Titus Sparrow Park", "https://www.boston.gov/news/mayor-wu-and-boston-parks-and-recreation-department-celebrate-improvements-titus-sparrow-park"], ["the city's 2023 open space plan", "https://www.boston.gov/sites/default/files/file/2023/07/Appendices_0.pdf"],
              ["a copy of the state's field and court guide (2006)", "https://cdn2.sportngin.com/attachments/document/0089/1446/field_guide.pdf"], ["Northeastern on Carter Playground", "https://news.northeastern.edu/2025/03/24/faculty-staff/carter-playground-tennis-courts-perk/"],
              ["Simmons on Daly Field", "https://www.simmons.edu/student-experience/athletics-and-fitness/daly-field/features-daly-field"]],
  "source_from": "the city, the state and the universities that share two of the parks", "source_note": "We list lights only where the city or the operator says a court has them.",
  "labels": [["Downtown", 42.3575, -71.0610], ["East Boston", 42.3760, -71.0330], ["Charlestown", 42.3800, -71.0660], ["Brighton", 42.3510, -71.1530], ["Roxbury", 42.3260, -71.0830], ["South Boston", 42.3350, -71.0400], ["Jamaica Plain", 42.3130, -71.1170],
             ["Dorchester", 42.2950, -71.0620], ["West Roxbury", 42.2800, -71.1620], ["Mattapan", 42.2720, -71.0920], ["Hyde Park", 42.2560, -71.1220]],
  "parks": sorted(out, key=lambda r: r["name"]), "left_off": OFF,
  "sources_differ": ["Franklin Park has two courts in the city's data; its July 2026 update says all five new ones are finished and in use", "Billings Field has two full courts and a half court in the city's data; the photo and the city's plan show three full courts",
                     "The state guide linked here is a copy from 2006; the state's current one doesn't open for us, so the state rules could have changed"]}
nlit = sum(r["lit"] > 0 for r in out); city["words"]["lead"] = city["words"]["lead"].replace("LIT", str(nlit))
(HERE / "ma-boston.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
t = (len({r["name"].split(",")[0] for r in out}), sum(r["courts"] for r in out), nlit); print(len(out), t); assert t == (46, 97, 12)
