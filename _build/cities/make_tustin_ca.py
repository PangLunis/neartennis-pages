"""Tustin, California public courts -> _build/cities/ca-tustin.json, which build_city_pages.py reads. Four city parks, all with lights.
Sources, read Jan 1, 2027: the city's park pages, its tennis page (changed Aug 10, 2026), its 2026 fee schedule, its adult sports page, its current projects page, and the Tustin Tennis Club's site.
Counts: our own, by eye, on aerial photos from Apr 10, 2026. They match the city's counts at all four parks.
Lights: the city's pages say so for Tustin Sports Park, Columbus Tustin and Magnolia Tree. They don't say for Veterans Sports Park; the photo shows tall light poles with lamps around its four courts.
Booking: the tennis page explains booking for Veterans only. The fee schedule prices tennis courts at all four parks. Nothing says whether an open court is free to walk on, and the page says so.
The club's Friday evening ends at 9 on the city's page and at 10 on the club's, so we only give the start.
Left off: Tustin High School (public hours not confirmed), courts beside homes that aren't on the city's park list, private clubs and apartments.
Re-check: the fees each April, and the Top Tennis Academy plan (15 courts, in review).
Pins are ours (on the courts). Run: python3 -I _build/cities/make_tustin_ca.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.tustinca.org/"
TEN, FEES = S + "1141/Tennis-Courts", S + "DocumentCenter/View/19836/2026-Comprehensive-Schedule-of-Fees"
ADULT, PROJ, PB = S + "457/Adult-Sports-Programs", S + "1080/Current-Projects", S + "1140/Pickleball"
CLUB = "https://www.tustintennisclub.org/"

# name, lat, lon, address, zip, courts (all lit), park page, note
ROWS = [
  ("Tustin Sports Park", 33.7351631, -117.7849596, "12850 Robinson Dr", "92782", 6, S + "1365/Tustin-Sports-Park", "The most courts in the city. Open sunrise to 10 p.m. every day"),
  ("Columbus Tustin Park", 33.7498756, -117.8209676, "14712 Prospect Ave", "92780", 4, S + "1355/Columbus-Tustin-Park", "Open sunrise to 10 p.m. every day"),
  ("Veterans Sports Park", 33.7158881, -117.826899, "1645 Valencia Ave", "92782", 4, S + "1136/Veterans-Sports-Park", "Open 6 a.m. to 10 p.m. every day. You can book up to 5 business days ahead. Eight pickleball courts are separate"),
  ("Magnolia Tree Park", 33.7195106, -117.8132857, "2274 Fig Tree Dr", "92780", 3, S + "1360/Magnolia-Tree-Park", "Open sunrise to 10 p.m. every day. The Tustin Tennis Club has all three courts on some mornings, afternoons and evenings"),
]
parks = [{"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": c, "lights": True, "reserve": 0, "walkon": 0, "url": page, "note": note}
         for n, la, lo, ad, z, c, page, note in ROWS]

city = {"city": "Tustin", "state": "CA", "gov": "the City of Tustin", "checked": "2027-01-01", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Tustin, California: map, lights, prices",
    "desc": "{courts} public tennis courts with lights at {parks} city parks in Tustin, California: where they are, when they're open, and how to book one. Checked {date}.",
    "lead": "{courts} outdoor courts at {parks} city parks in Tustin, California, and every one has lights. Tustin Sports Park has the most, with six.",
    "sub": "Booking a court costs $9 an hour if you live in Tustin and $12 if you don't. You book by phone or in person, not online.",
    "lit_head": "Courts with lights"},
  "book": {"url": TEN, "text": "The city's tennis page", "phone": "714-573-3326",
    "more": [["2026 fee schedule", FEES]]},
  "rules": [
    ["Booking a court", "Call 714-573-3326 or go to City Hall, 300 Centennial Way, Monday to Thursday from 7:30 a.m. to 5:30 p.m. or Friday from 8 a.m. to 5 p.m. You can book Veterans Sports Park up to 5 business days ahead. The city's pages don't explain booking at the other three parks, so ask when you call."],
    ["Price", "$9 an hour for Tustin residents and $12 for everyone else. The city's 2026 fee schedule gives the same prices for the tennis courts at all four parks."],
    ["Just want to play?", "The city's pages don't say whether you can use an open court without booking. Call 714-573-3326 to ask before you go."],
    ["Lights", "The parks close at 10 p.m. The city doesn't say what time the court lights go off."],
    ["Magnolia Tree Park", "The Tustin Tennis Club has all three courts on Monday, Wednesday and Friday from 8 to 11 a.m., Monday from 6:30 to 10 p.m., Friday evening from 6 p.m. and Saturday from 2 to 5 p.m."],
    ["Join the club", "The Tustin Tennis Club is a nonprofit that plays social doubles. It costs $25 a year, or $40 for a couple. Guests can play free on three days a year."],
    ["Lessons", "The city runs tennis classes for adults. Call 714-573-3326 for the next session."],
    ["Pickleball", "Veterans Sports Park has eight separate pickleball courts, with open play every day from noon to 4 p.m. and no booking needed then."],
    ["Other courts", "Tustin High School has six courts. We couldn't confirm when the public can use them, so they aren't counted here. Tustin Hills Racquet & Pickleball Club, just outside the city, is for members."],
    ["Planned", "A tennis academy with 15 courts has been proposed at Valencia and Armstrong avenues. The city was still reviewing it when we checked."]],
  "sources": [["City of Tustin: tennis courts and booking", TEN], ["City of Tustin: 2026 fee schedule (PDF)", FEES], ["City of Tustin: Tustin Sports Park", S + "1365/Tustin-Sports-Park"], ["City of Tustin: Columbus Tustin Park", S + "1355/Columbus-Tustin-Park"], ["City of Tustin: Veterans Sports Park", S + "1136/Veterans-Sports-Park"], ["City of Tustin: Magnolia Tree Park", S + "1360/Magnolia-Tree-Park"], ["City of Tustin: pickleball", PB], ["City of Tustin: lessons and clubs", ADULT], ["City of Tustin: current projects", PROJ], ["Tustin Tennis Club", CLUB]],
  "source_from": "these public pages",
  "source_note": "We also counted every court on aerial photos from April 2026. The city's pages don't mention lights at Veterans Sports Park, but the photo shows light poles around its tennis courts.",
  "labels": [["Newport Ave", 33.73805, -117.82217], ["Red Hill Ave", 33.7279, -117.82096], ["I-5", 33.72449, -117.80189], ["Edinger Ave", 33.71241, -117.81276], ["Tustin Ranch Rd", 33.70752, -117.81836]],
  "parks": parks, "schools": [],
  "left_off": {"Tustin High School": "6 courts, public hours not confirmed", "Courts beside homes in Tustin Ranch and at Laurelwood": "Not on the city's park list", "Tustin Hills Racquet & Pickleball Club": "Members only, outside the city", "Apartments": "Private"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert got == (17, 4, 17), got
(HERE / "ca-tustin.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places,", got[2], "lit")
