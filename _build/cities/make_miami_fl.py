"""Miami, Florida public courts -> _build/cities/fl-miami.json, which build_city_pages.py reads. Sixteen city parks, three of them with a tennis center.
Sources, read Jan 1, 2027: the city's page for each park, its Parks and Recreation page (pickleball days), its 2026-27 permit handbook (pages 5 and 18), the Moore Park clinic flyer, and its building project pages.
Counts: by eye on aerial photos from January 8, 2025, checked again at all 16 places on the November 17, 2025 photos. The city's park pages don't give numbers.
Lights: poles with lamps in the same photos. Douglas Park's third court (in its own fence) and Legion Memorial have none we could see.
Left off: Seamans Park (inside the port), a school field on NE 2nd Ave, two old courts behind a building near Grapeland Heights Park, high schools, apartment courts.
Re-check: Curtis community center (until about August 2027), Armbrister and Douglas community centers, Morningside shoreline, the handbook each July, the clinic price.
Pins are ours (on the courts). Run: python3 -I _build/cities/make_miami_fl.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
M = "https://www.miami.gov/"
P = M + "Parks-Public-Places/Parks-Directory"
DEPT = M + "My-Government/Departments/Parks-and-Recreation"
CIP = M + "My-Government/Departments/Office-of-Capital-Improvements/Capital-Improvements-Projects-Construction-Notices-Per-District/"
CURTIS = CIP + "District-1-Capital-Improvements-Highlights/Gerry-Curtis-Park-New-Community-Center"
MORNING = CIP + "District-2-Capital-Improvements-Projects-1-1/Morningside-Park-Waterfront-Improvements"
LEGION = CIP + "District-5-Capital-Improvements-Projects/Legion-Park-Community-Building-Improvements-District-5"
FILES = M + "files/sharedassets/public/v/1/parks/"
BOOK, CLINIC = FILES + "city-of-miami-parks-permit-handbook-26-27.pdf", FILES + "moore-park-tennis-clinics.pdf"
TC, NB = "Tennis centers", "Other city parks"

# group, name, lat, lon, address, zip, courts, lit, page, phone, courts with pickleball lines, note
ROWS = [
  (TC, "Moore Park", 25.810514, -80.208477, "765 NW 36th St", "33127", 11, 11, "Moore-Park", "305-960-5166", 0, "The tennis center is open 8 a.m. to 8 p.m. Monday to Friday and 8 to 2 on Saturday. It's closed on Sunday"),
  (TC, "Morningside Park", 25.826420, -80.181504, "750 NE 55th Ter", "33137", 8, 8, "Morningside-Park", "305-533-3531", 0, "The tennis center is open 7 a.m. to 9 p.m. on weekdays, and 7 to 6 on weekends and holidays"),
  (TC, "Kirk Munroe Tennis Center", 25.729652, -80.244103, "3101 Florida Ave", "33133", 5, 5, "Kirk-Munroe-Tennis-Center", "305-533-3537", 1, "Open 8 a.m. to 10 p.m. every day"),
  (NB, "Shenandoah Park", 25.756041, -80.228726, "1800 SW 21st Ave", "33145", 4, 4, "Shenandoah-Park", "305-533-3510", 0, "Open 7 a.m. to 10 p.m. every day. Two of the courts also have junior lines"),
  (NB, "Douglas Park", 25.739187, -80.253030, "2755 SW 37th Ave", "33133", 3, 2, "Douglas-Park", "305-476-9780", 1, "Open 7 a.m. to 10 p.m. every day. The third court has its own fence, and we saw no lights over it"),
  (NB, "Bryan Park", 25.760953, -80.232403, "2301 SW 13th St", "33145", 2, 2, "Bryan-Park", "305-533-3501", 0, "Open 7 a.m. to 8:30 p.m. every day. Four pickleball courts are next to the tennis courts"),
  (NB, "Esther Mae Armbrister Park", 25.726832, -80.256350, "4000 Grand Ave", "33133", 2, 2, "Esther-Mae-Armbrister-Park", "305-533-3543", 0, "Park hours are 7 a.m. to 10 p.m. The courts are about a block east of the field, next to basketball courts"),
  (NB, "Henderson Park", 25.776269, -80.210407, "950 NW 3rd St", "33128", 2, 2, "Henderson-Park", "305-960-2914", 0, "Open 7 a.m. to 9 p.m. every day"),
  (NB, "Margaret Pace Park", 25.792654, -80.185932, "1745 N Bayshore Dr", "33132", 2, 2, "Margaret-Pace-Park", "305-533-3552", 0, "Park hours are 7 a.m. to 10 p.m. The park is on the bay, and you pay for street parking nearby"),
  (NB, "Manolo Reyes Park", 25.768579, -80.294452, "6030 SW 2nd St", "33144", 2, 2, "Manolo-Reyes-Park", "305-960-2980", 2, "Open 7 a.m. to 9 p.m. every day. There are two separate pickleball courts as well"),
  (NB, "Robert King High Park", 25.771485, -80.308454, "7025 W Flagler St", "33144", 2, 2, "Robert-King-High-Park", "305-533-3520", 0, "Open 7 a.m. to 10 p.m. every day"),
  (NB, "Charles Hadley Park", 25.819636, -80.219295, "1350 NW 50th St", "33142", 2, 2, "Charles-Hadley-Park", "305-960-4630", 0, "Open 7 a.m. to 10 p.m. Monday to Friday, and 8 to 7 on weekends"),
  (NB, "Legion Memorial Park", 25.836739, -80.180555, "6447 NE 7th Ave", "33138", 2, 0, "Legion-Memorial-Park", "305-533-3548", 0, "Open 7 a.m. to 9 p.m. Monday to Friday, and 8 to 6 on weekends"),
  (NB, "Athalie Range Park", 25.833574, -80.204080, "525 NW 62nd St", "33150", 1, 1, "Athalie-Range-Park", "305-533-3523", 1, "Open 7 a.m. to 10 p.m. Monday to Friday, and 8 to 6 on weekends. Pickleball has set hours here, listed above"),
  (NB, "Gerry Curtis Park", 25.794129, -80.234953, "1901 NW 24th Ave", "33125", 1, 1, "Gerry-Curtis-Park", "305-634-4961", 0, "Open 7 a.m. to 9:30 p.m. Monday to Friday, and 8 to 6 on weekends. A new community center is being built near the court"),
  (NB, "Coral Gate Park", 25.758723, -80.245816, "1415 SW 32nd Ave", "33145", 1, 1, "Coral-Gate-Park", "305-960-5130", 1, "Open 7 a.m. to 9 p.m. every day. Pickleball has set hours here, listed above"),
]
parks = []
for g, n, la, lo, ad, z, c, lit, page, phone, lines, note in ROWS:
    r = {"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": 0, "url": f"{P}/{page}", "phone": phone, "area": g}
    if lines: r["pickleball"] = lines
    r["note"] = note
    parks.append(r)

city = {"city": "Miami", "state": "FL", "gov": "the City of Miami", "checked": "2027-01-01", "parks_word": "parks", "groups": [TC, NB],
  "words": {"title": "Public tennis courts in Miami, Florida: map, lights, hours",
    "desc": "{courts} public tennis courts at {parks} city parks in Miami, Florida, with hours, lights and phone numbers. Three of the parks have tennis centers. Checked {date}.",
    "lead": "{courts} public courts at {parks} city parks in Miami, Florida. We saw lights over 47 of them in aerial photos.",
    "sub": "Three of the parks have tennis centers, and Moore Park's is the biggest with 11 courts. The other 13 parks have one to four courts each."},
  "book": {"url": P, "text": "City of Miami parks directory", "phone": "305-416-1300",
    "more": [["Miami Parks and Recreation", DEPT]]},
  "rules": [
    ["What it costs", "We couldn't find an hourly price on the city's website. Its 2026-27 handbook says the fees and rules for most of its tennis courts are posted at the courts. It also says the city sells annual passes for tennis. Call the park before you go, or the parks office at 305-416-1300."],
    ["Booking a court", "We didn't find a way to book a tennis court online. The city's park permits are for things like parties, events and sports seasons."],
    ["Playing on a Sunday", "The Moore Park tennis center is closed on Sundays. Morningside is open from 7 a.m. to 6 p.m. and Kirk Munroe from 8 a.m. to 10 p.m. We saw no Sunday closing at the other 13 parks."],
    ["Shared with pickleball", "The city has set pickleball times at some parks. At Coral Gate they're Sunday, Tuesday and Thursday from 9 a.m. to sunset. At Athalie Range they're Monday, Wednesday and Friday from 8 to 1 and 6 to 9, and Sunday from 9 to 4. Both parks have just one tennis court, with pickleball lines on it, so call first on those days. Kirk Munroe has pickleball on Tuesday, Thursday and Sunday, and Douglas on Tuesday, Thursday, Friday and Sunday."],
    ["Lights", "We looked for light poles in aerial photos. The two courts at Legion Memorial and one of the three at Douglas don't seem to have any. We couldn't find what time the lights go off, so check with the park if you plan to play late."],
    ["Lessons", "The city has a flyer for adult clinics at Moore Park, at $10 a class. Beginners meet on Monday and Wednesday from 6:30 to 7:30 p.m., and intermediate and advanced players on Tuesday and Thursday at the same time. The flyer has no date on it, so call 305-960-5173 to confirm."],
    ["Teams and leagues", "A seasonal sports permit costs $30 per court per hour at Armbrister, Athalie Range and Douglas."],
    ["Building work", "Gerry Curtis Park is getting a new community center. Work started in February 2026 and should take about 18 months. The plans show it south of the tennis court. At Morningside the city is rebuilding the shoreline, and it says the western side of the park, where the tennis courts are, stays open."],
    ["Legion Memorial Park", "The city's page for this park doesn't mention tennis. But its building project there included a new tennis court and a new surface for the old one, and we saw both in photos from November 2025."],
    ["What we left out", "This page is only for parks run by the City of Miami. Courts in Miami Beach, Coral Gables and Key Biscayne aren't here. We also left out two courts at Seamans Park, which is inside the port, and school courts, because we couldn't find a page that says when the public can use them."]],
  "sources": [["parks directory", P], ["Parks and Recreation", DEPT], ["2026-27 permit handbook", BOOK], ["Moore Park clinic flyer", CLINIC], ["Gerry Curtis Park project", CURTIS], ["Morningside Park project", MORNING], ["Legion Park project", LEGION]],
  "source_note": "We counted the courts on aerial photos from January and November 2025. The city's park pages list tennis at 15 of these 16 parks, but they don't say how many courts each one has.",
  "labels": [["I-95", 25.82437, -80.2067], ["I-195", 25.81138, -80.19287], ["SR 836", 25.78426, -80.24652], ["US-1", 25.74063, -80.23597], ["NW 20th St", 25.7952, -80.20846]],
  "parks": parks, "schools": [],
  "left_off": {"Seamans Park": "Two courts painted PORTMIAMI, inside the port", "School field on NE 2nd Ave": "Three worn courts", "Near Grapeland Heights Park": "Two old courts behind a building", "High schools": "No page says when the public can use them", "Apartment and condo courts": "Private, or nothing says they're public"}}
got = (sum(r["courts"] for r in parks), len({r["name"].split(",")[0] for r in parks}), sum(r["lit"] for r in parks))
assert got == (50, 16, 47), got
(HERE / "fl-miami.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks,", got[2], "lit")
