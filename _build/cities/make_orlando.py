"""Orlando park courts -> _build/cities/fl-orlando.json, which build_city_pages.py reads.
City parks, addresses, hours and prices: the city's own park pages. Barnett, Turnbull and Warren: Orange County's park pages; all three are just outside the city line.
Courts were counted, and light poles looked for, by eye on aerial photos from April 26, 2024. Pins are ours. All read Dec 27, 2026.
School courts, apartment courts, private clubs, and courts farther outside the city line are left out.
Run: python3 -I _build/cities/make_orlando.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
D = "https://www.orlando.gov/Parks-the-Environment/Directory/"
O = "https://www.ocfl.net/CultureParks/Parks.aspx?m=dtlvw&d="
CENTRE, RULES = D + "Orlando-Tennis-Centre", D + "Orlando-Tennis-Centre/Orlando-Tennis-Centre-Rules"
USTA, GATLIN, CANE = "https://www.ustanationalcampus.com/en/home/play/book-a-court.html", "https://fortgatlin.com", "https://www.mgtennis.com/services"

# name, lat, lon, address, courts, courts with lights, note, park page
ROWS = [
  ("Barnett Park", 28.56058, -81.44456, "4801 W Colonial Dr", 2, 0, "A county park. The courts are about half a mile north of its street address. In winter it closes at 6 p.m. daily", O + "3"),
  ("Blue Jacket Park", 28.57711, -81.33680, "2501 General Rees Ave", 3, 3, "The park is open 6 a.m. to 11 p.m. daily", D + "Blue-Jacket-Park"),
  ("Delaney Park", 28.52877, -81.37162, "1055 Delaney Ave", 2, 0, None, D + "Delaney-Park"),
  ("Demetree Park", 28.53319, -81.31954, "650 Santiago Ave", 1, 0, None, D + "Demetree-Park"),
  ("East Lake Park", 28.42269, -81.23372, "10193 Lake District Ln", 2, 0, "Also called East Park. The city said its separate pickleball courts would close for maintenance from October 1, 2026", D + "East-Lake-Park"),
  ("Hankins Park", 28.52521, -81.41970, "1340 Lake Park Ct", 1, 1, "The neighborhood center's page lists tennis court rental at $2 a day", D + "Hankins-Park-Neighborhood-Center"),
  ("Ivey Lane Park", 28.54513, -81.43607, "291 Silverton St", 1, 0, None, D + "Ivey-Lane-Park"),
  ("Jackson Neighborhood Center", 28.53444, -81.39397, "1002 W Carter St", 2, 2, "The center's page lists tennis court rental at $2 an hour", D + "Jackson-Neighborhood-Center"),
  ("Langford Park", 28.54086, -81.35758, "1808 E Central Blvd", 1, 1, "Shares its slab with two basketball half courts", D + "Langford-Neighborhood-Center"),
  ("Orlando Tennis Centre", 28.56830, -81.41095, "2055 W New Hampshire St", 17, 17, "Pay to play, open to 10 p.m. on weekdays. 11 clay and 6 hard courts, and a practice wall. 4 pickleball courts are lined on 2 of the hard courts", CENTRE),
  ("Rock Lake Neighborhood Center", 28.54891, -81.40760, "440 N Tampa Ave", 1, 0, None, D + "Rock-Lake-Neighborhood-Center"),
  ("Rosemont Neighborhood Center", 28.60056, -81.43987, "4872 Rose Bay Dr", 1, 1, "The center's page lists tennis court rental at $2 an hour", D + "Rosemont-Neighborhood-Center-and-Pool"),
  ("Turnbull Park", 28.48312, -81.31186, "4941 Turnbull Dr", 1, 0, "A county park. In winter it closes at 6 p.m. daily. Pickleball lines too", O + "41"),
  ("Warren Park", 28.46206, -81.33915, "3406 Warren Park Rd", 2, 0, "A county park. In winter it closes at 6 p.m. daily. Pickleball lines too", O + "42"),
]
parks = []
for name, lat, lon, address, courts, lit, note, page in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "url": page}
    if note: r["note"] = note
    if name == "Orlando Tennis Centre": r["phone"] = "407-246-4469"
    parks.append(r)

city = {"city": "Orlando", "state": "FL", "gov": "City of Orlando", "checked": "2026-12-27", "parks_word": "city and county parks",
  "words": {"title": "Public tennis courts in Orlando: map, lights, clay courts and prices",
    "desc": "{courts} public tennis courts at {parks} city and county parks in and around Orlando: where they are, which have lights, and what a day at the city's tennis center costs. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city and county parks.",
    "sub": "The biggest is the city's Orlando Tennis Centre: 17 lighted courts, 11 of them clay, for $12 a day per player if you aren't a member. It's open to 10 p.m. on weekdays.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights"},
  "book": {"url": CENTRE, "text": "Orlando Tennis Centre", "phone": "407-246-4469", "more": [["USTA National Campus", USTA], ["Fort Gatlin", GATLIN], ["Lake Cane", CANE]]},
  "rules": [
    ["Orlando Tennis Centre", "Open Monday to Friday 8 a.m. to 10 p.m., Saturday and Sunday 8 a.m. to 5 p.m. Non-members pay $12 a day per player. Everyone checks in at the welcome desk and pays before playing. Only members can reserve a court."],
    ["Park hours", "Delaney, Demetree and East Lake parks are open sunrise to sunset. The three county parks (Barnett, Turnbull and Warren) are open 8 a.m. to 8 p.m. in summer and 8 a.m. to 6 p.m. in winter."],
    ["Lights", "We list lights where the city says so, or where we saw light poles at the courts on aerial photos. We don't know how late they stay on at the parks."],
    ["Other places anyone can pay to play", "The USTA National Campus in Lake Nona isn't a city park, but anyone can book online: $24 an hour on clay or $20 on a hard court, plus tax. Fort Gatlin and Lake Cane, two county tennis centers just outside the city line, are $4 an hour on weekdays until 5 p.m., then $6, and $6 on weekends."]],
  "sources": [["The city's Orlando Tennis Centre page", CENTRE], ["its rules page", RULES], ["the city's park directory", D.rstrip("/")], ["Orange County's park pages", O + "3"]],
  "source_from": "the city and the county",
  "source_note": "We counted the courts on aerial photos from April 2024, so a court changed since then may differ.",
  "sources_differ": ["Hankins, Jackson and Langford: the city's 2023 parks inventory says 2, 4 and 2 courts; the April 2024 photos show 1, 2 and 1",
    "Northwest Neighborhood Center: the city's directory lists a hard tennis court; the photo shows tennis lines painted over a basketball slab, with no net",
    "Pleasant Valley Park: a photo on its page is captioned as a tennis court; the aerial photo shows basketball only",
    "Wadeview Park: only the Spanish copy of the city's table lists 3 courts there, shared with Boone High School",
    "Warren Park: the federal protected areas map (PAD-US, https://doi.org/10.5066/P96WBCHS) shows it as city land; the county has the park page"],
  "labels": [["Downtown", 28.5376, -81.3797], ["College Park", 28.5720, -81.3895], ["Baldwin Park", 28.5699, -81.3275], ["MetroWest", 28.5157, -81.4789], ["Lake Nona", 28.3976, -81.2639], ["Orlando Airport", 28.4129, -81.3094]],
  "parks": parks, "schools": [],
  "left_off": {"Northwest Neighborhood Center": "tennis lines on a basketball slab, no net on the photo", "Pleasant Valley Park": "basketball only on the photo", "Wadeview Park": "shared with Boone High School; not in the English table",
    "Engelwood": "the courts are on school grounds", "Dover Shores": "pickleball only", "Fort Gatlin and Lake Cane tennis centers": "county centers about 500 m outside the line; named in the rules", "USTA National Campus": "not a city or county park; named in the rules"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (37, 14, 6), (courts, len(parks), lit)
(HERE / "fl-orlando.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
