"""Beaverton, Oregon public courts -> _build/cities/or-beaverton.json, which build_city_pages.py reads.
The courts are run by the Tualatin Hills Park & Recreation District (THPRD), which covers Beaverton and the places next to it, so this
page has all 34 sites on the district's list, not only the 17 inside the city limits. Counts are the district's own list, added up (90);
its text still says 97. Aerial photos from March 22, 2026 match the list at every site. Addresses are from the district's map. Pins are ours.
The land outline is Beaverton plus the 11 Census places around it. The six indoor courts come from the club file. All read Dec 30, 2026.
Run: python3 -I _build/cities/make_beaverton.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "https://www.tualatinhillsparks.org/"
D = G + "Facilities/Facility/Details/"
CENTER = G + "191/Babette-Horenstein-Tennis-Center"
BOOK = G + "192/Court-Information"
LIST = G + "198/Outdoor-Tennis-Courts"
PB = G + "461/Pickleball"
HMT = G + "832/HMT-Pickleball-Facility"
B, P = "Beaverton", "Portland"
SCHOOL = "Closed during the school day"

# name, lat, lon, address, town, courts, backboard, pickleball lines on, note, page
ROWS = {
 "Tennis center and Cedar Hills": [
  ("Babette Horenstein Tennis Center", 45.518594, -122.837877, "15707 SW Walker Rd", B, 8, 1, 0, "Pickleball is played on these courts too. The center also has six indoor courts", CENTER),
  ("Cedar Park Middle School", 45.50666, -122.79594, "11100 SW Park Way", P, 4, 1, 0, "Beaverton High School gets to use them first. They also have the shorter lines for kids", D + "Cedar-Park-Tennis-Courts-35"),
  ("Meadow Park Middle School", 45.5163, -122.82427, "14100 SW Downing St", B, 4, 0, 0, SCHOOL, D + "Meadow-Park-Middle-School-137"),
  ("Center Street Park", 45.49596, -122.79901, "11895 SW Center St", B, 2, 0, 0, "Paths also come in from SW 121st Avenue and SW Mercer Terrace", D + "Center-Street-Park-42"),
  ("Forest Hills Park", 45.51229, -122.79195, "1070 SW Portola Ave", P, 2, 1, 0, "Come in from SW Portola Avenue, off SW Butner Road", D + "Forest-Hills-Park-48"),
  ("Ridgewood View Park", 45.50497, -122.78042, "10001 SW Ardenwood St", P, 2, 0, 1, "Just east of Highway 217", D + "Ridgewood-View-Park-98"),
  ("Roxbury Park", 45.50212, -122.78808, "2385 SW Roxbury Ave", P, 2, 1, 0, "At the corner of SW Berkshire Street", D + "Roxbury-Park-92"),
 ],
 "North: Bethany to Cedar Mill": [
  ("PCC Rock Creek", 45.56441, -122.85691, "17705 NW Springville Rd", P, 6, 1, 0, "Two of the courts can be reserved at set times from April through November", D + "PCC-Rock-Creek-63"),
  ("Sunset Park", 45.52643, -122.81913, "13707 NW Science Park Dr", P, 4, 1, 2, "Can be closed during the school day and for high school tennis in spring", D + "Sunset-Park-78"),
  ("Cedar Mill Park", 45.52799, -122.78413, "10385 NW Cornell Rd", P, 2, 1, 0, "Near NW 102nd Avenue", D + "Cedar-Mill-Park-19"),
  ("Five Oaks Middle School", 45.53133, -122.84943, "1600 NW 173rd Ave", B, 2, 0, 0, SCHOOL + ". Two more courts here are shut for good because of cracks. The way in is from NW 167th Avenue, off Cornell Road", D + "Five-Oaks-Middle-School-45"),
  ("Lost Park", 45.53456, -122.79002, "2120 NW 111th Ave", P, 2, 0, 0, "There isn't much parking on NW 111th Avenue. A path also comes in from NW La Cassel Crest Lane", D + "Lost-Park-142"),
  ("Rock Creek Landing Park", 45.56081, -122.89739, "21450 NW Rock Creek Blvd", P, 2, 0, 1, "At the corner of NW Cornelius Pass Road", D + "Rock-Creek-Landing-Park-96"),
  ("Somerset Meadows Park", 45.54537, -122.85265, "3400 NW Parkview Dr", B, 2, 1, 0, "The courts are on the north side of the park", D + "Somerset-Meadows-Park-90"),
  ("Somerset West Park", 45.54475, -122.8655, "18300 NW Park View Blvd", P, 2, 0, 0, "Park at the Somerset West Swim Center", D + "Somerset-West-Park-85"),
  ("Terra Linda Park", 45.53461, -122.8197, "13855 NW Pettygrove St", P, 2, 0, 0, "Next to Terra Linda Elementary School. You can also come in from NW Burton Street", D + "Terra-Linda-Park-77"),
 ],
 "East: West Slope to Garden Home": [
  ("Garden Home Park", 45.46174, -122.76101, "8020 SW 83rd Ave", P, 2, 1, 0, "The way in is from SW 82nd Avenue, off Garden Home Road", D + "Garden-Home-Park-60"),
  ("McMillan Park", 45.48459, -122.7775, "4900 SW Chestnut Pl", B, 2, 0, 0, "Come in from SW Chestnut Place, north of SW Cypress Street", D + "McMillan-Park-139"),
  ("Mitchell Park", 45.52112, -122.77418, "225 NW 93rd Pl", P, 2, 1, 0, "A path also comes in from W Stark Street", D + "Mitchell-Park-134"),
  ("Raleigh Park", 45.49465, -122.75594, "3500 SW 78th Ave", P, 2, 1, 0, "The park also has four courts just for pickleball", D + "Raleigh-Park-101"),
  ("Vista Brook Park", 45.47123, -122.76756, "6697 SW 88th Ave", P, 2, 1, 0, "Just off SW Scholls Ferry Road", D + "Vista-Brook-Park-75"),
  ("West Sylvan Middle School", 45.50388, -122.76109, "8111 SW West Slope Dr", P, 2, 0, 0, "In the small park next to the school. Come in from SW West Slope Drive, off SW Canyon Lane", D + "West-Sylvan-School-71"),
 ],
 "South Beaverton": [
  ("Camille Park", 45.4648, -122.78372, "10299 SW Marjorie Ln", B, 4, 0, 0, "Southridge High School gets to use them first. Two of the courts can be reserved at set times from June through September", D + "Camille-Park-16"),
  ("Highland Park Middle School", 45.47002, -122.81632, "7000 SW Wilson Ave", B, 4, 0, 0, SCHOOL, D + "Highland-Park-Middle-School-144"),
  ("Conestoga Middle School", 45.4465, -122.80485, "12250 SW Conestoga Dr", B, 3, 1, 0, SCHOOL + ", and from 4 to 6:30 pm in the high school spring season", D + "Conestoga-Middle-School-44"),
  ("Greenway Park", 45.45505, -122.80163, "9150 SW Downing Dr", B, 2, 1, 0, "Behind Greenway Elementary School", D + "Greenway-Park-68"),
  ("Hart Meadows Park", 45.45974, -122.84141, "16999 SW Rigert Rd", B, 2, 0, 0, "The courts are south of SW Rigert Road", D + "Hart-Meadows-Park-81"),
  ("Murrayhill Park", 45.43887, -122.83316, "14845 SW Murray Scholls Dr", B, 2, 0, 0, "You can't drive up to these. Walk in from the parking lot west of 24-Hour Fitness at Murray Scholls Town Center", D + "Murrayhill-Park-106"),
  ("Ridgecrest Park", 45.46504, -122.80117, "7594 SW Cresmoor Dr", B, 2, 0, 0, "You can also come in from Green Lane, off Hall Boulevard", D + "Ridgecrest-Park-100"),
  ("Summercrest Park", 45.46117, -122.84492, "8138 SW 165th Ave", B, 2, 0, 0, "Paths also come in from SW Rigert Road", D + "Summercrest-Park-83"),
 ],
 "Aloha": [
  ("Mt. View Champions Park", 45.47994, -122.85457, "5915 SW 170th Ave", B, 4, 0, 0, SCHOOL + ". Next to Mountain View Middle School", D + "Mt-View-Champions-Park-130"),
  ("Hazeldale Park", 45.47866, -122.87752, "19500 SW Rosa Rd", B, 2, 0, 0, "Come in from SW Rosa Road", D + "Hazeldale-Park-87"),
  ("Melilah Park", 45.49846, -122.86333, "2960 SW 182nd Ave", "Aloha", 2, 0, 0, "The courts are on the west side, by the small parking lot on SW 182nd Avenue", D + "Melilah-Park-136"),
  ("Barsotti Park", 45.48934, -122.84741, "16610 SW Blanton St", B, 1, 0, 0, "This is a 60-foot court made for kids, not a full-size one", D + "Barsotti-Park-34"),
 ],
}
LIT = {"Babette Horenstein Tennis Center", "PCC Rock Creek"}
parks = []
for g, rows in ROWS.items():
    for n, lat, lon, a, town, c, bb, pb, note, url in rows:
        p = {"name": n, "area": g, "lat": lat, "lon": lon, "address": a, "town": town, "courts": c, "lit": c if n in LIT else 0, "reserve": 0, "walkon": 0,
             "note": note, "url": url}
        if n in LIT: p["lights"] = True
        if bb: p["backboard"] = True
        if pb: p["pickleball"] = pb
        if n.startswith("Babette"): p["reserve"] = c; p["winter"] = "Covered by an air dome from about October through April"
        parks.append(p)

city = {
  "city": "Beaverton", "state": "OR", "gov": "the Tualatin Hills Park & Recreation District", "checked": "2026-12-30",
  "parks_word": "parks and schools",
  "groups": list(ROWS), "locality": {g: "Beaverton" for g in ROWS},
  "words": {
    "title": "Public tennis courts in Beaverton, Oregon: map, lights and prices",
    "desc": "{courts} public outdoor tennis courts at {parks} places in and around Beaverton, Oregon: where they are, which have lights, which close for school and what the tennis center costs. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} parks, schools and other places in and around Beaverton, Oregon. Two of those places have lights: the Babette Horenstein Tennis Center and PCC Rock Creek.",
    "sub": "Nearly all the courts are free, first come, first served. The tennis center is by reservation, and an outdoor court there is $13.50 an hour if you live in the park district or $17 if you don't.",
    "indoor_head": "Indoor tennis",
    "indoor": "Beaverton has its own public indoor courts at the Babette Horenstein Tennis Center. These are the places nearby where people who aren't members can play, some only as a member's guest.",
  },
  "indoor_miles": 8.6,
  "book": {"url": BOOK, "text": "How to reserve at the tennis center", "phone": "503-629-6331",
           "more": [["The park district's court list", LIST]]},
  "rules": [
    ["Turning up to play", "Away from the tennis center, courts are free and first come, first served unless someone has a permit. When other people are waiting, the park district asks you to stop after 60 minutes."],
    ["The tennis center", "Every court at the Babette Horenstein Tennis Center is by reservation. You need a free online account, and the staff has to approve it first. Courts open up at 7:30 am, a week ahead if you live in the district and six days ahead if you don't."],
    ["What the center costs", "Outdoor courts are $13.50 an hour for people who live in the district and $17 for everyone else. Indoor courts are $27.75 or $34.50, and $20.50 or $26 on weekdays from 2 to 4 pm. The page doesn't say which price you pay while the outdoor courts are covered, so ask when you book."],
    ["If you can't make it", "Cancel an indoor court at least 48 hours ahead and an outdoor court at least 4 hours ahead, online or by phone."],
    ["Center hours", "Monday to Thursday 9 am to 10 pm, Friday 9 am to 9 pm, Saturday and Sunday 8 am to 7 pm. In the summer months it closes at 5 pm on weekends."],
    ["Reserving somewhere else", "Two courts at PCC Rock Creek can be reserved from April through November, Monday to Thursday 5 to 9:30 pm and Sunday 10 am to 1 pm. Two courts at Camille Park can be reserved from June through September: Monday, Wednesday and Friday 5 to 8 pm, and Tuesday, Thursday and Saturday 10 am to 1 pm."],
    ["Courts at schools", "They can be closed during the school day, and from 4 to 6:30 pm in the high school spring season. Parks are open from dawn to dusk."],
    ["What's changing", "The tennis center's stadium court is closed. It's being turned into 12 pickleball courts that should open in fall 2027."],
  ],
  "sources": [
    ["Tualatin Hills Park & Recreation District: outdoor tennis courts", LIST],
    ["Babette Horenstein Tennis Center", CENTER],
    ["Reservations, prices and rules", BOOK],
    ["Pickleball courts", PB],
    ["The new pickleball courts", HMT],
  ],
  "source_from": "the park district that runs these courts",
  "runs": "The park district",
  "source_note": "It covers Beaverton and the places next to it, so half of these 34 places are outside the city limits. Its page says there are 97 outdoor tennis courts, but its own list adds up to 90, and aerial photos from March 2026 match the list.",
  "sources_differ": [
    "97 courts in the district's text, 90 in its list; 15 courts at the center in its text, 14 now that the stadium court is closed",
    "PCC Rock Creek reservations: April to November on the court page (used here), April to October on the list, May to September on the 2024 map",
    "Time limit when busy: 60 minutes on the web pages (used here), 90 on the 2024 map",
    "Sunset Park: pickleball lines on two of four courts on its page and the pickleball page (used here), on four in the list",
    "Rock Creek Landing and Ridgewood View: two pickleball courts on one tennis court, per the pickleball page",
    "Vista Brook Park: 6410 SW Scholls Ferry Rd in the list, 6697 SW 88th Ave on the map and its page (used here)",
    "Mt. View Champions Park: 17500 SW Farmington Rd in the list, 5915 SW 170th Ave on the map and its page (used here)",
  ],
  "labels": [
    ["Bethany", 45.5565, -122.838],
    ["Cedar Mill", 45.5255, -122.802],
    ["Aloha", 45.4925, -122.872],
    ["Downtown", 45.4865, -122.805],
    ["Raleigh Hills", 45.4835, -122.7655],
    ["Murrayhill", 45.4455, -122.826],
  ],
  "parks": parks, "schools": [],
  "left_off": {
    "Cedar Hills Park": "Courts for pickleball, no tennis",
    "High school courts": "Nothing official found about public play",
    "HOA, apartment and club courts": "Private",
  },
}
tot = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks))
assert tot == (90, 34, 14), tot
(HERE / "or-beaverton.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print("or-beaverton.json", tot)
