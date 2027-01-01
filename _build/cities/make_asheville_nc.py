"""Asheville, North Carolina public courts -> _build/cities/nc-asheville.json, which build_city_pages.py reads. Aston Park Tennis Center (12 clay) and 11 shared hard courts in five city parks.
Sources, read Jan 1, 2027: the city's Play Pickleball & Tennis page (rules, sharing schedule, lights), its park pages, its fee list (updated July 1, 2026), and the Asheville Tennis Association's pages (Aston Park hours, prices and booking; the city's July 2, 2026 notice on court hours).
Counts: our own, by eye, on photos from Feb 1, 2025. They match the city and the association.
Lights: the city says all five hard-court parks have them except Kenilworth, and that all 12 Aston Park courts do.
Aston Park hours: the association's 2026 hours close earlier on Friday to Sunday than the city page. Both are on the page.
Left off: the old cracked courts behind the Tempie Avery Montford center (the city lists no tennis there), Asheville High School and the Omni Grove Park Inn (public use not confirmed), private clubs and apartments, and the racquet club's downtown site, which has closed for good.
Re-check: Aston Park's 2027 hours and prices (around April 1, and the fee list each July 1), Montford Park repairs (early 2027), and the sharing schedule once the city's pickleball complex opens.
Pins are ours (the middle of the courts). Run: python3 -I _build/cities/make_asheville_nc.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.ashevillenc.gov/"
P = S + "locations/"
PLAY, FEES = S + "service/play-pickleball/", S + "department/finance/city-fees-and-charges/"
ATA = "https://www.avltennis.com/"
ASTON, HOURS = ATA + "aptc", ATA + "ata-blog/2026-court-sharing-schedule"
RMC = "https://www.reservemycourt.com/"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, page, note, more
ROWS = [
  ("Aston Park Tennis Center", 35.590546, -82.5609133, "336 Hilliard Ave", "28801", 12, 12, 0, "aston-park-tennis-center", "Clay courts, open April through November. You pay by the hour. There are two small courts for kids 8 and under", {"phone": "828-251-4074", "book": RMC, "backboard": True}),
  ("Murphy-Oakley Park", 35.5637048, -82.5152836, "715 Fairview Rd", "28803", 3, 3, 3, "murphy-oakley-park", "Tennis goes first 7 a.m. to 2 p.m. Tue, Thu, Sun and 2 to 10 p.m. Mon, Wed, Fri, Sat", {}),
  ("Malvern Hills Park", 35.5742824, -82.6092327, "75 Rumbough Pl", "28806", 2, 2, 2, "malvern-hills-park", "Bike polo has the courts on Sunday from 5 to 9 p.m. Tennis goes first 8 a.m. to 2 p.m. Tue, Thu, Sun and 2 to 9 p.m. Mon, Wed, Fri, Sat", {}),
  ("Montford Park", 35.6068622, -82.5662619, "345 Montford Ave", "28801", 2, 2, 2, "montford-park", "Tennis goes first 8 a.m. to 2 p.m. Mon, Wed, Fri, Sat and 2 to 9 p.m. Tue, Thu, Sun", {}),
  ("Weaver Park", 35.6137018, -82.5545841, "200 Murdock Ave", "28804", 2, 2, 2, "weaver-park", "The courts are on the Merrimon Ave side. Tennis goes first 7 a.m. to 2 p.m. Mon, Wed, Fri, Sat and 2 to 10 p.m. Tue, Thu, Sun", {}),
  ("Kenilworth Park", 35.5776446, -82.5416867, "79 Wyoming Rd", "28803", 2, 0, 2, "kenilworth-park", "Tennis goes first 8 a.m. to 2 p.m. Tue, Thu, Sat, Sun and 2 to 9 p.m. Mon, Wed, Fri", {}),
]
parks = []
for name, lat, lon, address, z, courts, lit, lines, page, note, more in ROWS:
    r = {"name": name, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "lights": bool(lit), "reserve": 0, "walkon": 0, "url": P + page + "/"}
    if lines: r["pickleball"] = lines
    if note: r["note"] = note
    r.update(more)
    parks.append(r)

city = {"city": "Asheville", "state": "NC", "gov": "the City of Asheville", "checked": "2027-01-01", "parks_word": "parks",
  "words": {"title": "Public tennis courts in Asheville, North Carolina: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} parks in Asheville, North Carolina: 12 clay courts at Aston Park, 11 free hard courts, and when tennis goes first. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Asheville, North Carolina: 12 clay courts at Aston Park and 11 free hard courts in five other parks.",
    "sub": "The clay courts close for the winter, from December through March. The hard courts are shared with pickleball, and each park has set times when tennis goes first.",
    "lit_head": "Courts with lights", "day_head": "Courts without lights",
    "indoor_head": "Indoor tennis near Asheville",
    "indoor": "We didn't find a public indoor tennis center in Asheville. These two private clubs let non-members play."},
  "indoor_miles": 14, "indoor_pages": [["North Carolina", "/indoor-tennis/north-carolina/"]],
  "book": {"url": PLAY, "text": "The city's tennis and pickleball page", "phone": "828-259-5800",
    "more": [["Book a court at Aston Park", RMC]]},
  "rules": [
    ["Getting a free court", "The 11 hard courts are first come, first served, and you can't book them. The city's time limits are 1 hour for singles, 1.5 hours for doubles and 2 hours for groups of 6 to 12."],
    ["Sharing with pickleball", "All 11 hard courts have lines for both sports. If a court is open, you can play either one. When there isn't room for everyone, the sport that has that time goes first and the other players give up the court. Each park's tennis times are next to its name in the park list."],
    ["Hours and lights", "Courts at Kenilworth, Malvern Hills and Montford are open 8 a.m. to 9 p.m. and the lights shut off at 9. At Murphy-Oakley and Weaver, the sharing schedule runs from 7 a.m. to 10 p.m. Kenilworth has no lights."],
    ["Aston Park prices", "City residents pay $7 an hour per person, or $6 at 65 and up and $5 from 18 to 22. Everyone else pays $9, $8 or $7. Kids 17 and under play free. The pro shop takes cards, not cash."],
    ["Booking at Aston Park", "Call the pro shop at 828-251-4074 or use ReserveMyCourt, up to 4 days ahead. Booking opens at 7 a.m. each day."],
    ["Aston Park hours", "In the 2026 season it was open 9 a.m. to 9 p.m. Monday to Thursday, 9 a.m. to 3 p.m. on Friday, and 9 a.m. to 6 p.m. on weekends. We haven't seen the 2027 hours yet."],
    ["Season passes", "A 2026 pass covered court fees at Aston Park for the season: $449 for an adult who lives in the city and $549 for one who doesn't. Seniors, ages 18 to 22 and families have their own prices."],
    ["Ball machine", "Aston Park rents one for $20 an hour, with the court included. It's $15 if you have a season pass."],
    ["Montford Park repairs", "The city plans storm repairs in this park in early 2027. It says the sports courts will stay open, but the way in may change for a while."],
    ["Other courts", "Asheville High School and the Omni Grove Park Inn have courts too. We couldn't confirm that the public can use them, so they aren't counted here."]],
  "sources": [["City of Asheville: tennis and pickleball courts", PLAY], ["City of Asheville: Aston Park Tennis Center", P + "aston-park-tennis-center/"], ["City of Asheville: fees", FEES],
    ["Asheville Tennis Association: Aston Park", ASTON], ["Asheville Tennis Association: court hours notice", HOURS], ["Montford Park repairs", "https://publicinput.com/montfordhistoricparks"]],
  "source_from": "these public pages",
  "source_note": "We also counted every court on aerial photos from February 2025. The Aston Park hours are the tennis association's. The city's page has it open until 7 p.m. from Friday to Sunday, so call before a late game.",
  "labels": [["Merrimon Ave", 35.63207, -82.5495], ["Tunnel Rd", 35.58679, -82.5101], ["Overlook Rd", 35.48897, -82.53764]],
  "parks": parks, "schools": [],
  "left_off": {"Tempie Avery Montford Community Center": "Old cracked courts; the city lists no tennis there", "Asheville High School": "5 courts, public use not confirmed", "Omni Grove Park Inn": "Hotel courts, public use not confirmed", "Country Club of Asheville, apartments": "Private", "Asheville Racquet Club Downtown": "Closed for good"}}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]), sum(r.get("pickleball", 0) for r in parks))
assert got == (23, 6, 21, 5, 11), got
(HERE / "nc-asheville.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks,", got[2], "lit")
