"""Charleston public courts -> _build/cities/sc-charleston.json, which build_city_pages.py reads.
Places, addresses, court counts, lights, hours and rules: the City of Charleston's tennis, pickleball and park pages.
LTP Daniel Island's counts and prices: its own tennis page. St. Andrew's: the park district's own pages, courts counted by us.
Counts were compared with aerial photos from October 21 and November 6, 2025. Pins are ours. All read Dec 28, 2026.
School and college courts, private clubs and neighborhood association courts are left out.
Run: python3 -I _build/cities/make_charleston.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.charleston-sc.gov/"
D = C + "Facilities/Facility/Details/"
LIST, TENNIS, PICKLE = C + "2075/Tennis-Courts", C + "1760/Tennis", C + "2584/Pickleball"
LTP = "https://ltpchs.com/tennis/"
SAPP = "https://www.standrewsparks.info/tennis"
FOREST = "https://www.live5news.com/2026/06/16/charleston-rebuild-park-aquatic-center-with-38m-project/"
MAYFEE = C + "DocumentCenter/View/40833"
MINUTES = C + "AgendaCenter/ViewFile/Minutes/_02192026-10694"
PERMIT = C + "DocumentCenter/View/36612"
BID = C + "bids.aspx?bidID=892"

PAY, FREE_LIT, FREE_DAY, ASK = "Tennis centers where you pay", "Free city courts with lights", "Free city courts without lights", "Call before you go"
# name, lat, lon, address, courts, courts with lights, tennis courts with pickleball lines, note, page, phone, town
ROWS = {
  PAY: [
    ("Peggy Bohne Tennis Center", 32.78188, -79.99649, "19 Farmfield Ave", 15, 15, 0, "Hard courts, open Monday to Thursday 8 a.m. to 10 p.m., Friday 8 a.m. to 7 p.m., Saturday 8 a.m. to 2 p.m. and Sunday 10 a.m. to 6 p.m. It used to be called the Charleston Tennis Center. The city's page says there is a nominal fee and recommends reserving", D + "Peggy-Bohne-Tennis-Center-38", "843-769-8258", None),
    ("Maybank Tennis Center", 32.75265, -79.98269, "1880 Houghton Dr", 13, 8, 0, "8 hard courts, the ones the city lists with lights, and 5 clay courts. You can rent by the hour or buy a yearly membership. It closes from noon to 2 p.m. Monday to Friday", D + "Maybank-Tennis-Center-70", "843-406-8814", None),
    ("LTP Daniel Island", 32.86187, -79.90183, "161 Seven Farms Dr", 20, 20, 0, "City-owned and run by LTP, which lists 14 clay and 6 hard courts. Without a membership, hard courts are $10 an hour and clay courts $15, booked the same day", LTP, "843-849-5300", None),
  ],
  FREE_LIT: [
    ("Moultrie Playground", 32.77604, -79.94201, "41 Ashley Ave", 6, 6, 0, "Pickleball has its own courts here", D + "Moultrie-Playground-20", None, None),
    ("Jack Adams Tennis Center", 32.79465, -79.95575, "209 Congress St", 6, 6, 0, None, D + "Jack-Adams-Tennis-Center-74", None, None),
    ("Bees Landing Recreation Center", 32.83129, -80.09505, "1580 Ashley Gardens Blvd", 6, 6, 0, "The city's list calls these the Arthur B. Schirmer Jr. Tennis Center", D + "Bees-Landing-Recreation-Center-5", None, None),
    ("Alan Fleming Tennis Complex", 32.72552, -80.08423, "1727 Bozo Ln", 6, 6, 0, "In Johns Island Park. The courts had cracks early in 2026, and the city had them on its list to be updated", D + "Johns-Island-Park-66", None, "Johns Island"),
    ("Mary Utsey Park", 32.81815, -79.99874, "1350 Orange Grove Rd", 2, 2, 0, "Also called Orange Grove Playground. The city lists pickleball lines here", D + "Mary-UtseyOrange-Grove-Playground-72", None, None),
    ("Parkshore Park", 32.82421, -79.98861, "1 Windsor Pl", 2, 2, 0, "In August 2026 the city asked for bids to build four pickleball courts in this park", D + "Parkshore-Park-23", None, None),
    ("Harborview / Fort Johnson Park", 32.74089, -79.91647, "625 Harborview Rd", 2, 2, 0, None, D + "HarborviewFt-Johnson-Park-77", None, None),
    ("Freedom Park", 32.84991, -79.91151, "985 Barfield St", 2, 2, 0, "On Daniel Island. The lights go out at 9 p.m. here", D + "Freedom-Park-52", None, None),
  ],
  FREE_DAY: [
    ("Lenevar Park", 32.80439, -80.0029, "1309 S Lenevar Dr", 4, 0, 2, None, D + "Lenevar-Park-75", None, None),
    ("Corinne Jones Playground", 32.80853, -79.95864, "131 Peachtree St", 2, 0, 0, "Also called Hester Park. The city lists pickleball lines here", D + "Corinne-Jones-Playground-Hester-Park-39", None, None),
    ("Hazel Parker Playground", 32.77416, -79.92692, "70 E Bay St", 1, 0, 0, "In August 2026 the city asked for bids to rebuild this court, so it may be closed for a while. Check before you go", D + "Hazel-Parker-Playground-1", None, None),
    ("Thomas Johnson Playground", 32.71368, -79.95835, "1443 Secessionville Rd", 1, 0, 0, "Also called Westchester. Trees hide most of this court on aerial photos, so we couldn't check its condition", D + "Thomas-Johnson-Playground-Westchester-58", None, None),
  ],
  ASK: [
    ("St. Andrew's Parks & Playground", 32.79718, -80.00256, "1095 Playground Rd", 11, 0, 0, "Run by a separate park district, not the city. Its website posts court hours but no price and no rule on walking on, so ask first. Courts are open Monday to Thursday 7 a.m. to 10 p.m., and until 8 p.m. the other days", SAPP, "843-763-4360", None),
  ],
}
parks = []
for group, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pickle, note, page, phone, town in rows:
        r = {"name": name, "area": group, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
             "reserve": 0, "walkon": courts if group in (FREE_LIT, FREE_DAY) else 0}
        if lit:
            r["lights"] = True
        if note:
            r["note"] = note
        if pickle:
            r["pickleball"] = pickle
        if page:
            r["url"] = page
        if phone:
            r["phone"] = phone
        if town:
            r["town"] = town
        parks.append(r)

city = {
  "city": "Charleston", "state": "SC", "gov": "City of Charleston", "checked": "2026-12-28",
  "parks_word": "parks and tennis centers",
  "groups": list(ROWS), "locality": {g: "Charleston" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Charleston, South Carolina: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} parks and tennis centers in Charleston, South Carolina: which are free, which have lights and what the tennis centers cost. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks and tennis centers in Charleston, South Carolina. Eleven of those places have lights.",
    "sub": "Twelve city parks are free, first come, first served. The three tennis centers charge: LTP Daniel Island is $10 an hour on hard courts and $15 on clay if you aren't a member.",
  },
  "book": {
    "url": LIST, "text": "The city's court list",
    "more": [["LTP Daniel Island prices", LTP], ["Maybank memberships (PDF)", MAYFEE]],
  },
  "rules": [
    ["Free courts", "The city says its public courts are free and first come, first served. That covers the twelve parks in the two free groups on this page."],
    ["Hours", "Courts with lights are open from dawn to 10 p.m., and courts without lights from dawn to dusk. At Freedom Park the lights go out at 9 p.m."],
    ["Peggy Bohne and Maybank", "You can rent a court by the hour at both. The city's pages don't give the hourly price, so ask when you call."],
    ["Maybank memberships", "A year on the hard courts is $100 for city residents and $200 for everyone else. With the clay courts it's $240 or $480. Seniors pay less, and anyone 18 or under plays free on the hard courts."],
    ["LTP Daniel Island", "Members can book 3 days ahead. Everyone else books the same day. The city's page says the center closes for the week of its pro tournament, and on some holidays."],
    ["Groups and lessons", "Organized use of a city court needs a permit: $25 an hour for each court plus an application fee, and double for people who live outside the city."],
    ["Pickleball", "The city lists pickleball lines on tennis courts at Lenevar Park, Mary Utsey Park and Corinne Jones. You play over the tennis nets there."],
    ["Closed: Forest Park", "The two courts on Playground Road aren't counted. The park closed in July 2026 for a rebuild that was expected to take 18 months, and the plans include the tennis courts."],
  ],
  "sources": [
    ["City of Charleston: tennis courts, hours and lights", LIST],
    ["City of Charleston: tennis", TENNIS],
    ["City of Charleston: pickleball", PICKLE],
    ["City of Charleston: Maybank memberships (PDF)", MAYFEE],
    ["City of Charleston: park permit fees (PDF)", PERMIT],
    ["City of Charleston: Hazel Parker court bid", BID],
    ["City of Charleston: Parkshore pickleball bid", C + "bids.aspx?bidID=891"],
    ["City of Charleston: Recreation Committee minutes, February 19, 2026 (PDF)", MINUTES],
    ["LTP Daniel Island: tennis", LTP],
    ["St. Andrew's Parks & Playground: tennis", SAPP],
    ["Live 5 News: Forest Park rebuild, June 16, 2026", FOREST],
  ],
  "source_from": "these public pages",
  "source_note": "We compared the counts with aerial photos from October 21 and November 6, 2025, and with satellite pictures through December 2026. Trees hid part of the courts at Bees Landing and Thomas Johnson. St. Andrew's doesn't give a count, so we counted its courts on the November photo. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "LTP Daniel Island: its own page says 14 clay and 6 hard courts; the city's list says 13 clay, 6 hard and 4 quick start courts. On the October 21, 2025 photo we could make out only three full-size hard courts beside the pickleball courts.",
    "Peggy Bohne Tennis Center: the city's court list still uses the old name, Charleston Tennis Center.",
    "Freedom Park: the city's court list says 2365 Daniel Island Drive; its park page says 985 Barfield Street.",
    "Parkshore Park: the city writes 1 Windsor Place; the Census and OpenStreetMap call the street Windsor Drive.",
    "Total: the city's tennis page says 87 courts, 74 with lights; its court list adds up to a different number.",
  ],
  "labels": [
    ["Daniel Island", 32.8725, -79.9200],
    ["James Island", 32.7277, -79.9500],
    ["West Ashley", 32.8150, -80.0480],
    ["Johns Island", 32.7440, -80.0600],
    ["Cainhoy", 32.9302, -79.8537],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Forest Park": "Closed since July 2026 for a rebuild; bare earth on satellite pictures from October and November 2026",
    "School and college courts": "Not on the city's list of public courts",
    "Neighborhood and club courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (99, 16, 75), tot
assert sum(1 for r in parks if r["lit"]) == 11
assert len(ROWS[FREE_LIT]) + len(ROWS[FREE_DAY]) == 12
(HERE / "sc-charleston.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("sc-charleston.json", tot)
