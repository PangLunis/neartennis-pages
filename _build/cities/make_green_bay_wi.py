"""Green Bay, Wisconsin public courts -> _build/cities/wi-greenbay.json, which build_city_pages.py reads.
Counts: the City of Green Bay's park pages (Facilities > each park, "Tennis Courts: N"), its Park, Recreation, and Open Space Plan 2025-2029, and our own count on aerial photos from May 2025. The plan says the city has 48 tennis courts on its own land; our 17 parks add up to exactly 48.
Lights and pickleball lines: the plan (lit: Astor 3, Beaumont 2, Edison 2, Eisenhower 2, Muir 2). Lines at Enos Colburn, Marquette and Red Smith come from the photos.
Two park pages give another count than the plan and the photos: Fisk (page 1, plan and photo 7) and Fort Howard (page 1, plan and photo 2). All pages read Dec 31, 2026. Satellite pictures from April to December 2026 show no court rebuilt or removed.
MacArthur Family Park is the plan's Beaver Dam Park. The city's pages print ZIP 54301 for many parks; ours are from the Census geocoder. Pins are ours (the middle of the courts).
Left out: Murphy Park (its two tennis courts became four pickleball courts in 2024), Danz Park (the old courts are going away), school courts.
Re-check: spring 2027 (worn courts; Edison's last two tennis courts may become pickleball courts; Farlin repair; MacArthur Family Park master plan; 2027 Parkee tennis dates).
Run: python3 -I _build/cities/make_green_bay_wi.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "https://www.greenbaywi.gov/"
F = C + "Facilities/Facility/Details/"
PLAN = C + "DocumentCenter/View/14603"
PICKLE, PARKEE, NOW = C + "869/Pickleball", C + "397/Parkee-Program", C + "1009/Current-Projects"
LIT, DAY = "Parks with lights", "Parks without lights"

# name, lat, lon, address, zip, courts, lit, courts that also have pickleball lines, city page, note
ROWS = {
LIT: [
  ("Astor Park", 44.49896, -88.00961, "1100 Porlier St", "54301", 3, 3, 1, "Astor-86", None),
  ("Beaumont Park", 44.50407, -88.05094, "1600 Sue Ln", "54304", 2, 2, 2, "Beaumont-103", None),
  ("Edison Park", 44.49179, -87.95012, "442 Alpine Dr", "54302", 2, 2, 2, "Edison-61", "Six more courts here are just for pickleball"),
  ("Eisenhower Park", 44.48789, -87.98343, "1762 Amy St", "54302", 2, 2, 0, "Eisenhower-74", "The surface looked worn in May 2025"),
  ("John Muir Park", 44.51242, -88.08009, "1761 Biemeret St", "54304", 2, 2, 1, "John-Muir-15", "The surface looked worn in May 2025"),
], DAY: [
  ("Baird Park", 44.51119, -87.93682, "2910 Humboldt Rd", "54311", 4, 0, 1, "Henry-S-Baird-98", None),
  ("Enos Colburn Park", 44.51469, -88.05952, "901 S Fisk St", "54304", 2, 0, 1, "Enos-Colburn-96", "The surface looked worn in May 2025"),
  ("Farlin Park", 44.51507, -87.98574, "1510 Harold St", "54302", 2, 0, 0, "Farlin-76", "The city's park plan calls for repairing or replacing these courts"),
  ("Fisk Park", 44.52338, -88.03283, "995 Dousman St", "54303", 7, 0, 0, "Hiram-C-Fisk-80", "Next to Green Bay West High School"),
  ("Fort Howard Park", 44.52913, -88.01883, "714 Augusta St", "54303", 2, 0, 0, "Fort-Howard-82", "The surface looked worn in May 2025"),
  ("Fritsch Park", 44.52805, -88.12160, "700 LaCount Rd", "54313", 2, 0, 1, "Ted-Fritsch-85", "The tennis lines were almost gone in May 2025"),
  ("Joannes Park", 44.50568, -87.99147, "215 S Baird St", "54301", 7, 0, 0, "Joannes-91", "Next to Green Bay East High School"),
  ("MacArthur Family Park", 44.51887, -88.08747, "1331 Hobart Dr", "54304", 2, 0, 0, "MacArthur-Family-Park-105", "Used to be called Beaver Dam Park"),
  ("Marquette Park", 44.51138, -88.04469, "1061 Hickory Hill Dr", "54304", 3, 0, 1, "Marquette-12", "The surface looked faded in May 2025"),
  ("Perkins Park", 44.53710, -88.05202, "600 N Fisk St", "54303", 2, 0, 0, "Perkins-165", None),
  ("Red Smith Park", 44.54683, -87.90698, "2820 Durham Rd", "54311", 2, 0, 2, "Red-Smith-167", None),
  ("Tank Park", 44.51088, -88.03483, "830 Fifth St", "54304", 2, 0, 0, "Tank-118", "The surface looked worn in May 2025"),
]}
OFF = {
  "Murphy Park": "Its two tennis courts became four pickleball courts in 2024",
  "Danz Park": "Old tennis courts; the city plans a small soccer pitch on them in 2027",
  "Green Bay Southwest High School": "7 courts, no official word that anyone can walk on",
  "Green Bay Preble High School": "7 courts, no official word that anyone can walk on",
  "Notre Dame de la Baie Academy": "8 courts, private school",
  "Oneida Golf & Country Club": "7 courts, members only",
  "Green Isle Park, Webster Park, Langlade Park and East Lawn Park": "Outside the city",
  "Pioneer Park": "7 courts in Ashwaubenon, outside the city",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, lit, lines, slug, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": lit, "lights": lit > 0, "reserve": 0, "walkon": 0, "url": F + slug}
        if lines: r["pickleball"] = lines
        if note: r["note"] = note
        parks.append(r)

city = {"city": "Green Bay", "state": "WI", "gov": "the City of Green Bay", "checked": "2026-12-31", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {a: "Green Bay" for a in ROWS},
  "words": {"title": "Public tennis courts in Green Bay, Wisconsin: map, lights and indoor",
    "desc": "{courts} public tennis courts at {parks} city parks in Green Bay, Wisconsin: which have lights, which share lines with pickleball, and where to play indoors. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in Green Bay, Wisconsin. Five parks have lights. The biggest groups are seven courts each at Fisk Park and Joannes Park.",
    "sub": "We found no city page for reserving a tennis court and no court fee, so plan to walk on when a court is free. City parks are open from 6 a.m. to 10 p.m.",
    "indoor_head": "Indoor tennis in and near Green Bay",
    "indoor": "Three places have indoor courts that people who aren't members can rent. Call ahead to reserve."},
  "indoor_pages": [["Wisconsin", "/indoor-tennis/wisconsin/"]],
  "book": {"url": PLAN, "text": "The city's park plan (PDF)", "more": [["Pickleball in city parks", PICKLE]]},
  "rules": [
    ["Walking on", "The city's pages don't show a way to reserve a tennis court or a price for one."],
    ["Hours", "Every one of these parks is open from 6 a.m. to 10 p.m."],
    ["Lights", "The city's park plan lists lighted tennis courts at Astor, Beaumont, Edison, Eisenhower and John Muir parks. It doesn't say when they go off."],
    ["Free lessons for kids", "In summer 2026 the city's free Parkee program (ages 6 to 18) had a tennis visit at ten of these parks: Astor, Beaumont, Enos Colburn, Farlin, Fisk, Fritsch, Joannes, John Muir, Marquette and Red Smith. The dates for 2027 aren't out yet."],
    ["Pickleball", "Twelve of the courts have pickleball lines too. Edison Park has six courts just for pickleball and Murphy Park has four, so try those first if you want pickleball."],
    ["Next to the high schools", "Fisk Park is beside West High and Joannes Park is beside East High. Both are city parks, but school teams may be using the courts in season."],
    ["No tennis here anymore", "Murphy Park's two tennis courts became four pickleball courts in 2024. The old courts at Danz Park are due to become a small soccer pitch in 2027."],
    ["What may change", "The city's plan says it may close some courts that need big repairs and build fewer, larger groups instead. Pickleball players have also asked for Edison Park's last two tennis courts."],
    ["School courts", "Southwest High and Preble High have seven courts each. We found no official word that anyone can walk on, so we left them out."],
    ["Just outside the city", "Pioneer Park in Ashwaubenon has seven courts and Green Isle Park in Allouez has four. They aren't in Green Bay, so they aren't counted here."]],
  "sources": [["park plan 2025-2029 (PDF)", PLAN], ["pickleball", PICKLE], ["Parkee program", PARKEE], ["current park projects", NOW]] + [[n, F + s] for n, s in (("Fisk Park", "Hiram-C-Fisk-80"), ("Joannes Park", "Joannes-91"))],
  "source_from": "the City of Green Bay",
  "source_note": "We also counted every court on aerial photos from May 2025. The city's plan says it has 48 tennis courts on its own land, and our count of the parks comes to the same number.",
  "sources_differ": [
    "Fisk Park: the city's park page says one tennis court; its plan and the aerial photo show seven.",
    "Fort Howard Park: the park page says one tennis court; the plan and the photo show two.",
    "MacArthur Family Park: called Beaver Dam Park in the city's plan, with the address 1402 Springdale Ln."],
  "labels": [["W Mason St", 44.5205, -88.1075], ["E Mason St", 44.4846, -87.9176], ["Shawano Ave", 44.5293, -88.0555], ["University Ave", 44.5240, -87.9454], ["Velp Ave", 44.5420, -88.0300]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (48, 17, 11, 12), got
(HERE / "wi-greenbay.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks")
