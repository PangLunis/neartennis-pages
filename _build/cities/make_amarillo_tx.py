"""Amarillo, Texas public courts -> _build/cities/tx-amarillo.json, which build_city_pages.py reads.
Places: every park with tennis on the city's own park map (updated March 2026), then Rebel Tennis Center, which belongs to the school district, then all 24 places our own list had in Amarillo, each looked at on photos.
Counts: the city's park map and tennis center page, checked by eye on aerial photos from January and August 2024. Memorial Park is the city's newer number (3 tennis, 6 pickleball); the 2024 photos show 5 and 2.
Lights: only where the city's map or tennis center page says so, plus Rebel Tennis Center (the tennis association's facilities page; light poles on the photos).
Left out: Will Rogers Park (on the city's map, but no nets and no lines on the photos); East, Benton and Ellwood parks (other sports now).
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_amarillo_tx.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
B = "https://www.amarillo.gov/"
ANTC = B + "parks/tennis-center/"
MAP = "https://storymaps.arcgis.com/stories/64c0d26f5dca452593983596411b854c"
RULES = B + "wp-content/uploads/2026/12/Park-Rules.pdf"
GUIDE = B + "wp-content/uploads/2026/12/2027-Spring-Park-Guide.pdf"
PADEL = B + "news/2025/10/16/padelcourtdebut/"
PLANS = B + "news/2025/07/15/pardon-the-construction-coa-pard-building-for-the-future-across-amarillo/"
BOOK = "https://secure.rec1.com/TX/amarillo-tx/catalog/index/db023c62b5cc99bf77bf03373ceb557c?filter=c2VhcmNoPUFtYXJpbGxvJTIwTmF0aW9uYWwlMjBUZW5uaXMlMjBDZW50ZXImbG9jYXRpb24lNUI0NDQ1OCU1RD0xJnJlbnRhbCU1QmZyb20lNUQ9JnJlbnRhbCU1QnRvJTVEPSZyZW50YWwlNUJmcm9tVGltZSU1RD0mcmVudGFsJTVCdG9UaW1lJTVEPSZyZW50YWwlNUJkdXJhdGlvbiU1RD0w"
AATA = "https://www.amarilloareatennis.org/"
ACC = "https://theamarillocountryclub.com/courts"
TGC = "https://www.tascosagolfclub.com/athletic-lifestyle/tennis"

# name, lat, lon, address, zip, courts, lit, note, more
ROWS = [
  ("Amarillo National Tennis Center", 35.15515, -101.90340, "5000 S Bell St", "79109", 11, 11, "$5 per player for 90 minutes. Three more courts indoors", {"url": ANTC, "book": BOOK, "phone": "806-359-2090"}),
  ("Rebel Tennis Center", 35.18644, -101.86086, "2501 Elmwood Dr", "79109", 11, 11, "Owned by the school district. Call for today's hours and any fee", {"phone": "806-326-3040"}),
  ("Sam Houston Park", 35.20709, -101.88175, "4101 Line Ave", "79106", 2, 2, "The city lists nets here. The lines looked faded on the 2024 photos", {}),
  ("Paramount Park", 35.17777, -101.87888, "3400 Fleetwood Dr", "79109", 1, 1, "", {}),
  ("Western Plateau School Park", 35.15598, -101.89231, "4927 Shawnee Trl", "79109", 1, 1, "The city lists it as a sports court, for tennis and basketball", {}),
  ("Memorial Park", 35.18450, -101.84659, "2501 S Washington St", "79109", 3, 0, "Six pickleball courts right beside them", {}),
  ("Ridgecrest School Park", 35.17168, -101.89697, "5306 SW 37th Ave", "79109", 1, 0, "", {"backboard": True}),
  ("Belmar School Park", 35.18346, -101.91289, "6342 Adirondack Trl", "79106", 1, 0, "", {}),
  ("Olsen School Park", 35.18622, -101.89257, "2409 Anna St", "79106", 1, 0, "The court looked worn on the 2024 photos. Four pickleball courts in the same park", {}),
  ("John Ward Memorial Park", 35.20284, -101.91565, "1100 Wallace Blvd", "79106", 1, 0, "Used to be called Medi Park. It had a net on the 2024 photos, but mostly pickleball lines", {}),
]
parks = []
for n, la, lo, ad, z, c, lit, note, more in ROWS:
    r = {"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, **more}
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Amarillo", "state": "TX", "gov": "the City of Amarillo", "checked": "2027-01-01", "parks_word": "places",
  "words": {"title": "Public tennis courts in Amarillo, Texas: map, lights, fees",
    "desc": "{courts} outdoor tennis courts at {parks} places in Amarillo, Texas: where they are, which have lights, what the tennis center costs, when parks are open and where to play indoors. Checked {date}.",
    "lead": "{courts} outdoor courts at {parks} places in Amarillo, Texas. Amarillo National Tennis Center and Rebel Tennis Center have 11 lit courts each, and three parks have lights too.",
    "sub": "City parks are open from 5 a.m. to midnight. The two tennis centers keep their own hours.",
    "indoor_head": "Indoor courts nearby", "indoor": "The city's tennis center has three indoor courts that anyone can book."},
  "book": {"url": BOOK, "text": "Book at the tennis center", "phone": "806-359-2090", "more": [["Tennis center page", ANTC], ["City park map", MAP], ["Park rules (PDF)", RULES]]},
  "rules": [
    ["Just want to play?", "Go to one of the eight parks. We found no fee and no way to reserve the tennis courts there, so it's first come, first served."],
    ["Amarillo National Tennis Center", "Outdoor courts are $5 per player for 90 minutes and indoor courts are $7. Book online, at the desk or by phone. They give your court to someone else if you're more than 15 minutes late."],
    ["Tennis center hours", "From April through October it's open from 8 a.m. to 10 p.m. Monday to Saturday, and from November through March it opens at 9 a.m. on those days. Sunday hours are 1 to 7 p.m. all year."],
    ["Membership", "A year at the tennis center is $225 for an adult, $125 for a junior and $53 for each extra family member. It covers every court, indoors too."],
    ["Rebel Tennis Center", "The Amarillo Area Tennis Association says these school district courts are open for public play all year. It lists winter hours of 4 to 8 p.m. on weekdays, 11 a.m. to 6 p.m. on Saturdays and 1 to 6 p.m. on Sundays, with longer hours in spring and summer. Call 806-326-3040 before you go."],
    ["Lights", "The city's park map lists lights on the courts at Sam Houston, Paramount and Western Plateau. The tennis association says Memorial Park has them too, but the city's map doesn't, so call 806-378-3036 before you plan a night match there."],
    ["School parks", "Belmar, Olsen, Ridgecrest and Western Plateau are city parks next to schools. We found nothing about sharing them on school days, so evenings and weekends are the safer bet."],
    ["Pickleball and padel", "The tennis center has nine pickleball courts and two padel courts, all lit, for the same $5. Memorial Park has six pickleball courts. Olsen has four and Westover Village Park has two, but bring your own net to those."],
    ["Leagues", "The Amarillo Area Tennis Association runs the USTA leagues here from March through October. You have to be 18 or older and a USTA member."],
    ["Kids", "The tennis center has classes for ages 4 and up. They start at $35 a month for the youngest group and $60 a month for beginners aged 7 to 11."],
    ["Private clubs", "Amarillo Country Club has five indoor courts and Tascosa Golf Club has three. Both are for members."],
    ["No tennis court there", "Will Rogers Park is on the city's map for tennis, but it has no nets, and we saw no lines on the 2024 photos. East, Benton and Ellwood parks are set up for other sports now. We don't count them."],
    ["High school courts", "Amarillo, Caprock, Palo Duro and Randall high schools have courts, but the tennis association says they aren't necessarily open to the public. We don't count them either."]],
  "sources": [["City of Amarillo: Amarillo National Tennis Center", ANTC], ["City of Amarillo: park map with what each park has", MAP], ["City of Amarillo: park rules and hours", RULES], ["City of Amarillo: spring 2027 park guide", GUIDE],
    ["City of Amarillo: padel courts open, October 2025", PADEL], ["City of Amarillo: park projects, including lights for Memorial Park", PLANS],
    ["Amarillo Area Tennis Association: places to play", AATA + "facilities"], ["Amarillo Area Tennis Association: leagues", AATA + "league-information"], ["Amarillo Country Club", ACC], ["Tascosa Golf Club", TGC]],
  "source_from": "these public pages",
  "source_note": "We also looked at every court on aerial photos from January and August 2024. They show five tennis courts at Memorial Park, but the city's newer map says three, so we use three.",
  "labels": [["Coulter St", 35.1334, -101.9200], ["Georgia St", 35.1442, -101.8661], ["Grand St", 35.1827, -101.7954], ["Amarillo Blvd", 35.2220, -101.7895], ["SW 45th Ave", 35.1638, -101.8737], ["Soncy Rd", 35.1386, -101.9380]],
  "parks": parks, "schools": [],
  "left_off": {"Will Rogers Park": "On the city's map for tennis and basketball with no nets; bare concrete with no lines on the 2024 photos",
    "East Park, Benton Park, Ellwood Park": "Our old list had tennis here. The city's map now lists soccer and basketball, basketball, and volleyball",
    "Amarillo High (8), Randall High (8), Caprock High (6), Palo Duro High (6), West Plains High (8), Bonham Middle (8)": "We found no page that says the public may just walk on",
    "Amarillo Country Club, Tascosa Golf Club, apartment and neighborhood courts": "Private"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert got == (33, 10, 26), got
(HERE / "tx-amarillo.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places,", got[2], "with lights")
