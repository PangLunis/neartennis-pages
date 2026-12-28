"""Toledo, Ohio public courts -> _build/cities/oh-toledo.json, which build_city_pages.py reads.
Places and addresses: the City of Toledo's tennis list, parks map and booking site.
Courts were counted by eye on aerial photos from March 26, 2026, and checked on satellite pictures through October 2026.
Pins are ours. All read Dec 28, 2026. Every pin is on city park land. Schools, private clubs and apartment courts are left out.
Run: python3 -I _build/cities/make_toledo.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
T = "https://toledo.oh.gov/"
LIST, OTTAWA = T + "residents/parks/recreation", T + "residents/parks/ottawa-park"
BOOK = "https://secure.rec1.com/OH/toledo-oh/catalog"
PMAP = "https://experience.arcgis.com/experience/1d19053d6de84002b9cef22ae32a8737"
NEWS = T + "news/2026/05/11/city-highlights-2026-parks-and-stream-restoration-projects-at-summer-kickoff-press-conference"
GROVE = T + "events/grove-patterson-tennis-courts-public-meeting"
FOUR, TWO, CALL = "Parks with four or more courts", "Parks with one or two courts", "Worn courts: call before you go"

# name, lat, lon, address, courts, courts with lights, tennis courts with pickleball lines, note, page
ROWS = {
 FOUR: [
  ("Jermain Park", 41.67193, -83.588, "1720 S Cove Blvd", 6, 6, 0, "New courts, with four pickleball courts beside them. The city's tennis list says ten, which matches the two added together", OTTAWA),
  ("Ottawa Park", 41.66425, -83.59296, "2204 W Bancroft St", 6, 0, 0, "The city calls these courts \"always free\". Its park page says four courts, its tennis list says six, and we saw six", OTTAWA),
  ("Willys Park", 41.68408, -83.57415, "1375 Hillcrest Ave", 4, 0, 0, "Worn surface, but the lines were clear and the nets were up. We didn't find these courts on the booking site", None),
 ],
 TWO: [
  ("Navarre Park", 41.63611, -83.50745, "907 White St", 2, 0, 0, "Rebuilt in 2025 with four pickleball courts beside them. The city's tennis list still says four. Its parks map says lighted, but we saw no light poles at the new courts", None),
  ("Highland Park", 41.63108, -83.58533, "1865 Finch St", 2, 0, 0, "New courts, with two pickleball courts beside them. On the city's parks map, not its tennis list", None),
  ("Wilson Park", 41.68222, -83.52894, "3235 Otto St", 2, 0, 0, "Painted in June 2025. On the city's parks map, not its tennis list", None),
  ("Smith Park", 41.65407, -83.56684, "910 Dorr St", 2, 0, 0, None, None),
  ("Joe E. Brown Park", 41.68401, -83.54927, "3304 Blanchard St", 2, 0, 0, "White lines on plain concrete. On the city's parks map, not its tennis list", None),
  ("Winterfeld Park", 41.63741, -83.64963, "4551 Hill Ave", 2, 0, 0, "Worn, with nets up", None),
  ("Copland Park", 41.59137, -83.62304, "4714 Copland Blvd", 2, 0, 2, "Some cracks", None),
  ("Foxglove Meadow Park", 41.69835, -83.62897, "4427 Willis Blvd", 2, 0, 2, "Many filled cracks", None),
  ("Harry Kessler Park", 41.71138, -83.48694, "4857 290th St", 2, 0, 2, "The city's tennis list says one court. We saw two, with some cracks", None),
  ("Pine Glen Park", 41.69713, -83.62082, "4256 Wynnewood Dr", 2, 0, 2, None, None),
  ("Trilby Park", 41.71466, -83.61969, "3125 Shawnee Rd", 1, 0, 0, "A new court, with two pickleball courts beside it", None),
 ],
 CALL: [
  ("Asbury Park", 41.69748, -83.56303, "4300 Asbury Dr", 2, 0, 0, "Badly cracked, with faint lines and no nets that we could see", None),
  ("Cass Ryan Eastgate Park", 41.59824, -83.65077, "2260 Eastgate Rd", 2, 0, 2, "Very worn, with lines only partly visible. On the city's parks map, not its tennis list", None),
  ("Sleepy Hollow Park", 41.65118, -83.6384, "4100 Overlook Blvd", 2, 0, 0, "Cracked, though the nets were up", None),
 ],
}
parks = []
for group, rows in ROWS.items():
    for name, lat, lon, address, courts, lit, pickle, note, page in rows:
        r = {"name": name, "area": group, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
             "reserve": 0, "walkon": 0}
        if lit:
            r["lights"] = True
        if note:
            r["note"] = note
        if pickle:
            r["pickleball"] = pickle
        if page:
            r["url"] = page
        parks.append(r)

city = {
  "city": "Toledo", "state": "OH", "gov": "City of Toledo", "checked": "2026-12-28",
  "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "Toledo" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Toledo, Ohio: map, lights and how to reserve",
    "desc": "{courts} public tennis courts at {parks} city parks in Toledo, Ohio: where they are, which are new, which look worn, how to reserve one, and indoor courts nearby. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Toledo, Ohio. The six at Jermain Park have lights, and the six at Asbury, Cass Ryan Eastgate and Sleepy Hollow looked worn enough to call about first.",
    "sub": "The city calls Ottawa Park's courts \"always free\". We found no fee for walking on at the other parks. Reserving ahead was $25 for 3 hours at the two parks where we could see a price.",
    "indoor_head": "Indoor clubs nearby",
    "indoor": "Launchpad Tennis, in the city, rents indoor courts to non-members. Perrysburg Tennis Center, south of the city, takes non-members with a weekday walk-on pass or at its adult mixers.",
  },
  "indoor_miles": 12,
  "book": {"url": BOOK, "text": "City's booking site", "phone": "419-936-2875",
           "more": [["City's tennis list", LIST], ["Ottawa and Jermain parks", OTTAWA], ["Map of city parks", PMAP]]},
  "rules": [
    ["Reserving a court", "Open the city's booking site and pick the Tennis Courts tab. On December 28, 2026 it showed a day rate of $25 for 3 hours at Jermain and Copland parks. We couldn't see a price for every park. You need an account to book."],
    ["Lights", "Lamp poles stand all around Jermain Park's courts, and the city's parks map calls them lighted. We don't know what hours they're on. We didn't see light poles at Ottawa or Navarre."],
    ["Worn courts", "Asbury, Cass Ryan Eastgate and Sleepy Hollow are listed by the city, but their courts looked badly worn or cracked on photos from March 2026. Call 419-936-2875 before you drive over."],
    ["On the city's list but not counted", "Bennett Park: a cracked slab with no lines or nets in March 2026. DeLucia Park: we saw woods and no court. Call first if you want to try either one."],
    ["Waiting for a rebuild", "Grove Patterson Park: the lines were nearly gone in March 2026. The city held a meeting in May 2025 on renovating the courts and planned to ask for grant money. We found no start date."],
    ["Now for pickleball", "Fort Meigs Sertoma Park: the city's 2026 project list has new pickleball courts here, so we don't count its old tennis courts."],
  ],
  "sources": [
    ["Tennis courts and other recreation places", LIST],
    ["Booking site for courts and shelters", BOOK],
    ["Ottawa and Jermain parks", OTTAWA],
    ["Map of city parks", PMAP],
    ["Parks projects for 2026", NEWS],
    ["Grove Patterson tennis courts meeting", GROVE],
  ],
  "source_from": "the City of Toledo",
  "source_note": "We counted courts on aerial photos from March 26, 2026, and checked for later changes on satellite pictures through October 2026. Contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Jermain Park: the city's tennis list says 10 courts; its booking site says 6 tennis and 4 pickleball, and the March 26, 2026 photo shows the same.",
    "Navarre Park: the city's tennis list says 4 courts; its booking site lets you reserve 2 tennis and 4 pickleball courts, and the March 26, 2026 photo shows the same.",
    "Navarre Park's lights: the city's parks map says lighted; no light poles seen at the rebuilt courts on the March 26, 2026 photo.",
    "Ottawa Park: the city's park page says 4 courts; its tennis list says 6, and the March 26, 2026 photo shows 6.",
    "Harry Kessler Park: the city's tennis list says 1 court; the March 26, 2026 photo shows 2.",
  ],
  "labels": [
    ["Point Place", 41.71894, -83.47938],
    ["Westgate", 41.67744, -83.62273],
    ["Downtown", 41.65238, -83.53885],
    ["Beverly", 41.60464, -83.60035],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Bennett Park": "On the city's tennis list; cracked slab without lines or nets on the March 26, 2026 photo",
    "DeLucia Park": "On the city's tennis list; no court seen at the park or its address on photos from June 2025 and March 2026",
    "Grove Patterson Park": "Lines nearly gone on the March 26, 2026 photo; renovation proposed in 2025",
    "Fort Meigs Sertoma Park": "Becoming pickleball courts (city project list, May 2026)",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (43, 17, 6), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [16, 21, 6]
(HERE / "oh-toledo.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("oh-toledo.json", tot)
