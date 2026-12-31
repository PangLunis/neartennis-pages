"""Torrance, California public courts -> _build/cities/ca-torrance.json, which build_city_pages.py reads.
The seven city parks are the only ones of the city's 33 park pages that list tennis. The pages give no court counts, so every court was counted by eye on aerial photos from April 8 and 9, 2026. The tennis center's count and prices are from its own rules sheet. Pins are ours. All pages read Dec 31, 2026.
Lights: the city says so for El Retiro and lists "Lighting Available" for Walteria; Wilson, Paradise, Hickory, La Romeria and Sur La Brea: light poles or their shadows on the photos. The tennis center charges a light fee.
Hickory: the city's page says 90503, the census puts the park in 90505.
Re-check: Wilson Park after January 12, 2027 (eight pickleball courts open); Paradise Park from July 2027 (construction to July 2028).
Run: python3 -I _build/cities/make_torrance_ca.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.torranceca.gov/Our-Community/"
PARK = C + "Parks/"
REC, FAQ = C + "Classes-and-Programs/Classes-Programs/Pickleball-and-Tennis", PARK + "Parks-Beaches-FAQ"
WILSON, PARADISE = C + "Events/Grand-Opening-Wilson-Park-Pickle-Ball-Courts", "https://engage.zencity.io/torrance-ca/en-US/projects/paradise-park-renovation"
NEWS = "https://www.rec.us/newsroom/rec-teams-up-with-the-city-of-torrance-to-power-up-pickleball-and-tennis"
SBTC, SBRULES = "https://www.southbaytenniscenter.com/court-rentals", "https://www.southbaytenniscenter.com/rules-rates"
ALTA = "https://cms2.revize.com/revize/redondobeachca/Community%20Services/Alta%20Vista%20&%20Wilderness%20Park/Alta%20Vista%20Court%20Fees.pdf"
CITY, PAID = "City parks", "Courts you pay for by the hour"

# name, lat, lon, address, zip, courts, courts that also have pickleball lines, note, page, more
ROWS = {
CITY: [
  ("Wilson Park", 33.82686, -118.3237, "2200 Crenshaw Blvd", "90501", 3, 0, "Two smaller courts for paddle tennis and pickleball are next to them", PARK + "Wilson-Park-Charles-H", {}),
  ("El Retiro Park", 33.8151908, -118.3779043, "126 Vista Del Parque", "90277", 2, 0, "The mailing address says Redondo Beach, but it's a Torrance city park. The baselines look worn on the April 2026 photo", PARK + "El-Retiro-Park", {}),
  ("Paradise Park", 33.835238, -118.3640861, "5006 Lee St", "90503", 2, 2, "The city plans to rebuild this park from July 2027 to July 2028", PARK + "Paradise-Park", {}),
  ("Sur La Brea Park", 33.8102241, -118.3132007, "23610 Cabrillo Ave", "90501", 2, 1, None, PARK + "Sur-La-Brea-Park", {}),
  ("Hickory Park", 33.8180332, -118.3349457, "2850 232nd St", "90505", 1, 0, None, PARK + "Hickory-Park", {}),
  ("La Romeria Park", 33.8531991, -118.3614061, "19501 Inglewood Ave", "90503", 1, 0, None, PARK + "La-Romeria-Park", {}),
  ("Walteria Park", 33.8049498, -118.3528836, "3855 242nd St", "90505", 1, 1, "Next to the basketball court. It has cracks on the April 2026 photo", PARK + "Walteria-Park", {}),
], PAID: [
  ("South Bay Tennis & Pickleball Center", 33.7886857, -118.337794, "25924 Rolling Hills Rd", "90505", 6, 6, "$20 an hour, or $15 for members. Lights are $3 an hour more", None, {"phone": "310-415-1969", "book": SBTC}),
]}
OFF = {
  "South High, Torrance High, West High, North High, Bishop Montgomery High": "School courts. We found no official word that anyone can walk on",
  "West End Racquet & Health Club, South End Racquet & Health Club": "Members and their guests",
  "Apartments, condos and company courts": "Private",
  "Alta Vista Park": "In Redondo Beach. Membership needed",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, lines, note, url, more in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": courts, "lights": True, "reserve": 0, "walkon": 0}
        if url: r["url"] = url
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r | more)

city = {"city": "Torrance", "state": "CA", "gov": "the City of Torrance", "checked": "2026-12-31", "parks_word": "places",
  "groups": list(ROWS), "locality": {a: "Torrance" for a in ROWS},
  "words": {"title": "Public tennis courts in Torrance, California: map, lights, prices",
    "desc": "{courts} public tennis courts at {parks} places in Torrance, California, all with lights: 12 in city parks and 6 you can rent by the hour. Checked {date}.",
    "lead": "{courts} public tennis courts at {parks} places in Torrance, California, all outdoors and all with lights. 12 of them are in seven city parks.",
    "sub": "The other six are at South Bay Tennis & Pickleball Center, where anyone can rent a court for $20 an hour."},
  "book": {"url": REC, "text": "The city's tennis page", "phone": "310-618-2720", "more": [["Rent a court at South Bay", SBTC], ["How the park courts are shared", NEWS]]},
  "rules": [
    ["Do I need to book a park court?", "No. Park courts are first come, first served when there's no lesson or organized play on them. A company called Rec runs the city's tennis and pickleball programs, and it says its calendar at rec.us/torranceca shows when courts are in use and when they're free. For questions, call the city at 310-618-2720."],
    ["Park hours", "All seven parks are open from 6 a.m. to 10 p.m. every day."],
    ["South Bay Tennis & Pickleball Center", "It's open from 8 a.m. to 9 p.m. Monday to Friday and 8 a.m. to 5 p.m. on weekends. Members can book seven days ahead and pay $15 an hour, and a membership is $200 a year. If you're not a member, plan to book on the day you play. Book online, in person or at 310-415-1969. The center holds a court for 10 minutes, and you get a credit if it rains."],
    ["Pickleball", "Wilson Park gets eight pickleball courts with lights. They open on January 12, 2027 at 11 a.m. All six tennis courts at the South Bay center have pickleball lines too, and it has nine courts just for pickleball."],
    ["Paradise Park", "The city plans to rebuild the park from July 2027 to July 2028. We'll check again before then to see if the tennis courts close."],
    ["Lights", "The city's page for El Retiro says its tennis courts have lights. Its page for Walteria lists lighting for the park. The other park pages don't mention tennis lights, but we saw light poles or their shadows by those courts on aerial photos from April 2026."],
    ["Dogs", "Dogs aren't allowed on any of the city's sports courts."],
    ["School courts", "We left out the courts at South, Torrance, West, North and Bishop Montgomery high schools. We found no official word that anyone can walk on."],
    ["Next door in Redondo Beach", "Alta Vista Park has city tennis courts, but every player needs a membership, which is $25 a year. A court is $10 to $13 an hour, plus $6 an hour for lights. Call 310-318-0670."]],
  "sources": [["city tennis page", REC], ["Rec's story about the city's courts", NEWS], ["parks questions and answers", FAQ], ["Wilson Park's new pickleball courts", WILSON], ["Paradise Park plan", PARADISE], ["South Bay center prices", SBTC], ["South Bay center rules", SBRULES], ["Redondo Beach court prices", ALTA]],
  "source_from": "the City of Torrance, Rec, South Bay Tennis & Pickleball Center and the City of Redondo Beach",
  "source_note": "Each city park has its own page, linked in its row. The city doesn't say how many courts each park has, so we counted them on aerial photos from April 2026.",
  "labels": [["Old Torrance", 33.8345, -118.3195], ["Del Amo", 33.8312, -118.3500], ["Walteria", 33.8010, -118.3500]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["courts"] for r in parks if r["area"] == CITY), len(ROWS[CITY]), sum(r.get("pickleball", 0) for r in parks))
assert got == (18, 8, 12, 7, 10), got
(HERE / "ca-torrance.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
