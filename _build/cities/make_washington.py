"""Washington, DC's own court data -> _build/cities/dc-washington.json, which build_city_pages.py reads.
City sources (Recreation Facilities, Open Data DC, CC BY 4.0, read Dec 26, 2026): recreation centers with phone and status
(src/washington-centers.json) and parks with a number of tennis courts (src/washington-parks.json). The Park Service's own pages
cover Montrose Park, Francis Field and East Potomac. The city's numbers are often old, so every court was counted from the air on
the newest dated photo (2025), and every difference is listed in sources_differ.
Lights are stated only where the poles can be seen in the photos. No mark isn't proof of no lights, so the page never says it.
A center's phone is shown only when the city lists the center as open.
Run: python3 -I _build/cities/make_washington.py"""
import collections, json
from pathlib import Path
HERE = Path(__file__).resolve().parent; SRC = HERE / "src"; DPR = "https://dpr.dc.gov/page/"
centers = {r["name"]: r for r in json.loads((SRC / "washington-centers.json").read_text())}
parks = {r["name"]: r["courts"] for r in json.loads((SRC / "washington-parks.json").read_text())}
NPS = "https://www.nps.gov/rocr/tennis-in-rock-creek-park.htm"
WORK = "Court work planned from fall 2026 to spring 2027, check before you go"; WORN = "The surface looked worn in 2025"
L = {"lights": True}; N = lambda text: {"note": text}

# name on our page, latitude, longitude, courts from the air, where, the city's center, the city's park, extras
NW = [
 ("Banneker Community Center", 38.922432, -77.023768, 8, "2500 Georgia Ave NW", "Banneker Community Center", "Banneker", L),
 ("Bruce Monroe Community Park", 38.928298, -77.024171, 1, "Irving St and Georgia Ave NW", None, "Bruce Monroe Community Park", N(WORN)),
 ("Chevy Chase Recreation Center", 38.964322, -77.080698, 2, "5500 41st St NW", "Chevy Chase Recreation Center", "Chevy Chase Recreation Center", {}),
 ("Forest Hills Playground", 38.950051, -77.065553, 2, "32nd and Chesapeake St NW", None, "Forest Hills Playground", {}),
 ("Fort Reno Park", 38.951048, -77.079419, 3, "41st and Chesapeake St NW", None, None, N(WORK)),
 ("Fort Stevens Recreation Center", 38.970584, -77.030184, 4, "1327 Van Buren St NW", "Fort Stevens Recreation Center", "Fort Stevens", L),
 ("Francis Field", 38.90782, -77.050456, 4, "25th and N St NW", None, "Francis", {"url": NPS, **N("First come, first served. " + WORN)}),
 ("Hardy Recreation Center", 38.909513, -77.085397, 2, "4500 Q St NW", "Hardy Recreation Center", "Hardy", {}),
 ("Hearst Recreation Center", 38.938516, -77.071614, 2, "3950 37th St NW", "Hearst Recreation Center", "Hearst", {"pickleball": 1}),
 ("Kennedy Recreation Center", 38.909187, -77.02101, 1, "1401 7th St NW", "Kennedy Recreation Center", "Kennedy", {**L, **N(WORK)}),
 ("Lafayette-Pointer Recreation Center", 38.968352, -77.066667, 4, "5900 33rd St NW", "Lafayette-Pointer Recreation Center", "Lafayette", {}),
 ("Marie Reed Community Center", 38.918448, -77.041367, 2, "2200 Champlain St NW", "Marie Reed Community Center", "Marie Reed", L),
 ("Montrose Park", 38.913314, -77.06161, 3, "R St NW", None, None, {"url": NPS, **N("First come, first served. The Park Service says 4 courts, the newest air photo shows 3")}),
 ("Newark Street Park", 38.934643, -77.076202, 3, "39th and Newark St NW", None, "Newark Community Gardens", {"pickleball": 1}),
 ("Palisades Community Center", 38.926071, -77.105381, 3, "5200 Sherier Pl NW", "Palisades Community Center", "Palisades", {"pickleball": 3, "url": DPR + "palisades-community-center"}),
 ("Powell Playground", 38.930608, -77.035939, 2, "16th and Lamont St NW", None, "16th Street Playground", {}),
 ("Raymond Recreation Center", 38.936614, -77.025947, 1, "3725 10th St NW", "Raymond Recreation Center", "Raymond", {}),
 ("Rose Park", 38.908303, -77.055296, 3, "2609 Dumbarton St NW", "Rose Park Recreation Center", "Rose Park", N("Separate pickleball courts")),
 ("Takoma Community Center", 38.969637, -77.016825, 5, "300 Van Buren St NW", "Takoma Community Center", "Takoma Community Center", {**L, **N("Separate pickleball courts")}),
 ("Turtle Park (Friendship Recreation Center)", 38.9429, -77.088656, 2, "4500 Van Ness St NW", "Friendship Recreation Center", "Friendship", {"pickleball": 1}),
 ("Volta Park", 38.910522, -77.067045, 2, "1555 34th St NW", "Volta Park Recreation Center", "Volta Park Recreation Center", {}),
]
NE = [
 ("Arboretum Community Center", 38.914157, -76.971387, 2, "2412 Rand Pl NE", "Arboretum Community Center", "Arboretum", {"pickleball": 1}),
 ("Brentwood Hamilton Park", 38.90834, -76.995284, 1, "600 Neal Pl NE", None, "Brentwood Park (Patterson Tract)", {}),
 ("Dakota Park", 38.921984, -76.961496, 1, "2350 South Dakota Ave NE", None, "Dakota Park", {}),
 ("Deanwood Community Center", 38.907402, -76.931989, 1, "1350 49th St NE", "Deanwood Community Center", "Deanwood", {**L, **N(WORN)}),
 ("Dwight A. Moseley Recreation Complex", 38.935373, -76.976651, 5, "1800 Perry St NE", None, "Dwight A. Moseley", {}),
 ("Edgewood Recreation Center", 38.925276, -77.002283, 2, "301 Franklin St NE", "Edgewood Recreation Center", "Edgewood", {**L, "pickleball": 1, "url": DPR + "edgewood-recreation-center-01"}),
 ("Fort Lincoln Park", 38.924614, -76.958744, 8, "3201 Fort Lincoln Dr NE", "Theodore Hagans Cultural Center", "Theodore Hagans", {**L, **N("Closed for a new surface that was due by fall 2026, check before you go")}),
 ("Harry Thomas Recreation Center", 38.913957, -77.006745, 1, "1743 Lincoln Rd NE", "Harry Thomas Recreation Center", "Harry Thomas", N(WORK)),
 ("Kelly Miller Park", 38.893003, -76.931128, 3, "49th and Brooks St NE", None, "Kelly Miller Park", {}),
 ("Kenilworth Park", 38.907007, -76.945316, 4, "Anacostia Ave NE", None, None, N(WORN)),
 ("Langdon Park", 38.926897, -76.977436, 4, "2901 20th St NE", "Langdon Park Community Center", "Langdon Park", {**L, **N("Pickleball lines on at least one court")}),
 ("River Terrace Park", 38.896202, -76.960295, 2, "By the Anacostia Riverwalk Trail NE", None, None, {**L, **N(WORN)}),
 ("Sherwood Recreation Center", 38.898592, -76.993489, 1, "640 10th St NE", "Sherwood Recreation Center", "Sherwood", L),
 ("Turkey Thicket Recreation Center", 38.938727, -76.992008, 6, "1100 Michigan Ave NE", "Turkey Thicket Recreation Center", None, {**L, "url": DPR + "turkey-thicket-recreation-center", **N("4 separate pickleball courts, and pickleball lines on tennis courts")}),
]
SE = [
 ("Anacostia Recreation Center", 38.87321, -76.981433, 9, "1800 Anacostia Dr SE", "Anacostia Recreation Center", "Anacostia Recreation Center", L),
 ("Benning Park (Woody Ward Community Center)", 38.880037, -76.929246, 1, "5100 Southern Ave SE", "Woody Ward Community Center", "Woody Yard", L),
 ("Benning Stoddert Recreation Center", 38.888025, -76.948452, 9, "100 Stoddert Pl SE", "Benning Stoddert Recreation Center", None, {}),
 ("Congress Heights Recreation Center", 38.842217, -76.997401, 1, "611 Alabama Ave SE", "Congress Heights Recreation Center", "Congress Heights", {**L, **N("The center is being rebuilt until spring 2027, call the city first")}),
 ("Fort Davis Recreation Center", 38.87008, -76.94503, 1, "1400 41st St SE", "Fort Davis Recreation Center", "Fort Davis", L),
 ("Fort Dupont Park", 38.883364, -76.954444, 4, "Ely Pl SE", None, None, N(WORN)),
 ("Fort Stanton Recreation Center", 38.857881, -76.979825, 1, "1812 Erie St SE", "Fort Stanton Recreation Center", "Fort Stanton", L),
 ("Garfield Park", 38.88125, -77.002733, 2, "F St and Virginia Ave SE", None, "Garfield Park", L),
 ("Hillcrest Recreation Center", 38.860645, -76.962731, 4, "3100 Denver St SE", "Hillcrest Recreation Center", None, {"pickleball": 1}),
 ("Randle Highlands Playground", 38.870366, -76.9638, 2, "3000 R St SE", None, "Randle Highlands", {**L, **N(WORN)}),
 ("Southeast Tennis and Learning Center", 38.838224, -76.995523, 7, "701 Mississippi Ave SE", "Southeast Tennis & Learning Center", None, {**L, **N("6 more courts indoors. Separate pickleball courts")}),
]
SW = [
 ("Bald Eagle Recreation Center", 38.817516, -77.010171, 2, "100 Joliet St SW", "Bald Eagle Recreation Center", "Bald Eagle Hill", L),
 ("East Potomac Tennis Center", 38.878602, -77.031105, 19, "1090 Ohio Dr SW", None, None, {**L, "surface": "10 clay, 9 hard", "phone": "(202) 554-5962", "url": "https://www.nps.gov/places/000/east-potomac-park-tennis-courts.htm", **N("Courts are rented by the hour. More courts indoors")}),
 ("Jefferson Field", 38.880807, -77.023527, 1, "7th and G St SW", None, "Jefferson Field", N("Separate pickleball courts")),
 ("King-Greenleaf Recreation Center", 38.875574, -77.012395, 1, "201 N St SW", "King-Greenleaf Recreation Center", "King-Greenleaf", {**L, "url": DPR + "king-greenleaf-recreation-center", **N("Separate pickleball courts")}),
 ("Randall Recreation Center", 38.880346, -77.009688, 3, "820 South Capitol St SW", "Randall Recreation Center", "Randall", L),
]
AREAS = {"Northwest": NW, "Northeast": NE, "Southeast": SE, "Southwest": SW}
SCHOOL = "a school's courts, and no page says when the public may play"
OFF = {**{k: SCHOOL for k in ("Roosevelt High School", "Hardy Middle School", "Benjamin Banneker High School", "Ron Brown High School", "H.D. Woodson High School", "Eastern High School", "Turner Elementary School", "Payne Elementary School")},
 "Fletcher-Johnson": "a closed school", "Rock Creek Park Tennis Center": "25 courts between two operators; the Park Service hasn't posted hours or fees yet (Dec 2, 2026)",
 "Mitchell Park": "the city says 1 court; from the air it has volleyball lines", **{k: "the city's park list gives it a tennis court; none seen from the air" for k in ("Rosedale", "Barry Farm", "Emery Heights", "Fort Greble", "Oxon Run Park", "K C Lewis", "Evans Park")}}
out, differ = [], []
for area, sites in AREAS.items():
    for name, lat, lon, n, where, center, city_park, extra in sites:
        r = {"name": name, "area": area, "lat": round(lat, 5), "lon": round(lon, 5), "address": where, "courts": n, "lit": 0}
        if center and centers[center]["status"] == "Open": r["phone"] = centers[center]["phone"]
        r.update(extra); out.append(r); listed = parks[city_park] if city_park else None
        if listed not in (None, n): differ.append(f"{name}: the city's park list says {listed}, on the page {n}")
differ.append("Montrose Park: the Park Service says 4, on the page 3 (photos of April 2022 and 2025)")
city = {"city": "Washington, DC", "state": "DC", "path": "/tennis-courts/washington-dc/", "gov": "the District of Columbia, the National Park Service", "source_from": "the city and the National Park Service",
  "locality": {a: "Washington" for a in AREAS}, "indoor_inside": True, "indoor_links": [["Maryland", "/indoor-tennis/maryland/"], ["Virginia", "/indoor-tennis/virginia/"]], "checked": "2026-12-26", "parks_word": "parks", "groups": list(AREAS),
  "words": {"title": "Public tennis courts in Washington, DC: map, lights, fees",
    "desc": "{courts} public tennis courts at {parks} parks and recreation centers in Washington, DC: which have lights or pickleball lines, how to reserve and what it costs. Checked {date}.",
    "lead": "{courts} public courts at {parks} parks and recreation centers, in all four parts of the city.", "sub": "Reserve a city court for $25 an hour if you live in DC, or $38 if you don't.",
    "indoor_head": "Indoor tennis centers in the city", "indoor": "Places where non-members can rent a court or join a class."},
  "book": {"url": "https://dcwashingtonweb.myvscloud.com/webtrac/web/search.html?module=FR&class=Tennis+Court", "text": "Reserve a court", "phone": "(202) 673-7647", "more": [["City court rules", "https://dpr.dc.gov/tennisrules"]]},
  "rules": [
    ["Reserve", "City courts can be reserved online. Adults pay $25 an hour with a DC address and $38 without one. For youth it's $5 or $8."],
    ["Time limit", "When players are waiting at a city court, play one hour of singles or an hour and a half of doubles. Anyone with a permit for the court goes first."],
    ["On the court", "City courts allow four players at most and no ball machines. Children under 15 need an adult with them."],
    ["Rock Creek Park", "Montrose Park and Francis Field belong to the National Park Service. They're first come, first served and open in daylight only. Play for an hour at most when others are waiting."],
    ["Tennis centers", "East Potomac rents outdoor and indoor courts to anyone, all year. The Rock Creek Park Tennis Center isn't in our count: it's changing hands, and its hours and fees aren't posted yet."],
    ["Pickleball", "On city courts, only where pickleball lines are painted. Those courts are first come, first served."]],
  "sources": [["DC Parks and Recreation tennis rules", "https://dpr.dc.gov/tennisrules"], ["fees", "https://dpr.dc.gov/page/fee-schedule"], ["pickleball", "https://dpr.dc.gov/node/1633916"], ["court work", "https://dgs.dc.gov/page/basketball-and-tennis-court-improvements"],
              ["Rock Creek Park tennis", NPS], ["East Potomac tennis", "https://www.nps.gov/places/000/east-potomac-park-tennis-courts.htm"],
              ["Open Data DC, Recreation Facilities (CC BY 4.0)", "https://www.arcgis.com/home/item.html?id=7122c1c815314588abe5c1864da8a355"]],
  "source_note": "The city's numbers are sometimes old, so we counted the courts on aerial photos. Lights are marked where we could see the poles.",
  "labels": [["Northwest", 38.9455, -77.0480], ["Northeast", 38.9130, -76.9850], ["Southeast", 38.8640, -76.9900], ["Southwest", 38.8300, -77.0200]],
  "parks": sorted(out, key=lambda r: r["name"]), "schools": [], "left_off": OFF, "sources_differ": differ}
assert (len(out), sum(r["courts"] for r in out)) == (51, 167)
(HERE / "dc-washington.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(out), "sites", sum(r["courts"] for r in out), "courts", {a: (sum(r["area"] == a for r in out), sum(r["courts"] for r in out if r["area"] == a)) for a in AREAS}, "lights", sum("lights" in r for r in out)); print("\n".join(differ))
