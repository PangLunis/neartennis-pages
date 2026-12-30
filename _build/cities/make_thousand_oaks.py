"""Thousand Oaks, California public courts -> _build/cities/ca-thousand-oaks.json, which build_city_pages.py reads.
Places, addresses, counts and lights: the Conejo Recreation & Park District's own park pages. Counts match aerial photos from
September 2025 (North Ranch: April 2026). Pins are ours. All read Dec 30, 2026. Schools, the university and private courts are left out.
Run: python3 -I _build/cities/make_thousand_oaks.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://www.crpd.org/"
LIST, TENNIS, RESV, REG = G + "tennis-courts", G + "tennis-pickleball", G + "reservations-permits", "https://secure.crpd.org/register/"
POLICY = G + "files/c424de4f5/reservations-pp-with-tournament-info.pdf"
RULES = G + "files/70d300d0f/Final+Ordinance+Manual+2024-1.pdf"
MID, WEST, EAST = "Central Thousand Oaks", "Newbury Park", "East side, toward Westlake Village"

# name, lat, lon, address, courts, note, page
ROWS = {
 MID: [
  ("Thousand Oaks Community Park", 34.21453, -118.86924, "2525 N Moorpark Rd", 4, "First come, first served. Beside Thousand Oaks High School", "thousand-oaks-community-park"),
  ("Wildflower Playfield", 34.21915, -118.89675, "635 W Avenida de los Arboles", 4, "First come, first served. Two pairs of courts", "wildflower-playfield"),
  ("Estella Park", 34.18024, -118.84703, "300 Erbes Rd", 1, "One court marked for tennis, pickleball and futsal. The net is kept locked; the park's page has the combination. The surface looked patched on the photo", "estella-park"),
 ],
 WEST: [
  ("Borchard Community Park", 34.1814, -118.9524, "190 N Reino Rd", 4, "First come, first served. Tennis lines only", "borchard-community-park"),
  ("Dos Vientos Community Park", 34.17416, -118.9824, "4801 Borchard Rd", 2, "First come, first served. Clear lines", "dos-vientos-community-park"),
  ("Rancho Conejo Playfields", 34.19154, -118.9113, "950 N Ventu Park Rd", 2, "Pickleball lines on both, and small nets were up on the photo. Six pickleball-only courts are next door", "rancho-conejo-playfields"),
  ("Del Prado Playfield", 34.17147, -118.97009, "402 Calle Del Prado", 1, "First come, first served. Pickleball lines on it too, with two pickleball-only courts beside it", "del-prado-playfield"),
 ],
 EAST: [
  ("Triunfo Community Park", 34.15505, -118.8455, "980 Aranmoor Ave", 3, "First come, first served. Two courts side by side and one just south", "triunfo-community-park"),
  ("North Ranch Playfield", 34.17865, -118.78973, "952 Rockfield St", 2, "Fresh green surface on the April 2026 photo. The park's page says it closes at 9 pm but lists court lights until 10 pm", "north-ranch-playfield"),
 ],
}
parks = [{"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": c, "reserve": 0, "walkon": 0,
          "note": note, "url": G + page, "lights": True}
         for g, rows in ROWS.items() for n, lat, lon, a, c, note, page in rows]

city = {
  "city": "Thousand Oaks", "state": "CA", "gov": "the Conejo Recreation & Park District", "checked": "2026-12-30",
  "parks_word": "parks", "runs": "The park district",
  "groups": list(ROWS), "locality": {MID: "Thousand Oaks", WEST: "Newbury Park", EAST: "Thousand Oaks"},
  "words": {
    "title": "Public tennis courts in Thousand Oaks, California: map, lights and rules",
    "desc": "{courts} public tennis courts at {parks} parks in Thousand Oaks and Newbury Park, California, all with lights until 10 pm: where they are, which are shared with pickleball, and how to reserve. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks in Thousand Oaks and Newbury Park, California, and every one is listed with lights from sunset to 10 pm. Borchard, Thousand Oaks Community Park and Wildflower have four each.",
    "sub": "The Conejo Recreation & Park District runs them. Most are first come, first served. Questions: 805-495-6471.",
  },
  "book": {"url": LIST, "text": "The district's list of tennis courts", "phone": "805-495-6471",
           "more": [["Lessons, leagues and tournaments", TENNIS], ["Reservations and permits", RESV]]},
  "rules": [
    ["What it costs", "We found no fee for walking on to a court."],
    ["Hours and lights", "The parks are open every day from 7 am to 10 pm, and court lights are listed from sunset to 10 pm. North Ranch Playfield's page gives a 9 pm closing time."],
    ["Shared with pickleball", "Del Prado, Rancho Conejo and Estella have pickleball lines on their tennis courts. For tennis lines only, try Borchard, Dos Vientos, Thousand Oaks Community Park, Triunfo, Wildflower or North Ranch."],
    ["Reservations", "The six parks marked first come, first served say so on their own pages. The district's policy also lets people and groups apply for certain fields and courts at every park here except Estella: at least five days ahead, two hours minimum. Ask the office which courts. Organized team practices and games, and any paid activity, need a permit."],
    ["Lessons and partners", "The district runs lessons each season for kids and adults, plus league play and tournaments, and says it can match you with a player. Call the Sports Office at 805-495-4674."],
    ["Indoor courts", "We don't know of an indoor tennis court within 45 miles."],
    ["Dogs, bikes and smoking", "Dogs must be on a leash of six feet or less, except inside Estella Park's off-leash area. No bikes, scooters, skates or skateboards on the tennis courts. Smoking and vaping are allowed only in the parking lots."],
  ],
  "sources": [
    ["Tennis courts", LIST],
    ["Tennis and pickleball", TENNIS],
    ["Reservation policy (PDF)", POLICY],
    ["Park rules, 2024 (PDF)", RULES],
  ],
  "source_from": "the Conejo Recreation & Park District",
  "source_note": "We checked the counts on aerial photos from September 2025 and, for North Ranch, April 2026.",
  "sources_differ": ["North Ranch Playfield: the park's page says open 7 am to 9 pm, and tennis lighted from sunset to 10 pm."],
  "labels": [
    ["Newbury Park", 34.1850, -118.9350],
    ["Downtown", 34.1755, -118.8600],
    ["Wildwood", 34.2230, -118.9150],
    ["North Ranch", 34.1900, -118.8050],
    ["Dos Vientos", 34.1650, -118.9900],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "North Ranch Neighborhood Park": "Basketball court only",
    "Cal Lutheran University": "Rented by the event only: three courts minimum, $100 an hour each",
    "School courts": "Nothing official about public play",
    "Westlake Athletic Club": "Members' club; public play unknown",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (23, 9, 23), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [9, 9, 5]
(HERE / "ca-thousand-oaks.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("ca-thousand-oaks.json", tot)
