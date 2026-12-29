"""Savannah public courts -> _build/cities/ga-savannah.json, which build_city_pages.py reads.
Places, addresses, court counts, lights, hours and prices: the City of Savannah's tennis page, park list, news, council papers
and revenue ordinance, and Chatham County's park pages. Counts were compared with aerial photos from July and September 2025.
Lake Mayer Park: the county's page says eight tennis courts, the photos show four, so we count four. Pins are ours. All read Dec 28, 2026.
School and college courts, private clubs, apartments and resorts are left out.
Run: python3 -I _build/cities/make_savannah.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.savannahga.gov/"
A = "https://agenda.savannahga.gov/"
K = "https://parks.chathamcountyga.gov/parks/park/"
TENNIS, PARKS, FORSYTH = C + "813/Tennis-Program", C + "351/Parks-Playgrounds", C + "m/newsflash/home/detail/3384"
FEES26 = C + "DocumentCenter/View/37555/2026_Revenue_Ordinance_Amended_FINAL"
FEES27 = A + "content/files/2027_revenue_ordinance__1.pdf"
COUNCIL = A + "publishing/may-28-2026-city-council-regular-meeting/1583_12348.html"

CENTERS, LIT, DAY, ASK = "City tennis centers", "Other courts with lights", "Neighborhood courts", "Worn courts: call before you go"
COUNTY = "912-652-6780"
# name, lat, lon, address, courts, courts with lights, note, page, phone
ROWS = {
  CENTERS: [
    ("Bacon Park Tennis Complex", 32.0093831, -81.0776638, "6262 Skidaway Rd", 16, 16, "Open Monday to Thursday 8 a.m. to 9 p.m., Friday 8 a.m. to 4 p.m., Saturday 8 a.m. to 3 p.m. and Sunday noon to 6 p.m. The city highly recommends booking ahead", TENNIS, "912-351-3850"),
    ("Daffin Park Tennis Complex", 32.0464754, -81.0820447, "1001 E Victory Dr", 9, 3, "The 3 hard courts have lights and the 6 clay courts don't. Open Monday to Thursday 8 a.m. to 8 p.m. in summer and to 6 p.m. in winter, Friday and Saturday 8 a.m. to 4 p.m. and Sunday noon to 6 p.m. The city highly recommends booking ahead", TENNIS, "912-351-3851"),
  ],
  LIT: [
    ("Forsyth Park", 32.0652915, -81.0965911, "Drayton St and Park Ave", 4, 4, "Rebuilt in 2026 and open again since September. Open from dawn to 9 p.m., with the lights on from 6 to 9 p.m. every day. To reserve, call the Bacon Park center", FORSYTH, "912-351-3850"),
    ("Lake Mayer Community Park", 31.99172, -81.08735, "1850 E Montgomery Crossroads", 4, 4, "A county park, open 8 a.m. to 9 p.m. every day. Pickleball has its own courts here. The county takes reservations by phone on weekdays", K + "lake-mayer", COUNTY),
  ],
  DAY: [
    ("Forrest Hills Playground", 32.0214069, -81.0759532, "4901 Skidaway Rd", 2, 0, "The city's page doesn't mention lights. It lists pickleball here too", TENNIS, None),
    ("Kennedy Park", 32.0729501, -81.1256777, "905 Collat Ave", 2, 0, "On the city's tennis page as Carver Heights, with no mention of lights. The city lists pickleball here too", TENNIS, None),
  ],
  ASK: [
    ("Retha Mae McCoy Community Park", 32.0633751, -81.0434353, "240 Riverview Dr", 2, 0, "A county park, open from 8 a.m. to dusk. The courts are old, bare asphalt, and we couldn't see nets on a photo from September 2025", K + "retha-mae-mccoy", COUNTY),
  ],
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, note, page, phone in rows:
        r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "area": area, "note": note, "url": page}
        if lit:
            r["lights"] = True
        if phone:
            r["phone"] = phone
        parks.append(r)

city = {
  "city": "Savannah", "state": "GA", "gov": "City of Savannah", "checked": "2026-12-28",
  "parks_word": "parks",
  "groups": list(ROWS), "locality": {g: "Savannah" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Savannah, Georgia: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} parks in Savannah, Georgia: which have lights, what the city charges and how to reserve one. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Savannah, Georgia. Four of those parks have lights.",
    "sub": "The city's fee list says $10 an hour for city residents and $15 for everyone else. It doesn't say which parks that covers, so ask when you call.",
  },
  "book": {
    "url": TENNIS, "text": "The city's tennis page", "phone": "912-351-3850",
    "more": [["2026 fee list (PDF)", FEES26]],
  },
  "rules": [
    ["Reserving", "The city highly recommends reserving at Bacon Park and Daffin Park. Call the center you want to play at. The Bacon Park center takes reservations for Forsyth Park too."],
    ["Prices", "The city's 2026 fee list charges $10 an hour for a tennis court, or $15 if you live outside the city. The 2027 list that went to the city council in December has the same prices."],
    ["County parks", "Lake Mayer and Retha Mae McCoy are Chatham County parks. To reserve, call the county at 912-652-6780 on weekdays, 8 a.m. to 5 p.m. We found no tennis price on the county's park pages."],
    ["Covered courts just outside the city", "L. Scott Stell Community Park, at 195 Scott Stell Rd, has four tennis courts under a roof, with lights and fans. It's a county park, open 8 a.m. to 9 p.m. every day. Those courts aren't counted on this page."],
    ["Not counted: Cloverdale", "The city's park list still names tennis courts at Cloverdale. On photos from 2025 the slab is broken and overgrown, with no lines."],
  ],
  "sources": [
    ["City of Savannah: tennis courts, hours and phone numbers", TENNIS],
    ["City of Savannah: parks and playgrounds", PARKS],
    ["City of Savannah: Forsyth Park tennis courts, September 2026", FORSYTH],
    ["City of Savannah: council paper on the Forsyth Park courts, May 28, 2026", COUNCIL],
    ["City of Savannah: 2026 fee list (PDF)", FEES26],
    ["City of Savannah: 2027 fee list (PDF)", FEES27],
    ["Chatham County: Lake Mayer Community Park", K + "lake-mayer"],
    ["Chatham County: Retha Mae McCoy Community Park", K + "retha-mae-mccoy"],
    ["Chatham County: L. Scott Stell Community Park", K + "l-scott-stell"],
  ],
  "source_from": "the city and Chatham County",
  "source_note": "We compared the counts with aerial photos from July and September 2025, and with satellite pictures through December 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Lake Mayer Community Park: the county's page says eight tennis courts with lights. On the 2025 photos we see four tennis courts and a separate block of pickleball courts, so we count four.",
    "Cloverdale: on the city's park list, but not on its tennis page.",
  ],
  "labels": [
    ["Historic District", 32.0772, -81.0950],
    ["Windsor Forest", 31.9755, -81.1400],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Cloverdale": "The slab is broken and overgrown on photos from July and September 2025",
    "L. Scott Stell Community Park": "Just outside the city limits; named in a rule on the page",
    "School and college courts": "Not on the city's or the county's list of public courts",
    "Club, resort and apartment courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (39, 7, 27), tot
assert sum(1 for r in parks if r["lit"]) == 4
(HERE / "ga-savannah.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ga-savannah.json", tot)
