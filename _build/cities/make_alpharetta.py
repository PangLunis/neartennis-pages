#!/usr/bin/env python3
"""Alpharetta, Georgia: writes ga-alpharetta.json for _build/build_city_pages.py. Read from the pages in "sources" on December 30, 2026."""
import json
from pathlib import Path
HERE = Path(__file__).parent

TENNIS = "https://www.alpharetta.ga.us/tennis-pickleball"
BOOK = "https://anc.apm.activecommunities.com/alpharetta/reservation/search?keyword=tennis"
NEWS = "https://content.civicplus.com/api/assets/3c4f0919-d23e-4370-83a6-f5dd523e8818?scope=all"
POLICY = "https://content.civicplus.com/api/assets/e0e9426c-771f-4baa-ac30-8caf66a27515?scope=all"
AJC = "https://www.ajc.com/news/local/new-pickleball-courts-coming-park-alpharetta/wxCyMUOKqUWQdw4xhY97jI/"
PHONE = "678-297-6130"

# name, lat, lon, address, courts, courts with lights, note
ROWS = [
  ("Wills Park Tennis Center", 34.07256, -84.30982, "Wills Rd and Old Milton Pkwy", 6, 6, "All six courts have pickleball lines too. Only courts 1 to 4 came up on the booking site, so call about 5 and 6"),
  ("North Park Tennis & Pickleball Center", 34.1097, -84.27919, "13450 Cogburn Rd", 3, 3, "Twelve pickleball courts are next to the tennis courts. There used to be five tennis courts here; two are pickleball courts now"),
  ("Webb Bridge Park Tennis & Pickleball Center", 34.06795, -84.2155, "4780 Webb Bridge Rd", 2, 2, "Six pickleball courts are next to the tennis courts"),
]
parks = [{"name": n, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0, "note": note, "url": TENNIS} for n, lat, lon, a, c, lit, note in ROWS]

city = {
  "city": "Alpharetta", "state": "GA", "gov": "City of Alpharetta", "checked": "2026-12-30", "parks_word": "parks", "indoor_miles": 16,
  "words": {
    "title": "Public tennis courts in Alpharetta, Georgia: map, lights and prices",
    "desc": "{courts} public tennis courts at {parks} parks in Alpharetta, Georgia, all with lights: where they are, what an hour costs and how to book. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Alpharetta, Georgia, and all of them have lights.",
    "sub": "An hour costs $5 if you live in the city. If a court is empty and nobody has booked it, you can play until someone with a booking shows up.",
    "lit_head": "Courts with lights", "day_head": "Courts without lights",
    "indoor_head": "Nearest indoor tennis",
    "indoor": "We don't know of any indoor courts in Alpharetta itself. These three are the closest that let in people who aren't members: Life Time with a day or guest pass, James Creek for same-day play, and Windy Hill only as a member's guest.",
  },
  "book": {
    "url": BOOK, "text": "Book a court on the city's site", "phone": PHONE,
    "more": [["The city's tennis page", TENNIS]],
  },
  "rules": [
    ["What it costs", "$5 an hour for people who live inside the city limits. The city's rental rules from 2025 add half for everyone else, which makes $7.50. Its 2026 pickleball newsletter says $10 an hour for people from outside the city, so check the price when you book."],
    ["Booking", "Book online up to a week ahead, for at least two hours. If you live outside the city, the booking site opens some courts to you only five days ahead."],
    ["Playing without a booking", "The city asks for a booking on every court. But if a court is empty and not booked, you may play until someone with a booking arrives."],
    ["Hours", "The city's tennis page says courts can be booked from 7 am to 10 pm every day."],
    ["Lessons", "Only teachers approved by the city may give lessons on these courts. For classes, call " + PHONE + "."],
  ],
  "sources": [
    ["City of Alpharetta: tennis and pickleball", TENNIS],
    ["City of Alpharetta: court booking", BOOK],
    ["City of Alpharetta: pickleball newsletter with court prices, 2026", NEWS],
    ["City of Alpharetta: rental rules and prices, 2025", POLICY],
    ["Atlanta Journal-Constitution: North Park's pickleball courts", AJC],
  ],
  "source_from": "these public pages",
  "source_note": "We checked the courts on satellite photos from October and November 2025.",
  "sources_differ": [
    "Price for people from outside the city: $10 an hour in the 2026 pickleball newsletter, $5 plus 50% in the 2025 rental rules",
    "Shortest booking: two hours on the city's tennis page and for Webb Bridge's tennis courts on the booking site; one hour at Webb Bridge and Wills Park in the 2025 rental rules",
  ],
  "labels": [["Downtown", 34.0754, -84.2941]],
  "parks": parks, "schools": [],
  "left_off": {
    "Alpharetta High, Webb Bridge Middle and other schools": "We found no page that says the public may play",
    "Ocee Park": "In Johns Creek",
    "Windward Lake Club and other clubs": "For members",
    "Neighborhood courts": "For residents",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (11, 3, 11), tot
(HERE / "ga-alpharetta.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ga-alpharetta.json", tot)
