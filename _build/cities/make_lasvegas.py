"""Las Vegas city park courts -> _build/cities/nv-las-vegas.json, which build_city_pages.py reads.
Parks, addresses and hours: each park's page on the city's website. Which parks have tennis: the city's own list of tennis parks and the inventory table in its 2023 parks plan.
Lights: the city lists none, so a park is marked when light poles or fixtures show on aerial photos from September 2025. Darling Tennis Center's own site says 23 lighted courts.
Courts were counted by eye on the same photos and agree with the plan's table. Pins are ours. All read Dec 26 and 27, 2026.
School courts, homeowners' courts and Clark County's parks are left out.
Run: python3 -I _build/cities/make_lasvegas.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.lasvegasnevada.gov"
P = C + "/Residents/Parks-Facilities"
BLOG = C + "/News/Blog/Detail/city-of-las-vegas-parks-offer-top-spots-for-basketball-tennis-and-pickleball"
PLAN = "https://files.lasvegasnevada.gov/planning/LV-ParksRec-Plan-2023.pdf"
REPORT = "https://files.lasvegasnevada.gov/parks-recreation/2025/PRCA-2025-Annual_Report-compressed.pdf"
PICKLE = C + "/News/Blog/Detail/play-pickleball-in-las-vegas"
NOTICE = "https://content.govdelivery.com/accounts/NVLASVEGAS/bulletins/4310405"
DARLING = "https://www.darlingtennis.com"
FEES = DARLING + "/_files/ugd/603e87_8283bd657e1e4609a150b5291b4dbee1.pdf"
SUNSET = "https://www.clarkcountynv.gov/government/departments/parks___recreation/sports/tennis/tennis-drop-in-reservations"
Y, N = True, False      # light poles or fixtures seen on the September 2025 photos

# name, lat, lon, address, courts, lights, note, page on the city's website
ROWS = [
  ("All American Park", 36.15320, -115.26246, "1551 S. Buffalo Drive", 4, Y, None, "All-American-Park"),
  ("Aloha Shores Park", 36.21588, -115.25851, "7550 Sauer St", 2, Y, "4 separate pickleball courts", "Aloha-Shores-Park"),
  ("Angel Park", 36.17045, -115.27905, "241 S. Durango Drive", 2, Y, None, "Angel-Park"),
  ("Bob Baskin Park", 36.15087, -115.18082, "2801 W. Oakey Blvd.", 4, Y, "New surface planned, no date given. 2 separate pickleball courts", "Bob-Baskin-Park"),
  ("Bruce Trent Park", 36.18645, -115.28685, "8851 Vegas Drive", 2, N, None, "Bruce-Trent-Park"),
  ("Children's Memorial Park", 36.22457, -115.24190, "6601 W. Gowan Road", 2, Y, None, "Childrens-Memorial-Park"),
  ("Darling Tennis Center", 36.17995, -115.27663, "7901 W. Washington Ave.", 23, Y, "$5 a person an hour, call to book", None),
  ("Garehime Heights Park", 36.23250, -115.29358, "3901 N. Campbell Road", 2, Y, None, "Garehime-Heights-Park"),
  ("Lorenzi Park", 36.18058, -115.18231, "3333 W. Washington Ave.", 10, Y, "Marty Hennessy Tennis Center. Construction was due to start in November 2026, so check before you go. 4 separate pickleball courts", "Lorenzi-Park"),
  ("Mountain Ridge Park", 36.29002, -115.27985, "7151 Oso Blanca Rd", 2, Y, None, "Mountain-Ridge-Park"),
  ("Patriot Park", 36.23293, -115.21010, "4050 Thom Blvd.", 1, Y, "2 separate pickleball courts", "Patriot-Park"),
  ("Police Memorial Park", 36.22292, -115.31068, "3250 Metro Academy Way", 2, N, "8 separate pickleball courts", "Police-Memorial-Park"),
  ("Rafael Rivera Park", 36.16443, -115.10766, "2850 Stewart Ave.", 2, N, None, "Rafael-Rivera-Park"),
  ("Sunny Springs Park", 36.29396, -115.26020, "7620 Golden Talon Ave.", 2, Y, None, "Sunny-Springs-Park"),
  ("W. Wayne Bunker Family Park", 36.23223, -115.25308, "7351 W. Alexander Rd", 2, Y, None, "W-Wayne-Bunker-Family-Park"),
  ("Wildwood Park", 36.19030, -115.21862, "1800 Wildwood Drive", 1, N, "Worn court, and we saw no net in September 2025", "Wildwood-Park"),
]
OFF = {"AnSan Sister City Park": "its page says tennis courts; none on the September 2025 photos and none in the 2023 plan's table", "Teton Trails Park": "2 courts in the 2023 plan's table, none on the photos or on its page; the table seems to swap it with Sunny Springs",
  "Huckleberry Park": "a park of the Providence development, not on the city's website or its December 2024 parks map", "Justice Myron E. Leavitt and Jaycee Community Park": "the courts next door belong to the school",
  "Centennial Hills Park": "pickleball only; the 4 tennis courts to the west belong to a school", "Durango Hills Park": "pickleball only", "Ernest Becker Park": "old courts removed"}

parks = []
for name, lat, lon, address, courts, lights, note, page in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0, "url": f"{P}/{page}" if page else DARLING}
    if name.startswith("Darling"): r["phone"] = "702-229-2100"
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Las Vegas", "state": "NV", "gov": "City of Las Vegas", "checked": "2026-12-27", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Las Vegas: map, lights, prices",
    "desc": "{courts} public tennis courts at {parks} city parks in Las Vegas, NV: where they are, which have light poles and what Darling Tennis Center costs. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks, and 12 of the parks have light poles at the courts.", "sub": "Darling Tennis Center has the most, with 23, at $5 a person an hour. We found no price or booking page for the other parks on the city's site.",
    "lit_head": "Courts with light poles", "day_head": "Courts without confirmed lights"},
  "book": {"url": P, "text": "City parks and facilities"},
  "rules": [
    ["Darling Tennis Center", "Courts are $5 per person per hour. The stadium court is $25 per person per hour. Call 702-229-2100 to book, up to 2 days ahead (7 with an annual pass). Open Monday to Thursday 7 a.m. to 9 p.m., Friday until 8 p.m. and Saturday until 3 p.m. Its price sheet leaves Sunday blank, so call first."],
    ["Lorenzi Park", "The city is adding 3 courts, a new surface on the 10 it has, and a clubhouse. Work was set to start on November 19, 2026. We found no finish date and nothing on whether the courts stay open, so check before you go. No Quit Tennis Academy runs the courts."],
    ["Park hours", "The city lists 7 a.m. to 11 p.m. for each of these parks. Darling Tennis Center keeps its own hours."],
    ["Lights", "The city's pages don't say which tennis courts have lights. We marked a park when we saw light poles on aerial photos from September 2025. We can't tell from a photo if they work, so ask before you plan a late match."],
    ["Near the Strip", "Most of the Strip is outside the city, in Clark County. The county's Sunset Park has 8 tennis courts you can reserve for $6 an hour per court. Courts nobody reserved are first come, first served, 6 a.m. to 11 p.m."],
    ["Not on this page", "AnSan Sister City Park's page says it has tennis courts, but we see none on the September 2025 photos."]],
  "sources": [["the city's park pages", P], ["its list of tennis parks", BLOG], ["its 2023 parks plan", PLAN], ["its 2025 parks report", REPORT], ["its list of pickleball parks", PICKLE], ["its notice about Lorenzi Park", NOTICE], ["Darling Tennis Center's price sheet", FEES], ["Clark County's Sunset Park page", SUNSET]],
  "source_from": "the city, Darling Tennis Center and Clark County",
  "source_note": "We counted the courts and looked for light poles on aerial photos from September 2025.",
  "sources_differ": ["Sunny Springs and Teton Trails: the 2023 plan's table gives the 2 courts to Teton Trails; the photos and the city's tennis list say Sunny Springs", "Police Memorial Park: 2 tennis courts in the plan and on the photos; not in the city's tennis list",
    "Darling Tennis Center: the website says courts can be booked 6 days ahead with a pass, the December 2025 price sheet says 7"],
  "labels": [["Downtown", 36.1692, -115.1407], ["Summerlin", 36.1913, -115.3019], ["Centennial Hills", 36.2717, -115.2644], ["Lone Mountain", 36.2323, -115.3140], ["Charleston Heights", 36.1664, -115.2330], ["Tule Springs", 36.2983, -115.2157], ["Providence", 36.2920, -115.3195]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (63, 16, 12), (courts, len(parks), lit)
(HERE / "nv-las-vegas.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with light poles", sum(r["lit"] for r in parks), "lit")
