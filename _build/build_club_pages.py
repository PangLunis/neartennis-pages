# /// script
# requires-python = ">=3.11"
# dependencies = ["shapely>=2"]
# ///
"""Builds /indoor-tennis/ (one page per state plus a list of states), sitemap.xml and robots.txt
from data/club_facts.json, the same file the apps read. Run: uv run _build/build_club_pages.py
Wording fixes for the web pages only live in _build/copy_fixes.json, keyed by club id."""
import collections, datetime, html, json, math, re, shutil, sys
from pathlib import Path
from shapely.geometry import shape, Point, box
from shapely.ops import transform

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://neartennis.com"
APP = "https://apps.apple.com/app/id6767210713"
MIN_CLUBS = 1          # a state needs this many indoor clubs to get its own page
esc = lambda s: html.escape(str(s if s is not None else ""), quote=True)

NAMES = dict(zip("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split(),
    "Alabama,Alaska,Arizona,Arkansas,California,Colorado,Connecticut,Delaware,Washington DC,Florida,Georgia,Hawaii,Idaho,Illinois,Indiana,Iowa,Kansas,Kentucky,Louisiana,Maine,Maryland,Massachusetts,Michigan,Minnesota,Mississippi,Missouri,Montana,Nebraska,Nevada,New Hampshire,New Jersey,New Mexico,New York,North Carolina,North Dakota,Ohio,Oklahoma,Oregon,Pennsylvania,Rhode Island,South Carolina,South Dakota,Tennessee,Texas,Utah,Vermont,Virginia,Washington,West Virginia,Wisconsin,Wyoming".split(",")))
GEO_NAME = {"DC": "District of Columbia"}
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
CITIES = json.loads((ROOT / "_build/cities.json").read_text())
FIX = json.loads((ROOT / "_build/copy_fixes.json").read_text())

data = json.loads((ROOT / "data/club_facts.json").read_text())
geo = {f["properties"]["name"]: shape(f["geometry"]) for f in json.loads((ROOT / "_build/us_states.geojson").read_text())["features"]}

def state_of(a):
    m = re.search(r",\s*([A-Z]{2})\b(?:\s+\d{5}(?:-\d{4})?)?\s*$", a or "")
    return m.group(1) if m else None
def parts(a): return [p.strip() for p in a.split(",")]
def town_of(a):
    p = parts(a); return p[-2] if len(p) >= 2 else p[0]
def street_of(a):
    p = parts(a); return ", ".join(p[:-2])

# Same range wording as the homepage ("$40 to $60"), so the two never read differently
WHEN = r"(?:mon(?!th)|tue|wed|thu|fri|sat|sun|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?"
RANGE = re.compile(r"(\d\s?[ap]?m?|\d\s?[ap]\.m\.|\b(?:am|pm|noon|midnight|open|day)|\b" + WHEN + r")\s*[\u2012-\u2014\-]\s*(?=\$?\.?\d|(?:" + WHEN + r"|noon|midnight|close|memorial|labor)\b)", re.I)
TIME = re.compile(r"\b(\d{1,2})(?::(\d\d))?\s?(?:([ap])\.m\.|([ap])m\b)", re.I)
def times(s): return TIME.sub(lambda m: m.group(1) + (":" + m.group(2) if m.group(2) not in (None, "00") else "") + (m.group(3) or m.group(4)).lower() + "m", s)
# a phone number or a year pair ("2024-25") is not a range, so its dashes stay
KEEP = re.compile(r"((?:\(\d{3}\)\s*|\b\d{3}[-.\s])\d{3}[-\u2010-\u2014]\d{4}(?!\d)|\b20\d\d[-\u2010-\u2014]\d\d(?!\d))")
def ranges(s):
    s = "".join(p if i % 2 else RANGE.sub(r"\1 to ", p) for i, p in enumerate(KEEP.split(times(s))))
    return re.sub(r"\s+\|\s+", ": ", s).replace("\n", "; ")
def money_words(s):
    s = ranges(s)
    s = re.sub(r"\s*/\s*(?:hr|hour)\b\.?", " an hour", s, flags=re.I)
    s = re.sub(r"(\$\d[\d,]*)\.00\b", r"\1", s)
    s = re.sub(r"\$(\d{4,6})(?!\d|,\d)", lambda m: f"${int(m.group(1)):,}", s)
    return re.sub(r"\s+", " ", re.sub(r"\bper hour\b", "an hour", s))
def price_words(s):
    """The club file keeps prices short for the app ("$36–$68/hr + $5 fee"); a page has room for words."""
    s = re.sub(r"\s*/\s*(\d+) (min|hr)\b", lambda m: f" for {m.group(1)} {'minutes' if m.group(2) == 'min' else 'hours'}", s)
    s = re.sub(r" \+ (\$[\d.]+) fee$", lambda m: f" plus {'an' if re.match(r'[$](8|11|18)(?![0-9])', m.group(1)) else 'a'} {m.group(1)} fee", s)
    s = re.sub(r" \+ (\$[\d.]+)/yr$", r" plus \1 a year", s)
    s = re.sub(r" \+ court$", " plus the court", re.sub(r" \+ fee$", " plus a fee", re.sub(r" \+ day pass$", " plus a day pass", s)))
    return re.sub(r"(an hour|minutes|hours) (?:a person|each)$", r"\1 per person", money_words(s))
SIMPLE = re.compile(r"^\$(\d+(?:\.\d\d)?)(?:\s*[–-]\s*\$?(\d+(?:\.\d\d)?))?\s*(?:/hr|/hour|per hour)$")

# The big price beside a club's name: what a court costs, with any fee on top said right under it
HEAD = re.compile(r"^(\$\d+(?:\.\d\d)?)(?:\s*[–-]\s*(\$?\d+(?:\.\d\d)?))?((?:/hr|/\d+ min|/\d+ hr| a court)?(?: a person| each)?)( \+ (?:\$[\d.]+(?: fee|/yr)|fee|day pass))?$")
def headline(rate):
    m = HEAD.match(rate or "")
    if not m or not m.group(3): return ""
    lo, hi, unit, extra = m.groups()
    amount = lo + (" to $" + hi.lstrip("$") if hi else "")
    per = price_words("$1" + unit)[2:].strip()
    plus = price_words("$1/hr" + extra)[len("$1 an hour"):].strip() if extra else ""
    return f'<p class="price">{esc(amount)}<span>{esc(per)}</span>' + (f'<span class="plus">{esc(plus)}</span>' if plus else "") + "</p>"

def phone(p):
    if not p: return None
    m = re.match(r"^\D*1?\D*(\d{3})\D*(\d{3})\D*(\d{4})\s*(?:(?:ext\.?|x)\s*(\d+))?$", p.strip(), re.I)
    if not m: return (p, None)
    a, b, c, x = m.groups()
    return (f"({a}) {b}-{c}" + (f" ext. {x}" if x else ""), f"+1{a}{b}{c}" + (f";ext={x}" if x else ""))

def nice_date(iso, year=False):
    d = datetime.date.fromisoformat(iso); return f"{d:%b} {d.day}" + (f", {d.year}" if year else "")
WORDS = {i: w for i, w in enumerate("Zero One Two Three Four Five Six Seven Eight Nine".split())}
def plural(n, one, many=None): return f"{n:,} {one if n == 1 else (many or one + 's')}"

GROUPS = [
    ("yes", "book", "Book a court without joining", "Anyone can rent a court at these clubs. Some ask for a free account, a guest fee or a season booking."),
    ("limited", "guest", "Get in as a guest or for a class", "Non-members can play here some of the time: with a member, on a guest pass, or in a clinic or lesson."),
    ("members_only", "members", "Members only", "You need a membership, or a member to bring you."),
    ("unknown", "call", "Call first", "These have indoor courts, but we couldn't confirm whether non-members can play."),
]
MARK = {
    "yes": '<circle cx="8" cy="8" r="6.4"/>',
    "limited": '<circle cx="8" cy="8" r="5.6" class="ring"/><path d="M8 2.4a5.6 5.6 0 0 1 0 11.2z"/>',
    "members_only": '<rect x="2.8" y="2.8" width="10.4" height="10.4" rx="1.6"/>',
    "unknown": '<circle cx="8" cy="8" r="5.2" class="ring"/>',
}
def mark(k): return f'<svg class="mk mk-{k}" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true">{MARK[k]}</svg>'
WORDMARK = '<span class="wm">NearTenn<span class="ii">\u0131<span class="ball"></span></span>s</span>'
APPLE = re.search(r'<a class="hero-badge".*?<svg viewBox="0 0 24 24" aria-hidden="true">(.*?)</svg>', (ROOT / "index.html").read_text(), re.S).group(1)
BADGE = f'<a class="badge" href="{APP}" rel="noopener" aria-label="Download NearTennis on the App Store"><svg viewBox="0 0 24 24" aria-hidden="true">{APPLE}</svg><span><small>Download on the</small>App Store</span></a>'

def facts(r):
    f = dict(r["facts"]); f.update(FIX.get(r["id"], {})); return f

def state_map(st, clubs):
    g = geo[GEO_NAME.get(st, NAMES[st])]
    lat0 = g.centroid.y; k = math.cos(math.radians(lat0))
    flat = transform(lambda x, y, z=None: ([a * k for a in x], [-b for b in y]) if hasattr(x, "__iter__") else (x * k, -y), g)
    x0, y0, x1, y1 = flat.bounds
    for r in clubs:       # a club on a pier or an island can sit just outside the outline
        x0, x1 = min(x0, r["lon"] * k), max(x1, r["lon"] * k); y0, y1 = min(y0, -r["lat"]), max(y1, -r["lat"])
    s = min(560 / (x1 - x0), 430 / (y1 - y0)); pad = 14
    W, H = (x1 - x0) * s + 2 * pad, (y1 - y0) * s + 2 * pad
    X = lambda lon: (lon * k - x0) * s + pad
    Y = lambda lat: (-lat - y0) * s + pad
    flat = flat.simplify(0.5 / s)
    d = ""
    for p in (flat.geoms if flat.geom_type == "MultiPolygon" else [flat]):
        if p.area * s * s < 3: continue
        d += "M" + "L".join(f"{(a - x0) * s + pad:.1f} {(b - y0) * s + pad:.1f}" for a, b in p.exterior.coords[:-1]) + "Z"
    dots = ""
    order = {"unknown": 0, "members_only": 1, "limited": 2, "yes": 3}
    for r in sorted(clubs, key=lambda r: order[facts(r)["publicPlay"]]):
        pk = facts(r)["publicPlay"]
        dots += f'<a href="#{esc(r["id"])}" tabindex="-1"><title>{esc(r["name"])}, {esc(town_of(r["address"]))}</title><g class="mk-{pk}" transform="translate({X(r["lon"])-6:.1f} {Y(r["lat"])-6:.1f}) scale(.75)"><circle class="halo" cx="8" cy="8" r="8"/>{MARK[pk]}</g></a>'
    labels = ""; taken = [(X(r["lon"]) - 7, Y(r["lat"]) - 7, X(r["lon"]) + 7, Y(r["lat"]) + 7) for r in clubs]
    over = lambda a, b: max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
    edge = flat.boundary; L, Rt = 0, W      # the picture grows sideways when a label needs the room
    for name, lat, lon in CITIES.get(st, []):
        assert geo[GEO_NAME.get(st, NAMES[st])].buffer(0.06).contains(Point(lon, lat)), (st, name)
        x, y, w = X(lon), Y(lat), 7.1 * len(name) + 4; best = None
        for dx, dy, an in [(0, 4, "middle"), (9, 4, "start"), (-9, 4, "end"), (0, -10, "middle"), (0, 19, "middle"), (9, -8, "start"), (-9, -8, "end"), (9, 16, "start"), (-9, 16, "end"), (26, 4, "start"), (-26, 4, "end"), (0, -26, "middle"), (0, 34, "middle")]:
            left = x + dx - {"start": 0, "end": w, "middle": w / 2}[an]; q = (left, y + dy - 11, left + w, y + dy + 4)
            cost = (0 if (dx, dy) == (0, 4) else 8) + 1.5 * max(0, abs(dx) + abs(dy) - 19) + sum(over(q, t) for t in taken) + 0.8 * (max(0, -q[0]) + max(0, q[2] - W)) * W / 560 + 900 * (q[1] < 0 or q[3] > H)
            cost += 1.5 * edge.intersection(box((q[0] - pad) / s + x0, (q[1] - pad) / s + y0, (q[2] - pad) / s + x0, (q[3] - pad) / s + y0)).length * s
            if best is None or cost < best[0] - 1: best = (cost, dx, dy, an, q)
        cost, dx, dy, an, q = best
        if cost > 120: print(f"left off the map, no clear spot: {st} {name} ({cost:.0f})"); continue
        taken.append(q); L, Rt = min(L, q[0] - 2), max(Rt, q[2] + 2)
        labels += f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{an}">{esc(name)}</text>'
    return f'<svg class="map" viewBox="{L:.0f} 0 {Rt-L:.0f} {H:.0f}" style="--ar:{(Rt-L)/H:.3f}" role="img" aria-label="Map of indoor tennis clubs in {esc(NAMES[st])}. Every club is in the lists below."><path class="land" d="{d}"/>{dots}<g class="lbl" aria-hidden="true">{labels}</g></svg>'

PERIOD = {"month": " a month", "year": " a year", "week": " a week", "season": " a season", "day": " a day", "quarter": " a quarter"}
def dues_text(f):
    if not f.get("dues"): return None
    ds = f["dues"]; per = {None if re.search(r"/(?:mo|month|yr|year)\b", str(d["price"])) else d.get("period") for d in ds}
    same = len(per) == 1
    items = [f'{d["plan"]} {d["price"]}' + ("" if same or re.search(r"/(?:mo|month|yr|year)\b", str(d["price"])) else PERIOD.get(d.get("period"), "")) for d in ds[:6]]
    if len(ds) > 6: items.append(f"and {len(ds) - 6} more on the club's site")
    t = ", ".join(items) + (PERIOD.get(per.pop(), "") if same else "")
    if re.match(r"(?:none|no|\$0)\.?$", str(f.get("initiationFee") or ""), re.I): t += ". No joining fee"
    elif f.get("initiationFee"): t += ". " + ("" if re.search(r"\bfee\b", f["initiationFee"], re.I) else "Joining fee ") + f["initiationFee"]
    t = t.rstrip(".") + "."
    if f.get("duesNote"): t += " " + f["duesNote"].rstrip(".") + "."
    return money_words(t)

def club_row(r, year=False):
    f = facts(r); k = f["publicPlay"]; o = []
    bits = []
    if f.get("indoorCourts"): bits.append(plural(f["indoorCourts"], "indoor court"))
    if f.get("surfaces"): bits.append(" and ".join(f["surfaces"]) if len(f["surfaces"]) < 3 else ", ".join(f["surfaces"]))
    street = street_of(r["address"])
    where = esc(town_of(r["address"])) + (f'<span class="st">{esc(street)}</span>' if street else "")
    price_side = price_line = ""
    rate = f.get("nonMemberRate")
    if rate and k != "members_only":
        t = price_words(rate)
        # a longer sentence written for the page still shows in full; the headline comes from the club file
        price_side = headline(rate) or headline(r["facts"].get("nonMemberRate"))
        if not headline(rate): price_line = f'<div><dt>Price</dt><dd>{esc(t)}</dd></div>'
    note = f.get("publicPlayNote") or ("" if k != "unknown" else "Their public pages don't say whether non-members can play.")
    extra = price_line; more = ""; what = []
    if bits: extra += f'<div><dt>Courts</dt><dd>{esc(", ".join(bits))}</dd></div>'
    if f.get("seasonal"): what.append("season"); more += f'<div><dt>Season</dt><dd>{esc(ranges(f["seasonal"]))}</dd></div>'
    if f.get("hours"): what.insert(0, "hours"); more += f'<div><dt>Hours</dt><dd>{esc(money_words(f["hours"]))}</dd></div>'
    d = dues_text(f)
    if d: what.append("membership prices"); more += f'<div><dt>To join</dt><dd>{esc(d)}</dd></div>'
    if more and k == "yes": extra += more; more = ""
    if more:
        t = " and ".join(what) if len(what) < 3 else ", ".join(what[:-1]) + " and " + what[-1]
        more = f'<details><summary>{t[0].upper() + t[1:]}</summary><dl>{more}</dl></details>'
    links = ""
    if f.get("bookingURL") and k in ("yes", "limited"): links += f'<a class="book" href="{esc(f["bookingURL"])}" rel="noopener">{"Book a court" if k == "yes" else "Booking page"}</a>'
    if f.get("website"): links += f'<a href="{esc(f["website"])}" rel="noopener">{"Yelp page" if "yelp.com/" in f["website"] else "Website"}</a>'
    ph = phone(f.get("phone"))
    if ph: links += f'<a href="tel:{ph[1]}">{esc(ph[0])}</a>' if ph[1] else f'<span>{esc(ph[0])}</span>'
    links += f'<a href="https://www.google.com/maps/dir/?api=1&amp;destination={r["lat"]},{r["lon"]}" rel="noopener">Directions</a>'
    src = f'Checked {nice_date(f["checked"], year)}'
    if f.get("sourceURL"): src = f'<a href="{esc(f["sourceURL"])}" rel="noopener">{src}</a>'
    return (f'<li class="club" id="{esc(r["id"])}"><div class="top"><div><h3>{esc(r["name"])}</h3><p class="where">{where}</p></div>{price_side}</div>'
            + '<div class="facts">' + (f'<p class="note">{esc(money_words(note))}</p>' if note else "")
            + (f'<dl>{extra}</dl>' if extra else "") + more + f'<p class="links">{links}<span class="src">{src}</span></p></div></li>')

def outdoor_row(r):
    f = facts(r)
    link = f.get("website") or f.get("bookingURL") or f.get("sourceURL")
    name = f'<a href="{esc(link)}" rel="noopener">{esc(r["name"])}</a>' if link else esc(r["name"])
    note = money_words(f.get("publicPlayNote") or "")
    return f'<li><b>{name}</b> <span>{esc(town_of(r["address"]))}</span><p>{esc(note)}</p></li>'

def head(title, desc, path, ld):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta name="apple-itunes-app" content="app-id=6767210713">
<meta name="theme-color" content="#0B1B2B">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/assets/favicon-64.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/clubs.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<" + chr(92) + "/")}</script>
</head>
<body>
'''
FOOT = f'''<footer><div class="wrap"><p>Every club fact comes from the club's own website or another public page, with the date we checked it. Prices change, so check with the club before you drive over. Something wrong or missing? Email <a href="mailto:support@neartennis.com">support@neartennis.com</a>.</p>
<p class="fl"><a href="/">Club map</a><a href="/indoor-tennis/">All states</a><a href="/support.html">Support</a><a href="/privacy.html">Privacy</a><a href="/terms.html">Terms</a></p>
<p>NearTennis is an independent app and isn't affiliated with these clubs. © 2026 Ryan Eckert</p></div></footer>
</body>
</html>
'''
def crumbs(*c): return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(c)]}

indoor = collections.defaultdict(list); outdoor_open = collections.defaultdict(list)
for r in data["records"]:
    st = state_of(r["address"]); f = facts(r)
    if f.get("hide"): continue
    if f["indoor"] is True: indoor[st].append(r)
    elif f["indoor"] is False and f["publicPlay"] == "yes" and f.get("publicPlayNote"): outdoor_open[st].append(r)
PAGES = sorted((s for s in indoor if len(indoor[s]) >= MIN_CLUBS), key=lambda s: NAMES[s])
path_of = lambda s: f"/indoor-tennis/{slug(NAMES[s])}/"

def neighbors(st):
    g = geo[GEO_NAME.get(st, NAMES[st])].buffer(0.05)
    return [s for s in PAGES if s != st and g.intersects(geo[GEO_NAME.get(s, NAMES[s])])]

def town_index(clubs):
    """Long lists run A to Z inside each group, so a town can be in three places. This is the one list of all of them."""
    if len(clubs) < 12: return ""
    rows = "".join(f'<li><a href="#{esc(r["id"])}">{mark(facts(r)["publicPlay"])}<span><b>{esc(town_of(r["address"]))}</b> {esc(r["name"])}</span></a></li>'
                   for r in sorted(clubs, key=lambda r: (town_of(r["address"]).lower(), r["name"].lower())))
    return f'<details class="towns"><summary>Find your town</summary><ul>{rows}</ul></details>\n'

def city_line(*states):
    """'Playing outside?' line with links to these states' city pages (tennis-courts/, from _build/cities/*.json)."""
    links = []
    for p in sorted((ROOT / "_build/cities").glob("*.json")):
        c = json.loads(p.read_text()); st = c.get("state")
        if st not in states: continue
        url = c.get("path") or f"/tennis-courts/{path_of(st).strip('/').split('/')[-1]}/{re.sub(r'[^a-z0-9]+', '-', c['city'].lower()).strip('-')}/"
        assert (ROOT / url.strip("/") / "index.html").exists(), url
        links.append((url, esc(c["city"])))
    if len(states) > 1: links.sort(key=lambda x: x[1])
    if not links: return ""
    if len(links) == 1:
        return f'<p class="sub">Playing outside? See the <a href="{links[0][0]}" style="color:inherit">public courts in {links[0][1]}</a>.</p>'
    names = [f'<a href="{u}" style="color:inherit">{n}</a>' for u, n in links]
    return f'<p class="sub">Playing outside? See the public courts in {", ".join(names[:-1])} and {names[-1]}.</p>'
def all_cities(line):
    """The same line on the All states page, ending with a link to /tennis-courts/ (build_city_pages.py)."""
    n = len([p for p in (ROOT / "_build/cities").glob("*.json")])
    return line.replace(".</p>", f', or pick from <a href="/tennis-courts/" style="color:inherit">all {n} cities and counties</a>.</p>')
def state_page(st):
    name = NAMES[st]; clubs = indoor[st]; by = collections.defaultdict(list)
    for r in clubs: by[facts(r)["publicPlay"]].append(r)
    for v in by.values(): v.sort(key=lambda r: (town_of(r["address"]).lower(), r["name"].lower()))
    n, ny, nl = len(clubs), len(by["yes"]), len(by["limited"])
    prices = []
    for r in by["yes"]:
        m = SIMPLE.match(facts(r).get("nonMemberRate") or "")
        if m: prices.append((float(m.group(1)), float(m.group(2) or m.group(1))))
    s1 = f'We checked {plural(n, "indoor tennis club")} in {name}.'
    if ny: s1 += f' At {ny if ny > 1 else "one"} of them, anyone can book a court without joining.' if ny < n else " Anyone can book a court at every one of them."
    if nl == 1: s1 += " One more takes non-members as guests or in classes." if ny else " One of them takes non-members as guests or in classes."
    elif nl: s1 += f' Another {nl} take non-members as guests or in classes.' if ny else f' {WORDS.get(nl, nl)} of them take non-members as guests or in classes.'
    if n == 1: s1 = f"We know of one indoor tennis club in {name}." + {"yes": " Anyone can book a court there without joining.", "limited": " It takes non-members as guests or in classes.", "members_only": " It's for members only."}.get(facts(clubs[0])["publicPlay"], " We couldn't confirm whether non-members can play there.")
    elif n == 2 and nl == 2: s1 = f"We checked 2 indoor tennis clubs in {name}. Both take non-members as guests or in classes."
    elif n == 2 and ny == 2: s1 = f"We checked 2 indoor tennis clubs in {name}. Anyone can book a court at both."
    no = len(outdoor_open[st])
    if n < 3 and no: s1 += f" {plural(no, 'outdoor club takes', 'outdoor clubs take')} non-members{' too' if ny or nl else ''}, listed below."
    s2 = ""
    if len(prices) >= 4:
        lo, hi = min(p[0] for p in prices), max(p[1] for p in prices)
        s2 = f'Where the court price is all a non-member pays, it runs from ${lo:g} to ${hi:g} an hour. Clubs that add a guest fee show it with their price below.'
    dates = sorted(facts(r)["checked"] for r in clubs)
    two = dates[0][:4] != dates[-1][:4]  # checked across New Year: say the year on both dates and on every club
    span = nice_date(dates[0], two) + (" to " + nice_date(dates[-1]) if dates[0] != dates[-1] else "") + f", {dates[-1][:4]}"
    title = f"Indoor tennis in {name}: {plural(n, "club")} and who can book"
    desc = f"{plural(n, 'indoor tennis club')} in {name}" + (f", {ny} where anyone can book a court without joining" if ny else "") + ". Prices, hours, phone numbers and guest rules, with the date we checked."
    items = []
    for i, r in enumerate(sorted(clubs, key=lambda r: [g[0] for g in GROUPS].index(facts(r)["publicPlay"]))):
        f = facts(r); a = parts(r["address"]); z = re.search(r"\d{5}", a[-1])
        t = {"@type": "TennisComplex", "name": r["name"], "address": {k: v for k, v in {"@type": "PostalAddress", "streetAddress": street_of(r["address"]) or None, "addressLocality": town_of(r["address"]), "addressRegion": st, "postalCode": z.group(0) if z else None, "addressCountry": "US"}.items() if v},
             "geo": {"@type": "GeoCoordinates", "latitude": r["lat"], "longitude": r["lon"]}}
        ph = phone(f.get("phone"))
        if ph and ph[1]: t["telephone"] = ph[1].split(";")[0]
        if f.get("website"): t["url"] = f["website"]
        if f["publicPlay"] != "members_only" and HEAD.match(r["facts"].get("nonMemberRate") or ""): t["priceRange"] = price_words(r["facts"]["nonMemberRate"])
        items.append({"@type": "ListItem", "position": i + 1, "item": t})
    ld = {"@context": "https://schema.org", "@graph": [crumbs(("NearTennis", "/"), ("Indoor tennis by state", "/indoor-tennis/"), (name, path_of(st))), {"@type": "ItemList", "name": f"Indoor tennis clubs in {name}", "numberOfItems": n, "itemListElement": items}]}
    out = head(title, desc, path_of(st), ld)
    jump = "".join(f'<a href="#{a}">{mark(k)}<span>{h}</span><b>{len(by[k])}</b></a>' for k, a, h, _ in GROUPS if by[k])
    out += f'''<header class="hero"><div class="wrap"><nav class="bar" aria-label="Site"><a class="brand" href="/" aria-label="NearTennis home">{WORDMARK}</a><a class="up" href="/indoor-tennis/">All states</a></nav>
<div class="cols"><div><h1>Indoor tennis in {esc(name)}</h1><p class="lead">{esc(s1)}</p>{f'<p class="sub">{esc(s2)}</p>' if s2 else ''}{city_line(st)}
<nav class="jump" aria-label="On this page">{jump}</nav><p class="when">Checked {esc(span)}. Each list runs A to Z by town.</p></div>
{state_map(st, clubs)}</div></div></header>
<main class="wrap">
{town_index(clubs)}'''
    first = True
    for k, a, h, blurb in GROUPS:
        if not by[k]: continue
        out += f'<section id="{a}" class="g-{k}"><h2>{mark(k)}{h}</h2><p class="blurb">{esc(blurb)}</p><ul class="clubs">{"".join(club_row(r, two) for r in by[k])}</ul></section>\n'
        if first:
            out += f'<aside class="app"><img src="/assets/app-icon-100.png" alt="" width="56" height="56" loading="lazy"><p><b>See which of these is closest to you</b>The free NearTennis app sorts indoor clubs by drive time. No account needed.</p>{BADGE}</aside>\n'
            first = False
    od = sorted(outdoor_open[st], key=lambda r: town_of(r["address"]).lower())
    if od: out += f'<section id="outdoor"><h2><span>Outdoor clubs that take <span class="nb">non-members</span></span></h2><p class="blurb">{"For when it warms up." if n > 2 else "You can play at these without joining."}</p><ul class="outdoor">{"".join(outdoor_row(r) for r in od)}</ul></section>\n'
    nb = neighbors(st)
    if nb: out += '<section class="near"><h2>Nearby states</h2><p>' + "".join(f'<a href="{path_of(s)}">{esc(NAMES[s])} <span>{len(indoor[s])}</span></a>' for s in nb) + "</p></section>\n"
    return out + "</main>\n" + FOOT

def rents(s):
    k = sum(1 for r in indoor[s] if facts(r)["publicPlay"] == "yes")
    return f"{k or 'none'} rent{'s' if k == 1 else ''} to anyone"

def hub():
    total = sum(len(indoor[s]) for s in PAGES); ty = sum(1 for s in PAGES for r in indoor[s] if facts(r)["publicPlay"] == "yes")
    title = "Indoor tennis clubs by state: where non-members can play"
    desc = f"{total} indoor tennis clubs in {len(PAGES)} states and DC, with which ones let anyone book a court, prices, hours and phone numbers." if "DC" in PAGES else f"{total} indoor tennis clubs in {len(PAGES)} states, with which ones let anyone book a court, prices, hours and phone numbers."
    if "DC" in PAGES: desc = desc.replace(f"in {len(PAGES)} states", f"in {len(PAGES)-1} states")
    ld = {"@context": "https://schema.org", "@graph": [crumbs(("NearTennis", "/"), ("Indoor tennis by state", "/indoor-tennis/"))]}
    rows = "".join(f'<li><a href="{path_of(s)}"><b>{esc(NAMES[s])}</b><span>{plural(len(indoor[s]), "club")}</span><span>{rents(s)}</span></a></li>' for s in PAGES)
    return head(title, desc, "/indoor-tennis/", ld) + f'''<header class="hero"><div class="wrap"><nav class="bar" aria-label="Site"><a class="brand" href="/" aria-label="NearTennis home">{WORDMARK}</a><a class="up" href="/">Club map</a></nav>
<h1>Indoor tennis by state</h1><p class="lead">{total} indoor clubs, and at {ty} of them anyone can book a court without joining. Pick a state for prices, hours and guest rules.</p>{all_cities(city_line(*(s for s in NAMES if s not in PAGES)))}</div></header>
<main class="wrap"><ul class="states">{rows}</ul>
<aside class="app"><img src="/assets/app-icon-100.png" alt="" width="56" height="56" loading="lazy"><p><b>See which club is closest to you</b>The free NearTennis app sorts indoor clubs by drive time. No account needed.</p>{BADGE}</aside></main>
''' + FOOT

def not_found():
    return head("Page not found | NearTennis", "This page isn't here. Look up a club on the map or pick a state.", "/404.html", {"@context": "https://schema.org", "@type": "WebPage", "name": "Page not found"}).replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"') + f'''<header class="hero"><div class="wrap"><nav class="bar" aria-label="Site"><a class="brand" href="/" aria-label="NearTennis home">{WORDMARK}</a><a class="up" href="/indoor-tennis/">All states</a></nav>
<h1>That page isn't here</h1><p class="lead">Look up a club on <a href="/" style="color:inherit">the map</a>, or <a href="/indoor-tennis/" style="color:inherit">pick a state</a> to see every indoor club in it.</p></div></header>
<main class="wrap"></main>
''' + FOOT

def home_numbers():
    """The homepage counts in the browser. The same numbers go in the page itself for anything that reads it without running scripts."""
    yes = [r for r in data["records"] if r["facts"]["indoor"] is True and r["facts"]["publicPlay"] == "yes" and not facts(r).get("hide")]
    states = {state_of(r["address"]) for r in yes} - {None}; ty = len(yes)
    p = ROOT / "index.html"; s = p.read_text()
    for i, v in (("n-net", f"{ty:,}"), ("n-states", str(len(states - {"DC"})))):
        s, k = re.subn(rf'(<b id="{i}">)[^<]*(</b>)', rf"\g<1>{v}\g<2>", s); assert k == 1, i
    s, k = re.subn(r'(<span id="n-states-label">)[^<]*(</span>)', r"\g<1>states" + (" + DC" if "DC" in states else "") + r"\g<2>", s); assert k == 1
    p.write_text(s)

def main():
    out = ROOT / "indoor-tennis"
    old = {p.parent.name for p in out.glob("*/index.html")} if out.exists() else set()
    # A page's date in the sitemap only moves when the page itself changed.
    dates = dict(re.findall(r"<loc>" + re.escape(SITE) + r"([^<]*)</loc><lastmod>([^<]*)<", (ROOT / "sitemap.xml").read_text())) if (ROOT / "sitemap.xml").exists() else {}
    day = str(data["generated"])[:10]
    def put(url, text):
        p = ROOT / url.strip("/") / "index.html"; p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists() or p.read_text() != text: dates[url] = day
        p.write_text(text)
    for s in PAGES:
        put(path_of(s), state_page(s)); old.discard(path_of(s).strip("/").split("/")[-1])
    put("/indoor-tennis/", hub())
    home = (ROOT / "index.html").read_text(); home_numbers()
    if (ROOT / "index.html").read_text() != home: dates["/"] = day
    if old: print("NOT in this build any more (left in place):", sorted(old))
    cities = sorted("/" + str(p.parent.relative_to(ROOT)) + "/" for p in (ROOT / "tennis-courts").glob("**/index.html"))      # written by build_city_pages.py
    urls = ["/", "/indoor-tennis/"] + [path_of(s) for s in PAGES] + cities + ["/support.html"]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc>" + (f"<lastmod>{dates.get(u, day)}</lastmod>" if "indoor-tennis" in u or u == "/" else "") + "</url>\n" for u in urls) + "</urlset>\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    (ROOT / "404.html").write_text(not_found())
    small = {NAMES[s]: len(v) for s, v in indoor.items() if s not in PAGES}
    print(f"{len(PAGES)} state pages, {sum(len(indoor[s]) for s in PAGES)} indoor clubs. Too few for a page: {small}")
if __name__ == "__main__": main()
