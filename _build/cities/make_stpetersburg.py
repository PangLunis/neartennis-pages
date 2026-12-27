"""St. Petersburg public courts -> _build/cities/fl-st-petersburg.json, which build_city_pages.py reads.
City parks, addresses, price and booking: the city's own parks pages. The clay courts: the St. Petersburg Tennis Center's own site.
Courts were counted, and light poles looked for, by eye on aerial photos from January 25, 2025 and on Pinellas County's 2026 photos. Pins are ours. All read Dec 27, 2026.
School courts, apartment courts, hotels and private clubs are left out, and so are the 2 closed courts at Crescent Lake Park.
Run: python3 -I _build/cities/make_stpetersburg.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://www.stpeteparksrec.org/"
B = P + "business_detail_T11_R%d.php"
COURTS, FEES, CRESCENT = P + "sports___fields/courts.php", P + "rentals/athletic_fields.php", P + "parks___facilities/crescent_lake_park.php"
BOOK = "https://anc.apm.activecommunities.com/stpete/reservation/landing/quick?groupId=2"
T = "https://stpetetenniscenter.com/"
CENTER = "St. Petersburg Tennis Center"
PB = "6 separate pickleball courts beside them"

# name, lat, lon, address, courts, courts with lights, note, park page
ROWS = [
  ("Azalea Park", 27.79134, -82.73989, "1600 72nd St N", 4, 4, "The courts are about 0.4 mile north of the park's street address", B % 3),
  ("Bartlett Park", 27.75047, -82.64093, "2000 7th St S", 2, 0, "Next to the tennis center's clay courts, with " + PB, B % 4),
  ("Campbell Park", 27.76328, -82.65331, "601 14th St S", 4, 4, None, B % 5),
  ("Childs Park", 27.75787, -82.69391, "4301 13th Ave S", 1, 1, "2 separate pickleball courts beside it", B % 6),
  ("Coquina Key Park", 27.73708, -82.63172, "3595 Locust St SE", 2, 2, PB, B % 8),
  ("Denver Park", 27.82301, -82.61160, "Denver St NE & Ohio Ave NE", 2, 2, PB + ". The park closes at 11 p.m. daily", P + "parks___facilities/denver_park.php"),
  ("Fossil Park", 27.83205, -82.64595, "6635 Dr. Martin Luther King Jr. St N", 4, 4, PB, B % 9),
  ("Jack Puryear Park", 27.82429, -82.62380, "5701 Lee St NE", 6, 6, None, B % 12),
  ("Lake Vista Park", 27.71306, -82.65135, "1401 62nd Ave S", 8, 8, None, B % 13),
  ("North Shore Park", 27.78355, -82.62525, "901 North Shore Dr NE", 4, 4, None, B % 18),
  ("Northwest Park", 27.79250, -82.71490, "5801 22nd Ave N", 4, 4, PB, B % 20),
  ("Riviera Bay Park", 27.84699, -82.62930, "8131 Macoma Dr NE", 1, 0, "2 separate pickleball courts beside it", B % 391),
  (CENTER, 27.75120, -82.64084, "650 18th Ave S", 20, 14, "In the city's Bartlett Park. $14.95 a day per player plus tax if you aren't a member, free under 18", T),
  ("Walter Fuller Park", 27.79581, -82.74600, "7891 26th Ave N", 2, 2, "Separate pickleball courts beside them", B % 21),
  ("Wildwood Park", 27.75973, -82.66848, "1000 28th St S", 2, 2, None, B % 22),
  ("Woodlawn Park", 27.78730, -82.65617, "1450 16th St N", 4, 4, "Older, worn courts. A May 2025 news report said Woodlawn Elementary School uses them and that the city plans to rebuild here with 2 tennis courts", B % 23),
]
parks = []
for name, lat, lon, address, courts, lit, note, page in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": page}
    if note: r["note"] = note
    if name == CENTER: r.update(phone="727-823-2225", surface="Clay", book=T + "book/")
    parks.append(r)

city = {"city": "St. Petersburg", "state": "FL", "gov": "City of St. Petersburg", "checked": "2026-12-27", "parks_word": "places",
  "words": {"title": "Public tennis courts in St. Petersburg, FL: map, lights, clay courts and prices",
    "desc": "{courts} public tennis courts at {parks} places in St. Petersburg, Florida: where they are, which have lights, how to reserve one, and what a day on clay costs. Checked {date}.",
    "lead": "{courts} public outdoor courts: 15 city parks and one tennis center.",
    "sub": "The biggest is the St. Petersburg Tennis Center: 20 clay courts, 14 with lights. Anyone can book. It's $14.95 a day per player plus tax, and free under 18.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights"},
  "book": {"url": BOOK, "text": "Reserve a city park court", "phone": "727-893-7298", "more": [["Book a clay court", T + "book/"], ["City court fees", FEES]]},
  "rules": [
    [CENTER, "Monday to Friday 8 a.m. to 8:30 p.m., closed 1 to 3 p.m. for court care. Saturday and Sunday 8 a.m. to 2 p.m. Guests can book up to 24 hours ahead and pay when they book. Clay-court or all-court shoes only."],
    ["Reserving a park court", "The city rents its park courts for $15 an hour. You reserve online with a Parks & Rec Connect account and pay when you book. Most courts can be used from 7 a.m. to 11 p.m."],
    ["Playing without a reservation", "The city's pages don't say how walk-up play works on its tennis courts. To ask, call the Athletics office at 727-893-7298, Monday to Friday 9 a.m. to 5 p.m."],
    ["Lights", "We list lights where the city or the tennis center says so, or where we saw light poles at the courts on aerial photos. We don't know how late they stay on at the parks."],
    ["Closed for now", "The city says the 2 tennis courts at Crescent Lake Park are closed, so we don't count them. Its page doesn't say why or for how long."]],
  "sources": [["The city's list of courts", COURTS], ["its court fees page", FEES], ["its reservation page", BOOK], ["its Crescent Lake Park page", CRESCENT], ["the St. Petersburg Tennis Center's site", T + "courts/"]],
  "source_from": "the city and its tennis center",
  "source_note": "We counted the courts on aerial photos from January 2025 and on Pinellas County's 2026 photos, so a court changed since then may differ.",
  "sources_differ": ["Northwest Park: the park's page says 2 tennis courts; the city's reservation page and the 2026 photos show 4",
    "Walter Fuller Park: the city's page says 4 pickleball courts; the 2026 photos show 6",
    "Riviera Bay Park: the court is on the city's reservation page and on the photos; the park's own page is nearly empty",
    "North Shore Park: the federal protected areas map (PAD-US, https://doi.org/10.5066/P96WBCHS) calls this ground Elva Rouse Park; the city lists the courts at North Shore Park",
    "Woodlawn Park: school use and the rebuild plan are from the St. Pete Catalyst, May 30, 2025; the 2026 photos still show the 4 old courts"],
  "labels": [["Downtown", 27.7713577, -82.6403870], ["Tyrone", 27.7933825, -82.7327320], ["Gulfport", 27.7483613, -82.7034334], ["Kenneth City", 27.8155812, -82.7201004], ["Gateway", 27.8786598, -82.6407163]],
  "parks": parks, "schools": [],
  "left_off": {"Crescent Lake Park": "2 courts, closed according to the city's park page; look again", "Bay View Park": "not on the city's list of tennis courts"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit, sum(r["lit"] for r in parks)) == (70, 16, 14, 61), (courts, len(parks), lit)
(HERE / "fl-st-petersburg.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
