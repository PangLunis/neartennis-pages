"""Brooklyn Park, Minnesota public courts -> _build/cities/mn-brooklynpark.json, which build_city_pages.py reads.
Which parks have tennis: the City of Brooklyn Park's parks and trails chart (September 2022). How many courts and which have lights: the park pages of its 2019 ten-year park system plan (Central 2 with lights, Noble 2 with lights, Hamilton 2, Hartkopf 2, River 2, Sunnylane 2, Willows of Aspen 1, Willowstone 2). The city gives no count for Bass Creek and Norwood. We counted all ten parks on aerial photos from April 16, 2026 and got the same numbers (Bass Creek 2, Norwood 2). All pages read Dec 31, 2026.
Hartkopf isn't ticked for tennis in the 2022 chart, but both courts and their nets are in the April 2026 photo. Lakeland is ticked, but the court is gone (the 2019 plan said to remove it; the photo shows basketball and garden plots).
Willows of Aspen was repaved after that photo: the city said the week of August 17, 2026 for about three weeks, and satellite pictures show new asphalt by October 2 and a colored surface by November 6. Its new lines are unknown, so no pickleball lines are given.
Pickleball lines: seen in the April 2026 photo at Bass Creek, Central, Hamilton, Norwood and Willowstone (two courts each). Pins are ours (the middle of the courts).
Re-check: spring 2027 (Willows of Aspen's lines, the worn courts at Hartkopf and Sunnylane, 2027 lesson dates and price).
Run: python3 -I _build/cities/make_brooklyn_park_mn.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.brooklynpark.org/"
CHART = C + "wp-content/uploads/2022/09/Parks-Features.pdf"
PLAN = C + "wp-content/uploads/2019/10/AppendixAandB.pdf"
MAP = C + "wp-content/uploads/2020/04/2020-Parks-and-Trails-Map.pdf"
ORD = C + "wp-content/uploads/2020/08/Park-Ordinance-2022.pdf"
LESSON, PICKLE = C + "adults/adult-sports-2/adult-tennis/", C + "adults/adult-sports-2/adult-pickleball/"
WILLOW = C + "city-projects/park-improvement-projects/in-the-works/willows-of-aspen-park-project/"
USTA = "https://www.usta.com/content/dam/usta/sections/northern/pdf/2026-updated-tennis-in-your-park-sites.pdf"
LIT, DAY = "Parks with lights", "Parks without lights"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, note
ROWS = {
LIT: [
  ("Central Park", 45.10550, -93.34463, "8440 Regent Ave N", "55443", 2, 2, 2, "City tennis lessons are here in summer"),
  ("Noble Sports Park", 45.12944, -93.33948, "4701 Oak Grove Pkwy", "55443", 2, 2, 0, None),
], DAY: [
  ("Bass Creek Park", 45.07595, -93.39182, "6665 Boone Ave N", "55428", 2, 0, 2, None),
  ("Hamilton Park", 45.10200, -93.36274, "6101 Candlewood Dr", "55445", 2, 0, 2, None),
  ("Hartkopf Park", 45.08869, -93.36325, "7324 Hampshire Ave N", "55428", 2, 0, 0, "The surface looked worn in April 2026"),
  ("Norwood Park", 45.10297, -93.30783, "8100 Newton Ave N", "55444", 2, 0, 2, "Six more courts here are just for pickleball"),
  ("River Park", 45.10294, -93.28254, "101 83rd Ave N", "55444", 2, 0, 0, None),
  ("Sunnylane Park", 45.06757, -93.38173, "6240 Sunny Lane", "55428", 2, 0, 0, "The surface looked worn in April 2026"),
  ("Willowstone Park", 45.12686, -93.30759, "1909 95th Ave N", "55444", 2, 0, 2, None),
  ("Willows of Aspen Park", 45.13354, -93.32815, "9838 Fallgold Pkwy", "55443", 1, 0, 0, "The court was repaved in fall 2026"),
]}
OFF = {
  "Lakeland Park": "The city's 2022 chart still lists tennis, but the court is gone in the April 2026 photo",
  "North Hennepin Community College": "No tennis anymore; the April 2026 photo shows a lawn",
  "Park Center Senior High School": "10 courts, no official word that anyone can walk on",
  "Champlin Park High School": "12 courts, no official word that anyone can walk on",
  "North View Middle School": "4 courts, no official word that anyone can walk on",
  "Sipe Park and Evergreen Park": "2 courts each, just outside the city",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, lit, lines, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": 0}
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r)

city = {"city": "Brooklyn Park", "state": "MN", "gov": "the City of Brooklyn Park", "checked": "2026-12-31", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {a: "Brooklyn Park" for a in ROWS},
  "words": {"title": "Public tennis courts in Brooklyn Park, Minnesota: map and lights",
    "desc": "{courts} public tennis courts at {parks} city parks in Brooklyn Park, Minnesota: which have lights, which share lines with pickleball, and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Brooklyn Park, Minnesota. The four at Central Park and Noble Sports Park have lights.",
    "sub": "We found no city page for reserving a tennis court and no court fee, so plan to walk on when a court is free. Parks are open from 6 a.m. to 10 p.m.",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "We don't know of an indoor tennis club in Brooklyn Park itself. These are in nearby cities, and some have rules for guests."},
  "indoor_pages": [["Minnesota", "/indoor-tennis/minnesota/"]],
  "book": {"url": LESSON, "text": "City tennis lessons", "more": [["The city's chart of what each park has (PDF)", CHART]]},
  "rules": [
    ["Walking on", "The city's pages don't show a way to reserve a tennis court. You need a permit from the city for a tournament or to have a court to yourself. To ask, call 763-493-8333."],
    ["Hours", "City parks are open from 6 a.m. to 10 p.m."],
    ["Lights", "Only Central Park and Noble Sports Park have lights on the tennis courts. The city doesn't say when they go off."],
    ["Lessons", "The city taught adult lessons at Central Park in summer 2026: six Wednesday evenings for $85, with a beginner and an intermediate class. Its 2019 park plan also lists tennis lessons at Noble Sports Park, Willows of Aspen Park and Willowstone Park."],
    ["Play in the park", "USTA Northern listed Central Park for its Tennis in Your Park program on Wednesdays and Saturdays from June to August 2026."],
    ["Pickleball", "Ten of the courts have pickleball lines too. Norwood Park also has six courts just for pickleball. From April to October the city runs free pickleball at Norwood and Bass Creek, so those tennis courts can be busy."],
    ["New surface at Willows of Aspen", "The city had the one court here repaved from August 2026, and satellite pictures from November show a colored surface. We haven't seen its new lines yet."],
    ["No tennis here anymore", "The city's 2022 chart still lists tennis at Lakeland Park, but the April 2026 photo shows basketball courts and gardens there. At North Hennepin Community College it shows a lawn where a tennis court used to be."],
    ["School courts", "Park Center Senior High has 10 courts, Champlin Park High has 12 and North View Middle School has 4. We found no official word that anyone can walk on, so we left them out."],
    ["Just outside the city", "Sipe Park and Evergreen Park have two courts each. They aren't in Brooklyn Park, so they aren't counted here."]],
  "sources": [["what each park has (PDF, 2022)", CHART], ["park system plan (PDF, 2019)", PLAN], ["parks and trails map (PDF, 2020)", MAP], ["park rules (PDF)", ORD], ["adult tennis lessons", LESSON], ["adult pickleball", PICKLE], ["Willows of Aspen project", WILLOW], ["USTA Northern park sites (PDF)", USTA]],
  "source_from": "the City of Brooklyn Park and USTA Northern",
  "source_note": "We also counted every court on aerial photos from April 2026. The city doesn't give a number for Bass Creek and Norwood, so those two counts come from the photos.",
  "sources_differ": [
    "Hartkopf Park: two tennis courts in the 2019 plan, none in the 2022 chart; both courts and their nets are in the April 2026 photo.",
    "Lakeland Park: tennis in the 2022 chart, but the 2019 plan said to remove the court and it's gone in the April 2026 photo.",
    "Central Park: 8440 Regent Ave N in the city's plan, 8232 Regent Ave N in USTA Northern's list."],
  "labels": [["Brooklyn Blvd", 45.0945, -93.3732], ["85th Ave N", 45.1088, -93.3200], ["93rd Ave N", 45.1231, -93.3700], ["Noble Pkwy", 45.1160, -93.3384]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (19, 10, 4, 10), got
(HERE / "mn-brooklynpark.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks")
