"""Fargo, North Dakota public courts -> _build/cities/nd-fargo.json, which build_city_pages.py reads.
Which parks: the six the Fargo Park District lists under "Tennis Court" on fargoparks.com. Counts and pins: aerial photos from
April 2024 and September 2025; they add up to 32, the number in the district's own 2024 fact sheet. Lights: the light poles at
Island Park on the April 2024 photo. All read Dec 30, 2026. School, country club, apartment and backyard courts are left out.
Run: python3 -I _build/cities/make_fargo.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
F = "https://www.fargoparks.com/"
PARK = F + "parks-and-facilities/"
LIST = F + "taxonomy/term/147"
RULES = F + "sites/default/files/2026-08/Ordinance%20-Final-%208.12.2026.pdf"
OPEN26 = F + "news/april-14-2026-park-board-meeting-recap"
CP = "https://courtsplus.org/"
LIT, DAY = "Courts with lights", "Daytime courts"

# name, lat, lon, address, courts, lit, pickleball lines on, note, page
ROWS = {
 LIT: [
  ("Island Park", 46.86994, -96.78886, "302 7th St S", 7, 7, 0, "Fargo's oldest park, downtown. The courts are in three groups, and they also have smaller lines for kids' tennis", "island-park"),
 ],
 DAY: [
  ("Discovery Park", 46.82057, -96.81203, "3740 18th St S", 6, 0, 0, "All six in one row, next to Discovery Middle School. Summer leagues and lessons are held here", "discovery-park"),
  ("Bennett Park", 46.79729, -96.80887, "1900 58th Ave S", 6, 0, 2, "On the south side of the city", "bennett-park"),
  ("Kennedy Park", 46.81250, -96.85168, "4501 42nd St S", 6, 0, 0, "On the southwest side. The paint looked worn on a photo from April 2024", "kennedy-park"),
  ("Elephant / Percy Godwin Park", 46.90410, -96.77790, "100 19th Ave N", 5, 0, 0, "On the north side, in a group of three and a group of two. Summer lessons for kids are held here", "elephant-percy-godwin-park"),
  ("Oak Grove Park", 46.88212, -96.76981, "170 Maple St N", 2, 0, 0, "By the river, near downtown. The park road was rebuilt in summer 2026, and the park district expected that to be finished in mid-August", "oak-grove-park"),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, c, lit, pb, note, page in rows:
        p = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0,
             "url": PARK + page}
        if note: p["note"] = note
        if lit: p["lights"] = True
        if pb: p["pickleball"] = pb
        parks.append(p)

city = {
  "city": "Fargo", "state": "ND", "gov": "the Fargo Park District", "runs": "The park district", "checked": "2026-12-30",
  "parks_word": "parks",
  "groups": list(ROWS), "locality": {g: "Fargo" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Fargo, North Dakota: map, lights and rules",
    "desc": "{courts} public tennis courts at {parks} parks in Fargo, North Dakota: where they are, which have lights, and where to play indoors in winter. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Fargo, North Dakota. Island Park downtown has the most courts, with 7, and it's the only park where we found lights.",
    "sub": "All of them are Fargo Park District courts. In winter, the park district's own fitness center has seven indoor courts, with extra rules for people who aren't members.",
    "indoor_head": "Indoor tennis in Fargo",
    "indoor": "Courts Plus is the park district's fitness center. It has seven tennis courts for $22 an hour, and people who aren't members pay a $15 guest fee on top.",
  },
  "book": {"url": LIST, "text": "Fargo Park District", "phone": "701-499-6060",
           "more": [["Indoor courts at Courts Plus", CP + "tennis/"]]},
  "rules": [
    ["Turning up to play", "We found no way to reserve an outdoor court on the park district's website, and no fee for playing."],
    ["Busy times", "In summer 2026 there were lessons for kids at Elephant Park and Discovery on weekday mornings, more youth training at Discovery on weekday afternoons, and adult leagues there on Monday and Tuesday evenings."],
    ["Hours", "Parks are open from 6 am to 10 pm, unless a sign at the park says something else."],
    ["Lights", "You can see light poles at all three groups of courts at Island Park. The park district's website doesn't say when the lights are on."],
    ["Season", "In 2026 the outdoor courts were open by mid-April. We didn't find a date for when the nets come down in the fall."],
    ["Playing indoors", "You can book a court at Courts Plus online or by phone at 701-237-4805. If you come without a member, you have to live at least 50 miles outside Fargo or buy a $150 punch card, so call before you go. Bring a photo ID."],
    ["Pickleball", "Brunsdale, Longfellow and Valley View parks have 17 courts just for pickleball. Two of the tennis courts at Bennett Park have pickleball lines too."],
    ["Coaching", "Doing business in a park, like giving paid lessons, takes a permit or permission from the park district."],
    ["Questions", "The Fargo Park District is at 701-499-6060."],
  ],
  "sources": [
    ["Fargo Park District: parks with tennis courts", LIST],
    ["Fargo Park District: park rules, August 2026 (PDF)", RULES],
    ["Fargo Park District: courts open for 2026", OPEN26],
    ["Courts Plus: tennis", CP + "tennis/"],
    ["Courts Plus: guest rules and prices", CP + "memberships/"],
  ],
  "source_from": "the park district",
  "source_note": "The park pages don't say how many courts there are, so we counted them on aerial photos. Our total is the same 32 the park district gives in its own fact sheet. The lights at Island Park come from a photo from April 2024, where you can see the poles.",
  "sources_differ": [],
  "labels": [
    ["Downtown", 46.8775, -96.8015],
    ["NDSU", 46.8935, -96.8020],
    ["West Acres", 46.8600, -96.8480],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Fargo North, South and Davies high schools, Carl Ben Eielson Middle School": "Nothing official found about public play",
    "Fargo Country Club": "Members only",
    "Apartment and backyard courts": "Private",
    "Brunsdale, Longfellow, Valley View": "Pickleball only",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (32, 6, 7), tot
(HERE / "nd-fargo.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("nd-fargo.json", tot)
