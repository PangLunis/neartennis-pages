"""Springfield, Massachusetts public courts -> _build/cities/ma-springfield.json, which build_city_pages.py reads. The city's parks only.
Sources, read Jan 1, 2027: the city's tennis and pickleball page (updated July 7, 2026), park addresses, vehicle fees (updated July 30, 2025), its closed bids list, the Springfield Tennis Club's site, The Reminder (Hubbard, Nov 2024) and NEPM (clay, Sept 2024).
Counts: our own, by eye, on Esri photos from March 18, 2025. Blunt 6, Forest Park 15 hard + 8 clay, Hubbard 2, Nathan Bill 4, Van Horn 4. Greenleaf was rebuilt after the photo (opened Sept 26, 2025), so its 1 court is the city page's number.
The city page names only the Blunt courts with pickleball lines (2 of 6) and says 1 tennis court at Hubbard; The Reminder and the photo both say 2.
Lights: the city lists none and parks are open dawn to dusk, so none are claimed.
Left off: Nahorniak (Balliet) Park, 2 cracked courts on the photo, not on the city's tennis page, design bid 27-077 (Dec 17, 2026).
Re-check: Nathan Bill and Nahorniak rebuilds (bids 27-035, 27-077), car fees and the club's price each spring.
Run: python3 -I _build/cities/make_springfield_ma.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.springfield-ma.gov/"
TENNIS, FACILITIES, CAR = S + "park/facilities/pickleball", S + "park/park-facilities", S + "park/park-fees"
BIDS = S + "finance/procurement-bids/closed_bids.php"
CLUB = "https://www.forestparktennis.com/"
HUBBARD = "https://thereminder.com/local-news/hampden-county/springfield/springfield-announces-conclusion-of-three-neighborhood-projects/"
NEPM = "https://www.nepm.org/regional-news/2024-09-06/springfield-tennis-star-tim-mayotte-returns-home-to-help-fix-up-forest-park-clay-courts"
FOREST, OTHER = "Forest Park", "Other city parks"

# name, lat, lon, address, zip, courts, courts that also have pickleball lines, note, more
ROWS = {
FOREST: [
  ("Forest Park, hard courts", 42.08378, -72.56360, "299 Sumner Ave", "01108", 15, 0, "Five rows of three. There's a fee to drive into the park", {}),
  ("Forest Park, clay courts", 42.08355, -72.56600, "309 Sumner Ave", "01108", 8, 0, "Red clay, across the park road from the hard courts. Public, and the Springfield Tennis Club looks after them", {}),
], OTHER: [
  ("Blunt Park", 42.12645, -72.54790, "1800 Roosevelt Ave", "01109", 6, 2, None, {}),
  ("Nathan Bill Park", 42.0947943, -72.5407429, "149 Plumtree Rd", "01118", 4, 4, "The city is planning to rebuild these courts", {}),
  ("Van Horn Park", 42.12440, -72.59095, "625 Armory St", "01104", 4, 0, "Plain asphalt courts", {}),
  ("Hubbard Park", 42.15064, -72.49210, "201 Parker St", "01151", 2, 0, "Rebuilt in 2024. Two more courts here are just for pickleball", {}),
  ("Greenleaf Park", 42.1171169, -72.496996, "1187 Parker St", "01129", 1, 0, "Rebuilt in 2025. Six more courts here are just for pickleball", {}),
]}
OFF = {
  "Nahorniak Park": "Two badly cracked courts that the city's tennis page doesn't list; the city took design bids in December 2026 to rebuild them",
  "Springfield Central High and Kiley Middle School": "No word on public hours",
  "Springfield College, Western New England University, American International College": "College courts, no word on public hours",
  "Pope Francis Prep and Pioneer Valley Christian Academy": "Private schools",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, lines, note, more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": 0, "lights": False, "reserve": 0, "walkon": 0}
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        r.update(more)
        parks.append(r)

city = {"city": "Springfield", "state": "MA", "gov": "the City of Springfield", "checked": "2027-01-01", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {a: "Springfield" for a in ROWS},
  "words": {"title": "Public tennis courts in Springfield, Massachusetts: map and clay courts",
    "desc": "{courts} public tennis courts at {parks} city parks in Springfield, Massachusetts: where the red clay courts are, what parking costs at Forest Park, and indoor clubs nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Springfield, Massachusetts. Forest Park has 23 of them, and eight of those are red clay, which is rare in New England.",
    "sub": "We found no fee to play. Courts are open from dawn to dusk. Driving into Forest Park costs $3 a day with Massachusetts plates.",
    "indoor_head": "Indoor clubs nearby",
    "indoor": "One club in Ludlow where anyone can rent a court, and one in Enfield, Connecticut that takes non-members as guests."},
  "indoor_pages": [["Massachusetts", "/indoor-tennis/massachusetts/"], ["Connecticut", "/indoor-tennis/connecticut/"]],
  "book": {"url": TENNIS, "text": "See the city's tennis page", "phone": "413-787-6435", "more": [["Springfield Tennis Club (clay courts)", CLUB], ["Courts in Worcester", "/tennis-courts/massachusetts/worcester/"]]},
  "rules": [
    ["Getting a court", "We found no fee and no booking page for a casual game. For questions, call the city's recreation office at 413-787-6435."],
    ["Hours and lights", "Courts are open every day from dawn to dusk. The city doesn't list lights at any of them, so plan to play in daylight."],
    ["Driving into Forest Park", "It's $3 a day with Massachusetts plates and $5 with plates from another state, cash only. A pass for the calendar year is $13 for Springfield residents, $7 for residents 60 and over, $23 for people from other Massachusetts towns and $28 for everyone else. Buy it with cash or a check at the Information Center by the Sumner Avenue entrance, and bring your car registration."],
    ["The clay courts", "Eight red clay courts that go back to the 1920s. They're public, and you don't have to join the club to play. Springfield Tennis Club membership helps pay for their upkeep. It's $60 a season, or $80 for a family, and it includes a yearly parking pass for the park."],
    ["Finding a game", "The Springfield Tennis Club's website lists a free Saturday morning mixer, open to everyone, from May to October. That notice is from 2024, so check with the club for this year's dates."],
    ["Newer courts", "Hubbard Park's courts were rebuilt in 2024. Greenleaf Park's new courts opened in September 2025."],
    ["Work coming up", "The city took bids from designers in September 2026 to rebuild the courts at Nathan Bill Park. We found no date for the work, so call before you go."],
    ["Pickleball", "Greenleaf has six courts just for pickleball and Hubbard has two. All four tennis courts at Nathan Bill have pickleball lines too, and so do two at Blunt."],
    ["Nahorniak Park", "This park at 112 Seymour Avenue has two badly cracked tennis courts, so we didn't count them. The city took bids from designers in December 2026 to rebuild them."],
    ["Schools and colleges", "Several schools and colleges here have courts. We found no public hours for them, so they aren't counted."],
    ["Indoor courts", "Ludlow Tennis Club has eight indoor courts. Anyone can play, for $36 an hour plus a $15 guest fee. Enfield Tennis Club, just over the Connecticut line, has five. Non-members can play there as a guest up to six times a season, and the guest fee is $10."]],
  "sources": [["tennis and pickleball courts", TENNIS], ["park addresses", FACILITIES], ["Forest Park car fees and hours", CAR], ["bids for court work", BIDS], ["Springfield Tennis Club membership", CLUB + "membership"], ["the clay courts, from NEPM", NEPM], ["Hubbard Park's new courts, from The Reminder", HUBBARD]],
  "source_from": "the City of Springfield and the Springfield Tennis Club",
  "source_note": "We counted the courts on aerial photos from March 2025. Greenleaf Park was rebuilt after that, so its count comes from the city's page. The city's page lists fewer courts at Blunt and Hubbard than we saw.",
  "sources_differ": [
    "Blunt Park: the city's page lists only the two courts with pickleball lines; the photos show six tennis courts.",
    "Hubbard Park: the city's page says one tennis court; a November 2024 news story and the photos show two."],
  "labels": [["Downtown", 42.1040, -72.5820], ["Page Blvd", 42.1390, -72.5617], ["Boston Rd", 42.1330, -72.5258], ["Indian Orchard", 42.1575, -72.5040], ["Wilbraham Rd", 42.1163, -72.5228]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len({r["name"].split(",")[0] for r in parks}), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (40, 6, 0, 6), got
assert sum(r["courts"] for r in parks if r["area"] == FOREST) == 23
(HERE / "ma-springfield.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks")
