"""Albany, New York public courts -> _build/cities/ny-albany.json, which build_city_pages.py reads.
Places: the city's Parks table ticks tennis at 11 parks. Black Lives Matter Park is left out: the spring 2024 photo shows only a basketball court there.
Counts: New York State aerial photos from spring 2024, checked against Esri's from March 24, 2024. The city's Lincoln Park plan also says three.
Ridgefield Park: eight red clay courts that Albany Tennis Club runs in a city park. Guests pay $20 a visit.
Washington and Lincoln parks: the narrow courts with a wall are handball courts, so they aren't counted.
Westland Hills: a local newsletter said in April 2026 that the four courts were resurfaced; satellite pictures show the colour changing in summer 2025.
Hoffman Park: the community center is being rebuilt; satellite pictures show the courts' colour unchanged through 2026.
Lights: photos show floodlight poles at Washington Park and likely ones at Lincoln Park. The city's pages don't mention them, so lit is 0.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_albany_ny.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
A = "https://www.albanyny.gov/"
PARKS = A + "878/Parks"
HOURS = A + "1894/Parks-Beautification"
REC = A + "867/Recreation"
RES = A + "880/Facility-Reservations"
CENTERS = A + "879/REC-Centers"
PLAN = A + "797/Lincoln-Park-Master-Plan"
NEWS21 = A + "DocumentCenter/View/6238/REC-Summer-2021-Newsletter-Final?bidId="
CLUB = "https://www.albanytennisclub.com/membership"
CLUBAB = "https://www.albanytennisclub.com/about"
LOVE = "https://www.15love.org/programs/tennis/"
PB518 = "https://pickleball518.kit.com/posts/518-covered-courts-open-in-east-greenbush-and-more-local-pickleball-news"
WAMC = "https://www.wamc.org/news/2023-07-02/albany-announces-first-dedicated-pickleball-facility"

# name, lat, lon, address, zip, courts, note
ROWS = [
  ("Ridgefield Park", 42.65965, -73.78750, "316 Partridge St", "12208", 8, "Red clay courts run by Albany Tennis Club. Guests pay $20 a visit. The season is mid-May to mid-October"),
  ("Washington Park", 42.65768, -73.77570, "Near Madison Ave and New Scotland Ave", "12203", 6, "Five courts in a row and one just northeast of them. The two courts with walls next to them are for handball"),
  ("Westland Hills Park", 42.68045, -73.79690, "Between Colvin Ave and Brevator St", "12206", 4, "Two pairs of courts. A local newsletter said in April 2026 that they'd been resurfaced, with lines for tennis and pickleball"),
  ("Arbor Hill Park", 42.66425, -73.75315, "47 Lark St", "12210", 3, "Next to the Arbor Hill Community Center"),
  ("Lincoln Park", 42.64596, -73.77045, "Near Delaware Ave and Morton Ave", "12202", 3, "Three courts in a line. The narrow one with a wall beside them is for handball"),
  ("Hoffman Park", 42.63770, -73.77667, "7 Hoffman Ave", "12209", 2, "Next to a community center that's being rebuilt. The courts still showed on satellite pictures from 2026, but check before a special trip"),
  ("Hackett Park", 42.67190, -73.74134, "Near N Pearl St and N 1st St", "12204", 1, "One court next to basketball"),
  ("Krank Park", 42.63572, -73.76515, "1st Ave, near Elmendorf St", "12202", 1, "One court next to basketball"),
  ("Mater Christi Park", 42.64784, -73.84110, "New Scotland Ave, by the Mater Christi Pool", "12208", 1, "A blue court between the playground and basketball"),
  ("Rosemont Park", 42.67587, -73.80171, "Brevator St, near Rosemont St", "12203", 1, "One court next to basketball"),
]
parks = [{"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": 0, "reserve": 0, "walkon": 0, "note": t} for n, la, lo, ad, z, c, t in ROWS]

city = {"city": "Albany", "state": "NY", "gov": "the City of Albany", "checked": "2026-12-31", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Albany, New York: map, hours and court counts",
    "desc": "{courts} tennis courts at {parks} city parks in Albany, New York: where they are, how many courts each has, when they're open, which ones cost money and where to play indoors. Checked {date}.",
    "lead": "{courts} outdoor courts at {parks} city parks in Albany, New York. Twenty-two are regular park courts, and Washington Park has the most of those with six. The other eight are clay courts in Ridgefield Park, where guests of Albany Tennis Club pay $20 a visit.",
    "sub": "City parks open at sunrise. They close at 11 p.m. from May to October and at 10 p.m. the rest of the year.",
    "day_head": "City park courts",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "The closest indoor club is in Latham, just north of Albany. SPORTIME in Schenectady has six indoor courts, and non-members can play there with a free account."},
  "indoor_miles": 8, "indoor_pages": [["New York", "/indoor-tennis/new-york/"]],
  "book": {"url": PARKS, "text": "City parks page", "phone": "518-434-5699"},
  "rules": [
    ["Hours", "Every city park opens at sunrise. Closing time is 11 p.m. from May to October and 10 p.m. from November to April."],
    ["Clay courts at Ridgefield Park", "Albany Tennis Club runs these eight courts and says the public can book one. Guests pay $20 a visit and need shoes made for clay. The courts close from 1 to 3 p.m. every day for watering. Call 518-438-8846 to hear if they're open that day."],
    ["Lights", "Photos from spring 2024 show floodlight poles at Washington Park, and what look like light poles at Lincoln Park. The city's pages don't say if the lights work, so plan on daylight."],
    ["Reserving a court", "We found no way to reserve a regular tennis court on the city's pages, and no price for walking on to play. To ask, call the city's recreation department at 518-434-5699."],
    ["Pickleball lines", "The city said in 2021 that it had put pickleball lines on tennis courts at Arbor Hill, Hoffman, Mater Christi, Washington and Westland Hills parks. Capital Hills Golf Course has four courts just for pickleball."],
    ["Lessons", "15-LOVE, a local nonprofit, gives free tennis lessons to kids ages 4 to 18. They're outdoors in Albany and nearby cities from June to August, with classes for adults in summer too."],
    ["Black Lives Matter Park", "The city's park list shows tennis here, but we saw only a basketball court on a photo from spring 2024. We don't count it."],
    ["School courts", "Albany High School and Myers Middle School have eight courts each. We found nothing official about public play on them, so they aren't counted here."]],
  "sources": [["City of Albany: parks and what each one has", PARKS], ["City of Albany: park hours", HOURS], ["City of Albany: recreation", REC], ["City of Albany: facility reservations", RES],
    ["City of Albany: community centers", CENTERS], ["City of Albany: Lincoln Park master plan", PLAN], ["City of Albany: summer 2021 recreation newsletter (PDF)", NEWS21],
    ["Albany Tennis Club: membership and guests", CLUB], ["Albany Tennis Club: hours and rules", CLUBAB], ["15-LOVE: tennis program", LOVE],
    ["Pickleball518: Westland Hills Park courts, April 2026", PB518], ["WAMC: pickleball courts at Capital Hills", WAMC]],
  "source_from": "these public pages",
  "source_note": "We also counted every court on aerial photos from spring 2024, the newest clear ones we could find.",
  "labels": [["I-90", 42.7025, -73.8486], ["I-87", 42.6539, -73.8190], ["Western Ave", 42.6708, -73.8055], ["Central Ave", 42.6700, -73.7785], ["Delaware Ave", 42.6378, -73.7902]],
  "parks": parks, "schools": [],
  "left_off": {"Black Lives Matter Park, 484 Livingston Ave": "Ticked for tennis on the city's list, but only a basketball court on the spring 2024 photo",
    "Albany High School (8) and Myers Middle School (8)": "We found no page that says the public may just walk on",
    "The Albany Academy and Academy of the Holy Names": "Private schools",
    "University at Albany": "About nine courts on the map; we found no page about public use",
    "Capital Hills Golf Course": "Four pickleball courts, no tennis"}}
got = (sum(r["courts"] for r in parks), len(parks))
assert got == (30, 10), got
assert got[0] - 8 == 22
(HERE / "ny-albany.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
