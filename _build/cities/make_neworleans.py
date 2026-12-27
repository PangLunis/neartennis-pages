"""New Orleans public courts -> _build/cities/la-new-orleans.json, which build_city_pages.py reads.
Addresses, hours and prices: each owner's own page (the city's recreation department NORD, City Park, LSU New Orleans, Audubon Nature Institute, Tulane).
Courts were counted, and light poles looked for, by eye on aerial photos from October and November 2025. Tulane's center opened after that; its count is Tulane's own. Pins are ours. All read Dec 27, 2026.
School courts, private clubs and courts being rebuilt are left out.
Run: python3 -I _build/cities/make_neworleans.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
N = "https://nordc.org/Parks/"
NORD, CITY = "https://nordc.org/sports/tennis/", "https://neworleanscitypark.org/visit-city-park/tennis/"
LSU, AUD = "https://privateersports.com/sports/2024/10/8/rent-privateer-tennis-center.aspx", "https://audubonnatureinstitute.org/tennis"
TUL = "https://tulanegreenwave.com/feature/goldring-tennis-center"
CALL = "$5 an hour before 4 p.m. Monday to Thursday, $7 after 4 p.m. and on weekends. The city's pages differ on whether you need to reserve, so call first"

# name, lat, lon, address, courts, courts with lights, surface, note, page, phone, booking page
ROWS = [
  ("Atkinson-Stern Tennis Center", 29.93210, -90.09820, "4025 S Saratoga St", 10, 0, "9 clay, 1 hard", "Open until 9 p.m. Monday to Thursday, closed Friday. " + CALL, N + "atkinson-stern", "504-658-3060", None),
  ("Audubon Park Tennis Courts", 29.91853, -90.12851, "6320 Tchoupitoulas St", 10, 0, "Clay", "$18 an hour. Open 8 a.m. to 5 p.m. Tuesday to Sunday", AUD, "504-895-1042", "https://app.courtreserve.com/Account/Login"),
  ("City Park Tennis Center", 29.99795, -90.09850, "5900 Marconi Dr", 25, 25, "15 hard, 10 clay", "$22 an hour per court, taxes included. No cash. Also has a practice court with two backboards, and 4 pickleball courts", CITY, "504-483-9422", None),
  ("Goldring Tennis Center", 29.93214, -90.13293, "200 Broadway St", 6, 0, None, "Tulane's center, opened in 2026. $18 an hour per court, plus taxes and fees. No cash. Public times vary around the teams. Also has 4 pickleball courts", TUL, "504-247-1025", "https://tulane.emscloudservice.com/web/"),
  ("Joe W. Brown Tennis Center", 30.02909, -89.96890, "5601 Read Blvd", 10, 10, "Hard", "Refurbished in 2025. Closed Friday. " + CALL, N + "Joe-W-Brown-Park", "504-658-3071", None),
  ("Morris F.X. Jeff Park", 29.94024, -90.03022, "2529 General Meyer Ave", 2, 2, None, "Used to be called Behrman Park. Also has 2 pickleball courts", N + "behrman", None, None),
  ("Oak Park Playground", 30.00926, -90.07781, "1468 Riviera Ave", 1, 0, None, None, N + "Oak-Park", None, None),
  ("Privateer Tennis Center", 30.02860, -90.04740, None, 20, 20, "Hard", "At LSU New Orleans, which used to be the University of New Orleans. The way in is normally from Franklin Drive, near Lakefront Arena. From $15 an hour per court. No cash. Its online booking link wasn't working on December 27, 2026, so contact the center first", LSU, None, None),
]
parks = []
for name, lat, lon, address, courts, lit, surface, note, page, phone, book in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": page}
    for k, v in (("surface", surface), ("note", note), ("phone", phone), ("book", book)):
        if v: r[k] = v
    parks.append(r)

city = {"city": "New Orleans", "state": "LA", "gov": "City of New Orleans", "checked": "2026-12-27", "parks_word": "parks and tennis centers",
  "words": {"title": "Public tennis courts in New Orleans: map, lights, clay courts and prices",
    "desc": "{courts} public tennis courts at {parks} parks and tennis centers in New Orleans: where they are, which have lights, where the clay courts are, and what an hour costs. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks and tennis centers.",
    "sub": "The biggest is City Park: 25 lighted courts, $22 an hour. The cheapest centers are the city's own, Atkinson-Stern and Joe W. Brown, at $5 to $7 an hour.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights"},
  "book": {"url": CITY, "text": "City Park Tennis Center", "phone": "504-483-9422", "more": [["Privateer Tennis Center", LSU], ["Audubon Park", AUD], ["Goldring", TUL], ["the city's tennis page", NORD]]},
  "rules": [
    ["City Park", "Open Monday to Thursday 7 a.m. to 9 p.m., Friday to Sunday 7 a.m. to 7 p.m. You book online with a CourtReserve account."],
    ["The city's two tennis centers", "Atkinson-Stern is open until 9 p.m. Monday to Thursday and until 4 p.m. on weekends; the city's pages differ on whether it opens at 8 or 9 a.m. Joe W. Brown is open 11 a.m. to 9 p.m. Monday to Thursday and 8 a.m. to 4 p.m. on weekends. Both are closed on Friday."],
    ["The city's free courts", "The city's recreation department, NORD, lists open play every day from 9 a.m. to 9 p.m. with no fee, first come, first served. It says its courts are open to all Orleans Parish residents."],
    ["Being rebuilt", "The city lists the courts at A.L. Davis Park, Oliver Bush Park and Pontchartrain Park as under construction, so they aren't counted here."],
    ["Lights", "We list lights where the owner says so, or where we saw light poles at the courts on aerial photos."]],
  "sources": [["The city's tennis page", NORD], ["City Park's tennis page", CITY], ["LSU New Orleans' court rental page", LSU], ["Audubon's tennis page", AUD], ["Tulane's Goldring Tennis Center page", TUL]],
  "source_from": "the city and the tennis centers",
  "source_note": "We checked the courts on aerial photos from October and November 2025, so a court changed since then may differ. Goldring opened after those photos, so its count is Tulane's own.",
  "sources_differ": ["Union Playground: the city counts 2 tennis courts; the November 2025 photo shows two pickleball-size slabs",
    "Atkinson-Stern and Joe W. Brown: the city's tennis page says no reservations required; its park pages say reservations only",
    "Privateer Tennis Center: 6 worn clay courts beside the 20 hard ones aren't on the owner's page, so they aren't counted"],
  "labels": [["French Quarter", 29.9595, -90.0655], ["Lakeview", 30.0046, -90.1081], ["Algiers", 29.9413, -90.0376], ["New Orleans East", 30.0402, -89.9790], ["Gentilly", 30.0156, -90.0518], ["Uptown", 29.9364, -90.1012], ["Mid-City", 29.9687, -90.0929]],
  "parks": parks, "schools": [],
  "left_off": {"A.L. Davis Park, Oliver Bush Park, Pontchartrain Park": "under construction, says the city", "Union Playground": "two pickleball-size slabs on the photo", "Lafitte": "two worn courts with no net on the photo",
    "St. James Playspot": "one court on the photo, but no page from the owner mentions it", "New Orleans Lawn Tennis Club": "private club"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (84, 8, 4), (courts, len(parks), lit)
(HERE / "la-new-orleans.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
