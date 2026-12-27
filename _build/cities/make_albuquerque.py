"""Albuquerque park courts -> _build/cities/nm-albuquerque.json, which build_city_pages.py reads.
Courts, lights, backboards and addresses: the city's tennis court list. Hours, prices and booking of the two tennis centers: the city's page for each and its fees page. Pickleball lines: the city's pickleball page. Park hours: the city's park ordinance page.
Courts were counted by eye on aerial photos from March 2024, and all 31 counts match the city's list. Pins are ours. All read Dec 27, 2026.
School, college, apartment and private club courts, and courts outside the city limits, are left out.
Run: python3 -I _build/cities/make_albuquerque.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
PR = "https://www.cabq.gov/parksandrecreation/"
TENNIS, LIST = PR + "recreation/tennis", PR + "recreation/tennis/tennis-court-locations"
JERRY, SIERRA = PR + "recreation/tennis/jerry-cline-tennis-facility", PR + "recreation/tennis/sierra-vista-tennis-facility"
FEES, PICKLE = PR + "recreation/tennis/tennis-court-fees-rentals", PR + "recreation/pickleball"
ORD = PR + "resources-rules/city-of-albuquerque-park-ordinance"
NEWS_J, NEWS_S = PR + "news/newly-resurfaced-courts-at-jerry-cline-ready-for-play", PR + "news/game-set-refresh-sierra-vista-courts-to-be-resurfaced"

LINES = "Pickleball lines too"
# name, lat, lon, address, courts, courts with lights, note
ROWS = [
  ("Alamosa Park", 35.07174, -106.70741, "1100 Bataan Dr SW", 4, 0, LINES),
  ("Altura Park", 35.09827, -106.59906, "4101 Aspen Ave NE", 2, 0, None),
  ("Arroyo del Oso Park", 35.13912, -106.55174, "5301 Wyoming Blvd NE", 9, 0, None),
  ("Avalon Park", 35.07950, -106.73700, "9200 Starboard Rd NW", 2, 0, None),
  ("Aztec Park", 35.12164, -106.54131, "3400 Moon St NE", 6, 0, None),
  ("Columbus Park", 35.13897, -106.65397, "5301 Guadalupe Trl NW", 4, 2, LINES),
  ("Don Juan de Onate Park", 35.10609, -106.50566, "2104 Chelwood Park Blvd NE", 4, 0, None),
  ("Dorothy Jensen Blanchard-High Desert Park", 35.15141, -106.49073, "13100 Academy Rd NE", 2, 0, None),
  ("Eagle Ranch Park", 35.18879, -106.66753, "3500 Congress Ave NW", 2, 0, LINES),
  ("Fox Memorial Park", 35.08470, -106.58131, "700 Alvarado Dr NE", 2, 0, None),
  ("Glenwood Hills Park", 35.13467, -106.49047, "4901 Calle de Tierra NE", 2, 0, None),
  ("Hoffman Park", 35.11135, -106.54728, "2480 Mesa Linda Dr NE", 3, 0, LINES),
  ("Jerry Cline Tennis Center", 35.09519, -106.56752, "7205 Constitution Ave NE", 18, 13, "$4 a person, $3 for juniors and seniors"),
  ("Lauren C. Bolles Park", 35.07422, -106.50033, "13121 Skyview Ave NE", 4, 0, LINES),
  ("Loma del Norte Park", 35.16496, -106.56406, "7511 Burke St NE", 2, 0, LINES),
  ("Lynnewood Park", 35.11373, -106.50150, "2721 Marie Park Dr NE", 2, 0, LINES),
  ("Montgomery Park", 35.12643, -106.58106, "5510 Ponderosa Ave NE", 4, 0, LINES),
  ("Mountain View Park", 35.05652, -106.71430, "1400 7 Falls Pl SW", 2, 0, None),
  ("North Domingo Baca Park", 35.17750, -106.56383, "7521 Carmel Ave NE", 6, 6, None),
  ("Paradise Skies Park", 35.20960, -106.71041, "6100 Sagittarius Ave NW", 2, 0, "The courts are by Rockcliff Dr NW"),
  ("Pat Hurley Park", 35.08860, -106.69750, "3828 Rincon Rd NW", 2, 0, LINES + ", and 4 separate pickleball courts"),
  ("Quintessence Park", 35.16267, -106.53314, "9801 Quintessence Rd NE", 2, 0, LINES),
  ("Rinconada Park", 35.11831, -106.72425, "3125 Painted Rock Dr NW", 2, 0, LINES),
  ("Sierra Vista West Tennis Center", 35.15357, -106.69567, "5001 Montano Rd NW", 10, 0, "$4 a person, $3 for juniors and seniors. Closes at sunset or earlier. " + LINES + ", and 2 separate pickleball courts"),
  ("Sister Cities Park", 35.15149, -106.57923, "6407 McKinney Dr NE", 4, 0, None),
  ("Stardust Skies Park", 35.12846, -106.56131, "4301 Pennsylvania St NE", 2, 0, None),
  ("Sunrise Terrace Park", 35.05953, -106.74553, "850 102nd St SW", 2, 0, "The paint looked very worn in March 2024"),
  ("Ventana Ranch Park", 35.19486, -106.72353, "10000 Universe Blvd NW", 12, 12, LINES),
  ("Wellesley Park", 35.07703, -106.60803, "304 Wellesley Dr SE", 2, 0, None),
  ("Wilson Park", 35.06259, -106.57939, "6188 Anderson Ave SE", 6, 0, "Beside Wilson Middle School. Also called the Becky Lee Memorial Tennis Courts"),
  ("Zuni Park", 35.10767, -106.56357, "2423 Mesilla St NE", 6, 0, None),
]
CENTER = {"Jerry Cline Tennis Center": ("505-224-6682", JERRY), "Sierra Vista West Tennis Center": ("505-767-5445", SIERRA)}
BACKBOARD = {"Arroyo del Oso Park", "Columbus Park", "Jerry Cline Tennis Center", "Montgomery Park", "Stardust Skies Park", "Ventana Ranch Park"}
parks = []
for name, lat, lon, address, courts, lit, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
    if name in CENTER: r["reserve"] = courts; r["phone"], r["url"] = CENTER[name]
    if name in BACKBOARD: r["backboard"] = True
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Albuquerque", "state": "NM", "gov": "City of Albuquerque", "checked": "2026-12-27", "parks_word": "city parks and tennis centers",
  "words": {"title": "Public tennis courts in Albuquerque, NM: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks and tennis centers in Albuquerque, New Mexico: where they are, which have lights, and what the two tennis centers cost. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and tennis centers.", "sub": "The city's two tennis centers have 28 courts for $3 to $4 a person, and you reserve by phone or in person up to two days ahead. The city lists lights at four places.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights",
    "indoor_head": "Indoor tennis nearby", "indoor": "Lobo Tennis Club has 6 indoor courts. Non-members pay a guest court fee and can only book on the day of play."},
  "book": {"url": FEES, "text": "Prices and how to reserve", "more": [["City tennis page", TENNIS], ["City court list", LIST]]},
  "rules": [
    ["Tennis centers", "At Jerry Cline and Sierra Vista West you need a reservation, by phone or in person. The city takes them two days ahead, starting at 8 a.m. On Thursdays you can book both Saturday and Sunday."],
    ["Tennis center prices", "$4 a person for adults, and $3 for ages 55 and over or 18 and under. That's the daily rate, for 2 hours a day. A month costs $40, $30 for seniors and $15 for juniors. A ball machine is $10 per court hour."],
    ["Tennis center hours", "Jerry Cline is open Monday to Thursday 8 a.m. to 9 p.m., Friday 8 a.m. to 6 p.m., and weekends 8 a.m. to 5 p.m. Sierra Vista West is open Monday to Friday 8 a.m. to sunset, and weekends 8 a.m. to 5 p.m."],
    ["Drop-in tennis", "Jerry Cline runs drop-in play for intermediate players and up, $5 a person with balls included. Sign in at 6 p.m. on Mondays and Wednesdays or 11 a.m. on Sundays. For Tuesday and Thursday mornings, call first."],
    ["Park courts", "The other 29 places are city parks. The city's tennis pages don't say how to get a court there, or whether there is a charge. Parks are open 6 a.m. to midnight unless the park posts other hours."],
    ["Closed courts", "Barelas Park's tennis courts are closed until further notice, and the city says the ones at Los Altos Park are not coming back. We don't count either."],
    ["New surfaces", "In October 2025 the city said 13 of Jerry Cline's 18 courts had been resurfaced in the past year. Resurfacing of Sierra Vista West's 10 courts was due to start March 19, 2026."]],
  "sources": [["The city's tennis court list", LIST], ["its fees page", FEES], ["its Jerry Cline page", JERRY], ["its Sierra Vista West page", SIERRA], ["its pickleball page", PICKLE], ["its park hours", ORD], ["its Jerry Cline news", NEWS_J], ["its Sierra Vista news", NEWS_S]],
  "source_note": "We counted the courts on aerial photos from March 2024, so a court changed since then may differ.",
  "sources_differ": ["Alamosa Park: the city's pickleball page says its courts are lighted; the tennis court list doesn't, and we saw no light poles on the March 2024 photo",
    "Ventana Ranch Park: the tennis court list gives 1000 Universe; the pickleball page gives 10000 Universe, which fits the map",
    "Alamosa Park: the tennis court list spells the street Battan; the pickleball page and the map say Bataan",
    "The pickleball page holds two lists with different counts of pickleball lines at Eagle Ranch, Montgomery and Ventana Ranch; Zuni is on one of them only, and we saw no such lines there in March 2024",
    "Wilson Park: the tennis court list calls it Wilson School; a city news item says Wilson Park, beside Wilson Middle School"],
  "labels": [["Downtown", 35.08737, -106.65062], ["Old Town", 35.09505, -106.67086], ["Nob Hill", 35.07792, -106.60433], ["University of New Mexico", 35.08663, -106.62021], ["Sunport (airport)", 35.04838, -106.61677], ["Uptown", 35.10422, -106.56885], ["Taylor Ranch", 35.15996, -106.69879], ["Ventana Ranch", 35.19827, -106.73278], ["Balloon Fiesta Park", 35.18963, -106.59670]],
  "parks": parks, "schools": [], "left_off": {
    "Barelas Park": "closed until further notice (city news item)", "Los Altos Park": "the city's project page says the tennis courts will not be returning",
    "Carlos Rey Park": "soccer goals on the old court in March 2024", "South San Jose Park": "basketball and futsal courts, no tennis court on the photo"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (132, 31, 4), (courts, len(parks), lit)
(HERE / "nm-albuquerque.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
