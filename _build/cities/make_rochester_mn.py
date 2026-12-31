"""Rochester, Minnesota public courts -> _build/cities/mn-rochester.json, which build_city_pages.py reads. (Rochester, New York is make_rochester.py.)
Which parks have tennis: the park table on the City of Rochester's archived park and trails map (2012), then every one of those parks looked at on aerial photos from October 2, 2025. Courts are counted on those photos. Gone since the 2012 map: Cook Park (six pickleball courts now) and the Lutheran school site.
Kutzky Park (Outdoor Tennis Center): 14 courts, but the city is rebuilding courts 9-14; its news of October 22, 2026 says fencing, color, posts and nets should be done in spring 2027. Only the front eight (rebuilt in 2019) are counted.
Soldiers Field: the city's 2022 park plan says four courts; the downtown visitor guide says "6 outdoor lighted tennis courts" (old count). Residents quoted in the plan's appendix talk about these courts' lights, and the photo shows light poles beside them. That's why lit = 4. No sign of lights was found for the other parks; the Outdoor Tennis Center closes at 9 p.m.
Walk-on: the city's picnic shelter page says tennis courts in parks are first come, first served except for city leagues and tournaments.
Pickleball lines: seen in the photo at Goose Egg (both courts) and Allendale (one). Pins are ours (the middle of the courts). All pages read Dec 31, 2026.
Re-check: spring 2027 (courts 9-14 open? Outdoor Tennis Center season dates and prices), indoor prices each September.
Run: python3 -I _build/cities/make_rochester_mn.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C, R = "https://www.rochestermn.gov/", "https://www.rochestertennis.com/rtc/"
TENNIS = C + "activities-parks-culture/tennis-courts/"
NEWS = C + "news/posts/rochester-outdoor-tennis-center-receives-200-000-usta-grant-for-court-reconstruction/"
FIRST = C + "activities-parks-culture/event-hosting-rentals-reservations/picnic-shelters/"
MAP = C + "media/wmcgm4l4/park-trails-map-archive.pdf"
PLAN = C + "media/rf4jzbd0/soldiersfield_masterplanupdate_october2022.pdf"
GUIDE = "https://www.downtownrochestermn.com/go/soldiers-memorial-field-park"
OUT, IN = R + "Facilities/Outdoor", R + "Facilities/Indoor"
BRO = R + "Documents/Outdoor_Brochure.pdf"
CENTER, WALK = "Outdoor Tennis Center", "First come, first served"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, note
ROWS = {
CENTER: [
  ("Kutzky Park", 44.02600, -92.48500, "400 16th Ave NW", "55901", 8, 0, 0, "$10 a player without a membership. Six more courts are being rebuilt until spring 2027"),
], WALK: [
  ("Soldiers Field Memorial Park", 44.013585, -92.46855, "244 Soldiers Field Dr SW", "55902", 4, 4, 0, "The city doesn't say when the lights go off"),
  ("Allendale Park", 44.05590, -92.49043, "1895 Allendale Park Ln NW", "55901", 1, 0, 1, None),
  ("Elmcroft Park", 43.983813, -92.470408, "505 Elmview Pl SW", "55902", 1, 0, 0, None),
  ("Fox Valley Park", 44.010961, -92.507199, "957 Foxcroft Cir SW", "55902", 2, 0, 0, None),
  ("Goose Egg Park", 44.032687, -92.46594, "199 8th St NW", "55901", 2, 0, 2, None),
  ("Northern Heights Park", 44.045833, -92.44807, "919 22nd St NE", "55906", 2, 0, 0, "Next to Churchill Elementary School"),
  ("Quarry Hill Park", 44.03202, -92.43929, "2100 9th St NE", "55906", 2, 0, 0, None),
  ("Younge Park", 44.011174, -92.500417, "2571 Fox Valley Dr SW", "55902", 2, 0, 0, "The surface looked worn in October 2025"),
]}
OFF = {
  "Kutzky Park courts 9 to 14": "Being rebuilt; the city expects them to be finished in spring 2027",
  "Cook Park": "Pickleball only now, six courts",
  "Lutheran school site": "Tennis on the city's 2012 map, no court in the October 2025 photo",
  "Martin Luther King Jr. Park": "A visitor page lists tennis; the October 2025 photo shows only a basketball court",
  "Century High School": "8 courts, no official word that anyone can walk on",
  "Mayo High School": "7 courts, no official word that anyone can walk on",
  "John Marshall High School": "7 courts, no official word that anyone can walk on",
  "Willow Creek Middle School": "4 courts, no official word that anyone can walk on",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, lit, lines, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": courts if area == WALK else 0}
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        if area == CENTER: r.update(url=TENNIS, book=OUT, phone="507-281-6186")
        parks.append(r)

city = {"city": "Rochester", "state": "MN", "gov": "the City of Rochester", "checked": "2026-12-31", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {a: "Rochester" for a in ROWS},
  "words": {"title": "Public tennis courts in Rochester, Minnesota: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks in Rochester, Minnesota: which are free to walk on, which have lights, what the Outdoor Tennis Center costs, and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Rochester, Minnesota. Eight are at the Outdoor Tennis Center in Kutzky Park, and the four at Soldiers Field have lights.",
    "sub": "At eight of the parks, courts are first come, first served. At the Outdoor Tennis Center, anyone can reserve a court for $10 a player from May to September.",
    "indoor_head": "Indoor tennis in Rochester",
    "indoor": "Rochester's winters are long, so here's where to play inside. The Rochester Tennis Connection's indoor courts are open to everyone."},
  "indoor_pages": [["Minnesota", "/indoor-tennis/minnesota/"]],
  "book": {"url": OUT, "text": "Outdoor Tennis Center hours and prices", "more": [["The city's tennis page", TENNIS], ["Summer 2026 classes and prices (PDF)", BRO]]},
  "rules": [
    ["Walking on", "The city says tennis courts in its parks are first come, first served, except for city leagues and tournaments. We found no court fee outside the Outdoor Tennis Center. For questions, call Parks and Recreation at 507-328-2311."],
    ["Outdoor Tennis Center", "Rochester Tennis Connection runs the courts at Kutzky Park for the city. In 2026 the season started May 16, and the listed hours were 8 a.m. to 9 p.m. every day until September 15. To reserve a court, call 507-281-6186."],
    ["Prices at the center", "Without a membership you paid $10 a player in 2026. Season memberships were $115 for an adult, $165 for a family, $90 for a senior and $65 for a student, plus tax. Members play and reserve for free. We haven't seen the 2027 prices yet."],
    ["Six courts closed until spring", "The city is rebuilding courts 9 to 14 at the Outdoor Tennis Center. In October 2026 it said the fencing, court color and nets should be finished in spring 2027. The center will then have 14 courts, but we only count the eight that aren't being rebuilt."],
    ["Lights", "The downtown visitor guide lists the Soldiers Field courts as lighted, and light poles show in the October 2025 aerial photo. We found no sign of lights at the other parks."],
    ["Lessons", "In summer 2026 the Outdoor Tennis Center had classes for ages 4 and up. Adult lessons were $68 for four weeks. Call 507-288-4851 to sign up."],
    ["Pickleball", "The tennis courts at Goose Egg Park and Allendale Park have pickleball lines too. Cook Park is pickleball only now, with six courts."],
    ["School courts", "Century High has 8 courts, Mayo High 7, John Marshall High 7 and Willow Creek Middle School 4. We found no official word that anyone can walk on, so we left them out."]],
  "sources": [["tennis page", TENNIS], ["Outdoor Tennis Center court news (October 2026)", NEWS], ["first come, first served rule", FIRST], ["park map with addresses (PDF, 2012)", MAP], ["Soldiers Field plan (PDF, 2022)", PLAN], ["Rochester Tennis Connection outdoor courts", OUT], ["Rochester Tennis Connection indoor courts", IN], ["downtown visitor guide on Soldiers Field", GUIDE]],
  "source_from": "the City of Rochester, Rochester Tennis Connection and the downtown visitor guide",
  "source_note": "The city's map of parks with tennis is from 2012, so we looked at every one of them on aerial photos from October 2025 and counted the courts there.",
  "sources_differ": [
    "Soldiers Field: four courts in the city's 2022 plan and in the photo, six in the downtown visitor guide.",
    "Outdoor Tennis Center: the city's tennis page says 14 courts, but six of them are being rebuilt.",
    "Cook Park: tennis on the 2012 map, pickleball only now."],
  "labels": [["2nd St SW", 44.0217, -92.5120], ["19th St NW", 44.0438, -92.5130], ["55th St NW", 44.0796, -92.5162], ["Broadway Ave S", 43.9960, -92.4629], ["12th St SE", 44.0078, -92.4400]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (24, 9, 4, 3), got
(HERE / "mn-rochester.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks")
