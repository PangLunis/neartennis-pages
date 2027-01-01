"""Livonia, Michigan public courts -> _build/cities/mi-livonia.json, which build_city_pages.py reads.
Places: the city's tennis page, minus Shelden Park (closed since April 2026 for a rebuild), plus Laurel South Park, which is on the park list in the city's 2018 master plan draft.
Counts: aerial photos from April 7, 2026. The city says one court at Devon-Aire Woods and at Tennis Court Park; the photos show two at each.
Shelden Park: the city's plan shows tennis and pickleball courts west of Woodring Ave. Its pavilion page says the park is closed; a local radio site said on December 30, 2026 that it should open in summer 2027.
Devon-Aire Woods: on the city's list for resurfacing in 2026, and satellite pictures show the brown surface turning fresh red between April 23 and June 27, 2026.
Lights: none. The city says its tennis courts are not lit.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_livonia_mi.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
L = "https://www.livonia.gov/"
TENNIS = L + "1591/Tennis"
PAV = L + "1569/Pavilions"
RULES = L + "1568/Park-Rules"
RENT = L + "1939/Facility-Rentals"
WORK = L + "1594/Construction-Projects"
PICKLE = L + "1586/Pickleball"
SKATE = L + "1584/In-Line-Skating"
PLAN = L + "DocumentCenter/View/11161/2026-4-14-Shelden-Park-Plan-Graphic-PDF"
BOOK3 = L + "DocumentCenter/View/2103/Systems-Development-Book-3-of-4-PDF"
NEWS = L + "CivicSend/ViewMessage/message/259199"
RADIO = "https://wcsx.com/2026/12/30/new-and-updated-kid-friendly-spots-set-to-open-in-metro-detroit-in-2027/"

# name, lat, lon, address, zip, courts, note
ROWS = [
  ("Rotary Park", 42.41344, -83.36236, "32300 Six Mile Rd", "48152", 6, "Two groups of three courts, resurfaced in May 2025. The park also has restrooms and picnic shelters"),
  ("Bicentennial Park", 42.42875, -83.39265, "35400 Seven Mile Rd", "48152", 4, "The city calls these courts newly renovated, and its summer lessons are here. It lists pickleball at this park too, but we saw no pickleball lines on these four"),
  ("Devon-Aire Woods Park", 42.36149, -83.34643, "9515 Sunset St", "48150", 2, "Next to the ice arena. New surface in spring 2026. The city's tennis page says one court, but we counted two from the air"),
  ("Laurel South Park", 42.40223, -83.42233, "Near Hix St and Blue Skies Dr", "48154", 2, "A city park that isn't on the city's tennis page. We saw two courts with nets up on the April 2026 photo"),
  ("Nash Park", 42.39466, -83.34331, "Henry Ruff St and Nye Rd", "48154", 2, "North of Roosevelt Elementary, next to an inline skating rink"),
  ("Tennis Court Park", 42.39538, -83.41679, "Five Mile Rd, west of Newburgh Rd", "48154", 2, "Next to an inline skating rink. The city's tennis page says one court, but we counted two from the air"),
  ("Wilson Acres Park", 42.35912, -83.31928, "Floral St, north of Joy Rd", "48150", 2, "The park also has a playground. Nets were up on both courts on the April 2026 photo"),
  ("Country Homes Park", 42.36282, -83.39193, "35400 Richland St", "48150", 1, "One court by Garfield Elementary, next to an inline skating rink"),
]
parks = [{"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": 0, "reserve": 0, "walkon": 0, "note": t} for n, la, lo, ad, z, c, t in ROWS]

city = {"city": "Livonia", "state": "MI", "gov": "the City of Livonia", "checked": "2026-12-31", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Livonia, Michigan: map, hours and court counts",
    "desc": "{courts} public tennis courts at {parks} city parks in Livonia, Michigan: where they are, how many courts each has, when they're open and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Livonia, Michigan. Rotary Park has the most with six, then Bicentennial Park with four. The rest have one or two.",
    "sub": "City parks are open from 6 a.m. to dusk, and none of the tennis courts have lights. Shelden Park isn't counted because it's closed while the city rebuilds it.",
    "day_head": "City park courts",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Livonia's recreation center runs indoor tennis lessons in the fall, winter and spring, but we found no court rental there. The closest indoor clubs are in Novi, Southfield and Farmington Hills."},
  "indoor_miles": 12, "indoor_pages": [["Michigan", "/indoor-tennis/michigan/"]],
  "book": {"url": TENNIS, "text": "City tennis page", "phone": "734-466-2900"},
  "rules": [
    ["Hours", "Livonia's parks are open from 6 a.m. to dusk."],
    ["Lights", "The city says its tennis courts aren't lit."],
    ["Shelden Park is closed", "We don't count its eight old tennis courts. The city began rebuilding the park in April 2026, and the plan includes new tennis and pickleball courts. A local radio station said in December 2026 that it should open in summer 2027."],
    ["Pickleball lines", "None of these courts had pickleball lines on photos from April 2026. Devon-Aire Woods got its new surface after that, so its lines may have changed. Compton Park has six courts just for pickleball."],
    ["Reserving a court", "The city's rental page covers shelters, ball fields and volleyball courts, but not tennis courts. Groups of 20 or more need a permit."],
    ["Cost", "We found no price on the city's pages for just walking on to play."],
    ["Lessons", "The city has tennis lessons all year. They're at Bicentennial Park in summer and indoors at the Jack E. Kirksey Recreation Center, 15100 Hubbard St, the rest of the year. Call 734-466-2900."],
    ["High school courts", "Churchill, Franklin and Stevenson high schools have 29 courts between them. We found nothing official about public play on them, so they aren't counted here."]],
  "sources": [["City of Livonia: tennis", TENNIS], ["City of Livonia: park rules", RULES], ["City of Livonia: pavilions and park amenities", PAV], ["City of Livonia: facility rentals", RENT],
    ["City of Livonia: construction projects", WORK], ["City of Livonia: pickleball", PICKLE], ["City of Livonia: inline skating courts", SKATE], ["City of Livonia: Shelden Park plan, April 2026 (PDF)", PLAN], ["City of Livonia: 2018 master plan draft with the park list (PDF)", BOOK3],
    ["City of Livonia: newsletter about the Rotary Park courts", NEWS], ["WCSX: parks opening in Metro Detroit in 2027", RADIO]],
  "source_from": "these public pages",
  "source_note": "We also counted every court on aerial photos from April 2026. Satellite pictures show Devon-Aire Woods getting its new surface that spring.",
  "labels": [["I-96", 42.3826, -83.3600], ["Six Mile Rd", 42.4115, -83.3950], ["Plymouth Rd", 42.3676, -83.4070], ["Middlebelt Rd", 42.4080, -83.3348], ["Newburgh Rd", 42.3800, -83.4117]],
  "parks": parks, "schools": [],
  "left_off": {"Shelden Park": "Closed for a rebuild since April 2026; the eight old courts are gone from the plan",
    "Compton Park": "Six pickleball courts, no tennis on the April 2026 photo",
    "Livonia Athletic District, 14255 Stark Rd": "Old tennis courts without nets, replaced by pickleball courts next to them",
    "Burton Hollow and Fairway Farms swim clubs, On The Pond Condominiums": "Private",
    "Churchill (9), Franklin (10) and Stevenson (10) high schools": "We found no page that says the public may just walk on"}}
got = (sum(r["courts"] for r in parks), len(parks))
assert got == (21, 8), got
(HERE / "mi-livonia.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
