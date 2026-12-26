"""Austin's own court facts -> _build/cities/tx-austin.json, which build_city_pages.py reads.
Parks, addresses and lights come from the city's facility points (arcgis.com item 27aa5e7c4be74a439078b3fef086296c, edited Dec 16, 2026), the pickleball
lines and the five MULTI parks from austintexas.gov/parks/pickleball, closures from austintexas.gov/parkclosures, prices and hours from each tennis center's own site.
All read Dec 26, 2026. Every count was checked by eye on aerial photos from Nov 5 and 8, 2025.
Run: python3 -I _build/cities/make_austin.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
RIPPNER, ATC, CASWELL, GREY = "https://rippnertennis.com/court-reservations/", "https://www.playatctennis.com/pages/scheduler/index.cfm", "https://www.caswelltennisatx.com/", "https://www.greyrockgolfandtennis.com/tennis/tennis-details"

# name, lat, lon, address, courts, lights on, pickleball lines on (the city's pickleball page)
HOOD = [("Bailey Park", 30.30221, -97.74751, "1101 W 33rd St", 2, 2, 0), ("Beverly S. Sheffield Northwest District Park", 30.35021, -97.74132, "7000 Ardath St", 4, 4, 2), ("Brentwood Park", 30.34111, -97.73185, "6807 Yates Ave", 2, 2, 1),
        ("Don Baylor Park", 30.28676, -97.76477, "2008 Enfield Rd", 2, 0, 1), ("Dottie Jordan Park", 30.31471, -97.67497, "2801 Loyola Ln", 2, 2, 0), ("Eastwoods Park", 30.29025, -97.7317, "3001 Harris Park Ave", 2, 2, 0),
        ("Forest North Park", 30.46831, -97.78389, "13320 Lyndhurst St", 3, 3, 0), ("Givens District Park", 30.27397, -97.69076, "3810 Oak Springs Dr", 1, 1, 0), ("Joslin Park", 30.22863, -97.79264, "2106 Cimarron Trl", 2, 2, 0),
        ("Little Stacy Park", 30.24779, -97.74313, "1401 Sunset Ln", 2, 2, 0), ("Metz Park", 30.25176, -97.71891, "2401 Canterbury St", 1, 1, 0), ("Oak View Park", 30.41837, -97.76994, "10902 Oak View Dr", 2, 0, 0),
        ("Patterson Park", 30.29728, -97.7105, "4200 Brookview Rd", 2, 2, 1), ("Ramsey Park", 30.31242, -97.74429, "4201 Rosedale Ave", 2, 2, 0), ("Riata Park", 30.4285, -97.74057, "12401 Riata Trace Pkwy", 2, 2, 0),
        ("Shipe Park", 30.30763, -97.72683, "4400 Avenue G", 2, 2, 0), ("South Austin Park", 30.24251, -97.76812, "1100 Cumberland Rd", 1, 1, 0), ("Springwoods Park", 30.45048, -97.78066, "9207 Anderson Mill Rd", 2, 0, 1)]
# "multi-purpose" courts, which the city keeps for tennis and pickleball only; its tennis map leaves them out
MULTI = [("Dick Nichols District Park", 30.21213, -97.86307, "8011 Beckett Rd", 2, 2), ("Little Zilker Park", 30.25154, -97.77499, "2016 Bluebonnet Ln", 2, 2), ("Mountain View Park", 30.42977, -97.79022, "8900 Westerkirk Dr", 2, 0),
         ("North Lake Creek Park", 30.48666, -97.79956, "9201 North Lake Creek Pkwy", 1, 0), ("Rosewood Park", 30.27089, -97.71399, "2300 Rosewood Ave", 1, 1)]
CENTER = [("Austin High Tennis Center", 30.2746, -97.76889, "1717 W Cesar Chavez St", 8, "Free when the school isn't using it, see above", None, None),
          ("Austin Tennis & Pickleball Center", 30.31298, -97.63842, "7800 Johnny Morris Rd, Walnut Creek Sports Park", 10, "Adults $5, or $6 from outside Austin", ATC, "512-928-8119"),
          ("Caswell Tennis Center", 30.2879, -97.7522, "2312 Shoal Creek Blvd", 8, "Call for the price", CASWELL, "512-478-6268"),
          ("Grey Rock Tennis Club", 30.1804, -97.91162, "7401 State Highway 45", 8, "Adults $8", GREY, "512-301-8685"),
          ("Pharr Tennis Center", 30.29709, -97.70933, "4201 Brookview Rd", 8, "Adults $5", RIPPNER, "512-477-7773"),
          ("South Austin Tennis Center", 30.24129, -97.76738, "1000 Cumberland Rd", 10, "Adults $5", RIPPNER, "512-442-1466")]
OFF = {"Kealing School Park": "three courts at a middle school; the city marks them as restricted and gives no public hours", "Perry Neighborhood Park": "two courts; the city marks them as restricted and doesn't say when the public can play",
       "Pan American Neighborhood Park": "only pickleball lines on the Nov 2025 photo", "Gus Garcia District Park": "a basketball court on the photo, no tennis court", "Balcones District Park, Hancock Recreation Center, Mary Moore Searight Metro Park": "one multi-purpose court each on the city's pickleball page; no tennis court found on the photo"}
out = []
for n, lat, lon, a, c, lit, p in HOOD:
    r = {"name": n, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": c}
    if p: r["pickleball"] = p
    if n == "Shipe Park": r["walkon"] = 0; r["note"] = "Closed for repairs since December 3, 2026"
    out.append(r)
for n, lat, lon, a, c, lit in MULTI:
    out.append({"name": n, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": lit, "reserve": 0, "walkon": c, "note": "Two pickleball courts next to it" if n == "Rosewood Park" else "Also lined for pickleball"})
for n, lat, lon, a, c, note, book, phone in CENTER:
    r = {"name": n, "lat": lat, "lon": lon, "address": a, "courts": c, "lit": c, "reserve": 0, "walkon": 0, "note": note}
    if book: r["book"] = book
    if phone: r["phone"] = phone
    out.append(r)
city = {"city": "Austin", "state": "TX", "checked": "2026-12-26", "parks_word": "city parks and tennis centers",
  "book": {"url": RIPPNER, "text": "Reserve at Pharr or South Austin", "more": [["Austin Tennis & Pickleball Center", ATC], ["Caswell", CASWELL], ["Grey Rock", GREY]]}, "price": "$5 a person", "indoor_miles": 18,
  "words": {"sub": "Neighborhood courts are first come, first served. Five tennis centers take reservations and charge by the person.", "lit_head": "Courts with lights", "day_head": "Courts with no lights listed",
            "indoor_head": "Indoor club nearby", "indoor": "The closest indoor courts we know of that non-members can book are in Buda, about 15 miles south of downtown."},
  "rules": [
    ["Neighborhood parks", "Walk on. If people are waiting, play for an hour, then give up the court. These courts can't be reserved."],
    ["Tennis centers", "Reserve with the center. At Pharr and South Austin, adults pay $5, seniors $4 and juniors $3 a person for up to an hour, and more for longer. At Austin Tennis & Pickleball Center it's also $5, $4 and $3, or $6 if you live outside the city. Grey Rock is $8, $6 and $5. Caswell doesn't post its price, so call."],
    ["How far ahead", "Two days at Austin Tennis & Pickleball Center, Caswell and Grey Rock."],
    ["Austin High", "Eight lighted courts the city shares with the school. They're free when the school isn't using them: weekdays 5:30 to 10 p.m. in the school year, and 7 a.m. to 10 p.m. every day in summer."],
    ["Closed now", "The two courts at Shipe Park have been closed for repairs since December 3, 2026. The city hasn't given a reopening date."]],
  "sources": [["Austin Parks and Recreation, tennis", "https://www.austintexas.gov/parks/tennis"], ["courts lined for pickleball", "https://www.austintexas.gov/parks/pickleball"], ["park closures", "https://www.austintexas.gov/parkclosures"],
              ["city map data", "https://www.arcgis.com/home/item.html?id=27aa5e7c4be74a439078b3fef086296c"], ["Pharr", "https://rippnertennis.com/pharr-tennis-center/"], ["South Austin", "https://rippnertennis.com/south-austin/"],
              ["Austin Tennis & Pickleball Center", "https://www.playatctennis.com/pages/index.cfm?siteid=25021"], ["Caswell", "https://www.caswelltennisatx.com/copy-of-policies"], ["Grey Rock", "https://www.greyrockgolfandtennis.com/tennis/rates"]],
  "source_from": "the city and its tennis centers",
  "labels": [["Downtown", 30.2672, -97.7431], ["Hyde Park", 30.3050, -97.7290], ["Mueller", 30.2985, -97.7050], ["Zilker", 30.2560, -97.7760], ["Oak Hill", 30.2350, -97.8650], ["North Austin", 30.3800, -97.7100], ["Anderson Mill", 30.4560, -97.8070], ["South Austin", 30.2050, -97.7900]],
  "parks": sorted(out, key=lambda r: r["name"]), "left_off": OFF,
  "sources_differ": ["The city's map data has one court fewer at Sheffield (two fewer), Brentwood, Don Baylor, Patterson, Shipe and Springwoods, where a court is lined for pickleball too, and at Dottie Jordan and Joslin; the photos show the counts used here"]}
(HERE / "tx-austin.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
t = (len(out), sum(r["courts"] for r in out), sum(r["walkon"] for r in out), sum(r["lit"] > 0 for r in out)); print(t); assert t == (29, 96, 42, 24)
