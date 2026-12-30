"""Santa Clarita (California) public courts -> _build/cities/ca-santa-clarita.json, which build_city_pages.py reads.
Lights and addresses: the city's park pages. Court counts: the city's own court maps, checked by eye on aerial photos from April 18, 2026.
School hours: the city's tennis page and its flyer. All read Dec 30, 2026. Pins are ours. The college, the other schools, the private
clubs and the homeowners' courts are left out.
Run: python3 -I _build/cities/make_santa_clarita.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://santaclarita.gov/"
TENNIS = S + "recreation/tennis/"
PARK = S + "parks-division/blog/2023/06/07/"
RULES = S + "wp-content/uploads/sites/42/migration/FinaldraftGraphics.pdf"
FLYER = S + "recreation/wp-content/uploads/sites/26/2025/04/HS.jpg"
WINTER = S + "recreation/wp-content/uploads/sites/26/2025/10/"
PICKLE = S + "adult-sports/pickleball/"
SKY = S + "parks-division/blog/2024/04/18/skyline-ranch-park/"
LIT = S + "parks-division/blog/tag/tennis-court-lighted/"

CITY, SCHOOL = "City parks", "High schools open to the public"
# area, name, lat, lon, address, courts, courts with lights, tennis courts with pickleball lines, note, page, phone
ROWS = [
  (CITY, "Valencia Heritage Park", 34.43290, -118.55745, "24155 Newhall Ranch Rd", 3, 3, 0, "City classes use these courts the most. Last winter they ran Monday to Friday from late afternoon, and on Saturday mornings", PARK + "valencia-heritage-park/", ""),
  (CITY, "Valencia Summit Park", 34.40721, -118.55641, "26147 McBean Pkwy", 3, 3, 0, "City classes ran here last winter from Monday to Wednesday in the late afternoon and evening, and on Thursday and Saturday mornings", PARK + "valencia-summit-park/", ""),
  (CITY, "Valencia Glen Park", 34.39490, -118.54792, "23750 Via Gavola", 2, 2, 0, "City classes ran here last winter on Wednesday evenings and Saturday mornings", PARK + "valencia-glen-park/", ""),
  (CITY, "Vista Canyon Park", 34.41660, -118.42977, "16950 Lost Canyon Rd", 2, 2, 0, "On the east side of the city, in Canyon Country. Three pickleball courts stand next to them", PARK + "vista-canyon-park/", ""),
  (CITY, "Skyline Ranch Park", 34.43534, -118.45741, "18355 Skyline Ranch Rd", 2, 0, 2, "Monday, Wednesday, Friday and Saturday are the city's pickleball days here, so come on another day for tennis. The park's page doesn't list court lights", SKY, ""),
  (SCHOOL, "Canyon High School", 34.42794, -118.47363, "19300 Nadal St", 6, 6, 0, "Open to the public Monday to Friday 7 to 9 p.m., and Saturday and Sunday 8 a.m. to 4 p.m.", "", "661-250-3739"),
  (SCHOOL, "Saugus High School", 34.44035, -118.51743, "21900 Centurion Way", 6, 0, 0, "Open to the public Saturday and Sunday 8 a.m. to 4 p.m.", "", "661-250-3739"),
]
parks = []
for area, name, lat, lon, address, courts, lit, pickle, note, page, phone in ROWS:
    r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit, "reserve": 0, "walkon": 0, "note": note}
    if lit: r["lights"] = True
    if pickle: r["pickleball"] = pickle
    if page: r["url"] = page
    if phone: r["phone"] = phone
    parks.append(r)

city = {
  "city": "Santa Clarita", "state": "CA", "gov": "City of Santa Clarita", "checked": "2026-12-30", "parks_word": "places",
  "groups": [CITY, SCHOOL], "locality": {CITY: "Santa Clarita", SCHOOL: "Santa Clarita"},
  "words": {
    "title": "Public tennis courts in Santa Clarita, California: map, lights and hours",
    "desc": "{courts} public tennis courts at {parks} places in Santa Clarita, California: five city parks, four of them with lights, and two high schools with public hours. Checked {date}.",
    "lead": "{courts} public outdoor courts in Santa Clarita, California. Five city parks have 12 of them, and four of those parks have lights. Two high schools have the other 12, with set hours for the public.",
    "sub": "City classes get the courts first. The rest of the time the park courts are open for anyone to play, until 10 p.m.",
  },
  "book": {
    "url": TENNIS, "text": "The city's tennis page and class news", "phone": "661-250-3739",
    "more": [["City parks with lit tennis courts", LIT], ["Court rules (PDF)", RULES]],
  },
  "rules": [
    ["Hours at the parks", "The city's court rules say sunrise to 10 p.m."],
    ["Hours at the schools", "Canyon High School is open to the public Monday to Friday 7 to 9 p.m., and Saturday and Sunday 8 a.m. to 4 p.m. Saugus High School is open Saturday and Sunday 8 a.m. to 4 p.m. Questions: 661-250-3739."],
    ["Can I reserve a court?", "We found no way to reserve one on the city's tennis page. People waiting for a court have to stay there in person."],
    ["City classes", "They have priority on the park courts, and the city posts the schedule on its tennis page. Last winter most of them were in the late afternoon and evening or on Saturday morning. Classes for this winter start in January."],
    ["When others are waiting", "Warm up for five minutes at most, then play one set of singles or two sets of doubles. If you don't want to play a set, you can rally for 30 minutes."],
    ["On the court", "Wear tennis shoes that don't leave marks. No pets, skateboards, bikes or skates. Only instructors the city has authorized may teach here."],
    ["Pickleball", "Vista Canyon Park has three pickleball courts next to the tennis courts, and Bouquet Canyon Park has eight. At Skyline Ranch Park four are painted on the two tennis courts, and the city's pickleball days there are Monday, Wednesday, Friday and Saturday. La Mesa Junior High School has 12, open to the public Saturday and Sunday 8 a.m. to 2 p.m."],
    ["Indoor tennis", "We don't know of any indoor tennis courts in or near Santa Clarita."],
    ["Private courts", "The Paseo Club in Valencia is for members. Many neighborhoods here have their own courts for the people who live there, so we don't count those."],
  ],
  "sources": [
    ["City of Santa Clarita: tennis and pickleball classes, and school courts", TENNIS],
    ["City of Santa Clarita: high school courts open to the public (flyer)", FLYER],
    ["City of Santa Clarita: court rules (PDF)", RULES],
    ["City of Santa Clarita: parks with lit tennis courts", LIT],
    ["City of Santa Clarita: Valencia Heritage Park", PARK + "valencia-heritage-park/"],
    ["City of Santa Clarita: Valencia Summit Park", PARK + "valencia-summit-park/"],
    ["City of Santa Clarita: Valencia Glen Park", PARK + "valencia-glen-park/"],
    ["City of Santa Clarita: Vista Canyon Park", PARK + "vista-canyon-park/"],
    ["City of Santa Clarita: Skyline Ranch Park", SKY],
    ["City of Santa Clarita: winter 2026 classes at Valencia Heritage Park (PDF)", WINTER + "vhp.pdf"],
    ["City of Santa Clarita: winter 2026 classes at Valencia Summit Park (PDF)", WINTER + "sp.pdf"],
    ["City of Santa Clarita: winter 2026 classes at Valencia Glen Park (PDF)", WINTER + "vgp.pdf"],
    ["City of Santa Clarita: pickleball", PICKLE],
    ["The Paseo Club", "https://www.thepaseoclub.com/"],
  ],
  "source_note": "We counted the courts on the city's own court maps and on aerial photos from April 2026. The lights at Canyon High School are from those photos.",
  "sources_differ": [],
  "labels": [
    ["Valencia", 34.4190, -118.5650],
    ["Newhall", 34.3790, -118.5270],
    ["Saugus", 34.4270, -118.5180],
    ["Canyon Country", 34.4180, -118.4610],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "College of the Canyons": "Rented through its facilities office; no public hours found",
    "Valencia, Hart and Golden Valley high schools, Placerita Junior High": "No page that says the public may play",
    "The Paseo Club": "Members",
    "Homeowners' and apartment courts": "Residents",
    "Bouquet Canyon Park": "Pickleball only",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (24, 7, 16), tot
(HERE / "ca-santa-clarita.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ca-santa-clarita.json", tot)
