"""Fairfax County, Virginia public courts -> _build/cities/va-fairfax-county.json, which build_city_pages.py reads. One page for the county's own parks, like Arlington's.
Source of every row: the Fairfax County Park Authority's own park list (the map layer behind its "Find A Court" page), read Dec 31, 2026. It already shows the changes the county announced in October 2025.
Every place was checked by eye on aerial photos from February and March 2025. All counts match except Chandon: the list says 1 court, the photo shows 2. Pins are ours.
Lights: as the county's list says. Mastenbrook-Greenway Downs has only a practice court, so it has no row.
Jefferson District: closed Aug 24, 2026 to rebuild all 8 courts. Satellite pictures: bare concrete in late October, painted again by Dec 7-18. No reopening notice found in the county's news or the December board papers.
Re-check: Jefferson District's reopening; the court rental price; Virginia Hills and Fort Hunt, which were badly patched.
Run: python3 -I _build/cities/make_fairfax_county_va.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
FX = "https://www.fairfaxcounty.gov/parks/"
COURTS, PERMITS = FX + "rules/athletic-courts", FX + "permits"
FORM = FX + "sites/parks/files/Assets/documents/administrative/court-use-application.pdf"
REGS = FX + "sites/parks/files/assets/documents/administrative/app7regs.pdf"
NEWS, JEFF, WAKE = FX + "news/2026/improved-tennis-courts-coming-jefferson-district-park", FX + "golf/jefferson/park", FX + "reccenter/audrey-moore/facilities"
MAP = "https://fairfaxcountygis.maps.arcgis.com/apps/webappviewer/index.html?id=2589c7c81a04437b81d83f8b078e9271"

# name, lat, lon, address, town, courts, lights, shared with pickleball (all / some), practice courts, parking, page
ROWS = {
  "McLean and Falls Church area": [
    ("Jefferson District Park", 38.876934, -77.216914, "7900 Route 29", "Falls Church", 8, True, None, 2, "lot", "https://www.fairfaxcounty.gov/parks/golf/jefferson/park"),
    ("McLean Central Park", 38.941238, -77.185113, "1468 Dolley Madison Blvd", "McLean", 3, True, "some", 2, "lot", None),
    ("Linway Terrace Park", 38.924873, -77.154012, "6246 Linway Ter", "McLean", 2, True, "all", 2, "lot", None),
    ("Westgate Park", 38.920521, -77.208618, "7508 Magarity Rd", "Falls Church", 2, True, "all", 0, "none", None),
    ("Lewinsville Park", 38.926657, -77.189669, "1659 Chain Bridge Rd", "McLean", 5, False, "some", 2, "lot", None),
    ("Justice Park", 38.855318, -77.149941, "3312 Peace Valley Ln", "Falls Church", 4, False, None, 0, "street", None),
    ("Roundtree Park", 38.853594, -77.192453, "3320 Annandale Rd", "Falls Church", 3, False, "some", 0, "lot", None),
    ("Idylwood Park", 38.890588, -77.214533, "7715 Virginia Ln", "Falls Church", 2, False, None, 2, "lot", None),
    ("Lillian Carey Park", 38.842825, -77.137381, "6000 Summers Ln", "Falls Church", 2, False, "all", 0, "none", None),
    ("Olney Park", 38.915419, -77.193415, "1840 Olney Rd", "Falls Church", 2, False, None, 2, "lot", None),
    ("Pine Spring Park", 38.872763, -77.208531, "7600 Willow Ln", "Falls Church", 2, False, None, 2, "none", None),
    ("Woodburn School Site", 38.852303, -77.212082, "3401 Hemlock Dr", "Falls Church", 2, False, None, 0, "none", None),
    ("Spring Lane Park", 38.854288, -77.125994, "3400 Carlyn Hill Dr", "Falls Church", 1, False, "all", 0, "street", None),
  ],
  "Vienna, Reston and Herndon": [
    ("Nottoway Park", 38.885663, -77.273144, "9537 Courthouse Rd", "Vienna", 6, True, None, 2, "lot", "https://www.fairfaxcounty.gov/parks/nottoway-park"),
    ("Cunningham Park", 38.892185, -77.25168, "1001 Park St SE", "Vienna", 2, True, "all", 0, "street", None),
    ("Stratton Woods Park", 38.942941, -77.386151, "2431 Fox Mill Rd", "Reston", 2, True, "all", 0, "lot", None),
    ("Wolf Trails Park", 38.927808, -77.267919, "9328 Old Courthouse Rd", "Vienna", 2, True, None, 2, "lot", None),
    ("Stuart Road Park", 38.97969, -77.362551, "12001 Lake Newport Rd", "Reston", 1, True, "all", 0, "lot", None),
    ("Bruin Park", 38.962347, -77.388158, "415 Van Buren St", "Herndon", 2, False, None, 0, "lot", None),
    ("Chandon Park", 38.95998, -77.398619, "900 Palmer Dr", "Herndon", 2, False, None, 0, "lot", None),
    ("Dunn Loring Park", 38.888088, -77.228379, "2540 Gallows Rd", "Vienna", 2, False, None, 1, "lot", None),
    ("Great Falls Nike Park", 38.99247, -77.32676, "1149 Utterback Store Rd", "Great Falls", 2, False, None, 2, "none", None),
    ("Kemper Park", 38.908234, -77.298861, "10206 Garrett St", "Vienna", 2, False, None, 0, "street", None),
    ("Navy Vale Park", 38.896936, -77.379492, "12504 Bennett Rd", "Herndon", 2, False, None, 0, "lot", None),
  ],
  "Annandale": [
    ("Wakefield Park", 38.819129, -77.224008, "8100 Braddock Rd", "Annandale", 10, True, None, 3, "lot", "https://www.fairfaxcounty.gov/parks/reccenter/audrey-moore"),
    ("Mason District Park", 38.833181, -77.176372, "6621 Columbia Pike", "Annandale", 6, True, None, 0, "lot", "https://www.fairfaxcounty.gov/parks/mason-district"),
    ("Annandale Park", 38.838299, -77.211915, "4030 Hummer Rd", "Annandale", 2, True, "all", 0, "lot", None),
    ("Backlick Park", 38.825465, -77.194023, "4516 Backlick Rd", "Annandale", 2, True, None, 2, "lot", None),
    ("Camelot School Site", 38.849106, -77.224728, "8100 Guinevere Dr", "Annandale", 2, True, None, 0, "none", None),
    ("Eakin Community Park", 38.852693, -77.239996, "8515 Tobin Rd", "Annandale", 2, False, None, 0, "lot", None),
    ("Kendale Woods Park", 38.841451, -77.194305, "3813A Kendale Rd", "Annandale", 2, False, None, 0, "street", None),
  ],
  "Fairfax, Burke and Centreville": [
    ("Chalet Woods Park", 38.851239, -77.463893, "14912 Cranoke St", "Centreville", 3, True, None, 0, "street", None),
    ("Rolling Valley West Park", 38.773958, -77.267304, "6512 Sydenstricker Rd", "Burke", 3, True, "some", 2, "lot", None),
    ("Greenbriar Park", 38.864752, -77.403258, "4601 Stringfellow Rd", "Chantilly", 2, True, None, 0, "lot", None),
    ("Rutherford Park", 38.821191, -77.264839, "4710 Guinea Rd", "Fairfax", 3, False, None, 0, "lot", None),
    ("Burke Station Park", 38.785805, -77.256949, "6013 Kerrwood St", "Burke", 2, False, None, 0, "street", None),
    ("Country Club View Park", 38.819759, -77.312883, "10609 Henrico St", "Fairfax", 2, False, None, 0, "lot", None),
    ("Eakin Park, Mantua section", 38.853024, -77.252749, "8928 Glenbrook Rd", "Fairfax", 2, False, None, 0, "lot", None),
    ("Fair Ridge Park", 38.86991, -77.37187, "12300 Meadow Field Dr", "Fairfax", 2, False, None, 0, "lot", None),
    ("Middleridge Park", 38.807722, -77.322499, "5425A Governor Yeardley Dr", "Fairfax", 2, False, None, 0, "lot", None),
    ("Popes Head Park", 38.815471, -77.35448, "5600 Quiet Brook Rd", "Fairfax", 2, False, None, 1, "lot", None),
    ("Royal Lake Park", 38.804581, -77.28936, "5344 Gainsborough Dr", "Fairfax", 2, False, None, 0, "lot", None),
    ("Carney Park", 38.852958, -77.34586, "11551 Random Hills Rd", "Fairfax", 1, False, None, 0, "lot", None),
  ],
  "Springfield and Lorton": [
    ("Hidden Pond Park", 38.772406, -77.240483, "8511 Greeley Blvd", "Springfield", 3, True, None, 0, "lot", "https://www.fairfaxcounty.gov/parks/hidden-pond"),
    ("Kings Park", 38.807418, -77.247723, "8717 Trafalgar Ct", "Springfield", 2, True, None, 0, "lot", None),
    ("South Run District Park", 38.748057, -77.273748, "7550 Reservation Dr", "Springfield", 2, True, "all", 0, "lot", "https://www.fairfaxcounty.gov/parks/reccenter/south-run"),
    ("Levelle W. Dupell Park", 38.735501, -77.179335, "6812 Newington Rd", "Lorton", 1, True, "all", 0, "lot", None),
    ("Hooes Road Park", 38.763394, -77.192814, "7233 Hooes Rd", "Springfield", 4, False, "some", 2, "lot", None),
    ("Pohick Estates Park", 38.713412, -77.200036, None, "Lorton", 3, False, None, 0, "lot", None),
    ("Deerlick Park", 38.811037, -77.181945, "6821 Braddock Rd", "Springfield", 2, False, None, 0, "lot", None),
    ("Lewis High Park", 38.782904, -77.168543, "6501 Deepford St", "Springfield", 2, False, None, 0, "street", None),
    ("Loisdale Park", 38.755959, -77.181058, "7419 Loisdale Rd", "Springfield", 2, False, None, 2, "street", None),
    ("Lower Potomac Park", 38.698617, -77.21217, "9515 Richmond Hwy", "Lorton", 2, False, None, 0, "none", None),
    ("Mason Neck West Park", 38.675715, -77.227121, "10418 Old Colchester Rd", "Lorton", 2, False, None, 0, "lot", None),
    ("Newington Heights Park", 38.724784, -77.240718, "8420 Monacan Rd", "Lorton", 2, False, "all", 0, "lot", None),
    ("Rollingwood Park", 38.749448, -77.214263, "7511 Chancellor Way", "Springfield", 2, False, None, 0, "street", None),
    ("Springvale Park", 38.776865, -77.189943, "6508 Spring Rd", "Springfield", 2, False, None, 0, "lot", None),
    ("West Springfield Park", 38.768106, -77.220785, "6805 Caneel Ct", "Springfield", 2, False, None, 0, "lot", None),
    ("Springfield Forest Park", 38.773454, -77.162441, "6400 Kalmia St", "Springfield", 1, False, None, 0, "street", None),
  ],
  "Alexandria area": [
    ("Carl Sandburg School Site", 38.729942, -77.060371, "8428 Fort Hunt Rd", "Alexandria", 6, True, None, 0, "none", None),
    ("Franconia Rec Center", 38.774267, -77.108302, "6601 Telegraph Rd", "Franconia", 3, True, None, 4, "lot", "https://www.fairfaxcounty.gov/parks/reccenter/franconia"),
    ("Stratford Landing Park", 38.727379, -77.070623, "2301 Stirrup Ln", "Alexandria", 2, True, None, 2, "street", None),
    ("Burgundy Park", 38.801486, -77.093439, "5516 Norton Rd", "Alexandria", 2, False, "all", 0, "street", None),
    ("Collingwood Park", 38.734909, -77.051338, "8200 West Boulevard Dr", "Alexandria", 2, False, "all", 1, "lot", None),
    ("Dowden Terrace Park", 38.840764, -77.126999, "5616 Bradley Blvd", "Alexandria", 2, False, None, 0, "lot", None),
    ("Fort Hunt Park", 38.718658, -77.067519, "8822 Linton Ln", "Alexandria", 2, False, "all", 0, "none", None),
    ("George Washington Rec Center", 38.728947, -77.094916, "8426 Old Mount Vernon Rd", "Alexandria", 2, False, "all", 0, "lot", "https://www.fairfaxcounty.gov/parks/reccenter/george-washington"),
    ("Martin Luther King Jr. Park", 38.736831, -77.083908, "8115 Fordson Rd", "Alexandria", 2, False, "all", 0, "lot", None),
    ("Mount Vernon Manor Park", 38.722893, -77.114513, "8600 McNair Dr", "Alexandria", 2, False, None, 0, "street", None),
    ("Muddy Hole Farm Park", 38.742458, -77.113283, "7941 Kidd St", "Alexandria", 2, False, None, 0, "lot", None),
    ("Pole Road Park", 38.724233, -77.132633, "5701 Pole Rd", "Alexandria", 2, False, None, 0, "none", None),
    ("Stoneybrooke Park", 38.770345, -77.098182, "3900 Stoneybrooke Dr", "Alexandria", 2, False, None, 0, "lot", None),
    ("Virginia Hills School Site", 38.773285, -77.102982, "6520 Diana Ln", "Alexandria", 2, False, None, 0, "lot", None),
    ("Walt Whitman School Site (Stephen Foster)", 38.741624, -77.073157, "2500 Parkers Ln", "Alexandria", 2, False, "all", 2, "none", None),
    ("Woodlawn Park", 38.730194, -77.115606, "4800 Manor Dr", "Alexandria", 2, False, None, 0, "lot", None),
    ("Woodley Hills Park", 38.721183, -77.096098, "8710 Old Mount Vernon Rd", "Alexandria", 2, False, None, 2, "lot", None),
    ("Wilton Woods School Site", 38.790214, -77.096457, "3701 Franconia Rd", "Alexandria", 1, False, None, 0, "street", None),
  ],
}

PARKING = {"lot": "Parking at the park", "street": "Street parking", "none": "The county lists no parking"}
NOTE = {
  "Jefferson District Park": "Closed in August 2026 so the county could rebuild all eight courts. They looked finished in December, but we found no notice that they're open. Check before you go",
  "Chandon Park": "The county's list says one court. We counted two on an aerial photo from 2025",
  "Virginia Hills School Site": "The courts were covered in patches on 2025 photos, and the lines were hard to see",
  "Fort Hunt Park": "Lots of patched cracks on 2025 photos",
  "Pole Road Park": "Faded lines on 2025 photos",
  "Rollingwood Park": "Faint lines on 2025 photos",
  "Pohick Estates Park": "The county's list gives no street address",
}
OFF = {
  "John Mastenbrook-Greenway Downs Park": "Only a practice court. Named in the rules",
  "Herndon, Vienna, Fairfax City, Falls Church": "Separate governments with their own parks. Named in the rules",
  "Reston Association, clubs, condos and apartments": "Not county courts",
  "Public schools not on the county park list": "No page found that says when anyone can walk on",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, town, courts, lights, shared, practice, parking, url in rows:
        bits = [{"all": "Shared with pickleball", "some": "Some courts are shared with pickleball"}.get(shared), f"{practice} practice court{'s' if practice > 1 else ''}" if practice else None,
                "Only outside school hours" if "School Site" in name else None, PARKING[parking], NOTE.get(name)]
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "town": town, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0, "note": ". ".join(b for b in bits if b)}
        if not address: r["address"] = town; del r["town"]
        if lights: r["lights"] = True
        if url: r["url"] = url
        parks.append(r)

city = {"city": "Fairfax County", "state": "VA", "gov": "Fairfax County", "runs": "The county", "checked": "2026-12-31", "parks_word": "places", "indoor_inside": True,
  "groups": list(ROWS), "locality": {a: "Fairfax County" for a in ROWS},
  "words": {"title": "Public tennis courts in Fairfax County, Virginia: map and lights",
    "desc": "{courts} free public tennis courts at {parks} places in Fairfax County, Virginia, from McLean and Reston to Springfield and Mount Vernon. Which have lights, and the rules. Checked {date}.",
    "lead": "{courts} free public courts at {parks} places run by Fairfax County, Virginia. 24 of the places have lights.",
    "sub": "You don't need a reservation. Courts are first come, first served unless someone has rented one.",
    "indoor_head": "Indoor tennis in the county", "indoor": "Bready Park is run by the Town of Herndon, and anyone can book a court there. At Burke you can play only in a member's group."},
  "book": {"url": COURTS, "text": "Read the county's court rules", "phone": "703-324-8516", "more": [["Court permits", PERMITS], ["County court map", MAP]]},
  "rules": [
    ["Getting a court", "Walk on. County courts are free and first come, first served when nobody has rented them."],
    ["When people are waiting", "Play one game, then give up the court. If two or more people are waiting, you can't hold a court or use it to practice by yourself."],
    ["Hours", "County parks open half an hour before sunrise and close half an hour after sunset. You can stay later to use a court with lights. The closing time is posted at the court."],
    ["Lights", "The lights stay on until 11 p.m. at Jefferson District Park, and they go off at or near 11 at Wakefield Park. We couldn't find a time for the other places."],
    ["Jefferson District Park", "The county closed all eight courts on August 24, 2026 to replace them with new concrete ones, and expected that to take about 10 weeks. Satellite pictures from December show them painted again. We couldn't find a notice that they're open, so check before you drive over."],
    ["Renting a court", "It costs $15 an hour for each court, and you have to rent at least three hours in total. Apply at least 7 business days ahead. Anyone who rented the court goes first. For questions, call the permits office at 703-324-8516."],
    ["Lessons", "You can't teach on a county court without a permit. Renting one for paid lessons costs $20 an hour for each court."],
    ["School grounds", "Camelot, Carl Sandburg, Virginia Hills, Walt Whitman, Wilton Woods and Woodburn are on school grounds. The county says you can play there only outside school hours."],
    ["Pickleball", "Where a tennis court also has pickleball lines, we say so in its row. Wakefield has eight courts only for pickleball, George Washington has six, Greenbriar has five, and Franconia and Lewinsville have four each. Those aren't in our count."],
    ["Practice courts", "Some places also have practice courts. They aren't in our count. John Mastenbrook-Greenway Downs Park, at 2858 Woodlawn Avenue in Falls Church, has a practice court but no full court."],
    ["On the court", "No pets, and no sports the court wasn't made for."],
    ["Not in our count", "This page covers the county's own courts. Herndon, Vienna, Fairfax City and Falls Church have their own parks. Courts that belong to the Reston Association, clubs, condos and apartments aren't here either."]],
  "sources": [["Athletic court rules", COURTS], ["county court map", MAP], ["court rental form (PDF)", FORM], ["park regulations (PDF)", REGS], ["Jefferson District project", NEWS], ["Jefferson District Park", JEFF], ["Wakefield Park courts", WAKE]],
  "source_from": "the Fairfax County Park Authority",
  "source_note": "Court counts, lights and parking come from the county's own park list. We checked every place on aerial photos from February and March 2025.",
  "labels": [["McLean", 38.9440, -77.2130], ["Reston", 38.9560, -77.3420], ["Vienna", 38.9040, -77.2640], ["Annandale", 38.8290, -77.2010], ["Centreville", 38.8400, -77.4290], ["Burke", 38.7930, -77.2720], ["Springfield", 38.7890, -77.1870], ["Mount Vernon", 38.7120, -77.0900], ["Lorton", 38.7000, -77.2420]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(1 for r in parks if r["lit"]))
assert got == (189, 77, 77, 24), got
(HERE / "va-fairfax-county.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "places")
