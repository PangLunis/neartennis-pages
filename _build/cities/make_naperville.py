"""Naperville, Illinois public courts -> _build/cities/il-naperville.json, which build_city_pages.py reads.
Which parks: the six with tennis in the Naperville Park District's own park finder. Counts: the park district's 2027 Winter Program
Guide (page 115), checked on aerial photos from March 9, 2026. Pins are ours. All read Dec 30, 2026. School, club, HOA and
apartment courts are left out.
Run: python3 -I _build/cities/make_naperville.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://napervilleparks.org/"
LOC = G + "location/"
TENNIS = G + "tennis"
FAQ = G + "parksfaqs"
GUIDE = "https://online.flippingbook.com/view/623544756/115/"
RULES = "https://online.flippingbook.com/view/697119873/37/"
LIT, DAY = "Courts with lights", "Daytime courts"

# name, lat, lon, address, courts, lit, pickleball lines on, note, page
ROWS = {
 LIT: [
  ("Knoch Park", 41.7655453, -88.1574988, "724 S West St", 12, 12, 0, "The biggest group of public courts in Naperville, in two rows of six. It has separate pickleball courts", "knochpark"),
  ("Nike Sports Complex", 41.7986323, -88.1532834, "288 W Diehl Rd", 8, 8, 8, "Pickleball players bring their own nets, and there are four courts just for pickleball. Building work on other parts of the park is planned through 2028", "nikesportscomplex"),
  ("DuPage River Sports Complex", 41.7134218, -88.129688, "2807 S Washington St", 4, 4, 4, "Pickleball players bring their own nets", "dupageriversportscomplex"),
  ("Wolf's Crossing Community Park", 41.7040536, -88.2309519, "3252 Wolf's Crossing Rd", 2, 2, 2, "It also has four courts just for pickleball", "wolfscrossingcommunitypark"),
 ],
 DAY: [
  ("Ranchview Park", 41.7404493, -88.0970291, "1727 Ranchview Dr", 6, 0, 6, "Built on the roof of a concrete reservoir, with a plastic tile surface instead of painted asphalt", "ranchviewpark"),
  ("Ashbury Park", 41.7046693, -88.1837502, "1740 Conan Doyle Rd", 4, 0, 4, "These have a cushioned surface over the asphalt", "ashburypark"),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, c, lit, pb, note, page in rows:
        p = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0,
             "note": note, "url": LOC + page}
        if lit: p["lights"] = True
        if pb: p["pickleball"] = pb
        parks.append(p)

city = {
  "city": "Naperville", "state": "IL", "gov": "the Naperville Park District", "runs": "The park district", "checked": "2026-12-30",
  "parks_word": "parks",
  "groups": list(ROWS), "locality": {g: "Naperville" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Naperville, Illinois: map, lights and rules",
    "desc": "{courts} public tennis courts at {parks} parks in Naperville, Illinois: where they are, which have lights, which are shared with pickleball, and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Naperville, Illinois. Four of those parks have lights. Knoch Park has the most courts, with 12.",
    "sub": "The Naperville Park District runs all of them and leaves the nets up all year. Its own lessons and programs, and the school district's, get the courts first.",
    "indoor_head": "Indoor tennis in and near Naperville",
    "indoor": "Vaughan Tennis Center and Eola Tennis Academy, both in Aurora, rent courts to people who aren't members. The other three are membership clubs that let other people in for things like drills, lessons or league play.",
  },
  "book": {"url": TENNIS, "text": "Lessons from the park district", "phone": "630-848-5000",
           "more": [["Courts at each park, in the program guide", GUIDE]]},
  "rules": [
    ["Turning up to play", "We found no way to reserve a tennis court on the park district's website, and no fee for playing. Lessons and programs run by the park district and the school district have priority on the courts."],
    ["Hours", "The parks are open from sunrise until an hour after sunset. A court with lights stays open until the lights go off."],
    ["Lights", "The park district says its sports lights can be on until 10 or 11 pm, depending on the park. It doesn't give a time just for tennis."],
    ["Winter", "The tennis nets stay up all year. Fenced courts may be closed while there's snow or ice on them."],
    ["Pickleball", "Every park here except Knoch has pickleball lines on its tennis courts. At Ashbury, and on the west side at Ranchview, pickleball is played over the tennis nets."],
    ["Private lessons", "The park district's own lessons are $69 an hour with a staff instructor or $79 with a certified pro, for one to three people. Call 630-848-5000 to sign up. Anyone else needs a permit from the park district to teach in its parks."],
    ["Questions", "The park district is at 630-848-5000."],
  ],
  "sources": [
    ["Naperville Park District: tennis lessons and prices", TENNIS],
    ["Naperville Park District: 2027 Winter Program Guide, page 115, courts at each park", GUIDE],
    ["Naperville Park District: common questions, with nets and lights", FAQ],
    ["Naperville Park District: Ordinance 641, park hours and permits", RULES],
  ],
  "source_from": "the park district",
  "source_note": "The number of courts comes from the park district's program guide, and we checked it on aerial photos from March 2026. Its web page for Wolf's Crossing says four tennis courts, but the guide and the photo both show two.",
  "sources_differ": [
    "Wolf's Crossing Community Park: the park's page says 4 lit tennis courts lined for pickleball; the 2027 guide says 2 lit courts and the March 2026 photo shows 2",
  ],
  "labels": [
    ["Downtown", 41.7726, -88.1474],
    ["Cress Creek", 41.7885, -88.1625],
    ["White Eagle", 41.7225, -88.2090],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Neuqua Valley, Naperville North and Naperville Central high schools": "Nothing official found about public play",
    "Swim and racquet clubs, HOA and apartment courts": "Members or residents only",
    "Cress Creek Country Club": "Members only",
    "Frontier Sports Complex, Fort Hill": "Pickleball only",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (36, 6, 26), tot
assert sum(1 for r in parks if r["lit"]) == 4
(HERE / "il-naperville.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("il-naperville.json", tot)
