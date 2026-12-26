"""Seattle's own court data -> _build/cities/wa-seattle.json, which build_city_pages.py reads.
Three city sources: the court points (one per site, edited Dec 21, 2026), the court shapes (one per court, with lights and
how it's used) and the list on the reservation page. A fact goes in only when the city sources that carry it agree.
Run: python3 -I _build/cities/make_seattle.py"""
import collections, json, math, re
from pathlib import Path
HERE = Path(__file__).resolve().parent; SRC = HERE / "src"
pts = json.loads((SRC / "seattle-points.geojson").read_text())["features"]
rows = [f for f in json.loads((SRC / "seattle-courts.geojson").read_text())["features"] if f["properties"]["TENNIS"] == "Yes"]
table = json.loads((SRC / "seattle-table.json").read_text())

# Checked by hand on Dec 25, 2026 (aerial photos and each park's own page on seattle.gov)
OFF = {"South Park Playground": "rebuilt in 2025 with a basketball and street hockey court; no tennis court from the air"}
# never listed here: Lowman Beach Park (court removed in 2022), Cowen Park and Cleveland Playfield (in the web list, not in the court data, not seen from the air),
# Meridian Playground (tennis lines on a basketball court, bring your own net)
NAME = {"Green Lake Park (East)": "Green Lake Park, east side", "Green Lake Park (West)": "Green Lake Park, west side", "Woodland Park (Lower Courts)": "Woodland Park, lower courts",
        "Woodland Park (Upper Courts)": "Woodland Park, upper courts", "Pendleton Miller Playfield": "Miller Playfield", "Fred Hutchinson Playground": "Hutchinson Playground", "Warren G. Magnuson Park": "Magnuson Park"}
TABLE = {"Cal Anderson Park": "Bobby Morris at Cal Anderson", "Rogers Playground": "Rogers Playfield", "West Magnolia Playfield": "Magnolia Playfield", "Pendleton Miller Playfield": "Miller Playfield",
         "Fred Hutchinson Playground": "Hutchinson Playground"}
ADDRESS = {"Green Lake Park (West)": "Green Lake Trail, west shore",     # the city's own field reads "Tennis Court, Green Lake Trail"
           "Dearborn Park": "2919 S Brandon St", "Montlake Playfield": "1618 E Calhoun St"}     # the court data has 9219 and 6118; the parks' own pages have these
def mid(f):
    g = f["geometry"]
    if g["type"] == "Point": return g["coordinates"][:2]
    r = (g["coordinates"][0] if g["type"] == "Polygon" else g["coordinates"][0][0])[:-1]
    return [sum(p[0] for p in r) / len(r), sum(p[1] for p in r) / len(r)]
far = lambda p, q: math.hypot((p[1] - q[1]) * 111320, (p[0] - q[0]) * 111320 * math.cos(math.radians(47.6)))
near = collections.defaultdict(list); schools = collections.defaultdict(list)
for f in rows:
    p = min(pts, key=lambda x: far(mid(x), mid(f)))
    if f["properties"]["SITEOWNER"] == "SPS": schools[f["properties"]["LOCATIONNAME"]].append(f)
    elif far(mid(p), mid(f)) < 350: near[p["properties"]["NAME"]].append(f)

out, differ = [], []
def one(name, p, fs, tb):
    q = [f["properties"] for f in fs]; a = p["properties"]; n = a["NUMCOURTS"]
    assert n == len(q), name
    lit = sum(x["LIGHTS"] == "Yes" for x in q); assert (lit > 0) == (a["LIGHTS"] == "Yes"), name
    r = {"name": NAME.get(name, name), "lat": round(mid(p)[1], 5), "lon": round(mid(p)[0], 5), "address": ADDRESS.get(name, a["ADDRESS"].replace(" / ", " and ")), "courts": n, "lit": lit,
         "reserve": sum(x["RESERVATIONSTATUS"] == "Reservable" for x in q), "walkon": sum(x["RESERVATIONSTATUS"] == "Drop-In" for x in q), "pickleball": sum(x["PICKLEBALL"] == "Yes" for x in q)}
    if tb:
        bb = (a["BACKBOARD"] == "Yes", tb["back"] > 0)
        if all(bb): r["backboard"] = True
        elif any(bb): differ.append(f"{name}: backboard in only one city source")
        if tb["surface"] == ["Blacktop"]: r["surface"] = "Blacktop"
    return r
vol = [p for p in pts if p["properties"]["NAME"].startswith("Volunteer Park")]
for p in sorted(pts, key=lambda p: p["properties"]["NAME"]):
    name = p["properties"]["NAME"]
    if name in OFF or p in vol: continue
    base = re.sub(r" \(.*", "", name); tb = table.get(TABLE.get(name, base))
    if not tb: differ.append(f"{name}: not on the reservation page")
    elif not re.search(r"\(", name) and tb["courts"] != p["properties"]["NUMCOURTS"]: differ.append(f"{name}: page says {tb['courts']} courts, data says {p['properties']['NUMCOURTS']}")
    out.append(one(name, p, near[name], tb))
# the two pairs at Volunteer Park sit 50 m apart, so they're one stop
q = [f["properties"] for p in vol for f in near[p["properties"]["NAME"]]]; assert len(q) == 4
out.append({"name": "Volunteer Park", "lat": round(sum(mid(p)[1] for p in vol) / 2, 5), "lon": round(sum(mid(p)[0] for p in vol) / 2, 5), "address": "1247 15th Ave E", "courts": 4, "lit": 2, "backboard": True,
            "reserve": sum(x["RESERVATIONSTATUS"] == "Reservable" for x in q), "walkon": sum(x["RESERVATIONSTATUS"] == "Drop-In" for x in q), "pickleball": 0, "note": "The lower pair has the lights."})
sch = []
for n, fs in sorted(schools.items()):
    c = [mid(f) for f in fs]
    sch.append({"name": {"Ballard HS Tennis Court": "Ballard High School", "Ingraham HS Tennis Court": "Ingraham High School", "Chief Sealth HS Tennis Court": "Chief Sealth High School"}[n],
                "lat": round(sum(x[1] for x in c) / len(c), 5), "lon": round(sum(x[0] for x in c) / len(c), 5), "address": "", "courts": len(fs), "lit": sum(f["properties"]["LIGHTS"] == "Yes" for f in fs),
                "reserve": sum(f["properties"]["RESERVATIONSTATUS"] == "Reservable" for f in fs), "walkon": 0, "pickleball": 0})
pages = json.loads((SRC / "seattle-park-pages.json").read_text()) if (SRC / "seattle-park-pages.json").exists() else {}
for r in out:
    if r["name"] in pages: r["url"] = pages[r["name"]]
city = {"city": "Seattle", "state": "WA", "checked": "2026-12-25",
  "parks_word": "city parks",
  "book": {"url": "https://anc.apm.activecommunities.com/seattle/reservation/search?keyword=tennis%20court&resourceType=0&equipmentQty=0", "phone": "(206) 684-4764"},
  "price": "$16 an hour",
  "rules": [
    ["Walk on", "City rules keep at least one court open for walk-on play at every park, but not at Amy Yee Tennis Center. If people are waiting, play for an hour, or an hour and a half for doubles."],
    ["Reserve", "$16 an hour for adults, at least a day ahead. Book online with a city account, call Amy Yee Tennis Center, or go there in person."],
    ["On the day", "Bring proof that you paid. If it rains, contact Amy Yee within 48 hours for a refund."],
    ["Surface", "Concrete everywhere except Kinnear Park, which has blacktop. Pickleball is only allowed on courts with pickleball lines."]],
  "sources": [["Seattle Parks and Recreation, tennis court reservations", "https://www.seattle.gov/parks/reserve/tennis-courts"],
              ["court rules", "https://www.seattle.gov/documents/Departments/ParksAndRecreation/Reserve/Athletic%20Scheduling/Outdoor%20Tennis%20Court%20Use%20and%20Rules%20revised%201980%20_ADA.pdf"],
              ["City of Seattle court map data", "https://data-seattlecitygis.opendata.arcgis.com/"]],
  "labels": [["Ballard", 47.6705, -122.3870], ["Magnolia", 47.6490, -122.4030], ["Queen Anne", 47.6385, -122.3590], ["Downtown", 47.6080, -122.3350], ["U District", 47.6610, -122.3110], ["West Seattle", 47.5600, -122.3870], ["Lake City", 47.7190, -122.2960], ["Beacon Hill", 47.5650, -122.3080], ["Rainier Beach", 47.5180, -122.2690]],
  "parks": sorted(out, key=lambda r: r["name"]), "schools": sch, "left_off": OFF, "sources_differ": differ}
(HERE / "wa-seattle.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(out), "sites", sum(r["courts"] for r in out), "courts,", sum(r["lit"] for r in out), "lit at", sum(r["lit"] > 0 for r in out), "sites; schools", sum(r["courts"] for r in sch)); print("\n".join(differ))
