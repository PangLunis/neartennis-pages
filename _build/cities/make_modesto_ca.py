"""Modesto, California public courts -> _build/cities/ca-modesto.json, which build_city_pages.py reads. Seven city parks.
Sources, read Jan 1, 2027: the city's parks list (33 tennis courts), its park and facility pages, its 2026 parks master plan, its amenities map (five courts at Sutton), the city council's January 13, 2026 resolutions, and the winter/spring 2027 activity guide.
Counts: counted by eye on September 2025 aerial photos; the total matches the city's own 33.
Lights: light poles seen at Beyer, Davis, Downey, Roosevelt and East La Loma in the 2024 and 2025 photos. The council's January 2026 resolution says the poles and fixtures at Downey, East La Loma and Roosevelt get new LED lights. The city's Roosevelt page still says "unlighted".
  Graceada: no poles seen and no current city page says. Sutton: none seen.
Left off: high schools, Modesto Junior College, private and apartment courts.
Re-check: whether the 2026 LED work is finished, the lights-off time, and the lesson dates each season.
Pins are ours (on the courts). Run: python3 -I _build/cities/make_modesto_ca.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
M = "https://www.modestogov.com/"
LIST = M + "535/City-Parks-Trails"
ROOS = M + "facilities/facility/details/Roosevelt-Park-133"
PLAN = M + "DocumentCenter/View/27192/2026-Parks-and-Recreation-Master-Plan-PDF"
RES = M + "ArchiveCenter/ViewFile/Item/4509"
GUIDE = M + "DocumentCenter/View/27265/Winter-Spring-Activity-Guide"

# name, lat, lon, address, zip, courts, lit, page, note
ROWS = [
  ("Beyer Community Park", 37.6896103, -120.9700454, "3700 Beyer Park Dr", "95355", 6, 6, M + "2773/Beyer-Community-Park", "Two sets of three courts. The park has restrooms, parking and a skate park"),
  ("Davis Community Park", 37.6817147, -121.0075182, "2701 College Ave", "95350", 6, 6, M + "2805/Davis-Community-Park", "Two sets of three courts beside the parking lot. The park has restrooms and a playground"),
  ("Downey Community Park", 37.6587762, -120.9740851, "1200 Brighton Ave", "95355", 6, 6, M + "2806/Downey-Community-Park", "Four courts together and two more just north of them. The park has restrooms and two play areas"),
  ("Roosevelt Park", 37.66454, -121.0033171, "801 W Orangeburg Ave", "95350", 4, 4, ROOS, "City tennis lessons meet here. The city's page for this park says the courts have no lights, but we saw light poles along both sides of them in aerial photos"),
  ("East La Loma Park", 37.6508142, -120.9611821, "2001 Edgebrook Dr", "95354", 4, 4, M + "2807/East-La-Loma-Community-Park", "Four courts in a row beside the parking lot. The park has restrooms, disc golf and a basketball court"),
  ("Sutton Community Park", 37.64449, -120.91747, "321 Norseman Dr", "95357", 5, 0, None, "Near Peter Johansen High School. The city's 2026 parks plan rated the tennis courts here below expectations"),
  ("Graceada Park", 37.6482029, -120.9980879, "401 Needham St", "95354", 2, 0, M + "2809/Graceada-Community-Park", "Just south of the park's 12 pickleball courts. We couldn't tell if the two tennis courts have lights. The park has restrooms and a playground"),
]
parks = []
for n, la, lo, ad, z, c, lit, page, note in ROWS:
    r = {"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": 0}
    if page: r["url"] = page
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Modesto", "state": "CA", "gov": "the City of Modesto", "checked": "2027-01-01", "parks_word": "parks",
  "words": {"title": "Public tennis courts in Modesto, California: map and lights",
    "desc": "{courts} public tennis courts at {parks} city parks in Modesto, California: where they are, which ones have lights, and when the city's lessons are. Checked {date}.",
    "lead": "{courts} public courts at {parks} city parks in Modesto, California. Five of the parks have courts with lights.",
    "sub": "We couldn't find a price for the tennis courts or a way to reserve one on the city's park pages. To ask, call the parks department at 209-577-5344.",
    "lit_head": "Courts with lights", "day_head": "Courts where we didn't see lights"},
  "book": {"url": LIST, "text": "The city's parks list", "phone": "209-577-5344",
    "more": [["Activity guide with tennis lessons (PDF)", GUIDE]]},
  "rules": [
    ["Just show up", "The city's park pages list prices for picnic areas and ball fields, but none for tennis. We found no online booking for the courts either."],
    ["Lights", "We saw light poles at Beyer, Davis, Downey, Roosevelt and East La Loma in aerial photos. We couldn't find what time the lights go off, so call 209-577-5344 before you plan a night match."],
    ["New lights at three parks", "In January 2026 the city council approved new LED lights for the courts at Downey, East La Loma and Roosevelt. We couldn't find a notice that the work is finished."],
    ["Lessons", "The city has group lessons at Roosevelt Park on Saturday mornings, for ages 5 to 9, 10 to 14, and 15 and up. Four weeks cost $50. The next sessions are February 6 to 27 and March 20 to April 10, 2027. Bring your own racquet."],
    ["Saturdays at Roosevelt", "On lesson days, classes run from 9 to noon, so some of the four courts may be in use then."],
    ["Park hours", "We couldn't find posted hours for these seven parks. Picnic rentals run from 8 a.m. to sunset."],
    ["Pickleball", "Graceada Park has 12 pickleball courts, right next to its tennis courts."],
    ["School and college courts", "Modesto Junior College and several high schools have courts too. We couldn't find a page that says when the public can use them, so they aren't in our count. At Sutton, the courts farther north are by the high school."]],
  "sources": [["parks list", LIST], ["2026 parks master plan", PLAN], ["council resolution on court lights", RES], ["winter and spring 2027 activity guide", GUIDE], ["Roosevelt Park", ROOS]],
  "source_note": "The city says it has 33 tennis courts, and we counted the same number on aerial photos from September 2025.",
  "labels": [["SR 99", 37.66442, -121.02881], ["Briggsmore Ave", 37.66746, -120.96798], ["Sylvan Ave", 37.68896, -120.94246], ["Pelandale Ave", 37.7005, -121.03475], ["Standiford Ave", 37.68948, -121.02507], ["Scenic Dr", 37.65466, -120.94163]],
  "parks": parks, "schools": [],
  "left_off": {"Peter Johansen High School": "Courts just north of Sutton's five; the city's map gives Sutton five", "Modesto Junior College; Enochs, Modesto and Central Catholic high schools": "No page says when the public can use them", "Roosevelt Junior High School": "On our app's list with seven; no tennis court in the September 2025 photo", "Modesto Sport, 200 Norwegian Ave": "A club", "Small private and apartment courts": "Nothing says they're public"}}
got = (sum(r["courts"] for r in parks), len({r["name"].split(",")[0] for r in parks}), sum(r["lit"] for r in parks))
assert got == (33, 7, 26), got
(HERE / "ca-modesto.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks,", got[2], "lit")
