"""Metro Nashville Parks and Recreation courts -> _build/cities/tn-nashville.json, which build_city_pages.py reads.
Parks and lights: the city's tennis page (updated May 26, 2026). Addresses: its park list and its field and community center pages.
Tennis center prices, hours and booking rules: the city's Centennial Sportsplex and Hadley pages. Pickleball: its pickleball page. Closed courts: its closures page (updated December 21, 2026).
Courts were counted by eye on aerial photos from January 2025 to January 2026. Pins are ours. All read Dec 26, 2026.
Other school courts, college courts and private courts inside the outline are left out.
Run: python3 -I _build/cities/make_nashville.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://www.nashville.gov/departments/parks"
TENNIS, RULES, PICKLE, CLOSED, LIST = P + "/athletics/tennis", P + "/athletics/court-rules", P + "/athletics/pickleball", P + "/about-us/parks-and-recreation-closures", P + "/parks"
PLEX = P + "/centennial-sportsplex/tennis"
HADLEY = P + "/community-centers-and-recreation/regional-recreation-centers/hadley/tennis"
Y, N = True, False      # lights: the city's tennis page says yes, or no (Parkwood: "Not available")

# name, lat, lon, address, courts, lights, courts with pickleball lines, note, page, phone
ROWS = [
  ("Cane Ridge Park", 35.99118, -86.62263, "419 Battle Rd", 4, Y, 0, None),
  ("Cedar Hill Park", 36.27491, -86.74502, "860 Old Hickory Blvd", 3, Y, 3, "Bring your own pickleball net"),
  ("Centennial Sportsplex", 36.15069, -86.81013, "224 25th Ave N", 12, Y, 0, "Reserve by phone, $10 an hour. Indoor courts and separate pickleball courts too", PLEX, "615-862-8490"),
  ("Charlotte Park", 36.15377, -86.87191, "6031 Deal Ave", 3, Y, 0, "Surface looked old in May 2025"),
  ("Hadley Park", 36.16699, -86.82378, "1037B 28th Ave N", 9, Y, 0, "Reserve by phone, $7 an hour. Practice wall, and indoor courts too", HADLEY, "615-862-8395"),
  ("Hartman Park", 36.20992, -86.82558, "2801 Tucker Rd", 2, Y, 0, None),
  ("Joelton Park", 36.31635, -86.86957, "21 Joelton Community Center Rd, Joelton", 3, Y, 0, "Joelton School on the city's tennis list"),
  ("Madison Park", 36.26675, -86.70172, "510 Cumberland Ave, Madison", 2, Y, 0, "The city lists 4, but 2 were basketball courts on our January 2025 photo. Lines for 2 pickleball courts, bring your own net"),
  ("McFerrin Park", 36.18233, -86.76837, "301 Grace St", 2, Y, 0, None),
  ("Reservoir Park", 36.13677, -86.77976, "824 Argyle Ave", 1, Y, 0, None),
  ("Richland Park", 36.15159, -86.84331, "4601 Charlotte Pike", 4, Y, 4, "Tennis goes first on courts 1 and 2, pickleball on 3 and 4"),
  ("Seven Oaks Park", 36.10944, -86.69640, "3474 McGavock Pike", 2, Y, 0, "4 pickleball courts beside them"),
  ("Shelby Park", 36.17010, -86.73542, "401 S 20th St", 4, Y, 4, "The city says the upper courts are closed for maintenance for now"),
  ("Ted Rhodes Park", 36.19297, -86.81750, "720 Mainstream Dr", 3, Y, 0, None),
  ("Two Rivers Park", 36.18764, -86.67788, "3150 McGavock Pike", 6, Y, 0, "By McGavock High School. Surface looked very worn in April 2025, with faint lines"),
  ("Whites Creek High School", 36.27525, -86.81991, "7277 Old Hickory Blvd, Whites Creek", 6, Y, 0, "On the city's list of public courts. Surface looked old in February 2025"),
  ("Bordeaux Gardens Park", 36.17862, -86.83970, "Snell Blvd and Panorama Dr", 2, N, 0, "Surface looked worn in May 2025"),
  ("Elmington Park", 36.13298, -86.82284, "3531 West End Ave", 2, N, 0, None),
  ("Fannie Mae Dees Park", 36.13631, -86.80650, "2400 Blakemore Ave", 3, N, 0, None),
  ("Green Hills Park", 36.09611, -86.80382, "1200 Lone Oak Rd", 3, N, 0, "Surface looked worn in May 2025"),
  ("Parkwood Park", 36.23578, -86.77076, "3220 Vailview Dr", 2, N, 0, "The city's list says \"not available\", but our May 2025 photo shows 2 newly painted courts"),
  ("Watkins Park", 36.16248, -86.79874, "616 17th Ave N", 3, N, 0, None),
  ("Woodmont Park", 36.11898, -86.83550, "912 Estes Rd", 1, N, 0, None),
]
OFF = {"Isaac Litton school park": "the city's list still says 2 tennis courts; the January 2025 photo shows 6 pickleball courts and no tennis", "Cleveland Park": "closed while the courts are rebuilt (closures page, December 21, 2026)",
  "Sevier Park": "closed for repairs (closures page, December 21, 2026)", "Whitfield Park": "the old courts are a parking lot now", "Granbery": "on an elementary school's grounds and not on the city's tennis list", "Old Hickory": "pickleball only on the city's lists"}

parks = []
for name, lat, lon, address, courts, lights, pickle, note, *more in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0}
    if pickle: r["pickleball"] = pickle
    if note: r["note"] = note
    if more: r["url"], r["phone"] = more
    parks.append(r)

city = {"city": "Nashville", "state": "TN", "gov": "Metro Nashville", "checked": "2026-12-26", "parks_word": "city parks and schools", "indoor_miles": 21,
  "words": {"title": "Public tennis courts in Nashville: map, lights, how to reserve",
    "desc": "{courts} public tennis courts at {parks} places in Nashville, TN: which have lights, which you can reserve and what they cost, and which are closed right now. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places, and 16 of them have lights.", "sub": "Most are first come, first served. At two tennis centers you can reserve by phone, from $7 an hour.",
    "lit_head": "Courts with lights", "day_head": "Courts with no lights listed",
    "indoor_head": "Indoor tennis centers nearby", "indoor": "Places that rent indoor courts by the hour, no membership needed. Two are city centers. The third is in Franklin, about 20 miles south."},
  "book": {"url": TENNIS, "text": "City tennis page", "phone": "615-862-8490", "more": [["Centennial Sportsplex", PLEX], ["Hadley Park", HADLEY]]},
  "rules": [
    ["First come, first served", "That's the rule on city park courts. If others are waiting, you can play for an hour and a half from when you started."],
    ["Reserving", "Two tennis centers take bookings by phone: Centennial Sportsplex (615-862-8490) and Hadley Park (615-862-8395). At the Sportsplex you can book 3 days ahead, or 7 if you're a member. You pay when you book. Call before you go, because leagues and tournaments take courts too."],
    ["Price", "Outdoor courts are $10 an hour at the Sportsplex and $7 at Hadley Park. Indoor courts are $25 and $15. That's per court, not per person. Paying by credit card adds 2.3%. Cancel 24 hours ahead to get a credit at the Sportsplex or a refund at Hadley Park."],
    ["Hours", "The Sportsplex is open 5 am to 9 pm Monday to Thursday, 5 am to 7 pm Friday, 8 am to 5 pm Saturday and 10 am to 4 pm Sunday (to 7 pm in winter). Hadley Park is open 8 am to 8 pm Monday to Thursday, 8 am to 7 pm Friday and 9 am to 2 pm Saturday, and on Sunday only if you've reserved."],
    ["Closed right now", "The city's closures page, updated December 21, 2026, says the courts at Sevier Park are closed for repairs and those at Cleveland Park are closed too. We don't count either here. The upper courts at Shelby Park are closed for maintenance."],
    ["Pickleball", "Richland, Shelby, Cedar Hill and Madison have pickleball lines on tennis courts, so bring a net. Litton is still on the city's tennis list, but our January 2025 photo shows only pickleball courts there."]],
  "sources": [["The city's tennis page", TENNIS], ["its court rules", RULES], ["Centennial Sportsplex", PLEX], ["Hadley Park", HADLEY], ["its pickleball page", PICKLE], ["its closures page", CLOSED], ["its park list", LIST]],
  "source_note": "Lights are the city's own list. We counted the courts on aerial photos from January 2025 to January 2026, and left out the 8 small courts for young children at the Sportsplex.",
  "sources_differ": ["Hadley Park: the city says 9 outdoor courts, we see 10 on the May 2025 photo; the page uses 9", "Madison Park: the city's list says 4, the January 2025 photo shows 2 tennis courts and 2 basketball courts", "Sportsplex 19 and Hadley 13 on the city's list include small or indoor courts"],
  "labels": [["Downtown", 36.1627, -86.7816], ["East Nashville", 36.1950, -86.7450], ["Madison", 36.2650, -86.7150], ["Donelson", 36.1650, -86.6650], ["Hermitage", 36.1900, -86.6100], ["Antioch", 36.0600, -86.6500], ["Bellevue", 36.0750, -86.9400], ["Joelton", 36.3200, -86.8800], ["Green Hills", 36.1050, -86.8150], ["Bordeaux", 36.2050, -86.8500]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (82, 23, 16), (courts, len(parks), lit)
(HERE / "tn-nashville.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
