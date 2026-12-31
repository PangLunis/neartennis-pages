"""Lafayette, Louisiana public courts -> _build/cities/la-lafayette.json, which build_city_pages.py reads.
Which parks: the city's park pages, plus Graham Brown Memorial Park, whose two courts are on the October/November 2025 aerial photos but not on its page.
Counts: aerial photos from Oct 27 and Nov 2, 2025. Lights: the city's park pages, its Sept 30, 2026 news story on Thomas Park and the Acadiana Tennis
Association's list of courts. All read Dec 30, 2026. School, university, club and private courts are left out.
Run: python3 -I _build/cities/make_lafayette.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
CITY = "https://www.lafayettela.gov/parks-arts-recreation-culture/"
P = CITY + "parks-trails-and-playgrounds/"
NEWS = "https://www.lafayettela.gov/news/posts/"
ATA = "https://playtennis.usta.com/acadianatennis/AboutUs/Facilities"

# name, lat, lon, address, zip, courts, lit, surface, backboard, note, page, phone
ROWS = [
  ("Beaver Park", 30.2121048, -91.9981197, "500 Fisher Rd", "70508", 13, 13, "8 clay, 5 hard", True, "The city's biggest tennis center. Two of the hard courts look worn", "beaver-park", "337-889-3848"),
  ("Thomas Park", 30.1835821, -92.0600908, "300 Geraldine St", "70503", 8, 4, None, True, "Has a tennis clubhouse. The four courts in the west row are new, finished in September 2026, and don't have lights yet", "thomas-park", "337-291-5554"),
  ("Acadiana Park", 30.2537066, -91.9846496, "1205 E Alexander St", "70501", 6, 2, None, False, "The city says the courts are lighted. The local tennis association says two of the six are", "acadiana-park", None),
  ("Heymann Park", 30.2185238, -91.9960853, "1500 S Orange St", "70501", 2, 2, None, True, "Worn surface", "heymann-park", None),
  ("Chargois Park", 30.1962829, -92.0683566, "321 Guilbeau Rd", "70506", 2, 0, None, False, None, "chargois-park", None),
  ("Debaillon Park", 30.2391547, -92.0414717, "510 Saucier Dr", "70506", 2, 0, None, False, "Worn surface", "debaillon-park", None),
  ("Dorsey-Donlon Park", 30.2472792, -92.0254024, "301 Cora St", "70501", 2, 0, None, False, "Badly worn, with faint lines. We couldn't make out nets on the October 2025 photo", "dorsey-donlon-park", None),
  ("Girard Park", 30.2060404, -92.0194067, "500 Girard Park Dr", "70503", 2, 0, None, True, None, "girard-park", None),
  ("Graham Brown Memorial Park", 30.2714184, -91.9979141, "1234 E Pont des Mouton Rd", "70507", 2, 0, None, False, "The city's page for this park doesn't mention tennis, but the courts and nets are there on a photo from November 2025", "graham-brown-memorial-park", None),
  ("Mouton Playground", 30.2407809, -91.9933846, "803 Center St", "70501", 2, 0, None, False, None, "mouton-playground", None),
]
parks = []
for n, lat, lon, a, z, c, lit, surface, wall, note, page, phone in ROWS:
    p = {"name": n, "lat": lat, "lon": lon, "address": a, "zip": z, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "url": P + page + "/"}
    if lit: p["lights"] = True
    if wall: p["backboard"] = True
    for k, v in (("surface", surface), ("note", note), ("phone", phone)):
        if v: p[k] = v
    parks.append(p)

city = {
  "city": "Lafayette", "state": "LA", "gov": "the City of Lafayette", "checked": "2026-12-30",
  "parks_word": "parks",
  "words": {
    "title": "Public tennis courts in Lafayette, Louisiana: map, lights and clay courts",
    "desc": "{courts} public tennis courts at {parks} parks in Lafayette, Louisiana: which have lights, where the clay courts and hitting walls are, and which courts are worn. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Lafayette, Louisiana. Just over half of them are at two tennis centers, Beaver Park and Thomas Park.",
    "sub": "Beaver Park has eight clay courts and five hard courts, all with lights. Thomas Park got four new courts in September 2026.",
    "lit_head": "Courts with lights",
    "day_head": "Courts without confirmed lights",
    "indoor_head": "Indoor tennis clubs nearby",
    "indoor": "Red Lerille's is a private club. If you live within 40 miles of Lafayette, you can come as a member's guest up to three times a year.",
  },
  "book": {"url": CITY, "text": "Lafayette parks page", "phone": "337-291-8374"},
  "rules": [
    ["Cost and booking", "We didn't find a court fee, posted court hours or a way to book online on the city's pages. For Beaver Park call 337-889-3848, for Thomas Park 337-291-5554, and for the other parks 337-291-8374."],
    ["Clay courts", "All eight are at Beaver Park. They're the only public clay courts we found in Lafayette."],
    ["New courts at Thomas Park", "The city finished four new courts on September 30, 2026. They were built so lights can be added later, so for now play there by day. The four older courts to the east have lights."],
    ["Hitting walls", "Beaver, Thomas, Heymann and Girard parks each have one."],
    ["Lessons", "Beaver Park and Thomas Park offer lessons by appointment."],
    ["Worn courts", "On photos from October 2025 the courts at Heymann, Debaillon and Dorsey-Donlon parks look worn. The newest courts in the city are at Thomas Park."],
    ["Pickleball", "Beaullieu Park has lighted pickleball courts and no tennis. Picard Park in Milton got four new pickleball courts in March 2026."],
    ["Near the city", "Lafayette's parks department also runs two courts at Picard Park in Milton, just south of the city, and two at Judice Park in Duson, to the west."],
  ],
  "sources": [
    ["City of Lafayette: parks, trails and playgrounds", P],
    ["City of Lafayette: Beaver Park", P + "beaver-park/"],
    ["City of Lafayette: Thomas Park", P + "thomas-park/"],
    ["City of Lafayette: four new courts at Thomas Park, September 2026", NEWS + "lcg-celebrates-investment-in-thomas-park-with-four-new-tennis-courts/"],
    ["City of Lafayette: Picard Park reopens, March 2026", NEWS + "lcg-parc-reopens-picard-park-with-new-amenities/"],
    ["Acadiana Tennis Association: list of courts", ATA],
  ],
  "source_from": "the city and the Acadiana Tennis Association",
  "source_note": "The city's park pages don't say how many courts there are, so we counted them on aerial photos from October and November 2025. The phone numbers for Beaver Park and Thomas Park come from the Acadiana Tennis Association.",
  "sources_differ": [
    "Acadiana Park: 'Lighted Tennis Courts' on the city's page; 2 of 6 lighted on the tennis association's list. Counted as 2.",
    "Thomas Park: 8 lighted on the tennis association's older list; the city's Sept 30, 2026 story says the four new courts have infrastructure for future lighting. Counted as 4.",
    "Graham Brown Memorial Park: no tennis on the city's page; 2 courts with nets on the Nov 2, 2025 photo.",
  ],
  "labels": [
    ["Downtown", 30.2241, -92.0165],
    ["River Ranch", 30.1745, -92.0330],
    ["Acadiana Mall", 30.1745, -92.0779],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "UL Lafayette courts": "Nothing official found about public play",
    "High school courts": "Nothing official found about public play",
    "Beaullieu Park": "Pickleball only",
    "City Club at River Ranch, Oakbourne Country Club, Red Lerille's outdoor courts": "Members and their guests",
    "Picard Park (Milton), Judice Park (Duson)": "Outside the city limits; named in the rules",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (41, 10, 21), tot
(HERE / "la-lafayette.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("la-lafayette.json", tot)
