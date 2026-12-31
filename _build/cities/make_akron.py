"""Akron, Ohio public courts -> _build/cities/oh-akron.json, which build_city_pages.py reads.
Parks, counts, addresses and permits: the city's sports page. Projects: the Akron Parks Collaborative's Parks Challenge page and the city's progress page.
Counts were checked by eye on aerial photos from 2025, and changes on satellite pictures through October 2026. All read December 31, 2026. Pins are ours.
University, school, club and apartment courts are left out.
Run: python3 -I _build/cities/make_akron.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
A = "https://www.akronohio.gov/departments/recreation_parks/"
SPORTS, CONTACT = A + "sports.php", A + "contact.php"
APC = "https://www.akronparks.org/akron-parks-challenge/"
WORK = "https://akron.clearpointstrategy.com/living-together/redesign-parks-with-residents-at-the-center/"
FOUR, TWO = "Parks with four or more courts", "Parks with one or two courts"

# name, lat, lon, address, zip, courts, note, page, extra
ROWS = {
 FOUR: [
  ("Hyre Park", 41.05113, -81.44624, "2449 Wedgewood Ave", "44312", 8, "Resurfaced in 2026 with help from a USTA grant", WORK, {}),
  ("Perkins Woods", 41.07689, -81.54026, "Edgewood Ave at Chestnut St", "44320", 6, "The city calls these the Ed Davis courts", SPORTS, {}),
  ("Firestone Park", 41.04228, -81.51838, "1480 Girard St", "44301", 4, None, SPORTS, {}),
  ("Mason Park", 41.06923, -81.49724, "700 E Exchange St", "44306", 4, "By the community center", SPORTS, {}),
  ("Prentiss Park", 41.04713, -81.56922, "1097 Battles Ave", "44314", 4, "Worn, and there's a plan to turn these courts into a skate park. Try another park first", APC, {}),
 ],
 TWO: [
  ("Kerr Park", 41.08300, -81.57158, "964 Nome Ave", "44320", 2, "Resurfaced and fenced through the Akron Parks Challenge", APC, {"pickleball": 2}),
  ("Reservoir Park", 41.07505, -81.46508, "1735 Hillside Terrace", "44305", 2, "Worn on the photos. Beside four pickleball courts", SPORTS, {}),
  ("Lane Field", 41.06913, -81.54548, "630 Vernon Odom Blvd", "44307", 2, "Faded, and we could see a net on only one of the two courts", SPORTS, {}),
  ("Patterson Park", 41.10609, -81.50459, "800 Patterson Ave", "44310", 2, "Worn, with dirt on one court in the photos", SPORTS, {}),
  ("Davenport Park", 41.05793, -81.43176, "2756 Mogadore Rd", "44312", 1, "Beside six pickleball courts", SPORTS, {}),
  ("Elizabeth Park", 41.09262, -81.51330, "68 E Lods St", "44304", 1, None, SPORTS, {}),
  ("Heintz-Hillcrest Park", 41.03211, -81.50944, "1780 Highview Ave", "44301", 1, "Beside two pickleball courts", SPORTS, {}),
  ("Northwest Park", 41.11560, -81.57590, "1730 Shatto Ave", "44313", 1, "Beside two pickleball courts", SPORTS, {}),
 ],
}
parks = []
for g, rows in ROWS.items():
    for name, lat, lon, address, z, courts, note, page, extra in rows:
        r = {"name": name, "area": g, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": 0, "reserve": 0, "walkon": 0, "url": page}
        if note: r["note"] = note
        parks.append({**r, **extra})

city = {
  "city": "Akron", "state": "OH", "gov": "City of Akron", "checked": "2026-12-31", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {g: "Akron" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Akron, Ohio: map, new surfaces and indoor tennis",
    "desc": "{courts} public tennis courts at {parks} city parks in Akron, Ohio: where they are, which were just resurfaced, which look worn, and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Akron, Ohio. The biggest set is the eight at Hyre Park, and they were resurfaced in 2026.",
    "sub": "Perkins Woods has six, and Firestone Park and Mason Park have four each. We found no charge to play at any of them.",
    "indoor_head": "Indoor tennis near Akron",
    "indoor": "Towpath Tennis Center and Green Tennis Club rent indoor courts by the hour to non-members. Latuchie, in Stow, takes them at its weekend social doubles.",
  },
  "indoor_miles": 11,
  "book": {"url": SPORTS, "text": "The city's tennis court list", "phone": "330-375-2804", "more": [["Park projects around Akron", APC]]},
  "rules": [
    ["Can I just walk on?", "Yes, as far as we can tell. The city says you don't pay or reserve for the courts at Heintz-Hillcrest, Northwest and Reservoir. It doesn't mention either one for the other tennis courts, only a permit for events and organized tournaments."],
    ["Hours", "The city gives 7 a.m. to sundown, weather permitting, for the courts at Heintz-Hillcrest, Northwest and Reservoir. It doesn't list hours for the other tennis courts."],
    ["Lights", "The city doesn't say that any of these courts have lights. We saw what look like light poles around the courts at Perkins Woods and Prentiss Park, but we don't know if they work."],
    ["Karona Park", "The city's list still has one tennis court here. The Akron Parks Collaborative says the old courts were being repaved as a multi-purpose play area, and satellite pictures show a new surface since September 2026. We couldn't tell if there's still a tennis net, so we don't count it."],
    ["Prentiss Park", "The Akron Parks Collaborative says partners are working to turn the tennis courts into a skate park. They were still there on satellite pictures from December 2026."],
    ["Pickleball", "Davenport, Heintz-Hillcrest, Northwest and Reservoir have pickleball courts beside the tennis courts. Waters Park, 111 Olive St, has six and no tennis. Both tennis courts at Kerr Park have pickleball lines."],
    ["University and school courts", "The University of Akron and Archbishop Hoban High School have their own tennis courts. They aren't city courts, so we don't count them."],
    ["Questions", "Call Akron Recreation and Parks at 330-375-2804."],
  ],
  "sources": [
    ["City of Akron: sports and court lists", SPORTS],
    ["City of Akron: recreation and parks phone number", CONTACT],
    ["City of Akron: park projects, with the Hyre Park courts", WORK],
    ["Akron Parks Collaborative: Akron Parks Challenge", APC],
  ],
  "source_from": "the City of Akron and the Akron Parks Collaborative",
  "source_note": "We checked every court count on aerial photos from 2025, and looked for changes on satellite pictures through fall 2026.",
  "sources_differ": [
    "City list: 14 parks, 39 courts. Karona Park (1) is left out: repaved between August 3 and September 7, 2026 as a multi-purpose play area, tennis not confirmed.",
    "The city's page gives Waters Park as 111 Olive Street for pickleball and 140 Olive Street for shuffleboard.",
  ],
  "labels": [
    ["Downtown", 41.0800, -81.5190],
    ["Ellet", 41.0660, -81.4390],
    ["Kenmore", 41.0370, -81.5600],
    ["Merriman Valley", 41.1290, -81.5400],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Karona Park": "Repaved in 2026; look again in spring 2027",
    "Waters Park": "Six pickleball courts now, no tennis",
    "Ohio and Erie Canal Park": "Pickleball and basketball now, no tennis",
    "University of Akron and Archbishop Hoban": "Six courts each, no word on public use",
    "Akron public high schools": "No tennis courts at Firestone, Buchtel, North, Ellet, East or Garfield on Ohio's aerial photos",
    "Fairlawn Swim & Tennis Club, Portage Country Club, Fairlawn Country Club": "Members",
    "Apartment and condo courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (38, 13, 0), tot
assert [sum(r["courts"] for r in parks if r["area"] == g) for g in ROWS] == [26, 12]
(HERE / "oh-akron.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("oh-akron.json", tot)
