"""Clifton, New Jersey public courts -> _build/cities/nj-clifton.json, which build_city_pages.py reads.
Places: the twelve city parks with tennis courts. The recreation site lists eleven of them; Sperling Park is missing there but is in the city's 2025 open space plan, and its two courts are on the photos.
Counts: aerial photos from May 11, 2025 show 28 courts. The plan's table gives the same number (28). The recreation site says 2 at Ravine Park, the plan and the photo say 3.
Dunney Park was being rebuilt on that photo (bare ground inside the fence); satellite pictures from November and December 2026 show blue courts there again.
Satellite pictures from December 20, 2026 show the courts still there at all twelve.
Lights: none confirmed. The city says the shared courts are open from dawn to dusk.
The city code is on a site whose robots file turns Claude away, so it isn't read or linked.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_clifton_nj.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.cliftonnj.org/"
REC = C + "220/Recreation"
PLAN = C + "DocumentCenter/View/28760/City-of-Clifton-Open-Space--Recreation-Plan-December-2025-Draft"
M = "https://cliftonnj.myrec.com/"
FAC = M + "info/facilities/default.aspx"
RULES = M + "forms/7009_clifton_court_rules_2026.pdf"
PERMIT = M + "forms/5951_fillable__park_permit_request_packet.pdf"
HOLSTER = "https://pou.house.gov/sites/evo-subsites/pou.house.gov/files/evo-media-document/city-of-clifton-holster-park-rehabilitation.pdf"
area = lambda f, a: f"{M}info/facilities/area_info.aspx?FacilityID={f}&AreaID={a}"

# name, lat, lon, address, zip, courts, page, note
ROWS = [
  ("Albion Memorial Park", 40.88916, -74.17313, "201 Maplewood Ave", "07013", 3, area(14731, 14747), "Pickleball lines on all three"),
  ("Holster Park", 40.85917, -74.18548, "699 Grove St", "07013", 3, area(14861, 14864), "Pickleball lines on all three. The courts sit well back from Grove St. The city wants to resurface them, so call before a special trip"),
  ("Ravine Park", 40.87840, -74.17211, "101 Rutgers Pl", "07013", 3, area(14740, 14741), "The only courts without pickleball lines. They have an older red and green surface. The recreation site says two courts, but we counted three from the air"),
  ("Stefan Tatarenko Memorial Park", 40.86807, -74.17437, "55 Broadale Ave", "07013", 3, area(14717, 14739), "Used to be called Robin Hood Park. The recreation site takes requests for these courts once you log in"),
  ("Chelsea Memorial Park", 40.84716, -74.16043, "51 Brighton Rd", "07012", 2, area(14839, 14952), "Pickleball lines on both"),
  ("Dudiak Park", 40.87625, -74.18132, "25 Stony Hill Rd", "07013", 2, area(14735, 14781), "Pickleball lines on both"),
  ("Dunney Park", 40.83481, -74.13567, "82 Cherry St", "07014", 2, area(14834, 14836), "Rebuilt since spring 2025, when the old courts had been stripped"),
  ("Latteri Park", 40.84550, -74.14935, "81 Allwood Pl", "07012", 2, area(14874, 14876), "Pickleball lines on both"),
  ("Main Memorial Park", 40.88167, -74.14760, "1395 Main Ave", "07011", 2, area(14723, 14786), "Pickleball lines on both"),
  ("Oak Ridge Park", 40.86092, -74.16462, "1061 Clifton Ave", "07013", 2, area(14737, 14738), "New in 2023, when the city rebuilt the park"),
  ("Sperling Park", 40.86060, -74.15566, "295 Speer Ave", "07013", 2, M + "info/facilities/details.aspx?FacilityID=14820", "The recreation site leaves these out, but they're in the city's 2025 plan and we can see them from the air"),
  ("Surgent Park", 40.86817, -74.18997, "963 Valley Rd", "07013", 2, area(14918, 14922), "Pickleball lines on both. The courts are behind the parking lot"),
]
parks = [{"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": 0, "reserve": 0, "walkon": 0, "url": u, "note": t} for n, la, lo, ad, z, c, u, t in ROWS]

city = {"city": "Clifton", "state": "NJ", "gov": "the City of Clifton", "checked": "2026-12-31", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Clifton, New Jersey: map, hours and pickleball lines",
    "desc": "{courts} public tennis courts at {parks} city parks in Clifton, New Jersey: where they are, which share pickleball lines, when they're open and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Clifton, New Jersey. Albion Memorial, Holster, Ravine and Stefan Tatarenko parks have three each, and the other eight have two.",
    "sub": "Almost all of them double as pickleball courts. The city says the shared courts are open from dawn to dusk, and you don't need a pickleball badge to use them.",
    "day_head": "City park courts",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Clifton has no indoor courts that we know of. Maywood, Bogota and West Orange are the closest, all about six or seven miles away. You can rent a court at each of these without joining."},
  "indoor_miles": 10, "indoor_pages": [["New Jersey", "/indoor-tennis/new-jersey/"]],
  "book": {"url": FAC, "text": "City list of parks and courts", "phone": "973-470-5956"},
  "rules": [
    ["Hours", "The city says courts shared by tennis and pickleball are open every day from dawn to dusk, except when the Recreation Department has a program on them."],
    ["Sharing with pickleball", "The city's 2025 plan says every tennis court except Ravine Park's can be used for pickleball too. Ravine's will match once that park is renovated."],
    ["Badges", "You need a Clifton Pickleball Program Badge only on the pickleball-only courts, at Richardson Scale Park, Anzaldi Park and the Pickleball Arena. The shared courts don't need one."],
    ["Groups and teams", "Organized play on the tennis courts needs a city permit. The form is on the recreation site, or call 973-470-5956."],
    ["Cost", "We found no price on the city's pages for just walking on to play."],
    ["Lights", "We couldn't confirm lights at any of the tennis courts, so plan on daylight."],
    ["Coming up", "In 2025 Clifton's member of Congress asked for federal money for Holster Park. The plan includes new surfaces on the tennis courts. We didn't find a start date."]],
  "sources": [["City of Clifton: Recreation Department", REC], ["Clifton Recreation: parks and courts", FAC], ["Clifton Recreation: 2026 court rules (PDF)", RULES], ["Clifton Recreation: park permit form (PDF)", PERMIT],
    ["City of Clifton: Open Space and Recreation Plan, December 2025 draft (PDF)", PLAN], ["U.S. House: Holster Park funding request (PDF)", HOLSTER]],
  "source_from": "these public pages",
  "source_note": "We also counted every court on aerial photos from May 2025, and the total matches the 28 in the city's plan. Satellite pictures from December 2026 show courts at all twelve parks.",
  "labels": [["Route 3", 40.8404, -74.1610], ["Route 46", 40.8836, -74.1421], ["Valley Rd", 40.8818, -74.1810], ["Van Houten Ave", 40.8659, -74.1637], ["Clifton Ave", 40.8747, -74.1433]],
  "parks": parks, "schools": [],
  "left_off": {"Richardson Scale Park, Anzaldi Park, Pickleball Arena": "Pickleball only",
    "Old courts by the railroad off Van Houten Ave (56a49051 in our list)": "Overgrown and abandoned on the 2025 photo"}}
got = (sum(r["courts"] for r in parks), len(parks))
assert got == (28, 12), got
(HERE / "nj-clifton.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
