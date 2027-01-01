"""Round Rock, Texas public courts -> _build/cities/tx-round-rock.json, which build_city_pages.py reads. The city's tennis complex and four neighborhood parks.
Sources, read Jan 1, 2027: the city's tennis complex page (court schedule), its park pages, its 2023 bond project pages, its summer 2026 recreation guide, and Community Impact's stories on the new complex.
Counts: the complex is 17 (the city's own number; still being built in the November 3, 2025 aerial photo). The four parks were counted by eye on the same photo.
Lights: the complex from the building contract and the opening story. Round Rock West and Frontier from light poles with lamps in the photo; the city's pages don't mention them.
Left off: Clay Madsen Park (two tennis courts in the 2016 photo, one shade roof over the whole slab since 2024; the city now calls it a covered sport court), University Village Park (on the city's tennis list, no court in the photo),
  the old 12 courts at Old Settlers Park (replaced by the new complex), high schools, neighborhood and apartment courts.
Re-check: the court schedule each season, Clay Madsen, and whether the old 12 courts are gone.
Pins are ours (on the courts). Run: python3 -I _build/cities/make_round_rock_tx.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
R = "https://www.roundrocktexas.gov/"
TPC = R + "city-departments/parks-and-recreation/facilities/tennis-and-pickleball-complex/"
LIST, P = R + "park-amenities/tennis/", R + "park/"
BOND = R + "bondprojects/"
CMRC = R + "city-departments/parks-and-recreation/facilities/clay-madsen-recreation-center-2/"
GUIDE = "https://cdnc.heyzine.com/flip-book/pdf/aff16cb0efbbefdb6e9d198b384a142f3fa39bc8-5.pdf"

# name, lat, lon, address, zip, courts, lit, page, phone, courts with pickleball lines, note
ROWS = [
  ("Tennis and Pickleball Complex, Old Settlers Park", 30.5409, -97.6154, "3443 Aten Loop", "78665", 17, 17, TPC, "512-218-5540", 2, "New in spring 2026, on the east side of the park near Red Bud Lane. It has shade, seating areas, a hitting wall and nine separate pickleball courts"),
  ("Round Rock West Park", 30.5029562, -97.6923848, "500 Round Rock West Dr", "78681", 2, 2, P + "round-rock-west-park/", None, 0, "There's parking and a restroom"),
  ("Frontier Park", 30.4922648, -97.6871733, "Frontier Trail", "78681", 2, 2, P + "frontier-park/", None, 2, None),
  ("Stark Park", 30.5230801, -97.6642724, "Provident Ln", "78664", 2, 0, P + "stark-park/", None, 0, "Between Provident Lane and Mills Meadow Drive. The surface looked worn in a November 2025 photo"),
  ("Stella Park", 30.5238885, -97.673482, "Nancy Dr", "78664", 1, 0, P + "stella-park/", None, 0, "The city says this court is ADA accessible"),
]
parks = []
for n, la, lo, ad, z, c, lit, page, phone, lines, note in ROWS:
    r = {"name": n, "lat": la, "lon": lo, "address": ad, "zip": z, "courts": c, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": 0, "url": page}
    if phone: r["phone"] = phone
    if lines: r["pickleball"] = lines
    if note: r["note"] = note
    parks.append(r)

city = {"city": "Round Rock", "state": "TX", "gov": "the City of Round Rock", "checked": "2027-01-01", "parks_word": "parks",
  "words": {"title": "Public tennis courts in Round Rock, Texas: map and lights",
    "desc": "{courts} public tennis courts at {parks} parks in Round Rock, Texas: the new 17-court complex at Old Settlers Park and four neighborhood parks, with lights and busy times. Checked {date}.",
    "lead": "{courts} public courts at {parks} parks in Round Rock, Texas. The new complex at Old Settlers Park, which opened in spring 2026, has 17 of them.",
    "sub": "Any court at the complex that isn't reserved is first come, first served. Leagues and classes hold some of them at set times, which we list below.",
    "lit_head": "Courts with lights", "day_head": "Courts without lights"},
  "book": {"url": TPC, "text": "Court schedule at the complex", "phone": "512-218-5540",
    "more": [["The city's tennis parks", LIST]]},
  "rules": [
    ["Just show up", "At the complex, a court that isn't reserved is open to anyone. The city's page doesn't show a way to book one online or a price for tennis. We didn't find a charge at the other four parks either."],
    ["Busiest times at the complex", "Tuesday to Thursday from 6:30 to 8:30 p.m., when a local tennis association and city classes have 12 of the 17 courts. Courts A1 to A3, B5 and B6 aren't on the schedule then. On Mondays at that hour the association has seven courts, B6 and C1 to C6."],
    ["Weekday mornings", "Women's team tennis has courts B1 to B5 on Monday, Tuesday and Friday from 9:30 to 11:30. USTA leagues have C1 to C5 on Wednesday and Thursday from 9 to noon. City classes have A4 and A5 on Tuesday and Wednesday from 11:30 to 12:30."],
    ["Weekends", "USTA leagues have courts C1 to C5 from noon to 5 on Saturday, and from 9 to 2 and 4 to 6 on Sunday. The other 12 courts aren't on the weekend schedule."],
    ["Check the schedule first", "These times are from the city's page on January 1, 2027, and they can change with the season. Call 512-218-5540 on weekdays from 8 to 5 to ask."],
    ["Lights", "All 17 courts at the complex have them. We saw light poles at Round Rock West and Frontier in aerial photos, but the city's pages don't mention them. We couldn't find what time the lights go off at any of the parks."],
    ["Lessons", "City tennis classes meet at Old Settlers Park, for children and adults. In summer 2026 most cost $49 to $100 for a month of weekly classes."],
    ["Pickleball", "The complex has nine pickleball courts. Five of them are only for members from 7 a.m. to noon and from 5 to 10 p.m. every day. Membership is sold at the Clay Madsen and Baca centers."],
    ["Clay Madsen Park", "The city still lists tennis here. But a shade roof now covers the old courts, and the recreation center calls them a covered sport court. We couldn't tell if you can play tennis there, so it isn't in our count. Call 512-218-3220 to ask."],
    ["The old Old Settlers courts", "The park used to have 12 courts farther west. The city has moved tennis to the new complex, so use the Aten Loop address."],
    ["School courts", "Round Rock's high schools have courts too. We couldn't find a page that says when the public can use them, so they aren't in our count."]],
  "sources": [["Tennis and Pickleball Complex", TPC], ["parks with tennis", LIST], ["the new complex", BOND + "tennis-and-pickleball-courts/"], ["Old Settlers Park expansion", BOND + "old-settlers-park-expansion-overall/"], ["Clay Madsen Recreation Center", CMRC], ["summer 2026 recreation guide", GUIDE]],
  "source_note": "We counted the courts at the four neighborhood parks on aerial photos from November 2025. The complex was still being built then, so its 17 is the city's number. The city's tennis list also has University Village Park, but we saw no tennis court there in the photos.",
  "labels": [["I-35", 30.54718, -97.69225], ["US-79", 30.51746, -97.66294], ["SH 45", 30.48325, -97.65877], ["Gattis School Rd", 30.49631, -97.64559], ["Red Bud Ln", 30.51349, -97.6136], ["Sam Bass Rd", 30.51742, -97.69948]],
  "parks": parks, "schools": [],
  "left_off": {"Clay Madsen Park": "Two tennis courts in the 2016 photo; one shade roof over the whole slab since 2024, now called a covered sport court", "University Village Park": "On the city's tennis list; no tennis court in the November 2025 photo", "Old Settlers Park, old complex": "12 courts, replaced by the new complex", "Round Rock, Cedar Ridge and Stony Point high schools": "8 courts each. No page says when the public can use them", "Forest Creek, Lake Forest, The Creek and other neighborhood or apartment courts": "Private, or nothing says they're public"}}
got = (sum(r["courts"] for r in parks), len({r["name"].split(",")[0] for r in parks}), sum(r["lit"] for r in parks))
assert got == (24, 5, 21), got
(HERE / "tx-round-rock.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks,", got[2], "lit")
