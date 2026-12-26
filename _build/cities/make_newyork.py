"""New York City's own court data -> _build/cities/ny-new-york.json, which build_city_pages.py reads.
Two city sources: the court list on nycgovparks.org (src/newyork-list.json, 78 rows, read Dec 26, 2026) and the court map
(src/newyork-courts.json, one point per court, NYC Open Data, updated July 23, 2026). They disagree in places, and the map still
calls some courts active that are gone, so every difference was looked at from the air (LOOKED, ADDED and OFF below).
Lights are stated only where the map says so. A court without that mark isn't proof of no lights, so the page never says it.
Run: python3 -I _build/cities/make_newyork.py"""
import collections, json, math, re
from pathlib import Path
HERE = Path(__file__).resolve().parent; SRC = HERE / "src"; PARKS = "https://www.nycgovparks.org"
rows = json.loads((SRC / "newyork-list.json").read_text()); courts = [c for c in json.loads((SRC / "newyork-courts.json").read_text())["courts"] if c[3] == "Active"]
far = lambda a, b: math.hypot((a[0] - b[0]) * 111195, (a[1] - b[1]) * 111195 * math.cos(math.radians(40.7)))
groups = []     # courts of one property within 150 m of each other
for c in courts:
    hit = [g for g in groups if g[0][0] == c[0] and any(far(c[1:3], x[1:3]) < 150 for x in g)]
    if hit:
        hit[0].append(c)
        for h in hit[1:]: hit[0].extend(h); groups.remove(h)
    else: groups.append([c])
mid = lambda g: (sum(x[1] for x in g) / len(g), sum(x[2] for x in g) / len(g))

# name on our page: (names in the city list, map property, which group by its rough latitude or None, extras)
W = lambda text: {"winter": text}
SITES = [
 ("Alley Pond Park, Commonpoint center", ["Commonpoint Queens Tennis and Athletic Center at Alley Pond"], "Q001A", None, {"reserve": 4, "page": "/parks/alley-pond-park", **W("11 courts indoors October to April")}),
 ("Cunningham Park", ["Cunningham Tennis Center"], "Q021", None, W("10 courts under bubbles mid-October to late April")),
 ("Astoria Heights Playground", ["Astoria Heights Playground"], "Q014", None, {}), ("Astoria Park", ["Astoria Park"], "Q004", None, {}),
 ("Baisley Pond Park, north courts", ["Baisley Park"], "Q005", 40.6808, {}), ("Baisley Pond Park, south courts", ["Baisley South"], "Q005", 40.6696, {}),
 ("Broad Channel Park", ["Broad Channel Park"], "Q460", None, {}), ("Brookville Park", ["Brookville Park"], "Q008", None, {}),
 ("Detective Keith L. Williams Park", ["Det. Keith L. Williams Park"], "Q121", None, {}), ("Helen Marshall Playground", ["East Elmhurst (PS 127)"], "Q373", None, {}),
 ("Flushing Fields", ["Flushing Fields Memorial"], "Q086", None, {}), ("Flushing Meadows Corona Park", ["Flushing Meadows Corona Park"], "Q099", None, {}),
 ("Flushing Meadows Corona Park, World's Fair Playground", ["World's Fair Playground"], "Q084A", None, {}), ("Forest Park", ["Forest Park"], "Q015", None, {}),
 ("Highland Park", ["Highland Park- Lower Playground"], "B047", None, {"note": "10 full-size courts and 8 small ones for kids"}), ("Juniper Valley Park", ["Juniper Valley Park"], "Q102", None, {}),
 ("Kissena Park", ["Kissena Park", "Kissena Park"], "Q024", None, {"surface": "8 clay, 4 hard"}), ("Frank Principe Park", ["Maurice Park"], "Q131", None, {}),
 ("Bayswater Park", ["Michaelis Bayswater Park"], "Q007", None, {}), ("Police Officer Edward Byrne Park", ["Police Officer Edward Byrne Park"], "Q092", None, {}),
 ("Rockaway Community Park", ["Rockaway Community Park"], "Q371", None, {}), ("Roy Wilkins Park", ["Roy Wilkins Park"], "Q448", None, {}), ("Springfield Park", ["Springfield Park"], "Q107", None, {}),
 ("Archie Spigner Park", ["St. Albans Park"], "Q051", None, {}), ("Rochdale Park", ["Victor Hanson Community Center (Rochdale Park)"], "Q413", None, {}),
 ("Bensonhurst Park", ["Bensonhurst Park"], "B007", None, W("All 7 under a bubble mid-October to late April")),
 ("McCarren Park", ["McCarren Tennis Center"], "B058", None, {"reserve": 2, **W("All 7 under a bubble mid-October to late April")}),
 ("Prospect Park Tennis Center", ["Prospect Park Tennis Center"], "B068", None, {"surface": "9 clay, 2 hard", **W("All 11 under bubbles late October to early May")}),
 ("Cooper Park", ["Cooper Park Tennis Courts"], "B025", None, {}), ("Decatur Playground", ["Decatur Playground"], "B215", None, {}), ("Friends Field", ["Friends Field"], "B372", None, {}),
 ("Fort Greene Park", ["Ft. Greene Park"], "B032", None, {}), ("John J. Carty Park", ["J.J. Carty"], "B210W", None, {"note": "Some are small courts for kids"}), ("Jackie Robinson Park Playground", ["Jackie Robinson"], "B294", None, {}),
 ("McGuire Fields", ["Joseph T. McGuire Park"], "B166D", None, {}), ("Kaiser Park", ["Kaiser Playground"], "B129", None, {}), ("Kelly Park Playground", ["Kelly Playground"], "B051", None, {}),
 ("Leif Ericson Park", ["Leif Ericson Park"], None, (40.6319, -74.0137), {}), ("Lincoln Terrace Park", ["Lincoln Terrace Park"], "B054", None, {}), ("Linden Park", ["Linden Playground"], "B214", None, {}),
 ("Dyker Beach Park", ["Lucille Ferrier Tennis Courts (Dyker Beach Park)"], "B028", None, {}), ("Manhattan Beach Park", ["Manhattan Beach"], "B251", None, {}),
 ("Marine Park", ["Marine Park"], "B057", None, {"note": "12 full-size courts, the rest small ones for kids"}), ("McDonald Playground", ["McDonald Avenue Playground"], "B244", None, {}), ("McKinley Park", ["McKinley Park"], "B060", None, {}),
 ("Van Voorhees Playground", ["One Van Voorhees Park"], "B050", None, {}), ("Shore Road Park", ["Shore Road Playground"], "B082", None, {}), ("South Oxford Park", ["South Oxford Park"], "B407", None, {}),
 ("Crotona Park, Cary Leeds Center", ["Cary Leeds Tennis Center at Crotona Park"], "X010", None, W("10 courts under bubbles mid-October to late April, 10 stay outdoors")),
 ("Mill Pond Park, Stadium Tennis Center", ["Stadium Tennis Center at Mill Pond Park"], "X344", None, {"reserve": 3, **W("12 courts under bubbles mid-October to late April, 4 stay outdoors")}),
 ("Haffen Park", ["Haffen Park"], "X196", None, {}),
 ("Pelham Bay Park, Orchard Beach", ["Orchard Beach"], "X039", 40.8696, {"courts": 3}), ("Pelham Bay Park, Middletown Road", ["Pelham Bay Park"], "X039", 40.8498, {}),
 ("Seton Park", ["Seton Park"], "X201", None, {}), ("St. James Park", ["St. James Park"], "X044", None, {}), ("St. Mary's Park", ["St. Mary's Park"], "X045", 40.8125, {}),
 ("Van Cortlandt Park, by the lake", ["Van Cortlandt Park|Stadium"], "X092", 40.8909, {"courts": 6}), ("Van Cortlandt Park, Woodlawn", ["Van Cortlandt Park|Woodlawn"], "X092", 40.8958, {"courts": 6}),
 ("Williamsbridge Oval", ["Williamsbridge Oval"], "X104", None, {}),
 ("Queensboro Oval, Sutton East", ["Sutton Tennis at Queensboro Oval"], None, (40.7594, -73.9602), {"reserve": 2, "surface": "Clay", "note": "Open to city permits April 14 to September 14", **W("Under bubbles from mid-September to mid-April")}),
 ("Central Park", ["Central Park", "Central Park"], "M010", None, {"reserve": 6, "surface": "26 clay, 4 hard"}), ("Fort Washington Park", ["Fort Washington Park"], "M028", None, {}),
 ("Frederick Johnson Playground", ["Frederick Johnson Playground"], "M159", None, {"page": "/parks/M159"}), ("Howard Bennett Playground", ["Howard Bennett Playground"], "M217", None, {"note": "2 full-size courts and 4 small ones for kids"}),
 ("Inwood Hill Park", ["Inwood Hill Park"], "M042", None, {}), ("Pier 42", ["Pier 42"], None, (40.70998, -73.98301), {}),
 ("Riverside Park, 119th Street", ["Riverside Park|119th"], "M071", 40.812, {"reserve": 2}), ("Riverside Park, 96th Street", ["Riverside Park|96th"], "M071", 40.7968, {"reserve": 2, "surface": "Clay"}),
 ("Randall's Island Park, Sportime", ["Sportime at Randall's Island"], "M104", None, {"reserve": 4, "surface": "Hard and clay", "note": "Half the courts open to city permits, Friday before Memorial Day to Labor Day. Register with Sportime first", "winter": "20 courts indoors"}),
 ("Washington Market Park", ["Washington Market Park"], "M308", None, {}),
 ("Walker Park", ["Charles Kasper Tennis Courts"], "R015", None, {}), ("Fairview Park", ["Fairview Park"], "R153", None, {}), ("Greenbelt Recreation Center", ["Greenbelt Recreation Center"], "R129", None, {}), ("Wolfe's Pond Park", ["Wolfe's Pond Park"], "R031", None, {}),
]
# On the city's map but not on its list; real courts from the air, Dec 26, 2026
ADDED = [("Crocheron Park", "Q012", "Queens", 8, "33rd to 35th Aves at the Cross Island Pkwy", "/parks/crocheron-park", {}), ("Silver Lake Park", "R022", "Staten Island", 4, "927 Victory Blvd", "/parks/silver-lake-park", {}),
 ("Sperandeo Brothers Playground", "B163", "Brooklyn", 3, "343 Cleveland St", "/parks/sperandeo-brothers-playground", {}), ("Marcy Playground", "B217", "Brooklyn", 1, "753 Myrtle Ave", "/parks/marcy-playground", {}),
 ("Tilden Playground", "B234", "Brooklyn", 1, "4802 Tilden Ave", "/parks/tilden-playground", {}), ("Stars & Stripes Playground", "X193", "Bronx", 2, "3800 Baychester Ave", "/parks/stars-and-stripes-playground", {}),
 ("Kissena Corridor Park, Ella Fitzgerald Playground", "Q300A", "Queens", 1, "", "/parks/kissena-corridor-park", {}), ("John Jay Park", "M045", "Manhattan", 1, "76-01 FDR Drive", "/parks/john-jay-park-and-pool", {})]
OFF = {"Louis Pasteur Park": "on the list and the map with 2 courts; from the air there are only handball walls and a ball field",
 "Governor Smith Playground": "on the list with 3 courts, not on the map; from the air there are only handball and paddleball walls",
 "Van Cortlandt Park, stadium": "the list says 10 at the stadium; from the air there is no tennis court there. The 6 counted are north of it, by the parade ground",
 **{k: "on the map only; tennis lines painted on a play yard" for k in ("De Hostos Playground", "Russell Sage Playground", "Rory Staunton Field", "Dutch Kills Playground", "Clintonville Playground", "Spirit Playground", "Fountain of Youth Playground", "Robert E. Venable Park", "Playground One Twenty Five")},
 **{k: "on the map only; no tennis court from the air" for k in ("Winthrop Playground", "St. Catherine's Park", "Wald Playground", "Oakland Gardens", "Midland Field", "Moore Playground", "Peter's Field", "Paul Raimonda Playground", "Ericsson Playground", "Riverside Park South", "Colden Playground")},
 "East River Park": "on the map only; the park is a building site"}
LIT = {"Highland Park", "Lincoln Terrace Park", "Crotona Park, Cary Leeds Center", "Randall's Island Park, Sportime", "Haffen Park"}     # the map marks every court there, or all but one
WHERE = {"Alley Pond Park, Commonpoint center": "79-20 Winchester Blvd, Queens Village", "Cunningham Park": "196-00 Union Turnpike, Fresh Meadows", "Bensonhurst Park": "9000 Bay Parkway", "Flushing Meadows Corona Park": "", "Rockaway Community Park": "Almeda Ave, Beach 51st to Beach 56th St",
 "Van Cortlandt Park, by the lake": "Off Broadway near W 242nd St", "Van Cortlandt Park, Woodlawn": "W 233rd St and Jerome Ave", "Mill Pond Park, Stadium Tennis Center": "Gateway Center Blvd and E 150th St", "Randall's Island Park, Sportime": "1 Randall's Island Greenway",
 "McCarren Park": "N 13th St between Berry St and Bedford Ave", "Pier 42": "East River Greenway at Gouverneur St", "Frank Principe Park": "Maurice Ave and the LIE service road", "Queensboro Oval, Sutton East": "York Ave, E 59th to E 60th St", "Fairview Park": "Bricktown Way, near the parking lot",
 "Broad Channel Park": "Cross Bay Blvd, E 16th to E 18th Rd", "Police Officer Edward Byrne Park": "N Conduit Ave, 134th to 135th St", "Prospect Park Tennis Center": "Parkside Ave at the Parade Ground", "Fort Washington Park": "Hudson River at 170th St", "Central Park": "93rd St near West Drive",
 "Dyker Beach Park": "Cropsey Ave, Bay 8th St and Poly Place", "South Oxford Park": "Cumberland St, Atlantic Commons to Atlantic Ave", "Helen Marshall Playground": "25th Ave, 98th to 100th St", "Riverside Park, 96th Street": "Riverside Drive and W 96th St", "Riverside Park, 119th Street": "Riverside Drive and W 119th St",
 "Crotona Park, Cary Leeds Center": "E 173rd St and Crotona Ave", "Decatur Playground": "Decatur St, Marcus Garvey Blvd to Lewis Ave", "Astoria Heights Playground": "30th Rd, 45th to 46th St", "Pelham Bay Park, Orchard Beach": "1 Orchard Beach Rd", "Greenbelt Recreation Center": "501 Brielle Ave"}
def tidy(s):
    s = s.replace("&", "and").replace(", off of", " off").replace(" bet. ", ", between ")
    for a, b in (("Aves.", "Aves"), ("Ave.", "Ave"), ("St.", "St"), ("Blvd.", "Blvd"), ("Pkwy.", "Pkwy"), ("Rd.", "Rd"), ("Rds.", "Rds"), ("W. ", "W "), ("E. ", "E "), ("E.14th", "E 14th"), ("N. ", "N "), ("Avenue", "Ave"), ("Street", "St"), ("52 Ave", "52nd Ave"), ("119 Ave", "119th Ave"), ("147 Ave", "147th Ave"), ("95 St", "95th St"), ("136 St", "136th St"), ("145 St", "145th St"), ("193d", "193rd"), ("Malcolm X.", "Malcolm X"), ("Ave W and Bergen", "Ave W and Bergen Ave"), ("E 151 and E 153 Sts", "E 151st and E 153rd Sts"), ("Parkway Extension", "Pkwy Extension")): s = s.replace(a, b)
    return s.strip()

out, differ, used = [], ["Lights: the map marks 2 of 19 courts at Cunningham Park and 1 of 6 at Brookville Park, not said on the page"], set()
for name, keys, prop, pick, extra in SITES:
    mine = []
    for k in dict.fromkeys(keys):
        n, _, part = k.partition("|"); hit = [r for r in rows if r["name"] == n and part in r["where"]]; assert len(hit) == keys.count(k), (name, len(hit)); mine += hit
    used |= {id(r) for r in mine}; listed = sum(r["courts"] for r in mine); g = None
    if prop:
        gs = [g for g in groups if g[0][0] == prop]; g = min(gs, key=lambda g: abs(mid(g)[0] - pick)) if pick else gs[0]; assert pick or len(gs) == 1, (name, len(gs))
        if pick: assert abs(mid(g)[0] - pick) < 0.001, name
        lat, lon = mid(g)
    else: lat, lon = pick
    n = extra.get("courts", listed)
    if name == "Rockaway Community Park": n = 4     # list 3, map 4, 4 from the air
    if g and len(g) != listed or n != listed: differ.append(f"{name}: list {listed}, map {len(g) if g else 'none'}, on the page {n}")
    r = {"name": name, "area": mine[0]["borough"], "lat": round(lat, 5), "lon": round(lon, 5), "address": WHERE.get(name, tidy(mine[0]["where"])), "courts": n, "lit": 0}
    if name in LIT: r["lights"] = True
    for k in ("reserve", "surface", "note", "winter"):
        if extra.get(k): r[k] = extra[k]
    if ("winter" in r or "reserve" in r) and mine[0]["phone"]: r["phone"] = mine[0]["phone"]
    page = extra.get("page") or mine[0]["page"]
    if page: r["url"] = PARKS + page
    out.append(r)
left = [r["name"] for r in rows if id(r) not in used]; assert sorted(left) == ["Governor Smith Playground", "Louis Pasteur Park"], left
for name, prop, area, n, where, page, extra in ADDED:
    g, = [g for g in groups if g[0][0] == prop]; lat, lon = mid(g)
    if len(g) != n: differ.append(f"{name}: list none, map {len(g)}, on the page {n}")
    out.append({"name": name, "area": area, "lat": round(lat, 5), "lon": round(lon, 5), "address": where, "courts": n, "lit": 0, "url": PARKS + page, **extra})
city = {"city": "New York City", "state": "NY", "gov": "the City of New York", "locality": {"Manhattan": "New York"}, "indoor_inside": True,
  "zip_area": {"100": "Manhattan", "101": "Manhattan", "102": "Manhattan", "103": "Staten Island", "104": "Bronx", "112": "Brooklyn", "110": "Queens", "111": "Queens", "113": "Queens", "114": "Queens", "116": "Queens"}, "checked": "2026-12-26", "parks_word": "city parks",
  "groups": ["Manhattan", "Brooklyn", "Queens", "Bronx", "Staten Island"],
  "words": {"title": "NYC public tennis courts: map, permits, winter bubbles",
    "desc": "{courts} public tennis courts at {parks} city parks in all five boroughs: what a permit costs, where you can reserve, and which courts are covered in winter. Checked {date}.",
    "lead": "{courts} public courts at {parks} city parks, in all five boroughs.", "sub": "You need a city permit from April to late November: $15 for one visit, or $100 for the season.",
    "indoor_head": "Indoor clubs in the city", "indoor": "Clubs where non-members can rent a court or join a class. Some are the winter bubbles listed above."},
  "book": {"url": "https://www.nycgovparks.org/permits/tennis-permits", "text": "Get a permit", "more": [["Reserve a court", "https://www.nycgovparks.org/tennisreservation"]]},
  "rules": [
    ["Permit", "Outdoor courts need a city tennis permit from the first Saturday in April to the Sunday before Thanksgiving. A season costs $100 for adults, $20 from age 62 and $10 under 18."],
    ["One visit", "A single-play permit is $15 for an hour of singles or two hours of doubles, in any borough. Online orders come by mail and can take three weeks, so for the same day buy it in person, at a permit office or at the Central Park, Prospect Park, Alley Pond or Randall's Island courts."],
    ["Walk on", "Courts nobody is using are open for walk-on play. Many parks have a same-day sign-up sheet. Most courts run from 8 AM to dusk, and Central Park opens at 7 AM."],
    ["Reserve", "$15 an hour per court at the parks marked “to reserve” below, up to 7 days ahead but not for the same day. Everyone who plays still needs a permit. Central Park has its own rules."],
    ["Winter", "Nine tennis centers cover courts from about October to April and rent them by the hour. You don't need a city permit to play indoors. Phone numbers and the prices we found are below."],
    ["Surface", "Hard courts, unless the list says clay. Wear smooth-soled tennis shoes and use no more than six balls."]],
  "sources": [["NYC Parks tennis courts", "https://www.nycgovparks.org/facilities/tennis"], ["tennis permits", "https://www.nycgovparks.org/permits/tennis-permits"], ["online reservations", "https://www.nycgovparks.org/tennisreservation"],
              ["court rules", "https://codelibrary.amlegal.com/codes/newyorkcity/latest/NYCrules/0-0-0-87913"], ["NYC Open Data, Athletic Facilities, updated July 23, 2026", "https://data.cityofnewyork.us/d/qnem-b8re"]],
  "source_note": "Where the city's list and its map disagree, we counted the courts on aerial photos.",
  "labels": [["Manhattan", 40.7480, -73.9870], ["Brooklyn", 40.6400, -73.9480], ["Queens", 40.7120, -73.8200], ["Bronx", 40.8600, -73.8650], ["Staten Island", 40.5800, -74.1550]],
  "parks": sorted(out, key=lambda r: r["name"]), "schools": [], "left_off": OFF, "sources_differ": differ}
(HERE / "ny-new-york.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(out), "sites", sum(r["courts"] for r in out), "courts", dict(collections.Counter(r["area"] for r in out)), "winter", sum("winter" in r for r in out), "reserve", sum("reserve" in r for r in out)); print("\n".join(differ))
print("\n".join(f'{r["area"][:6]} | {r["name"]} | {r["address"]} | {r["courts"]} | {r.get("url","-")}' for r in city["parks"]))
