"""Hoover, Alabama public courts -> _build/cities/al-hoover.json, which build_city_pages.py reads.
Counts: the city's pickleball and tennis page for Simmons and Sertoma, and an aerial photo from November 1, 2025 for the Hoover Met; all
three match photos from October 31 to November 6, 2025. Addresses: the city's park pages and 2023 parks plan. The Hoover Met prices are
from search results for the tennis center's own site, which we could not open. Pins are ours. All read Dec 30, 2026. Birchtree (a
neighborhood club), schools, country clubs and private courts are left out.
Run: python3 -I _build/cities/make_hoover.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://www.hooveralabama.gov/"
LIST, SERT, MET, PLAN = G + "1413/Pickleball-Tennis-Facilities", G + "670/Sertoma-Park", G + "450/Hoover-Metropolitan-Complex", G + "1430/Parks-and-Public-Spaces-Plan-2023"
CITY, HM = "City parks", "Hoover Met tennis center"

# name, lat, lon, address, courts, lit, note, page
ROWS = {
 CITY: [
  ("Simmons Tennis Courts", 33.386015, -86.833379, "1575 Patton Chapel Rd", 4, 0, "Behind the big parking lot at Simmons Middle School, whose students use them too. The city's 2023 plan found no sign from the road. Six pickleball courts are next to them", ""),
  ("Sertoma Park", 33.395386, -86.810052, "3301 Thornton Dr", 4, 4, "Behind Green Valley Elementary School, with a playground, picnic tables and restrooms. The city lists all four courts as lighted", SERT),
 ],
 HM: [
  ("Hoover Met tennis center", 33.332444, -86.849848, "1060 RV Trace", 16, 16, "Hard courts in four rows of four, with lights at every court. Reserve ahead with the pro shop: 205-739-7042. Non-members pay $7 a person", MET),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, c, lit, note, url in rows:
        r = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "note": note}
        if url: r["url"] = url
        if lit: r["lights"] = True
        parks.append(r)

city = {
  "city": "Hoover", "state": "AL", "gov": "the City of Hoover", "checked": "2026-12-30",
  "parks_word": "places",
  "groups": list(ROWS), "locality": {g: "Hoover" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Hoover, Alabama: map, lights and what they cost",
    "desc": "{courts} public tennis courts at {parks} places in Hoover, Alabama: where they are, which have lights, how to reserve at the Hoover Met, and what non-members pay. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} places in Hoover, Alabama. The Hoover Met tennis center has 16 of them, to reserve by phone. Simmons and Sertoma Park have four each, and we found no fee at either one.",
    "sub": "Hoover Met pro shop: 205-739-7042. City of Hoover: 205-444-7500.",
  },
  "book": {"url": LIST, "text": "The city's tennis and pickleball page", "phone": "205-739-7042",
           "more": [["Hoover Metropolitan Complex", MET]]},
  "rules": [
    ["What it costs", "We found no fee at Simmons or Sertoma. At the Hoover Met, the tennis center's site lists a guest fee of $7 a person for anyone who isn't a member, paid by card, not cash. Ask when you call, since prices can change."],
    ["Reserving at the Hoover Met", "Courts there are reserved ahead of time through the pro shop, 205-739-7042. Its web pages don't agree on the opening hours, so ask about those too."],
    ["Membership", "The tennis center lists a year at $250 for one Hoover resident or $330 for a family, and $325 or $425 if you live outside the city. Members don't pay for court time."],
    ["Lights", "Sertoma Park and the Hoover Met have them. There are light poles at Simmons on our photo, but we found nothing from the city about when they're on, so plan on daylight there."],
    ["Pickleball", "Simmons has six pickleball courts and Veterans Park has eight, all outdoors. The Hoover Recreation Center has three indoors for its members."],
    ["Baseball week", "The SEC Baseball Tournament comes to the Hoover Met each May. Call before you drive over that week."],
    ["Indoor courts", "The closest indoor courts we know of that are open to everyone are at the Tuscaloosa Tennis Center, about 40 miles west."],
  ],
  "sources": [
    ["Pickleball and tennis facilities", LIST],
    ["Sertoma Park", SERT],
    ["Hoover Metropolitan Complex", MET],
    ["City parks plan, 2023", PLAN],
  ],
  "source_note": "The Hoover Met's fees, phone and address come from the tennis center's own site, as search results show it, so call to confirm them. We checked every count on aerial photos from October 31 to November 6, 2025.",
  "sources_differ": ["The city's park maintenance page says 16 tennis courts without naming them; we count 24."],
  "labels": [
    ["Bluff Park", 33.4030, -86.8560],
    ["Riverchase", 33.3560, -86.8050],
    ["Trace Crossings", 33.3380, -86.8600],
    ["Greystone", 33.4250, -86.6500],
    ["Lake Cyrus", 33.3440, -86.8930],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Birchtree Swim & Racquet Club": "Neighborhood club; the city's own page for it is gone",
    "School courts": "Nothing official about public play",
    "Riverchase, Greystone and Hoover country clubs": "Members' clubs, or public play unknown",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (24, 3, 20), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [8, 16]
(HERE / "al-hoover.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("al-hoover.json", tot)
