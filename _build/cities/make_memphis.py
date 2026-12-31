"""Memphis parks and tennis centers -> _build/cities/tn-memphis.json, which build_city_pages.py reads.
Centers: Tennis Memphis (the nonprofit that runs the city's centers) and the city's tennis page. Parks: each park's own page on memphisparks.com. T.O. Fuller State Park: America's State Parks. Leftwich lights: the lighting maker's page.
Courts and pickleball lines were counted by eye on aerial photos dated November 28, December 29 and December 30, 2025. The city says University Park has 4 tennis courts; the photo shows 3 and four pickleball courts. Light poles were seen at Eldon Roark, Frayser, Raleigh and Wolbrecht. Pins are ours. All read Dec 31, 2026.
Re-check: Bellevue (closed; the city expected the indoor work to end by early winter, more outdoor courts later), Wooddale (closed, no date), Alonzo Weaver Park (city lists 2 courts, none on the photo).
Run: python3 -I _build/cities/make_memphis.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
TM, CITY = "https://tennismemphis.org/", "https://memphisparks.com/"
RATES, FREE, CENTERS_TM, TENNIS, PARK = TM + "court-rental-rates-and-policies/", TM + "public-service-court-time/", TM + "tennis-centers/", CITY + "activity/tennis/", CITY + "park/"
FULLER = "https://www.americasstateparks.org/state-park/t-o-fuller-state-park/"
NEWSLETTER = "https://content.govdelivery.com/accounts/TNMEMPHIS/bulletins/423056e"
LIGHTS = "https://sportsbeams.com/projects/leftwich-tennis-center/"
CENTERS, PARKS = "Tennis centers", "Parks"
Y, N = True, False      # lights: the park's page, the lighting maker's page, or light poles seen at the courts

# name, lat, lon, address, courts, lights, note, phone, the park's page name on memphisparks.com
ROWS = {
CENTERS: [
  ("Leftwich Tennis Center", 35.115154, -89.922846, "4145 Southern Ave, in Audubon Park", 24, Y, "$16 for an hour and a half. 12 indoor courts too", "901-636-2700", "audubon-park"),
  ("Eldon Roark Tennis Center", 35.030607, -90.013339, "1500 Finley Rd", 8, Y, "$10 for an hour and a half, free on Wednesdays from 9 a.m. 4 indoor courts too", "901-332-0546", "raines-finley-park-whitehaven-community-center"),
  ("Frayser Tennis Center", 35.206700, -90.004914, "2907 N Watkins St", 8, Y, "Free", "901-636-2700", "frayser-park-ed-rice-community-center"),
  ("Raleigh Tennis Center", 35.225300, -89.911160, "3680 Powers Rd", 8, Y, "Free", "901-709-0577", "harry-c-pierotti-park-raleigh-community-center"),
  ("Wolbrecht Tennis Center", 35.092200, -89.859080, "1645 Ridgeway Rd", 6, Y, "$14 for an hour and a half. 2 indoor courts too", "901-767-2889", "wolbrecht-tennis-center"),
], PARKS: [
  ("Hickory Hill Park", 35.044246, -89.851850, "3910 Ridgeway Rd", 4, Y, None, None, "hickory-hill-park-community-center"),
  ("University Park", 35.166533, -89.990340, "University St and Edward Ave", 3, N, "4 pickleball courts next to them", None, "university-park"),
  ("Bert Ferguson Park", 35.139810, -89.781293, "8505 Trinity Rd, Cordova", 2, N, None, None, "bert-ferguson-park-community-center"),
  ("Glenview Park", 35.115851, -90.000700, "1141 S Barksdale St", 2, N, None, None, "glenview-park-community-center"),
  ("Martin Luther King Jr. Riverside Park", 35.089940, -90.083884, "South Pkwy W at Riverside Dr", 2, N, "Surface looked badly worn", None, "martin-luther-king-jr-riverside-park"),
  ("T.O. Fuller State Park", 35.067268, -90.112481, "W Mitchell Rd", 2, N, "State park, free to enter", "901-543-7581", None),
  ("Gaisman Park", 35.159742, -89.919250, "4223 Macon Rd", 1, N, None, None, "gaisman-park-community-center"),
]}
OFF = {
  "Bellevue Tennis Center": "Closed for renovation (4 outdoor, 2 indoor), no reopening date on its page",
  "Wooddale Tennis Center": "Closed for renovation (8 outdoor), no reopening date on its page",
  "Alonzo Weaver Park": "City page lists 2 courts, no tennis court on the December 2025 photo",
  "Schools, colleges, clubs, apartments and homes": "No word on public hours, or private",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lights, note, phone, page in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0}
        if lights: r["lights"] = True
        if note: r["note"] = note
        if phone: r["phone"] = phone
        if page: r["url"] = PARK + page + "/"
        parks.append(r)

city = {"city": "Memphis", "state": "TN", "gov": "the City of Memphis", "checked": "2026-12-31", "parks_word": "parks and tennis centers", "indoor_miles": 14,
  "groups": list(ROWS), "locality": {a: "Memphis" for a in ROWS},
  "words": {"title": "Public tennis courts in Memphis: map, lights, prices",
    "desc": "{courts} public tennis courts at {parks} parks and tennis centers in Memphis, TN: where they are, which have lights, what they cost and which are free. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks and tennis centers.", "sub": "Frayser and Raleigh are free tennis centers with eight lighted courts each. Leftwich, Eldon Roark and Wolbrecht charge by the hour and a half.",
    "indoor_head": "Indoor tennis nearby"},
  "book": {"url": RATES, "text": "Court prices and how to reserve", "phone": "901-636-2700", "more": [["Free court times", FREE], ["The tennis centers", CENTERS_TM], ["City tennis page", TENNIS]]},
  "rules": [
    ["Reserving", "A nonprofit called Tennis Memphis runs the city's tennis centers. To reserve at Leftwich, Eldon Roark or Wolbrecht, call the center, go in, or use an online account. Anyone can reserve up to two days ahead, or five days with a Player Card, which you buy. If you cancel less than 24 hours before, you still pay."],
    ["Prices", "Prices are per court for an hour and a half. Outdoor courts are $16 at Leftwich, $14 at Wolbrecht and $10 at Eldon Roark. Indoor courts are $40, $32 and $26."],
    ["Free court times", "Eldon Roark's eight outdoor courts are free on Wednesdays from 9 a.m. to 9 p.m. On Fridays from 5:30 to 7:30 p.m. its indoor and outdoor courts are all free. There are no reservations for these times, and you can sign up for a court up to 30 minutes early."],
    ["Kids", "Juniors can play free on any court that isn't reserved. An adult playing with a junior pays half. A paid reservation comes first."],
    ["Hours", "Eldon Roark and Wolbrecht are open from 7:30 a.m. to 9 p.m. Monday through Thursday, and until 7:30 p.m. Friday through Sunday. Leftwich has the same hours, except that it opens at 6:30 a.m. on Tuesday and Thursday and stays open until 9 p.m. on Friday. City parks are open from 6 a.m. to 8 p.m. in summer and until 6 p.m. in winter."],
    ["Closed right now", "Bellevue Tennis Center, at 1239 Orgill Ave, and Wooddale Tennis Center, at 3391 Castleman St, are both closed for renovation, so we don't count their 12 outdoor courts. In July 2026 the city expected Bellevue's indoor work to be done by late fall or early winter, but on December 31 its page still said closed. Wooddale's page doesn't give a date. Call 901-859-8822 for Bellevue and 901-767-2889 for Wooddale."],
    ["T.O. Fuller State Park", "The state park has two courts inside the city, and entry is free. It's open from 30 minutes before sunrise to 30 minutes after sunset."],
    ["Lights", "The city says Hickory Hill's courts have lights and Glenview's don't. The company that made Leftwich's lights says all 24 outdoor courts there have them. At Eldon Roark, Frayser, Raleigh and Wolbrecht we saw the light poles on aerial photos. We didn't find lights listed for the other parks, and we haven't checked that every light works."],
    ["Not there anymore", "The city's page for Alonzo Weaver Park still lists two tennis courts. We found none there on a photo from December 2025."]],
  "sources": [["Tennis Memphis: prices", RATES], ["free court times", FREE], ["the tennis centers", CENTERS_TM], ["the city's tennis page", TENNIS], ["the city's July 2026 newsletter", NEWSLETTER], ["Leftwich's lights", LIGHTS], ["T.O. Fuller State Park", FULLER]],
  "source_from": "the City of Memphis and Tennis Memphis",
  "source_note": "We counted the courts on aerial photos from November and December 2025. The city's page says University Park has four tennis courts, but the photo shows three, next to four pickleball courts.",
  "labels": [["Downtown", 35.1465, -90.0520], ["Midtown", 35.1390, -90.0050], ["East Memphis", 35.1120, -89.8850], ["Whitehaven", 35.0180, -90.0350], ["Cordova", 35.1560, -89.7760], ["Airport", 35.0480, -89.9790], ["Frayser", 35.2250, -90.0250]],
  "parks": parks, "schools": [], "left_off": OFF}
own = [r for r in parks if "url" in r]
assert (sum(r["courts"] for r in parks), len({r["name"] for r in parks}), len(parks), sum(r["lit"] for r in parks)) == (70, 12, 12, 58), (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
(HERE / "tn-memphis.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(sum(r["courts"] for r in parks), "courts,", len(parks), "places")
