# /// script
# requires-python = ">=3.11"
# dependencies = ["shapely>=2"]
# ///
"""Builds /tennis-courts/<state>/<city>/ from _build/cities/<st>-<city>.json (the city's own court facts, with sources and the
date we checked), the land outline next to it and data/club_facts.json for the indoor clubs nearby.
Without "groups" a page sorts its parks by lights. With "groups" (boroughs) it sorts them by each park's "area", and "words" holds its own text.
Run: uv run _build/build_city_pages.py, then uv run _build/build_club_pages.py for the sitemap."""
import collections, math, json, re, sys
from pathlib import Path
from shapely.geometry import shape, Point
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_club_pages as B
esc, slug, plural, SITE, NAMES = B.esc, B.slug, B.plural, B.SITE, B.NAMES

GLYPH = {
    "lit": '<circle cx="8" cy="8" r="3.9"/><path d="M8 .9v2M8 13.1v2M.9 8h2M13.1 8h2M3 3l1.4 1.4M11.6 11.6 13 13M13 3l-1.4 1.4M4.4 11.6 3 13"/>',
    "day": '<circle cx="8" cy="8" r="5.4"/>',
    "school": '<rect x="2.8" y="2.8" width="10.4" height="10.4" rx="1.6"/>',
    "indoor": '<path d="M8 1.9 14.4 7v6.6H1.6V7z"/>',
}
mark = lambda k: f'<svg class="mk ct-{k}" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true">{GLYPH[k]}</svg>'
miles = lambda a, b: math.hypot((a["lat"] - b["lat"]) * 69.05, (a["lon"] - b["lon"]) * 69.17 * math.cos(math.radians(a["lat"])))
rid = lambda r: slug(r["name"])
park = lambda r: re.sub(r",.*", "", r["name"])     # "Riverside Park, 96th Street" is part of Riverside Park
kind_of = lambda r: "indoor" if r.get("winter") else "lit" if r.get("lights") else "day"     # only on pages with boroughs

def city_map(c, land, kinds):
    k = math.cos(math.radians(land.centroid.y)); x0, y0, x1, y1 = land.bounds
    s = min(560 / ((x1 - x0) * k), 560 / (y1 - y0)); pad = 12
    X = lambda lon: (lon - x0) * k * s + pad
    Y = lambda lat: (y1 - lat) * s + pad
    W, H = (x1 - x0) * k * s + 2 * pad, (y1 - y0) * s + 2 * pad
    d = "".join("M" + "L".join(f"{X(a):.1f} {Y(b):.1f}" for a, b in ring.coords[:-1]) + "Z" for p in (land.geoms if land.geom_type == "MultiPolygon" else [land]) for ring in (p.exterior, *p.interiors))
    dots = ""; taken = []
    for kind in ("day", "school", "lit", "indoor"):
        for r in kinds.get(kind, []):
            x, y = X(r["lon"]), Y(r["lat"]); taken.append((x - 8, y - 8, x + 8, y + 8))
            dots += f'<a href="#{rid(r)}" tabindex="-1"><title>{esc(r["name"])}, {plural(r["courts"], "court")}</title><g class="ct-{kind}" transform="translate({x-7:.1f} {y-7:.1f}) scale(.875)"><circle class="halo" cx="8" cy="8" r="8.4"/>{GLYPH[kind]}</g></a>'
    over = lambda a, b: max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
    labels = ""; L, Rt = 0, W
    for name, lat, lon in c.get("labels", []):
        x, y, w = X(lon), Y(lat), 7.1 * len(name) + 4; best = None
        for dx in (0, -14, 14, -30, 30):
            for dy in (4, -10, 18, -22, 30):
                q = (x + dx - w / 2, y + dy - 11, x + dx + w / 2, y + dy + 4)
                cost = 4 * sum(over(q, t) for t in taken) + 2 * (abs(dx) + abs(dy - 4)) + 3 * max(0, -q[0], q[2] - W)
                if best is None or cost < best[0]: best = (cost, dx, dy, q)
        cost, dx, dy, q = best
        if cost > 130: print(f"left off the map, no clear spot: {name} ({cost:.0f})"); continue
        taken.append(q); L, Rt = min(L, q[0] - 2), max(Rt, q[2] + 2)
        labels += f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="middle">{esc(name)}</text>'
    return (f'<svg class="map" viewBox="{L:.0f} 0 {Rt-L:.0f} {H:.0f}" style="--ar:{(Rt-L)/H:.3f}" role="img" aria-label="Map of public tennis courts in {esc(c["city"])}. Every park is in the lists below.">'
            f'<path class="land" fill-rule="evenodd" d="{d}"/><g class="lbl" aria-hidden="true">{labels}</g>{dots}</svg>')

def how(r):
    n, a, b = r["courts"], r.get("reserve") or 0, r.get("walkon") or 0
    if b == n: return "Walk-on only"
    if a == n: return "Reserve ahead" if n == 1 else "All by reservation"
    if a and a + b != n: return f"{a} of {n} to reserve"     # the city doesn't say how the rest are used
    return ", ".join(x for x in (f"{a} to reserve" if a else "", f"{b} walk-on" if b else "") if x)

def court_row(r):
    bits = []
    if 0 < r.get("lit", 0) < r["courts"]: bits.append(f'Lights on {r["lit"]} of {r["courts"]}')
    if r.get("lights") and not 0 < r["lit"] < r["courts"]: bits.append("Lights")
    bits.append(how(r))
    if r.get("backboard"): bits.append("Backboard")
    if r.get("surface"): bits.append(r["surface"])
    p = r.get("pickleball") or 0
    if p: bits.append("Pickleball lines" if p == r["courts"] else f"Pickleball lines on {p}")
    for k in ("winter", "note"):
        if r.get(k): bits.append(r[k].rstrip("."))
    links = f'<a href="https://www.google.com/maps/dir/?api=1&amp;destination={r["lat"]},{r["lon"]}" rel="noopener" aria-label="Directions to {esc(r["name"])}">Directions</a>'
    if r.get("url"): links += f'<a href="{esc(r["url"])}" rel="noopener" aria-label="{"Park Service" if "nps.gov" in r["url"] else "Township" if "thewoodlandsparks" in r["url"] else "City"} page for {esc(r["name"])}">Park page</a>'
    if r.get("book"): links += f'<a href="{esc(r["book"])}" rel="noopener" aria-label="Reserve at {esc(r["name"])}">Reserve</a>'
    if r.get("phone"): links += f'<a href="tel:{B.phone(r["phone"])[1]}" aria-label="Call {esc(r["name"])}">{esc(r["phone"])}</a>'
    return (f'<li id="{rid(r)}"><h3>{mark(kind_of(r)) if kind_of(r) != "day" else ""}{esc(r["name"])}</h3><b class="n">{plural(r["courts"], "court")}</b>' + (f'<p class="where">{esc(", ".join(x for x in (r["address"], r.get("town")) if x))}</p>' if r.get("address") else "")
            + f'<p class="what">{esc(". ".join(b for b in bits if b))}</p><p class="links">{links}</p></li>')

def city_page(c, land):
    city, st = c["city"], c["state"]; path = c.get("path") or f"/tennis-courts/{slug(NAMES[st])}/{slug(city)}/"
    lit = [r for r in c["parks"] if r["lit"]]; day = [r for r in c["parks"] if not r["lit"]]; sch = c.get("schools", [])
    parks = len({park(r) for r in c["parks"]}); courts = sum(r["courts"] for r in c["parks"]); nl = len({park(r) for r in lit}); checked = B.nice_date(c["checked"], True)
    say = {k: v.format(courts=courts, parks=parks, date=checked) for k, v in c.get("words", {}).items()}
    here = {"lat": land.centroid.y, "lon": land.centroid.x}
    clubs = []
    for r in B.data["records"]:
        f = B.facts(r); d = miles(here, r)
        if f["indoor"] is True and not f.get("hide") and f["publicPlay"] in ("yes", "limited") and (land.buffer(0.002).covers(Point(r["lon"], r["lat"])) if c.get("indoor_inside") else d < c.get("indoor_miles", 11)): clubs.append((f["publicPlay"] != "yes", d, r))
    clubs = [r for *_, r in sorted(clubs, key=lambda x: x[:2])]
    title = say.get("title") or f"Public tennis courts in {city}: map, lights, reservations"
    desc = say.get("desc") or f"{courts} outdoor tennis courts at {parks} {c['parks_word']} in {city}, {st}: which have lights, which are walk-on, how to reserve and what it costs. Checked {checked}."
    items = [{"@type": "ListItem", "position": i + 1, "item": {"@type": "SportsActivityLocation", "name": f'{r["name"]} tennis courts', "address": {k: v for k, v in {"@type": "PostalAddress", "streetAddress": r.get("address") or None, "addressLocality": r.get("town") or c.get("locality", {}).get(r.get("area"), r.get("area") or city), "addressRegion": st, "addressCountry": "US"}.items() if v},
              "geo": {"@type": "GeoCoordinates", "latitude": r["lat"], "longitude": r["lon"]}}} for i, r in enumerate(lit + day)]     # lit is empty on pages with boroughs
    ld = {"@context": "https://schema.org", "@graph": [B.crumbs(("NearTennis", "/"), (f"Tennis courts in {city}", path)), {"@type": "ItemList", "name": f"Public tennis courts in {city}", "numberOfItems": len(items), "itemListElement": items}]}
    groups = [("lit", "lights", say.get("lit_head", "Courts with lights"), lit), ("day", "no-lights", say.get("day_head", "Courts without lights"), day), ("school", "schools", "High school courts you can reserve", sch)]
    nlit = sum(r["lit"] for r in lit); count = {"lit": nlit, "day": courts - nlit, "school": sum(r["courts"] for r in sch)}     # a park with lights on some courts is in the first list
    key = ""; kinds = {"lit": lit, "day": day, "school": sch}
    if c.get("groups"):
        groups = [(None, slug(g), g, [r for r in c["parks"] if r["area"] == g]) for g in c["groups"]]; assert sum(len(v) for *_, v in groups) == len(c["parks"]), "a park without a borough"
        count = {None: 0}; kinds = {k: [r for r in c["parks"] if kind_of(r) == k] for k in ("day", "lit", "indoor")}
        key = '<p class="key">' + "".join(f"<span>{mark(k)}{t}</span>" for k, t in (("indoor", "Covered in winter"), ("lit", "Lights"), ("day", "Other courts")) if kinds[k]) + "</p>" if sum(map(bool, kinds.values())) > 1 else ""     # one kind of dot needs no key
    total = lambda k, v: count[k] if k else sum(r["courts"] for r in v)
    jump = "".join(f'<a href="#{a}">{mark(k) if k else ""}<span>{h}</span><b>{total(k, v)}</b></a>' for k, a, h, v in groups if v)
    if clubs: jump += f'<a href="#indoor">{mark("indoor")}<span>{esc(say.get("indoor_head", "Indoor clubs nearby"))}</span><b>{len(clubs)}</b></a>'
    more = "".join(f'<a href="{esc(u)}" rel="noopener">{esc(t)}</a>' for t, u in c["book"].get("more", []))
    if c["book"].get("phone"): more += f'<a href="tel:{B.phone(c["book"]["phone"])[1]}">{esc(c["book"]["phone"])}</a>'
    has_state = (B.ROOT / "indoor-tennis" / slug(NAMES[st]) / "index.html").exists()      # no indoor clubs in a state (Arizona) = no state page to go up to
    up = f'<a class="up" href="/indoor-tennis/{slug(NAMES[st])}/">Indoor in {esc(NAMES[st])}</a>' if has_state else '<a class="up" href="/indoor-tennis/">Indoor tennis</a>'
    out = B.head(title, desc, path, ld) + f'''<header class="hero"><div class="wrap"><nav class="bar" aria-label="Site"><a class="brand" href="/" aria-label="NearTennis home">{B.WORDMARK}</a>{up}</nav>
<div class="cols"><div><h1>Tennis courts in {esc(city)}</h1><p class="lead">{esc(say["lead"]) if "lead" in say else f"{courts} public outdoor courts at {parks} {esc(c['parks_word'])}, and {nl} of those parks have lights."}</p><p class="sub">{esc(say["sub"]) if "sub" in say else f"Walk on to an open court, or reserve one for {esc(c['price'])}."}</p>
<nav class="jump" aria-label="On this page">{jump}</nav>{key}<p class="when">Checked {checked}. Numbers are courts, not parks.{" For indoor tennis, it&#x27;s the number of clubs." if clubs else ""}</p></div>
{city_map(c, land, kinds)}</div></div></header>
<main class="wrap">
<section id="how"><h2>How to get a court</h2><dl class="how">{"".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in c["rules"])}</dl>
<p class="links"><a class="book" href="{esc(c["book"]["url"])}" rel="noopener">{esc(c["book"].get("text", "Reserve a court"))}</a>{more}</p></section>
'''
    for k, a, h, v in groups:
        if not v: continue
        blurb = "The city takes reservations for these too. They aren't walk-on courts." if k == "school" else ""
        out += f'<section id="{a}"><h2>{mark(k) if k else ""}{h}</h2>' + (f'<p class="blurb">{esc(blurb)}</p>' if blurb else "") + f'<ul class="courts">{"".join(court_row(r) for r in v)}</ul></section>\n'
        if a == groups[0][1]: out += f'<aside class="app"><img src="/assets/app-icon-100.png" alt="" width="56" height="56" loading="lazy"><p><b>See which court is closest to you</b>The free NearTennis app sorts courts by drive time. No account needed.</p>{B.BADGE}</aside>\n'
    if clubs:
        rows = ""; zips = c.get("zip_area", {})     # in New York many addresses say only "New York", so go by zip code
        def town(r):
            z = re.findall(r"\b\d{5}\b", r["address"]); return zips.get(z[-1][:3], B.town_of(r["address"])) if z else B.town_of(r["address"])
        for r in clubs:
            f = B.facts(r); link = f.get("website") or f.get("sourceURL"); price = f.get("nonMemberRate")
            rows += f'<li><b><a href="{esc(link)}" rel="noopener">{esc(r["name"])}</a></b> <span>{esc(town(r))}</span><p>{esc(B.money_words(f.get("publicPlayNote") or ""))}</p></li>'
        who = say.get("indoor") or f"Clubs in and around {city} where non-members can play, a few only as the guest of a member."
        near = " More are just over the line in " + " and ".join(f'<a href="{esc(u)}">{esc(t)}</a>' for t, u in c["indoor_links"]) + "." if c.get("indoor_links") else ""
        # "indoor_pages": the state pages that hold these clubs' prices, when most of them are across a state line
        pages = " and ".join(f'<a href="{esc(u)}">{esc(t)}</a>' for t, u in c["indoor_pages"]) + (" indoor pages" if len(c["indoor_pages"]) > 1 else " indoor page") if c.get("indoor_pages") else f'<a href="/indoor-tennis/{slug(NAMES[st])}/">{esc(NAMES[st])} indoor page</a>'
        out += f'<section id="indoor"><h2>{mark("indoor")}{esc(say.get("indoor_head", "Indoor clubs nearby"))}</h2><p class="blurb">{esc(who)} Prices and hours are on the {pages}.{near}</p><ul class="outdoor">{rows}</ul></section>\n'
    src = ", ".join(f'<a href="{esc(u)}" rel="noopener">{esc(n)}</a>' for n, u in c["sources"])
    foot = B.FOOT.replace(B.FOOT[B.FOOT.index("<p>Every club fact"):B.FOOT.index('<p class="fl">')], f'<p>Court facts come from {esc(c.get("source_from", "the city"))}: {src}. {esc(c["source_note"]) + " " if c.get("source_note") else ""}Checked {checked}. {esc(c.get("runs", "The city"))} can close or change a court at any time, so look at its page before you drive over. Something wrong or missing? Email <a href="mailto:support@neartennis.com">support@neartennis.com</a>.</p>\n').replace("affiliated with these clubs", f"affiliated with {'the ' if c.get('gov', '').startswith(('City of ', 'Town of ', 'Village of ')) else ''}{esc(c.get('gov', 'the City of ' + city))} or these clubs")
    return path, out + "</main>\n" + foot.replace(ALL, CITIES)

ALL = '<a href="/indoor-tennis/">All states</a>'; CITIES = '<a href="/tennis-courts/">All cities</a><a href="/indoor-tennis/">Indoor by state</a>'     # footer links
assert B.FOOT.count(ALL) == 1

def outdoor_hub(cities):
    """/tennis-courts/: every city page on one page, by state, in the style of 'Indoor tennis by state'. cities = [(state, city, path, courts)]"""
    by = {}
    for st, city, path, n in cities: by.setdefault(st, []).append((city, path, n))
    sts = sorted(by, key=lambda s: NAMES[s]); ns = len([s for s in sts if s != "DC"]); dc = " and DC" if "DC" in by else ""; total = sum(x[3] for x in cities)
    title = "Public tennis courts by city: lights, hours and how to reserve"
    desc = f"{total:,} outdoor public tennis courts in {len(cities)} cities and counties, {ns} states{dc}. How many courts each park has, which have lights and how to reserve one."
    ld = {"@context": "https://schema.org", "@graph": [B.crumbs(("NearTennis", "/"), ("Outdoor courts by city", "/tennis-courts/"))]}
    rows = "".join(f'<section class="near" id="{slug(NAMES[s])}"><h2>{esc(NAMES[s])}</h2><p>' + "".join(f'<a href="{u}">{esc(c)} <span>{n}</span></a>' for c, u, n in sorted(by[s])) + "</p></section>\n" for s in sts)
    foot = B.FOOT.replace(B.FOOT[B.FOOT.index("<p>Every club fact"):B.FOOT.index('<p class="fl">')], '<p>Court facts come from each city or county and other public pages, with the date we checked on every page. Courts can close or change at any time, so look at the park page before you drive over. Something wrong or missing? Email <a href="mailto:support@neartennis.com">support@neartennis.com</a>.</p>\n').replace("affiliated with these clubs", "affiliated with these cities, counties or clubs").replace(ALL, CITIES)
    return B.head(title, desc, "/tennis-courts/", ld) + f'''<header class="hero"><div class="wrap"><nav class="bar" aria-label="Site"><a class="brand" href="/" aria-label="NearTennis home">{B.WORDMARK}</a><a class="up" href="/indoor-tennis/">Indoor tennis</a></nav>
<h1>Outdoor courts by city</h1><p class="lead">{total:,} public courts in {len(cities)} cities and counties. Pick one to see its parks on a map, which courts have lights and how to reserve. The number is how many courts it has.</p></div></header>
<main class="wrap">{rows}<aside class="app"><img src="/assets/app-icon-100.png" alt="" width="56" height="56" loading="lazy"><p><b>Your city isn\'t here?</b>The free NearTennis app shows public courts all over the country. No account needed.</p>{B.BADGE}</aside></main>
''' + foot

def main():
    cities = []
    for p in sorted((B.ROOT / "_build/cities").glob("*.json")):
        c = json.loads(p.read_text()); land = shape(json.loads(p.with_suffix("").with_suffix(".land.geojson").read_text())["geometry"])
        for r in c["parks"] + c.get("schools", []): assert land.buffer(0.004).covers(Point(r["lon"], r["lat"])), r["name"]
        ids = [rid(r) for r in c["parks"] + c.get("schools", [])]; assert len(ids) == len(set(ids)), "two rows with one name"
        path, page = city_page(c, land); d = B.ROOT / path.strip("/"); d.mkdir(parents=True, exist_ok=True); (d / "index.html").write_text(page); print(path, len(page) // 1024, "KB")
        cities.append((c["state"], c["city"], path, sum(r["courts"] for r in c["parks"])))
    (B.ROOT / "tennis-courts/index.html").write_text(outdoor_hub(cities)); print("/tennis-courts/", len(cities), "cities")
if __name__ == "__main__": main()
