"""Detroit public courts -> _build/cities/mi-detroit.json, which build_city_pages.py reads.
Which parks have tennis, addresses and rules: the City of Detroit's park pages, news, fee sheet, permit sheet and park map layers, and HYPE Athletics' page for the Belle Isle courts.
Courts were counted, and nets and light poles looked for, by eye on air photos from March 28 and April 11, 2026. All read Dec 27, 2026.
School courts, college courts and private clubs are left out.
Run: python3 -I _build/cities/make_detroit.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
D = "https://detroitmi.gov/"
P = D + "departments/detroit-parks-recreation/"
G = P + "parks-and-greenways/"
PERMIT = P + "recreation-events-permits"
FEES = D + "sites/detroitmi.localhost/files/2025-07/AthleticFieldInfo.pdf"
SHEET = D + "sites/detroitmi.localhost/files/2023-02/Parks%20and%20Recreation%20Event%20Reservations%20and%20Permits%20Information%20Sheet.pdf"
NEWS = D + "news/detroit-transforming-11-neighborhood-parks-heres-whats-coming"
CLARKNEWS = D + "news/mayor-joins-community-leaders-donors-celebrate-4m-renovation-clark-park-sw-detroit-anchor-1800s"
HYPE = "https://hypeathletics.org/belle-isle/"
VISIT = "https://www.belleisleconservancy.org/plan-your-visit"

# name, lat, lon, address, courts, courts with light poles, pickleball lines on, note, park page
ROWS = [
  ("Adams Butzel Recreation Complex", 42.3966181, -83.1685657, "14640 Meyers Rd", 2, 0, 0, None, P + "recreation-centers/adams-butzel-complex"),
  ("Belle Isle Park", 42.3396322, -82.9814822, "2402 Vista Dr", 9, 9, 0, "Run by HYPE Athletics in the state park. Some courts have extra lines for smaller courts, and the paint on the west side is worn", HYPE),
  ("Bessy Park", 42.4293891, -83.0021395, "12020 E Seven Mile Rd", 3, 0, 0, "Behind Brenda Scott Academy", None),
  ("Chandler Park", 42.3921355, -82.9744122, "12831 Frankfort St", 4, 0, 0, "Four pickleball courts beside them. There was building work next to the courts in March 2026", G + "chandler-park"),
  ("Clark Park", 42.3169, -83.0923, "4301 W Vernor Hwy", 3, 0, 0, None, G + "clark-park"),
  ("Comstock Park", 42.4417052, -83.1961715, "20340 Greenfield Rd", 4, 0, 0, None, None),
  ("Farwell Park", 42.4423543, -83.0597943, "4444 E Eight Mile Rd", 10, 0, 0, "Six new courts and four older ones had nets in March 2026. We didn't count the old courts beside them that had none", G + "farwell-park"),
  ("Kemeny Park", 42.275557, -83.1567342, "2260 S Fort St", 2, 0, 0, "One pickleball court beside them", G + "regional-and-riverfront-parks/kemeny-park"),
  ("Lafayette Plaisance Park", 42.3422949, -83.0370801, "1592 Antietam Ave", 4, 0, 0, None, None),
  ("Palmer Park", 42.4226757, -83.1100057, "200 Merrill Plaisance St", 9, 0, 0, "Six smaller courts beside them. The courts are just north of the park entrance at Woodward and Merrill Plaisance", G + "palmer-park"),
  ("Peterson Park", 42.4236087, -83.1965835, "18294 Greenfield Rd", 2, 0, 0, "Redone in 2026. The city says the work was finished in July. The March photo showed posts for two tennis and four pickleball courts", G + "current-park-projects/peterson-park"),
  ("Rouge Park", 42.37115, -83.25004, None, 2, 0, 0, "Near Spinoza Dr and Plymouth Rd", G + "regional-and-riverfront-parks/rouge-park"),
  ("Stoepel Park No. 1", 42.395031, -83.2358213, "10363 W Outer Dr", 11, 0, 2, None, None),
  ("Van Antwerp Park", 42.4371642, -83.167214, "19891 Wyoming St", 3, 0, 0, None, None),
  ("Young Park", 42.3456758, -83.0230209, "2751 Robert Bradby Dr", 2, 0, 0, "Two pickleball courts beside them", None),
]
parks = []
for name, lat, lon, address, courts, lit, pb, note, url in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0}
    if pb: r["pickleball"] = pb
    if note: r["note"] = note
    if url: r["url"] = url
    parks.append(r)

city = {"city": "Detroit", "state": "MI", "gov": "City of Detroit", "checked": "2026-12-27", "parks_word": "places", "indoor_miles": 20,
  "words": {"title": "Public tennis courts in Detroit, MI: map and prices",
    "desc": "{courts} public tennis courts at {parks} places in Detroit, Michigan: where they are, how to rent one, what it costs, and indoor courts nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places.",
    "sub": "The biggest are Stoepel Park No. 1, with 11 courts, and Farwell Park, with 10. The city charges residents $5 an hour to reserve a court, and everyone else $10.",
    "lit_head": "Courts with light poles", "day_head": "Courts without confirmed lights",
    "indoor": "Eleven clubs in and around Detroit where non-members can play in some way. Peachtree and Grosse Ile rent courts to anyone. Eastside, Birmingham and Troy let you visit three to six times a season. The others take a member, a class, a trial or a day pass.", "indoor_head": "Indoor clubs nearby"},
  "book": {"url": PERMIT, "text": "Ask for a permit", "phone": "313-224-1100", "more": [["The city's fee sheet (PDF)", FEES], ["Belle Isle courts", HYPE]]},
  "rules": [
    ["Reserving a city court", "You need a permit from the city's parks department. Its fee sheet says $5 an hour per court for Detroit residents and $10 for everyone else. Allow up to 14 days. The permit isn't good until you've paid in full."],
    ["Belle Isle", "HYPE Athletics runs these nine courts. Its page says $15 an hour to rent one, and to allow up to 14 days. Walking or biking onto the island costs nothing. Driving on takes a Michigan Recreation Passport."],
    ["Playing without a reservation", "The city says you need a reservation if you want a court to yourself for an event. If someone shows up with a permit for your court, you have to leave. We didn't find a page that says how everyday drop-in tennis works."],
    ["Hours", "The city's permit sheet says city parks are open 6 AM to 10 PM."],
    ["Lights", "Belle Isle is the only place where we saw light poles at the courts on the air photos. We don't know whether those lights work or how late they stay on."],
    ["Closed for now", "Heilmann Park is being rebuilt. The city says the work will be done in spring 2027 and will include new tennis courts."]],
  "source_from": "the city, Belle Isle's court operator and two park groups",
  "sources": [["The city's fee sheet", FEES], ["its permit sheet", SHEET], ["its permits page", PERMIT], ["its 2026 park news", NEWS], ["its Clark Park news", CLARKNEWS], ["HYPE Athletics' Belle Isle page", HYPE], ["the Belle Isle Conservancy", VISIT], ["People for Palmer Park", "https://www.peopleforpalmerpark.org/tennis.html"]],
  "source_note": "We counted the courts on aerial photos from March and April 2026, so a court changed since then may differ.",
  "sources_differ": ["The city's 2022 park layer has older counts: Farwell 24, Palmer 16 (small courts included), Clark 8, Peterson 6, Chandler 6, Young 4. We use the spring 2026 photos",
    "Dues (4), Lasky (2) and Romanowski (2) are in the 2022 layer, but no tennis court shows there on the 2024 or 2026 photos",
    "Bessy Park and Rouge Park aren't in the 2022 layer; the courts show on the 2026 photos inside the city's own park shapes",
    "Peterson Park: one city page says 'an updated tennis court', another 'updated tennis courts'; the new posts are for two"],
  "labels": [["Jefferson Chalmers", 42.3671478, -82.9405518], ["Hamtramck", 42.3928151, -83.0496438]],
  "parks": parks, "schools": [],
  "left_off": {"Heilmann Park": "four old courts, no nets seen in March 2026; being rebuilt until spring 2027",
    "Hammerberg Playfield": "six broken courts with weeds and no nets on the 2026 photos",
    "Chandler Park's old courts": "faded and cracked, no nets",
    "Eliza Howell Park": "a painted play area now, no tennis court",
    "Dues Park": "no tennis court on the 2024 or 2026 photos",
    "Jayne Lasky Park": "basketball only",
    "Romanowski Park": "basketball, futsal and pickleball only",
    "Viola Liuzzo Park": "pickleball only"}}
courts = sum(r["courts"] for r in parks); lit = sum(1 for r in parks if r["lit"])
assert (courts, len(parks), lit, sum(r["lit"] for r in parks)) == (70, 15, 1, 9), (courts, len(parks), lit)
(HERE / "mi-detroit.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(parks), "places", courts, "courts", lit, "with lights", sum(r["lit"] for r in parks), "lit")
