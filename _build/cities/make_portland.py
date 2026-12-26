"""Portland's own court facts -> _build/cities/or-portland.json, which build_city_pages.py reads.
Court counts come from the city's tennis page (portland.gov/parks/sports/tennis), addresses and light times from its park pages, fees from its 2026 and 2027 athletic permitting guidelines (same prices in both).
Pins are ours. All read Dec 26, 2026. Every court was checked by eye on aerial photos from March 22, 2026.
Lights are listed where the city's tennis page names them and its park page or court map agrees.
Run: python3 -I _build/cities/make_portland.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = "https://www.portland.gov/parks/"
UNSURE = "The city's tennis page lists lights here, but its park page doesn't"

# name, lat, lon, address, courts, courts with lights, note, city page
CITY = [("Alex Rovello Memorial Courts, Berkeley Park", 45.47270, -122.62304, "SE César E. Chávez Blvd and Bybee Blvd", 2, 2, None, "alex-rovello-memorial-courts"),
        ("Arbor Lodge Park", 45.57321, -122.69368, "N Bryant St and Delaware Ave", 2, 2, None, "arbor-lodge-park"),
        ("Argay Park", 45.55212, -122.51911, "NE 141st Ave and Failing St", 4, 4, None, "argay-park"),
        ("Brentwood Park", 45.47246, -122.60172, "SE 60th Ave and Duke St", 2, 0, UNSURE, "brentwood-park"),
        ("Brooklyn School Park", 45.49513, -122.64974, "SE 15th Ave and Bush St", 2, 2, None, "brooklyn-school-park"),
        ("Burlingame Park", 45.46789, -122.69064, "SW 12th Ave and Falcon St", 1, 0, None, "burlingame-park"),
        ("Clinton Park", 45.50180, -122.60518, "SE 55th Ave and Woodward St", 4, 0, UNSURE, "clinton-park"),
        ("Colonel Summers Park", 45.51616, -122.64676, "SE 17th Ave and Taylor St", 2, 2, None, "colonel-summers-park"),
        ("Columbia Park", 45.58029, -122.70955, "N Lombard St and Woolsey Ave", 2, 2, None, "columbia-park-and-annex"),
        ("Essex Park", 45.49414, -122.58433, "SE 79th Ave and Center St", 2, 2, None, "essex-park"),
        ("Fernhill Park", 45.56756, -122.62511, "NE 37th Ave and Ainsworth St", 2, 0, None, "fernhill-park"),
        ("Gabriel Park", 45.47379, -122.72118, "SW 45th Ave and Vermont St", 6, 6, "Separate pickleball courts in the same park", "gabriel-park"),
        ("Glenhaven Park", 45.54319, -122.58256, "NE 82nd Ave and Siskiyou St", 4, 0, None, "glenhaven-park"),
        ("Grant Park", 45.53991, -122.62940, "NE 33rd Ave and US Grant Pl", 6, 6, None, "grant-park"),
        ("Hamilton Park", 45.49189, -122.72110, "SW 45th Ave and Hamilton St", 2, 0, None, "hamilton-park"),
        ("Hillside Park", 45.52752, -122.70941, "653 NW Culpepper Ter", 1, 0, "Also has pickleball lines, and the city's pickleball page calls it pickleball only", "hillside-park"),
        ("Irving Park", 45.54616, -122.65793, "NE 7th Ave and Fremont St", 4, 4, "Lights go off at 10 p.m. from June to September and at 9:30 the rest of the year", "irving-park"),
        ("Kenilworth Park", 45.49088, -122.63230, "SE 34th Ave and Holgate Blvd", 2, 2, None, "kenilworth-park"),
        ("Lair Hill Park", 45.50208, -122.68055, "SW 2nd Ave and Woods St", 1, 1, "An older court. The lines looked faint from the air in March 2026", "lair-hill-park"),
        ("Laurelhurst Park", 45.51995, -122.62541, "SE César E. Chávez Blvd and Stark St", 2, 2, None, "laurelhurst-park"),
        ("Lents Park", 45.48566, -122.56988, "SE 92nd Ave and Holgate Blvd", 2, 2, None, "lents-park"),
        ("Mt. Scott Park", 45.48111, -122.58787, "SE 72nd Ave and Harold St", 2, 0, None, "mt-scott-park"),
        ("Mt. Tabor Park, west courts", 45.51290, -122.59930, "SE 60th Ave and Salmon St", 3, 3, None, "mt-tabor-park"),
        ("Mt. Tabor Park, east courts", 45.51490, -122.59030, "SE 69th Ave side of the park", 2, 0, None, "mt-tabor-park"),
        ("Parklane Park", 45.51353, -122.50430, "SE 155th Ave and Main St", 2, 0, None, "parklane-park"),
        ("Peninsula Park", 45.56940, -122.67271, "700 N Rosa Parks Way", 2, 2, "The city turns the lights off at 10 p.m. here", "peninsula-park"),
        ("Portland Heights Park", 45.50391, -122.70801, "SW Patton Rd and Old Orchard Rd", 2, 2, None, "portland-heights-park"),
        ("Rose City Park", 45.53866, -122.59846, "NE 62nd Ave and Tillamook St", 2, 2, None, "rose-city-park"),
        ("Sellwood Park", 45.46640, -122.66010, "SE 7th Ave and Miller St", 2, 0, "By the pool. The two lighted courts the city lists here are now laid out for pickleball", "sellwood-park"),
        ("Wallace Park", 45.53367, -122.70641, "NW 25th Ave and Raleigh St", 2, 0, UNSURE, "wallace-park"),
        ("Washington Park", 45.51958, -122.70650, "400 SW Kingston Ave", 6, 6, "Free and first come, first served, next to the Rose Garden. No pickleball. Parking nearby is paid", "https://www.explorewashingtonpark.org/tennis-courts"),
        ("Westmoreland Park", 45.47383, -122.64079, "SE McLoughlin Blvd and Bybee Blvd", 2, 2, None, "westmoreland-park"),
        ("Willamette Park", 45.47416, -122.67035, "S Macadam Ave and Nebraska St", 4, 4, None, "willamette-park"),
        ("Woodstock Park", 45.48301, -122.61119, "SE 47th Ave and Steele St", 2, 0, None, "woodstock-park")]
OFF = {"Northgate Park": "on the city's list with two lighted courts; the March 2026 photo shows a slab with no nets and hardly any lines", "Portland Tennis Center": "four outdoor courts, closed with the rest of the center since September 1, 2026",
       "Alberta Park": "one old court, not on the city's tennis page", "Creston Park": "dug up for construction", "Glenwood Park": "a slab with no lines", "Jackson Middle School": "a school", "Sellwood Park, second pad": "now laid out for pickleball"}
out = []
for n, lat, lon, a, c, lit, note, url in CITY:
    r = {"name": n, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": 0}
    if note: r["note"] = note
    r["url"] = url if url.startswith("http") else P + url
    out.append(r)
city = {"city": "Portland", "state": "OR", "checked": "2026-12-26", "parks_word": "city parks",
  "book": {"url": P + "sports/tennis", "text": "Portland Parks tennis page", "phone": "503-823-2525", "more": [["Court permits", P + "athletic-field-rental"]]},
  "words": {"title": "Public tennis courts in Portland, Oregon: map, lights, rules", "desc": "{courts} outdoor tennis courts at {parks} city parks in Portland, OR: where they are, which have lights, how long you can play and what it costs to hold a court. Checked {date}.",
            "lead": "{courts} public outdoor courts at {parks} city parks. LIT of those parks have lights.", "sub": "Open every day, just walk on. If others are waiting, play for one hour. To hold a court for a set time you need a city permit.", "lit_head": "Courts with lights", "day_head": "Courts with no lights listed"},
  "rules": [
    ["Court rules", "One hour when others are waiting. Wear non-marking shoes and bring no more than six balls onto a court. The city doesn't allow pickleball on its tennis courts."],
    ["Holding a court", "Call 503-823-2525, extension 3, for a simple permit. It covers two hours during the week and two hours on one weekend day, up to two weeks ahead. Adults pay $48.50 per park plus $11.25 an hour. Youth pay $12.25 plus $4.50 an hour. The city's fee guide adds 30% for people who live outside Portland. The 2027 prices are the same."],
    ["Lights", "Irving Park's lights go off at 10 p.m. from June to September and at 9:30 p.m. the rest of the year. Peninsula Park's go off at 10 p.m. We found no posted times for the other parks."],
    ["Portland Tennis Center", "Closed for repairs since September 1, 2026. The city expected the work to take 16 to 20 weeks. It has eight indoor courts and four outdoor ones, which we'll add here when it reopens."],
    ["Left off this list", "Northgate Park is on the city's list with two courts. In the air photo from March 2026 we saw no nets there and hardly any lines."]],
  "sources": [["the city's tennis page", P + "sports/tennis"], ["2026 permit guidelines", P + "documents/2026-athletic-permitting-guidelines-1/download"], ["2027 permit guidelines", P + "documents/2027-athletic-permitting-guidelines-2/download"],
              ["Portland Tennis Center", P + "portland-tennis-center"], ["Washington Park tennis courts", "https://www.explorewashingtonpark.org/tennis-courts"]],
  "source_from": "the city and Washington Park", "source_note": "We checked every court on air photos from March 2026.",
  "labels": [["Downtown", 45.5170, -122.6790], ["St. Johns", 45.5960, -122.7560], ["North Portland", 45.5880, -122.6800], ["Northeast", 45.5520, -122.6050], ["East Portland", 45.5320, -122.5300], ["Southeast", 45.5060, -122.6300], ["Southwest", 45.4570, -122.7100]],
  "parks": sorted(out, key=lambda r: r["name"]), "left_off": OFF,
  "sources_differ": ["Brentwood, Clinton and Wallace: the city's tennis page says lights, its park pages and court map don't", "Hillside: a tennis court on the tennis page and the park page, 'pickleball only' on the pickleball page; the photo shows a tennis court with pickleball lines",
                     "Sellwood: the tennis page lists two more lighted courts shared with pickleball; the photo shows only pickleball courts on that pad"]}
lit = len({r["name"].split(",")[0] for r in out if r["lit"]}); city["words"]["lead"] = city["words"]["lead"].replace("LIT", str(lit))
(HERE / "or-portland.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
t = (len({r["name"].split(",")[0] for r in out}), sum(r["courts"] for r in out), lit); print(len(out), t); assert t == (33, 88, 21)
