"""Shreveport, Louisiana public courts -> _build/cities/la-shreveport.json, which build_city_pages.py reads.
Counts: the city parks department's (SPAR) park pages plus our own count on aerial photos from October 2025. Lights: light poles seen on the photos (Querbes, Southern Hills, Bill Cockrell, A.B. Palmer, David Raines, Bilberry); the city's pages don't say which courts are lighted. We couldn't confirm any at Valencia, Airport or A.C. Steere.
Southern Hills: the park page says 10 tennis courts; the photos show 8 plus a pad with 6 pickleball courts. The park pages print ZIP 71129 for all three tennis centers; ours come from the centers' own pages and the Census map.
Prices are SPAR's January 2024 list, the newest we found. All pages read Dec 31, 2026. Pins are ours (the middle of the courts).
Not counted (no usable tennis lines): Mamie Hicks, Highland, Fairgrounds, Hyde. No court found on the photos: Ford, Ingleside. Caddo Parish parks aren't city parks.
Re-check spring and summer 2027: A.C. Steere rebuild (bids Sept 1, 2026), Highland and Bilberry resurfacing (bids Sept 2026), Mamie Hicks renovation (bids Oct 27, 2026), new SPAR prices.
Run: python3 -I _build/cities/make_shreveport_la.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.myspar.org/"
QT = "https://www.querbestennis.com/"
RATES = S + "Blog.aspx?IID=89#item"
CENTERS, PARKS = "City tennis centers", "City parks"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, city page, note, more
ROWS = {
CENTERS: [
  ("Querbes Tennis Center", 32.477619, -93.727884, "3507 Beverly Pl", "71104", 11, 11, 0, "308/Querbes", "Six clay courts and five hard courts, plus two pickleball courts", {"book": QT, "phone": "318-584-3127", "backboard": True}),
  ("Bill Cockrell Tennis Center", 32.466795, -93.863222, "4109 Pines Rd", "71119", 10, 10, 0, "300/Bill-Cockrell", "Also called Westside Park", {"phone": "318-673-7790"}),
  ("Southern Hills Tennis Center", 32.403024, -93.783375, "1000 W Bert Kouns Industrial Loop", "71118", 8, 8, 2, "309/Southern-Hills", "Six more courts here are just for pickleball", {"phone": "318-517-5674"}),
], PARKS: [
  ("Valencia Park", 32.495485, -93.718823, "1800 Viking Dr", "71101", 8, 0, 0, "311/Valencia-Park", None, {"backboard": True}),
  ("A.B. Palmer Park", 32.432543, -93.747558, "547 E 79th St", "71106", 5, 5, 0, "285/AB-Palmer", None, {}),
  ("Bilberry Park", 32.492978, -93.784805, "1902 Alabama Ave", "71109", 4, 4, 0, "298/Bilberry-Park", "Worn surface. The city asked for bids to resurface these courts in September 2026", {}),
  ("David Raines Park", 32.536465, -93.828469, "2920 Round Grove Ln", "71107", 2, 2, 0, "302/David-Raines", None, {}),
  ("Airport Park", 32.449069, -93.811335, "6500 Kennedy Dr", "71109", 2, 0, 0, "287/Airport-Park", None, {}),
  ("A.C. Steere Park", 32.464621, -93.719683, "4009 Youree Dr", "71105", 2, 0, 0, "328/AC-Steere-Purple-Park", "Closed to the public during school hours. Faded lines. The city asked for bids to rebuild these courts, so check first", {"backboard": True}),
]}
OFF = {
  "Mamie Hicks Park": "2 courts with the lines mostly gone; the city asked for bids to renovate them in October 2026",
  "Highland Park": "3 courts with no lines; the city asked for bids to resurface them in September 2026",
  "Fairgrounds Park": "Old, cracked court",
  "Hyde Park": "Old court with no lines or net",
  "Ford Park and Ingleside Park": "The city's pages list a tennis court, but we couldn't find one on the photos",
  "Pierremont Oaks Tennis Club, Southern Trace Country Club, East Ridge Country Club": "Private clubs",
  "LSU Shreveport": "8 courts, no word on public hours",
  "Schools and apartments": "No word on public hours, or private",
  "Bossier City courts": "Outside the city",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, lit, lines, slug, note, more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": 0, "url": S + slug}
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        r.update(more)
        parks.append(r)

city = {"city": "Shreveport", "state": "LA", "gov": "the City of Shreveport", "checked": "2026-12-31", "parks_word": "city parks and tennis centers",
  "groups": list(ROWS), "locality": {a: "Shreveport" for a in ROWS},
  "words": {"title": "Public tennis courts in Shreveport, Louisiana: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks and tennis centers in Shreveport, Louisiana: which have lights, where the clay courts are, and what they cost. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and tennis centers in Shreveport, Louisiana. Three city tennis centers have 29 of them, and Querbes has six clay courts.",
    "sub": "At the tennis centers an adult pays $4 for an hour, going by the city's 2024 price list. We found no fee for the courts in the other parks."},
  "indoor_pages": [["Louisiana", "/indoor-tennis/louisiana/"]],
  "book": {"url": QT, "text": "Reserve at Querbes", "phone": "318-584-3127", "more": [["Court prices", RATES], ["City parks department", S]]},
  "rules": [
    ["Prices at the tennis centers", "$4 for one hour or $8 for two for adults. $3 or $6 for juniors (10 to 18), seniors (65 and up), people who are disabled, and military, active or retired. Pickleball is $3.50 or $7. This is the city's January 2024 list, the newest we found, so ask when you call."],
    ["Yearly passes", "The same list has a year (January to December) at $375 for an adult, $250 for a junior, $292 for a senior and $563 for a family of two. Each extra family member is $125."],
    ["Querbes hours", "Monday to Thursday 8 a.m. to 9 p.m., Friday 8 a.m. to 6 p.m., Saturday 8 a.m. to 4 p.m., Sunday 10 a.m. to 4 p.m. From Memorial Day to Labor Day it closes from 1 to 4 p.m. Monday to Thursday. The rest of the year only the clay courts close at those times, for upkeep."],
    ["Clay courts", "The six at Querbes are the only public clay courts we found in the city. All the other courts are hard courts."],
    ["Lights", "The city's pages don't say which courts have lights. We saw light poles on aerial photos at Querbes, Southern Hills, Bill Cockrell, A.B. Palmer, David Raines and Bilberry. We couldn't confirm any at Valencia, Airport or A.C. Steere, so ask before you plan a night game."],
    ["Park hours", "The city lists hours for the community centers beside the courts, not for the courts. Most are open 8 a.m. to 8 p.m. on weekdays and 9 a.m. to 3 p.m. on Saturday, and closed on Sunday."],
    ["A.C. Steere Park", "The park is closed to the public during school hours in the school year. The city asked for bids in September 2026 to rebuild its two courts, so call 318-673-7727 before you go."],
    ["Courts to skip for now", "Mamie Hicks Park and Highland Park still have tennis courts, but the lines are gone or nearly gone. The city asked for bids to fix both in fall 2026. The old courts at Fairgrounds Park and Hyde Park aren't usable for tennis either."],
    ["Pickleball", "Southern Hills has six courts just for pickleball, and two of its tennis courts have pickleball lines too. Querbes has two pickleball courts."],
    ["Indoor courts", "The Indoors Racket Club at 8201 Tennis Court Lane has an indoor tennis building. We couldn't find its own website, its prices or whether non-members can play, so call 318-869-3303 first."],
    ["Just outside the city", "The Bossier Tennis Center in Bossier City, across the Red River, is a public center with 18 courts, 12 of them clay. It isn't in Shreveport, so it isn't counted here. Call 318-213-2108 for hours and prices."]],
  "sources": [["parks department", S], ["court prices", RATES], ["Querbes Tennis Center hours", QT + "hoursofoperation"], ["who runs Querbes and Southern Hills", QT + "about-rms"], ["Bossier Tennis Center", "https://www.bossiercity.org/414/Bossier-Tennis-Center"]] + [[n, S + s] for n, s in (("Querbes", "308/Querbes"), ("Southern Hills", "309/Southern-Hills"), ("Bill Cockrell", "300/Bill-Cockrell"), ("A.C. Steere Park", "328/AC-Steere-Purple-Park"))],
  "source_from": "the City of Shreveport and Querbes Tennis Center",
  "source_note": "We also counted every court on aerial photos from October 2025.",
  "sources_differ": [
    "Southern Hills Tennis Center: the city's park page says ten tennis courts; the photos show eight, plus six pickleball courts.",
    "Ford Park and Ingleside Park: the city's pages list a tennis court, but we couldn't find one on the photos."],
  "labels": [["Hollywood Ave", 32.4585, -93.8215], ["W 70th St", 32.4420, -93.7730], ["Hearne Ave", 32.4753, -93.7805], ["Youree Dr", 32.4270, -93.7091], ["Mansfield Rd", 32.4188, -93.7880]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (52, 9, 40, 2), got
assert sum(r["courts"] for r in parks if r["area"] == CENTERS) == 29
(HERE / "la-shreveport.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks")
