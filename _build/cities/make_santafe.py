"""Santa Fe park courts -> _build/cities/nm-santa-fe.json, which build_city_pages.py reads.
Parks, addresses and park rules: the City of Santa Fe's own pages. Courts and light poles were counted by eye on aerial photos from May 23, 2024 and May 20, 2025; satellite pictures through November 8, 2026 show no change since. Pins are ours. All read Dec 30, 2026.
School, college, apartment and private club courts are left out.
Run: python3 -I _build/cities/make_santafe.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SF = "https://santafenm.gov/"
OPEN = SF + "public-works/parks-and-open-space"
LOC = OPEN + "/parks-open-space-locator"
LIST = LOC + "/parks/city-parks-list-alphabetical"
RESERVE = OPEN + "/reserve-a-park-or-sports-field"
RULES = SF + "media/files/public_works/Park_Rules_3-23-25.pdf"
PLAN = SF + "document_center/document/7644"
NEWS_M, NEWS_H = SF + "news/multiple-parks-upgrades-underway", SF + "news/celebrate-the-new-tennis-courts-at-herb-martinez-park"
NEWS_F = SF + "news/ft-marcy-parks-new-pickleball-courts-ribbon-cutting"

# name, lat, lon, address, courts, courts with lights, note
ROWS = [
  ("Atalaya Park", 35.6727277, -105.9117105, "717 Camino Cabra", 2, 0, "Just south of Atalaya Elementary School. Enter at the school parking lot. The paint looked worn in May 2025"),
  ("Herb Martinez Park", 35.6481781, -105.985461, "2240 Camino Carlos Rey", 4, 0, "The city opened these new courts in November 2022"),
  ("Larragoite Park", 35.6769695, -105.9664861, "Agua Fria St and Cristobal Colon", 2, 0, None),
  ("Ron Shirley Alto Park", 35.6857883, -105.9638098, "1121 Alto St", 5, 0, "By the Bicentennial Pool"),
  ("Salvador Perez Park", 35.6709562, -105.9530964, "601 Alta Vista St", 4, 4, "We saw the light poles on aerial photos. The courts had fresh paint and no nets up in May 2025"),
]
parks = []
for name, lat, lon, address, courts, lit, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Santa Fe", "state": "NM", "gov": "City of Santa Fe", "checked": "2026-12-30", "parks_word": "city parks",
  "words": {"title": "Public tennis courts in Santa Fe, NM: map and lights",
    "desc": "{courts} public tennis courts at {parks} city parks in Santa Fe, New Mexico: where they are, which have lights, and the park rules. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Santa Fe, New Mexico.", "sub": "Salvador Perez Park is the one with light poles by the courts. The city's park pages don't list a court price or a way to reserve a tennis court.",
    "lit_head": "Courts with lights", "day_head": "Courts without confirmed lights",
    "indoor_head": "Indoor clubs nearby", "indoor": "Two private clubs in and around Santa Fe. One sells guest passes by phone, and the other only takes guests of its members."},
  "book": {"url": LIST, "text": "City park list", "more": [["Reserve a park for a group", RESERVE], ["Park rules (PDF)", RULES]], "phone": "505-955-2106"},
  "rules": [
    ["Getting a court", "The city's park pages don't say how to reserve a tennis court, or whether there is a charge. Groups under 50 don't need a permit for general use of a city park. League play and tournaments do."],
    ["Park hours", "City rules close the parks from 10 p.m. to 6 a.m."],
    ["On the courts", "Wear tennis shoes. Skates, skateboards, bikes and animals aren't allowed on the tennis courts."],
    ["Lights", "The city's pages don't say which tennis courts have lights. We looked at all five parks on aerial photos and saw light poles by the courts only at Salvador Perez, so check before you plan an evening game."],
    ["New courts", "In 2022 the city set out to build new courts at Atalaya, Herb Martinez and Larragoite, and to resurface the ones at Alto and Salvador Perez. Herb Martinez opened that November."],
    ["Where the lists differ", "The city says it has 16 tennis courts. We counted 17. Its park list also names tennis courts at Fort Marcy and at General Franklin E. Miles Park, but we saw none there in May 2025. Fort Marcy has pickleball courts now. The list leaves out the courts at Salvador Perez."]],
  "sources": [["The city's park list", LIST], ["its parks page", OPEN], ["its park reservation page", RESERVE], ["its park rules", RULES], ["its 2017 parks plan", PLAN], ["its March 2022 park news", NEWS_M], ["its Herb Martinez news", NEWS_H], ["its Fort Marcy news", NEWS_F]],
  "source_note": "We counted the courts on aerial photos from May 2024 and May 2025. Satellite pictures through November 2026 show no change since (contains modified Copernicus Sentinel data 2026).",
  "sources_differ": ["Salvador Perez Park: a 2015 city inventory and a 2017 city plan give 2 tennis courts; the 2024 and 2025 photos show 4",
    "Larragoite Park: the same two papers give 4 tennis courts; the photos show 2",
    "Ron Shirley Alto Park: the city's park list gives 1121 Alto St, the 2017 plan 1043 Alto St; the first is nearer the courts",
    "Atalaya Park: a federal land map shows state land; the city lists it as a city park"],
  "labels": [["Plaza", 35.68742, -105.93853], ["Tierra Contenta", 35.62277, -106.05034], ["Las Soleras", 35.61938, -106.01671]],
  "parks": parks, "schools": [], "left_off": {
    "Fort Marcy Park": "the city's list names tennis courts; the May 2025 photo shows pickleball courts only",
    "General Franklin E. Miles Park": "the city's list names tennis courts; the May 2025 photo shows ball fields and a skate park, no tennis court",
    "Santa Fe Community College": "4 courts; no page found that says the public may use them"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit) == (17, 5, 1), (courts, len(parks), lit)
(HERE / "nm-santa-fe.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
