"""Little Rock public courts -> _build/cities/ar-little-rock.json, which build_city_pages.py reads.
Places, addresses, hours and prices: the City of Little Rock's park pages, its Rebsamen Tennis Center page and its 2020 parks plan.
Courts were counted, and light poles looked for, by eye on aerial photos from February 11, February 23 and March 25, 2026 (Morehart: January 26, 2018). Pins are ours. All read Dec 28, 2026.
School courts, private clubs and apartment courts are left out.
Run: python3 -I _build/cities/make_littlerock.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://littlerock.gov/"
DIR, CLS = P + "parks-and-recreation/directory/", P + "parks-and-recreation/parks-classifications/"
HOOD, COMM = CLS + "neighborhood-parks/", CLS + "community-parks/"
RTC, RENT, FAQ = DIR + "rebsamen-tennis-center/", P + "parks-and-recreation/facilities/field-court-rental/", P + "faqs-parks-and-recreation/"
COUNCIL = P + "wp-content/uploads/meeting-agenda/AGENDA%20-%20WEB%20-%204-21-2026/R-RebsamenTennisCenterCourtResurfacing.pdf"
PLAN = "https://www.littlerock.gov/media/20750/classifications-and-land-needs-assessment-part-2.pdf"

# name, lat, lon, address, courts, courts with lights, note, page, phone
ROWS = [
  ("Rebsamen Tennis Center", 34.73831, -92.34683, "1501 Leisure Pl", 17, 17, "The city's public tennis center, listed as open 9 a.m. to 9 p.m. every day. $14 for the first hour and a half on weekday evenings and weekends. Players 16 and under play free, but paying players come first. It also has 3 lighted backboards", RTC, "501-664-0736"),
  ("Dunbar Park", 34.73412, -92.28456, "1001 W 16th St", 2, 2, "Next to the Dunbar Community Center", COMM + "dunbar-park/", None),
  ("Jim Dailey Fitness Center", 34.74844, -92.33007, "300 S Monroe St", 2, 2, "Beside War Memorial Park. The city lists outdoor tennis here, but the center sells memberships and its page doesn't say if you need one for the tennis courts. Call first", DIR + "jim-dailey-fitness-aquatic-center/", "501-918-3602"),
  ("Allsopp Park", 34.76205, -92.31427, "3700 Cedar Hill Rd", 2, 0, "The city's 2020 parks plan said these courts have no lights", COMM + "allsopp-park/", None),
  ("Meriwether Park", 34.76476, -92.35331, "1401 Florida St", 2, 0, "The city's 2020 parks plan said the lights here were rusting, and we couldn't confirm that they work", HOOD + "meriwether/", None),
  ("Reservoir Park", 34.7733, -92.36823, "8321 Cantrell Rd", 2, 0, None, CLS + "regional-parks/reservoir/", None),
  ("Morehart Park", 34.6536, -92.38145, "9300 Mabelvale Cut-off Rd", 2, 0, "Under tall trees. They were too shaded to check on the 2026 photo, so we counted them on one from 2018", COMM + "morehart/", None),
  ("Centennial Park", 34.73636, -92.29383, "1501 S Battery St", 1, 0, None, HOOD + "centennial/", None),
  ("Butler Park", 34.76314, -92.38467, "9800 N Rodney Parham Rd", 1, 0, "The city's 2020 parks plan called it a shared tennis and basketball court. It looked worn on a February 2026 photo, and we couldn't make out a net", HOOD + "butler/", None),
  ("Hanger Hill Park", 34.73627, -92.25697, "1201 Hanger St", 1, 0, "Worn on a March 2026 photo, and we couldn't make out a net", HOOD + "hanger-hill/", None),
  ("Ottenheimer Park", 34.67361, -92.35651, "7201 Dahlia Dr", 1, 0, "Faint lines on a February 2026 photo, and we couldn't be sure of a net", HOOD + "ottenheimer/", None),
]
parks = []
for name, lat, lon, address, courts, lit, note, page, phone in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": lit,
         "reserve": 0, "walkon": 0, "url": page}
    if note:
        r["note"] = note
    if phone:
        r["phone"] = phone
    parks.append(r)

city = {
  "city": "Little Rock", "state": "AR", "gov": "City of Little Rock", "checked": "2026-12-28",
  "parks_word": "city parks and centers",
  "words": {
    "title": "Public tennis courts in Little Rock, Arkansas: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} city parks and centers in Little Rock, Arkansas: where they are, which have lights, and what it costs to play. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks and centers.",
    "sub": "Rebsamen Tennis Center has 17 of them, all with lights. The park courts are in ones and twos, and some are worn, so read the notes before you go.",
    "lit_head": "Courts with lights or light poles",
    "day_head": "Courts without confirmed lights",
    "indoor_head": "Indoor tennis nearby",
    "indoor": "Across the river in North Little Rock, this city-run center has indoor courts you can reserve.",
  },
  "book": {
    "url": RTC, "text": "Rebsamen Tennis Center: hours and prices", "phone": "501-664-0736",
    "more": [["Renting a court at a city park", RENT]],
  },
  "rules": [
    ["Prices at Rebsamen", "The city lists $14 for the first hour and a half, singles or doubles, from 5 to 9 p.m. Monday to Friday and all day Saturday and Sunday. It mentions a different rate for other times but doesn't list it, so ask when you call."],
    ["Season passes", "Rebsamen sells season passes: $150 for an adult, $100 if you are over 62, $200 for a married couple and $150 for a married senior couple."],
    ["When Rebsamen may be closed", "The city can close the center for maintenance, safety, special events or tournaments. Call before a long drive."],
    ["New surface at Rebsamen", "In April 2026 the city approved resurfacing 14 of the courts. Satellite pictures show new color on courts there by the end of August."],
    ["Park courts", "The city's park pages name no price for playing at the other courts. To rent one, call 501-371-6859 Monday to Friday, 9 a.m. to 4:30 p.m."],
    ["Condition of the park courts", "The city's 2020 parks plan said that, apart from Rebsamen, the tennis courts in most parks were unplayable. On photos from February 2026 we could see nets at Dunbar, Jim Dailey, Allsopp, Meriwether, Reservoir and Centennial."],
    ["Park hours", "The city says most of its parks are open daily from 6 a.m. to 10 p.m. unless a sign says otherwise."],
    ["Lights", "The city says Rebsamen's courts are lighted, and its 2020 parks plan says the same of Dunbar's. At Jim Dailey we saw light poles around the courts on an aerial photo, but the city's page doesn't mention them."],
    ["Hindman Park", "The city's page still lists a tennis court at Hindman Park. Its 2020 parks plan says that court had become a basketball court, and we saw no tennis court on a February 2026 photo, so it isn't counted."],
  ],
  "sources": [
    ["City of Little Rock: Rebsamen Tennis Center", RTC],
    ["City of Little Rock: Jim Dailey Fitness and Aquatic Center", DIR + "jim-dailey-fitness-aquatic-center/"],
    ["City of Little Rock: field and court rental", RENT],
    ["City of Little Rock: parks questions and answers", FAQ],
    ["Little Rock parks plan, 2020: park reviews (PDF)", PLAN],
    ["Little Rock Board of Directors, April 21, 2026: Rebsamen resurfacing (PDF)", COUNCIL],
  ],
  "source_from": "the city",
  "source_note": "We counted courts and looked for light poles on aerial photos from February and March 2026, and from January 2018 for Morehart Park. New color at Rebsamen: contains modified Copernicus Sentinel data 2026.",
  "sources_differ": [
    "Rebsamen: the April 21, 2026 resolution covers 14 courts; its cover memo says all 17.",
    "Hindman Park: the city's park page lists a tennis court; the 2020 plan says it was converted to basketball; none seen on the February 11, 2026 photo.",
    "Benny Craig Park and East End Park: the 2020 plan lists tennis courts in poor condition; the city's park pages no longer name tennis.",
    "Jim Dailey: the center's page says 'Tennis court for outdoor play'; the 2020 plan says 2; 2 on the February 23, 2026 photo.",
  ],
  "labels": [["Chenal Valley", 34.7968, -92.4503], ["Airport", 34.7308, -92.2238]],
  "parks": parks, "schools": [],
  "left_off": {
    "Hindman Park": "The city's 2020 parks plan says its tennis court became a basketball court, and none was seen on the February 11, 2026 photo",
    "Benny Craig Park": "The city's park page doesn't name tennis, and the slab had no clear lines on the February 23, 2026 photo",
    "East End Park": "The city's park page doesn't name tennis. One court was left, with no net seen, on the March 25, 2026 photo",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (33, 11, 21), tot
(HERE / "ar-little-rock.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ar-little-rock.json", tot)
