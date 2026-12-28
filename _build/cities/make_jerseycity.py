"""Jersey City public courts -> _build/cities/nj-jersey-city.json, which build_city_pages.py reads.
City parks: the tennis court list and addresses on the city's recreation site. Lincoln Park: Hudson County's park page, parks FAQ and tennis reservation sheet.
Lights: the city's Recreation and Open Space Master Plan (2008), the Hamilton Park Neighborhood Association, and light poles on aerial photos (Lincoln Park, Bayside Park).
Courts were counted by eye on aerial photos from May 11, 2025 and on the state's 2020 photos. Pins are ours. All read Dec 28, 2026.
School courts and private buildings' courts are left out.
Run: python3 -I _build/cities/make_jerseycity.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
REC = "https://jcrec.recdesk.com/Community/Facility"
LIST = REC + "?type=8"
CO = "https://www.hcnj.us/"
LINCOLN = CO + "parks/lincoln-park/"
SHEET = CO + "wp-content/uploads/2025/05/Licoln-Park-Tennis.pdf"
FAQ = CO + "hcparks/parks-faqs/"
PLAN = "https://data.jerseycitynj.gov/api/datasets/1.0/master-plans/attachments/13_jersey_city_recreation_master_plan_pdf"
HPNA = "https://hpnajc.org/City-Resources-&-Links"
ORD = "https://hpna.wildapricot.org/resources/Documents/239parkord.pdf"

# name, page, lat, lon, address, courts, lit, walk-on, note
ROWS = [
  ("Lincoln Park", LINCOLN, 40.72438, -74.08627, None, 21, 1, 0, "County park. You need a reservation from 1 to 9 p.m. on weekdays and all day on weekends. Pickleball has its own courts beside these"),
  ("Pershing Field", REC + "/Detail?facilityId=109", 40.74315, -74.05382, "201 Central Ave", 4, 1, 0, None),
  ("Bayside Park", REC + "/Detail?facilityId=77", 40.69848, -74.08026, "1 Bayside Park Dr", 2, 1, 0, None),
  ("Hamilton Park", REC + "/Detail?facilityId=86", 40.72783, -74.04439, "25 West Hamilton Pl", 2, 1, 2, "The two courts are in separate pens. The neighborhood association says to use the sign-up sheet on each gate"),
  ("Terrace Avenue Park", REC + "/Detail?facilityId=197", 40.75259, -74.05659, "Terrace Ave & Thorne St", 1, 1, 0, "Also called Edward Crincoli Park. The lines looked faded on a May 2025 aerial photo"),
  ("Berry Lane Park", REC + "/Detail?facilityId=143", 40.71112, -74.06925, "1000 Garfield Ave", 2, 0, 0, None),
]
parks = []
for name, url, lat, lon, address, courts, lit, walk, note in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lit else 0,
         "reserve": 0, "walkon": walk, "url": url}
    if name == "Lincoln Park": r["phone"] = "201-362-8483"
    if note: r["note"] = note
    parks.append(r)

city = {
  "city": "Jersey City", "state": "NJ", "gov": "City of Jersey City, Hudson County", "runs": "The city or the county", "checked": "2026-12-28",
  "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in Jersey City, New Jersey: map and lights",
    "desc": "{courts} public tennis courts at {parks} parks in Jersey City, New Jersey: where they are, which have lights, and how to reserve one at Lincoln Park. Checked {date}.",
    "sub": "Lincoln Park has 21 of them. Hudson County takes reservations there by phone, up to two days ahead.",
    "day_head": "Courts without listed lights",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Places where non-members can play. Edgewater is in New Jersey and the rest are in New York City. A few only offer classes or lessons.",
  },
  "indoor_miles": 9, "indoor_pages": [["New York", "/indoor-tennis/new-york/"], ["New Jersey", "/indoor-tennis/new-jersey/"]],
  "book": {
    "url": SHEET, "text": "Lincoln Park tennis rules (PDF)", "phone": "201-362-8483",
    "more": [["City's list of tennis courts", LIST], ["Lincoln Park page", LINCOLN]],
  },
  "rules": [
    ["Lincoln Park hours", "The county says the courts are open 8 a.m. to 9 p.m. every day, and that hours can change. You need a reservation from 1 to 9 p.m. Monday to Friday, and from 8 a.m. to 9 p.m. on Saturday and Sunday."],
    ["Reserving there", "Reservations are by phone only, no more than two days ahead. Call 201-362-8483 between 9 a.m. and 5 p.m."],
    ["On the day", "Bring photo ID and arrive ten minutes early. You get one hour. You can ask for more time if a court is free. Only players with a court are allowed inside the tennis area."],
    ["Fees", "The county's tennis sheet and park pages don't name a court fee, so ask when you call."],
    ["City parks", "The city lists five parks with tennis courts, but its pages don't say how to get a court there. At Hamilton Park, the neighborhood association says both courts are first come, first served."],
    ["City park hours", "The city's park rules open its parks from 6 a.m. to 10 p.m. Each park posts its own hours."],
    ["Just outside the city", "Washington Park has more county tennis courts. They are over the line in Union City, so they aren't counted here."],
  ],
  "sources": [
    ["City of Jersey City: tennis courts on the recreation site", LIST],
    ["Hudson County: Lincoln Park", LINCOLN],
    ["Hudson County: Lincoln Park tennis reservations, May 2025 (PDF)", SHEET],
    ["Hudson County: parks questions and answers", FAQ],
    ["City of Jersey City: Recreation and Open Space Master Plan, 2008 (PDF)", PLAN],
    ["Hamilton Park Neighborhood Association: tennis courts", HPNA],
    ["City park rules, chapter 239 (PDF, neighborhood association's copy)", ORD],
  ],
  "source_from": "the city and Hudson County",
  "source_note": "We counted the courts on aerial photos from May 2025. Lights come from the city's 2008 parks plan, the neighborhood association and light poles on aerial photos.",
  "sources_differ": [
    "Bayside Park: the recreation site gives 1 Bayside Park Drive, the city's 2016 park list 480 Garfield Avenue. The first is used.",
    "Audubon Park, Leonard Gordon Park and McGovern Park had tennis courts in the city's 2008 plan. They aren't on its list now, and May 2025 photos show no tennis court there.",
  ],
  "labels": [],
  "parks": parks, "schools": [],
  "left_off": {
    "Washington Park": "The county's courts there are in Union City",
    "McGovern Park": "A painted slab with no lines or net on photos from 2020 and May 2025, and not on the city's list",
    "Leonard Gordon Park": "No tennis court on the May 2025 photo, and not on the city's list",
    "Audubon Park": "Now a soccer court and basketball, and not on the city's list",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (32, 6, 30), tot
(HERE / "nj-jersey-city.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("nj-jersey-city.json", tot)
