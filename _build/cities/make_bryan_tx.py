"""Bryan, Texas public courts -> _build/cities/tx-bryan.json, which build_city_pages.py reads.
Every city park below lists tennis on its own City of Bryan page, except the Bryan Regional Athletic Complex, which has no page of its own (its address is in the city's 2024 pickleball court list; the tennis court is on the photo). Counts: the city's where it gives one, and every court checked by eye on aerial photos from January 10 and 17, 2026. Pins are ours. All pages read Dec 31, 2026.
Lights: the city says so for Rayburn, Jane Long, Bonham, Tanglewood, Neal, Copperfield and the tennis center. Tiffany, Villa West, Sue Haswell and the athletic complex: light poles or their shadows on the photos.
Re-check: court reservation prices ($6/$8) and tennis center prices come from an August 2024 city page.
Run: python3 -I _build/cities/make_bryan_tx.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.bryantx.gov/"
PARK = C + "parks-facilities/details/?facilityId=TNT-COB-00000266-"
LIST, ADULT, RULES, RENT = C + "parks-facilities/", C + "parks-and-recreation/adult-programs/", C + "parks-and-recreation/park-rules/", C + "parks-and-recreation/facility-rental/"
COURTS = C + "news/posts/find-your-match-on-our-30plus-pickleball-courts/"
PEC, ISD = "https://phillipsevents.com/golf-tennis/", "https://www.bryanisd.org/page/facilities"
CITY, COVERED, PAID = "City parks", "Covered courts, with a city membership", "Another place to play"
SCHOOL = "Parts of the park are closed from 5 a.m. to 5 p.m. on weekdays in the school year"

# name, lat, lon, address, zip, courts, courts that also have pickleball lines, note, page, more
ROWS = {
CITY: [
  ("Jane Long Park", 30.65184, -96.39648, "1106 N Harvey Mitchell Pkwy", "77803", 8, 0, SCHOOL + ". The courts look worn on the January 2026 photo", PARK + "C889B95A-FA5C-44B7-A2A3-61DE6D58CF10", {}),
  ("Sam Rayburn Park", 30.68071, -96.34259, "1048 N Earl Rudder Fwy", "77802", 8, 0, SCHOOL, PARK + "19AFD9E3-D90A-4A79-9C81-05FB5927397D", {}),
  ("Bonham Park", 30.7013, -96.37989, "2315 Russell St", "77803", 2, 1, "Bring your own net for pickleball", PARK + "CD189871-F015-4C36-AAEA-8A47D2DF60B0", {}),
  ("Sue Haswell Memorial Park", 30.6734, -96.35853, "1142 E William J Bryan Pkwy", "77803", 2, 0, None, PARK + "3EE11281-379D-4204-AB23-6B47024EB1D0", {}),
  ("Tanglewood Park", 30.64221, -96.33676, "3901 Carter Creek Pkwy", "77802", 2, 0, None, PARK + "79334281-690A-4300-BB42-50FDC82C9AB7", {}),
  ("Tiffany Park", 30.65684, -96.30395, "3890 Copperfield Dr", "77802", 2, 0, "Parts of the park are closed until 5 p.m. on school days. The city lists two lined pickleball courts here too", PARK + "53EE8B15-5074-47B7-9D1E-74C4762408D9", {}),
  ("Villa West Park", 30.62354, -96.3911, "2050 W Villa Maria Rd", "77807", 2, 1, "The school next door can use the park during school hours. One court looks worn on the January 2026 photo", PARK + "5DBADBB4-F2C8-4BE3-BCDE-06B44053D206", {}),
  ("Bryan Regional Athletic Complex", 30.7181585, -96.4020947, "5440 N Texas Ave", "77803", 1, 0, "Next to three pickleball courts", None, {}),
  ("Copperfield Park", 30.67182, -96.29476, "5001 Canterbury Dr", "77802", 1, 1, "New LED lights in 2026", PARK + "3257FBAC-EA1C-4789-AA04-16B18D3ACC6F", {}),
  ("Neal Park", 30.67829, -96.37845, "600 W 22nd St", "77803", 1, 0, "Parts of the park are closed until 5 p.m. on school days. Three pickleball courts are separate", PARK + "6BB32091-2DAB-476D-BE8C-EEE820E21335", {}),
], COVERED: [
  ("Bryan Tennis Center", 30.6818246, -96.3336554, "2496 Austin's Colony Pkwy", "77802", 3, 3, "In Austin's Colony Park. Open 6 a.m. to 10 p.m. every day, for members", PARK + "198B41D8-11AF-4013-8B8D-3985E3133BE6", {"phone": "979-209-5528"}),
], PAID: [
  ("The Courts at Phillips Event Center", 30.6582931, -96.3352724, "1929 Country Club Dr", "77802", 6, 0, "$10 a person per hour if you're not a member. Members get first pick of the courts", None, {"phone": "979-776-0133"}),
]}
OFF = {
  "Bryan High School, Rudder High School, Davila Middle School, Stephen F. Austin Middle School": "25 courts. The district takes requests from local organizations; no page says when anyone can walk on",
  "The Traditions Club, Miramont Country Club": "Members",
  "Apartments and homes": "Private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, lines, note, url, more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": courts, "lights": True, "reserve": 0, "walkon": 0}
        if url: r["url"] = url
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r | more)

city = {"city": "Bryan", "state": "TX", "gov": "the City of Bryan", "checked": "2026-12-31", "parks_word": "places",
  "groups": list(ROWS), "locality": {a: "Bryan" for a in ROWS},
  "words": {"title": "Public tennis courts in Bryan, Texas: map, lights, prices",
    "desc": "{courts} tennis courts at {parks} places in Bryan, Texas, all with lights: 29 in city parks, 3 covered courts and 6 you can pay to use by the hour. Checked {date}.",
    "lead": "{courts} tennis courts at {parks} places in Bryan, Texas, all with lights. 29 of them are outdoors in ten city parks.",
    "sub": "The city also has three covered courts, which need a membership. The six courts at Phillips Event Center are open to anyone for $10 a person per hour."},
  "book": {"url": COURTS, "text": "The city's court list and prices", "phone": "979-209-5528", "more": [["City parks", LIST], ["Phillips Event Center", PEC]]},
  "rules": [
    ["Can I reserve a court?", "Park courts are first come, first served unless someone has reserved them. The city's 2024 price list says a court costs $6 an hour for Bryan residents and $8 for everyone else. That list is for its pickleball courts, so ask about tennis. Call 979-209-5528, or go to the Parks and Recreation office at 1309 E Martin Luther King Jr St, open Monday to Friday from 8 a.m. to 5 p.m."],
    ["Hours", "City parks are open from 5 a.m. to 11 p.m. every day."],
    ["School days", "Several parks share their grounds with a school. At Jane Long and Sam Rayburn, parts of the park are closed from 5 a.m. to 5 p.m. on weekdays in the school year. At Neal, Tiffany and Austin's Colony, parts are closed until 5 p.m. on school days. The city doesn't say if that includes the tennis courts, so plan to play after 5 p.m. or on a weekend."],
    ["Bryan Tennis Center", "You need a city membership, and you don't have to live in Bryan to buy one. For one person it's $60 for three months or $216 a year, or $50 and $180 for Bryan residents. For two people in a family it's $432 a year, or $360 for residents. Courts are first come, first served unless reserved. Reserving one is $18 an hour, or $15 for residents."],
    ["Phillips Event Center", "The courts are open from 8 a.m. to 8 p.m. Monday to Friday and 9 a.m. to 6 p.m. on weekends. A tennis membership is $35 a month plus tax."],
    ["Lights", "The city's 2024 court list says lights can be turned on from 7 to 11 p.m. Its pages don't mention tennis lights at Tiffany, Villa West, Sue Haswell or the Regional Athletic Complex, but we saw light poles or their shadows by those courts on aerial photos from January 2026."],
    ["School courts", "We left out 25 courts at Bryan High, Rudder High, Davila Middle and Stephen F. Austin Middle. The school district takes requests from local organizations, but we found nothing that says when anyone can walk on."],
    ["Next door in College Station", "College Station has 14 more public courts with lights, at five parks. They have their own page on this site."]],
  "sources": [["court list and prices, August 2024", COURTS], ["Bryan Tennis Center", ADULT], ["city parks", LIST], ["park rules", RULES], ["court and pavilion reservations", RENT], ["Phillips Event Center tennis", PEC], ["school district facilities", ISD]],
  "source_from": "the City of Bryan, Phillips Event Center and Bryan ISD",
  "source_note": "If a park has its own page, it's linked in its row. We checked every count on aerial photos from January 2026.",
  "labels": [["Downtown Bryan", 30.6744, -96.3725], ["Coulter Airfield", 30.7157, -96.3314]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["courts"] for r in parks if r["area"] == CITY), len(ROWS[CITY]), sum(r.get("pickleball", 0) for r in parks))
assert got == (38, 12, 29, 10, 6), got
(HERE / "tx-bryan.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
