"""Redmond, Washington public courts -> _build/cities/wa-redmond.json, which build_city_pages.py reads. Four city parks, two middle schools the city lists as open to the public, and King County's Marymoor Park.
Sources, read Jan 1, 2027: the city's park pages, its parks list (court rules), its pickleball page (school courts, lights), its Reservoir Park project page (last changed Dec 14, 2026) and King County's Marymoor Park page.
Counts: our own, by eye, on photos from Jan 27, 2025 (Apr 14, 2025 at Perrigo, a federal photo from Oct 7, 2023 at Hartman). They match the city and the county. Reservoir was rebuilt after those photos, so its three are the city's count.
Perrigo has three tennis-size courts. The city now uses the third for four pickleball courts, which it calls temporary, so we count two.
Lights: the city names them at Grass Lawn (until 10 p.m. December to February, nothing given for other months) and Perrigo. The Marymoor photo shows light poles, but the county's page closes the park at dusk and says nothing about court lights, so they count as unlit here.
Left off: Redmond High School and Evergreen Middle School (public use not confirmed), parks with pickleball courts only, private clubs, apartments and neighborhoods.
Marymoor is next to the city line, outside it. Its mailing address is Redmond.
Re-check: the noise barrier and benches at Reservoir, and the temporary pickleball courts at Perrigo.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_redmond_wa.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.redmond.gov/"
F = S + "Facilities/Facility/Details/"
PARKS, PB, RES = S + "1555/Parks", S + "1787/Pickleball", S + "2204/Reservoir-Park-Sport-Court-and-Tank"
MARY = "https://kingcounty.gov/en/dept/dnrp/nature-recreation/parks-recreation/king-county-parks/parks/marymoor"

# name, lat, lon, address, courts, lit, courts that also have pickleball lines, park page, note
ROWS = [
  ("Grass Lawn Park", 47.6694653, -122.1450682, "7031 148th Ave NE", 6, 6, 0, F + "Grass-Lawn-Park-62", "On until 10 p.m. from December to February. The city doesn't give a time for the rest of the year"),
  ("Perrigo Park", 47.6837991, -122.0819322, "9011 196th Ave NE", 2, 2, 0, F + "Perrigo-Park-66", "On until 11 p.m. from March to October and until 10 p.m. from November to February. A third court is set up for pickleball only"),
  ("Redmond Middle School", 47.6900586, -122.1183872, "10055 166th Ave NE", 6, 0, 6, None, "Open dawn to dusk. School and city programs go first"),
  ("Marymoor Park", 47.665064, -122.122507, "6046 W Lake Sammamish Pkwy NE", 4, 0, 0, MARY, "A King County park, open 8 a.m. to dusk. Parking costs $1 a day. You can walk on, or email the park to rent a court"),
  ("Rose Hill Middle School", 47.669995, -122.1584263, "13505 NE 75th St", 4, 0, 4, None, "Open dawn to dusk. School and city programs go first"),
  ("Reservoir Park", 47.685361, -122.1220177, "16317 NE 95th St", 3, 0, 3, F + "Reservoir-Park-45", "Rebuilt in 2026 on top of a water tank and open again. In December the city still had a noise barrier and benches to add"),
  ("Hartman Park", 47.6913758, -122.1059566, "17300 NE 104th St", 2, 0, 2, F + "Hartman-Park-63", "Open dawn to dusk. There's parking near the Redmond Pool"),
]
parks = []
for name, lat, lon, address, courts, lit, lines, page, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": "98052", "courts": courts, "lit": lit, "lights": bool(lit), "reserve": 0, "walkon": 0}
    if page: r["url"] = page
    if lines: r["pickleball"] = lines
    r["note"] = note
    parks.append(r)

city = {"city": "Redmond", "state": "WA", "gov": "the City of Redmond", "checked": "2027-01-01", "parks_word": "places", "indoor_miles": 6.3,
  "words": {"title": "Public tennis courts in Redmond, Washington: map, lights and hours",
    "desc": "{courts} public tennis courts at {parks} places in Redmond, Washington: which have lights, when they're open, and where to play indoors nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Redmond, Washington: four city parks, two middle schools and King County's Marymoor Park. Eight of the courts have lights.",
    "sub": "You can walk on to any court that isn't being used for a program or a rental. If others are waiting at a city or school court, you can play for one hour. The three courts at Reservoir Park are open again after being rebuilt.",
    "lit_head": "Courts with lights", "day_head": "Daytime courts",
    "indoor_head": "Indoor tennis near Redmond",
    "indoor": "Places in Redmond, Kirkland and Bellevue where non-members can play. Robinswood was closed in December after a power outage, so call before you go. At Bay Club you need a member to bring you."},
  "indoor_pages": [["Washington", "/indoor-tennis/washington/"]],
  "book": {"url": PARKS, "text": "The city's parks page", "phone": "425-556-2300",
    "more": [["Marymoor Park", MARY]]},
  "rules": [
    ["Getting a court", "City and school courts are walk-on. We didn't find a way to reserve one, or a charge to play. City programs go first."],
    ["Time limit", "At the city's parks and the two middle schools, you can play for one hour if others are waiting."],
    ["Lights", "The city lists court lights only at Grass Lawn and Perrigo. Everywhere else, plan to finish by dusk."],
    ["Marymoor Park", "These four courts belong to King County. You can walk on, or rent one through the park office at 206-477-7275. Parking is $1 a day, and the light rail stops at Marymoor Village."],
    ["Middle schools", "The courts at Redmond and Rose Hill middle schools can't be reserved by the public. The school district and the city use them first."],
    ["Lessons", "The city doesn't allow private lessons on its park courts."],
    ["Pickleball", "Perrigo Park's third court is now four pickleball courts, which the city calls temporary. The courts at Hartman, Reservoir and both middle schools have lines for both sports."],
    ["Other courts", "Redmond High School has courts too. We couldn't confirm when the public can use them, so they aren't counted here."]],
  "sources": [["City of Redmond: parks and court rules", PARKS], ["City of Redmond: pickleball and school courts", PB], ["City of Redmond: Reservoir Park courts", RES], ["City of Redmond: Grass Lawn Park", F + "Grass-Lawn-Park-62"], ["City of Redmond: Perrigo Park", F + "Perrigo-Park-66"], ["King County: Marymoor Park", MARY]],
  "source_from": "city and county public pages",
  "source_note": "We also counted the courts on aerial photos from 2023 and 2025. Reservoir Park was rebuilt after that, so its three courts are the city's count. The city's own page for that park still said it was closed on January 1, but its newer project page says the courts are open. Photos show light poles at Marymoor Park, but the county's page doesn't mention lights.",
  "labels": [["Redmond Way", 47.6747, -122.12495], ["Willows Rd", 47.68853, -122.14865], ["NE 40th St", 47.6461, -122.1322], ["NE 116th St", 47.70387, -122.11079]],
  "parks": parks, "schools": [],
  "left_off": {"Redmond High School": "6 courts, public hours not confirmed", "Evergreen Middle School": "4 courts, public use not confirmed", "Meadow, Nike, Spiritbrook, Viewpoint and Westside parks and the Municipal Campus": "Pickleball only", "Clubs, apartments and neighborhoods": "Private"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(r.get("pickleball", 0) for r in parks))
assert got == (27, 7, 8, 2, 15), got
(HERE / "wa-redmond.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places,", got[2], "lit")
