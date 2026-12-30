"""Bloomington, Minnesota public courts -> _build/cities/mn-bloomington.json, which build_city_pages.py reads.
Places, addresses and lights: the city's court map (June 2020) and its park pages. Counts: that map, corrected with aerial photos from
April 20, 2026 (Dred Scott and Bryant were rebuilt with fewer tennis courts). Pins are ours. All read Dec 30, 2026. Courts the city calls
private recreation facilities (Jefferson and Kennedy high schools, Indian Mounds Elementary), other schools, clubs and private courts are
left out.
Run: python3 -I _build/cities/make_bloomington.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://www.bloomingtonmn.gov/"
P = G + "pr/parks/"
MAP = G + "sites/default/files/66b_pickleball_tenniscourt_location_map.pdf"
RULES = G + "sites/default/files/2021-06/2019_parkrulesupdated11_5.pdf"
LEAGUE, YOUTH = G + "pr/adult-sports-and-leagues", G + "pr/youth-programs"
LIGHTS, WEST, MID, EAST = "Courts with lights", "West Bloomington", "Central Bloomington", "East Bloomington"

# name, lat, lon, address, courts, lit, note, page
ROWS = {
 LIGHTS: [
  ("Valley View Playfield", 44.83977, -93.2728623, "9000 Portland Ave S", 6, 6, "The Marcia Bach Tennis Courts, renamed in June 2026. Two rows of three. City leagues and Saturday kids' lessons used them in summer 2026", "valley-view-playfield"),
  ("Dred Scott Playfield", 44.8045453, -93.3853429, "10820 Bloomington Ferry Rd", 4, 4, "Four new courts in 2022, with six separate pickleball courts. City leagues, adult lessons and kids' camps used them in summer 2026", "dred-scott-playfield"),
  ("Smith Park", 44.8553987, -93.2635396, "8155 Park Ave S", 2, 2, "Also marked for pickleball. The city says to park on Park Ave just north of E 82nd St, or on E 82nd St at 10th Ave S", "smith-park"),
 ],
 WEST: [
  ("Sunrise Park", 44.8328981, -93.3926879, "9401 Bloomington Ferry Rd", 2, 0, "Also marked for pickleball", "sunrise-park"),
  ("Reynolds Park", 44.8514037, -93.3766457, "7201 W 83rd St", 2, 0, "Also marked for pickleball", "reynolds-park"),
  ("Hyland Hills Tennis Courts", 44.8253386, -93.3634828, "9858 Edgewood Rd", 2, 0, "A half-acre site with just the courts. Also marked for pickleball", "hyland-hills-tennis-courts"),
  ("Ridgeview Park", 44.8326631, -93.360592, "6001 W 94th St", 2, 0, "Tennis only on the city's map", "ridgeview-park"),
  ("Brye Park", 44.8131815, -93.3554008, "10500 Xavier Ave S", 1, 0, "Tennis only on the city's map", "brye-park"),
 ],
 MID: [
  ("Northcrest Park", 44.8556763, -93.3245217, "3500 W 81st St", 2, 0, "The surface looked new on the April 2026 photo. Also marked for pickleball", "northcrest-park"),
  ("Poplar Bridge Park", 44.84886, -93.3401415, "4600 W 85th St", 2, 0, "The city's map lists a backboard for hitting on your own. Also marked for pickleball", "poplar-bridge-park"),
  ("Brookside Park", 44.8229762, -93.3206149, "10000 Xerxes Ave S", 2, 0, "The city's map lists a backboard for hitting on your own. Also marked for pickleball", "brookside-park"),
  ("Haeg Park", 44.8542193, -93.308242, "8301 Penn Ave S", 2, 0, "Tennis only on the city's map", "haeg-park"),
  ("Southwood Park", 44.8001849, -93.3400838, "4800 Terracewood Dr", 2, 0, "Also marked for pickleball", "southwood-park"),
  ("Tarnhill Park", 44.8266271, -93.3393448, "9650 Little Rd", 1, 0, "One court, with a backboard on the city's map. Also marked for pickleball", "tarnhill-park"),
  ("Westwood Park", 44.8080467, -93.3235447, "3490 W 109th St", 1, 0, "One tennis court with pickleball lines too, next to eight courts just for pickleball", "westwood-park"),
  ("Southglen Park", 44.8100777, -93.3440851, "10701 Rich Rd", 1, 0, "One court, badly cracked on the April 2026 photo. Try another park first", "southglen-park"),
 ],
 EAST: [
  ("Bryant Park", 44.8486849, -93.2916337, "1001 W 85th St", 2, 0, "New courts, part of the park's 2025 rebuild. The city held adult lessons here in July and August 2026", "bryant-park"),
  ("Vanderbie Park", 44.8367479, -93.2922596, "1001 W 92nd St", 2, 0, "Also marked for pickleball", "vanderbie-park"),
  ("Wright's Lake Park", 44.8511831, -93.2492402, "8501 17th Ave S", 2, 0, "About half a mile from the Mall of America. Also marked for pickleball", "wrights-lake-park"),
  ("River Ridge Playlot", 44.8449294, -93.2393226, "8715 River Ridge Rd", 2, 0, "A small park with a playground. Also marked for pickleball", "river-ridge-playlot"),
  ("Gene C. Kelly Youth Playfield", 44.8177069, -93.2755626, "185 E 102nd St", 2, 0, "Badly cracked on the April 2026 photo. Try another park first", "gene-c-kelly-youth-playfield"),
  ("Cedarcrest Park", 44.8472253, -93.2533446, "8700 Bloomington Ave S", 1, 0, "One court, also marked for pickleball. The park has a free splash pad in summer", "cedarcrest-park"),
 ],
}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, c, lit, note, url in rows:
        r = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "note": note, "url": P + url}
        if lit: r["lights"] = True
        parks.append(r)

city = {
  "city": "Bloomington", "state": "MN", "gov": "the City of Bloomington", "checked": "2026-12-30",
  "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "Bloomington" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Bloomington, Minnesota: map, lights and indoor tennis",
    "desc": "{courts} public tennis courts at {parks} city parks in Bloomington, Minnesota: where they are, which have lights, which are new or worn, and indoor courts nearby for winter. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Bloomington, Minnesota. Valley View has six and Dred Scott has four, both with lights. The other parks have one or two each, and Smith Park's two are lit as well.",
    "sub": "Questions: Bloomington Parks and Recreation, 952-563-8877.",
    "indoor_head": "Indoor tennis near Bloomington",
    "indoor": "We don't know of an indoor club in Bloomington that rents courts to everyone. These are the closest we know of.",
  },
  "indoor_miles": 12.5,
  "indoor_pages": [["Minnesota", "/indoor-tennis/minnesota/"]],
  "book": {"url": MAP, "text": "The city's court map (PDF)", "phone": "952-563-8877",
           "more": [["City leagues and adult lessons", LEAGUE], ["City youth programs", YOUTH]]},
  "rules": [
    ["What it costs", "We found no fee to walk on and play. We didn't find a current price for reserving a court, so ask Parks and Recreation if you need one held."],
    ["Lights", "The city's map shows lights at Valley View, Dred Scott and Smith. We found no posted hours for them. Parks close at 10 pm unless a sign says otherwise."],
    ["Summer leagues", "In 2026 the city's doubles leagues ran Mondays to Thursdays, June 1 to August 27. Men played at Dred Scott and women at Valley View and Jefferson High School. If you want a court on one of those days, try another park."],
    ["Lessons and camps", "In summer 2026, Dred Scott had adult lessons on some evenings and kids' camps on some weekday mornings. Valley View had kids' lessons on Saturdays from 9 to 11 am. We haven't seen the 2027 dates yet."],
    ["Pickleball", "The city's map has 13 of these parks sharing tennis courts with pickleball, and Smith Park has the lines too. Westwood has eight courts just for pickleball, and Dred Scott has six."],
    ["School courts", "Jefferson and Kennedy high schools have seven courts each, and Indian Mounds Elementary has one. The city calls them private recreation facilities, owned by the school district, so we don't count them here."],
    ["Where the lists differ", "The city's court map is from June 2020. Since then Dred Scott went from six tennis courts to four and Bryant from four to two, when they were rebuilt."],
    ["Dogs and glass", "Dogs must be on a leash. Glass containers aren't allowed in the parks."],
  ],
  "sources": [
    ["City court map, June 2020 (PDF)", MAP],
    ["Dred Scott Playfield", P + "dred-scott-playfield"],
    ["Bryant Park", P + "bryant-park"],
    ["Adult sports and leagues", LEAGUE],
    ["Youth programs", YOUTH],
    ["Park rules (PDF)", RULES],
  ],
  "source_from": "the City of Bloomington",
  "source_note": "We checked every count on aerial photos from April 20, 2026.",
  "sources_differ": ["City court map 2020: 72 tennis courts including 22 at four schools; Dred Scott 6 (now 4), Bryant 4 (now 2)."],
  "labels": [
    ["Bush Lake", 44.8410, -93.3790],
    ["Normandale Lake", 44.8545, -93.3570],
    ["Mall of America", 44.8575, -93.2400],
    ["Oxboro", 44.8300, -93.2850],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Jefferson High School": "Seven courts; the city calls it a private recreation facility, school district owned",
    "Kennedy High School": "Seven courts; the city calls it a private recreation facility, school district owned",
    "Indian Mounds Elementary": "One court; the city calls it a private recreation facility, school district owned, city maintained",
    "Oak Grove and Olson middle schools": "Four courts each; nothing official about public play",
    "Girard Park": "Old court with no net, not on the city's court map",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (45, 22, 12), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [12, 9, 13, 11]
assert sum("arked for pickleball" in r["note"] or "pickleball lines too" in r["note"] for r in parks) == 14
(HERE / "mn-bloomington.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("mn-bloomington.json", tot)
