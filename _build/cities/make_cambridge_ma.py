"""Cambridge, Massachusetts public courts -> _build/cities/ma-cambridge.json, which build_city_pages.py reads. Seven city parks and one state park.
Sources, read Jan 1, 2027: the city's court list and rules (updated Oct 4, 2024), its court reservation answer (updated Feb 18, 2026), its parks guide (2022), its court location data (updated June 2026), its War Memorial, Hoyt Field and Greene-Rose project pages, and the Beacon Hill Times (North Point, Aug 2019).
Counts: our own, by eye, on Esri photos from March 18, 2025 and the state's spring 2025 photos. They match the guide where it gives a number: 4 at Anderson, 3 at War Memorial.
Lights: the city says War Memorial's are lit and the newspaper says North Point's is. Anderson, Glacken and Hoyt: poles with lamps around the courts on the photos. Riverside Press has tall poles nearby, but nothing shows they're for tennis, so it isn't counted as lit.
North Point isn't in the city's data because it's a state park (the court is called the Viaduct Courts).
Left off: MIT, Harvard and Lesley courts, and a house court.
Re-check: Hoyt Field's rebuild (could start fall 2027) and Rafferty Park, which is in the city's 2025 draft parks plan.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_cambridge_ma.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.cambridgema.gov/"
COURTS, WALKON, GUIDE = S + "iwantto/findanathleticcourt", S + "iwantto/requestanathleticfieldpermit", S + "CDD/parks/parksandplaygroundsguide"
WAR, HOYT = S + "Departments/publicworks/cityprojects/2019/warmemorialtenniscourts", S + "CDD/Projects/Parks/hoytfield"
DATA = S + "GIS/gisdatadictionary/Recreation/RECREATION_AthleticFacilities"
NORTH = "https://beaconhilltimes.com/2019/08/22/dcr-celebrates-opening-of-new-tennis-and-basketball-courts/"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, note
ROWS = [
  ("Anderson Courts", 42.390210, -71.128059, "109 Pemberton St", "02140", 4, 4, 0, "Across from Rindge Field"),
  ("War Memorial Tennis Courts", 42.373811, -71.109676, "459 Broadway", "02138", 3, 3, 3, "Next to Cambridge Rindge and Latin School and the main library"),
  ("Glacken Field", 42.380754, -71.152775, "661 Huron Ave", "02138", 3, 3, 0, "Near Fresh Pond"),
  ("Hoyt Field", 42.363080, -71.113148, "10 Montague St", "02139", 2, 2, 2, "Open until 11 p.m. The city is planning to rebuild the park"),
  ("North Point Park", 42.36949, -71.07247, "1 Education Cir", "02141", 1, 1, 0, "A state park. The court is beside the elevated train tracks, so follow the map pin. It doubles as a basketball half court"),
  ("Riverside Press Park", 42.362639, -71.114911, "2 Blackstone St", "02139", 2, 0, 0, "By Memorial Drive and the river"),
  ("Greene-Rose Heritage Park", 42.365831, -71.094314, "155 Harvard St", "02139", 1, 0, 1, None),
  ("Rafferty Park", 42.392751, -71.155052, "795 Concord Ave", "02138", 1, 0, 0, "An older court with basketball lines on it too. The city says you can walk in through the Sancta Maria nursing home's parking lot"),
]
parks = []
for name, lat, lon, address, z, courts, lit, lines, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "lights": bool(lit), "reserve": 0, "walkon": 0}
    if lines: r["pickleball"] = lines
    if note: r["note"] = note
    if name.startswith("War"): r["backboard"] = True
    parks.append(r)

city = {"city": "Cambridge", "state": "MA", "gov": "the City of Cambridge", "checked": "2027-01-01", "parks_word": "parks",
  "words": {"title": "Public tennis courts in Cambridge, Massachusetts: map, lights and hours",
    "desc": "{courts} public tennis courts at {parks} parks in Cambridge, Massachusetts: which have lights, how late they're open, how long you can play and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Cambridge, Massachusetts. Thirteen of them have lights, at five parks.",
    "sub": "Walk on: the city doesn't take tennis bookings from the public. If people are waiting, you get an hour.",
    "lit_head": "Courts with lights", "day_head": "Courts with no lights listed",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Anyone can rent a court by the hour at MIT's bubble on Memorial Drive and at Winchester Indoor Lawn Tennis Center. The others take non-members for classes, clinics or as a member's guest."},
  "indoor_miles": 7, "indoor_pages": [["Massachusetts", "/indoor-tennis/massachusetts/"]],
  "book": {"url": COURTS, "text": "The city's court list and rules", "phone": "617-349-4000", "more": [["Courts in Boston", "/tennis-courts/massachusetts/boston/"]]},
  "rules": [
    ["Getting a court", "City courts are first come, first served. Only the city's own programs, leagues and events can reserve one. If other players are waiting, courts change over on the hour."],
    ["City rules", "Wear shoes with non-marking soles. Private lessons, food, glass and pets aren't allowed on the courts."],
    ["Hours", "Most of these city parks are open from dawn to 10 p.m. from April through October, and close at dusk the rest of the year. Hoyt Field is open until 11 p.m. The city's parks guide says North Point Park is open 24 hours."],
    ["Lights", "We found no posted times for the court lights, or whether they stay on in winter. Call the city at 617-349-4000 to ask."],
    ["Sharing with pickleball", "War Memorial, Hoyt Field and Greene-Rose have pickleball lines and nets that move up and down. For tennis, turn the crank on the side until the net is 36 inches high at the center."],
    ["School and city events", "These come first on city courts. War Memorial is next to the high school, so have a backup in mind on school days."],
    ["Hoyt Field", "The city started planning a new Hoyt Field in summer 2026. Work could start as early as fall 2027, and parts of the park will close then."],
    ["College courts", "MIT, Harvard and Lesley have outdoor courts too. We counted only courts in public parks."]],
  "sources": [["City of Cambridge: court list and rules", COURTS], ["City of Cambridge: court reservations", WALKON], ["City of Cambridge: parks guide with hours (PDF)", GUIDE], ["City of Cambridge: court locations", DATA],
    ["City of Cambridge: War Memorial courts and lights", WAR], ["City of Cambridge: Hoyt Field plans", HOYT], ["Beacon Hill Times: North Point Park's court", NORTH]],
  "source_from": "these public pages",
  "source_note": "We counted every court on aerial photos from spring 2025. The city says War Memorial has lights, and the Beacon Hill Times says North Point does. At Anderson, Glacken and Hoyt we saw the lights on the photos, but haven't checked that they work.",
  "labels": [["Harvard Square", 42.3741, -71.1190], ["Porter Square", 42.3863, -71.1222], ["Central Square", 42.3654, -71.1038], ["Kendall Square", 42.3624, -71.0890]],
  "parks": parks, "schools": [],
  "left_off": {"MIT, Harvard and Lesley courts": "College courts, not public parks"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(r.get("pickleball", 0) for r in parks))
assert got == (17, 8, 13, 5, 6), got
(HERE / "ma-cambridge.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks,", got[2], "lit")
