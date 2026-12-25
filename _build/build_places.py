"""Town and ZIP tables for the home page's search, from the Census Bureau's public-domain gazetteer.
Usage: python3 -I _build/build_places.py FOLDER_WITH_THE_THREE_ZIPS
  2024_Gaz_place_national.zip, 2024_Gaz_cousubs_national.zip, 2024_Gaz_zcta_national.zip, saved as place.zip, cousubs.zip, zcta.zip
Writes assets/towns.txt  one line per state: ST|Town,lat*100,-lon*100;Town,...
       assets/zips.txt   one line per first three digits: 017|21,4226,7146;...
"""
import io, re, sys, zipfile
from pathlib import Path
src, out = Path(sys.argv[1]), Path(__file__).resolve().parent.parent / "assets"
STATES = set("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split())
# Where a "town" or "township" is what people call home, not only a line on a county map.
TOWNS = set("CT MA ME NH RI VT NY NJ PA MI".split())
END = re.compile(r"\s+(city and borough|consolidated government|metropolitan government|metro government|unified government|"
                 r"urban county|municipality|city|town|township|charter township|village|borough|CDP|plantation|gore|location)$")

def rows(name):
    z = zipfile.ZipFile(src / f"{name}.zip")
    t = io.TextIOWrapper(z.open(z.namelist()[0]), encoding="utf-8")
    head = [h.strip() for h in next(t).split("\t")]
    for line in t: yield dict(zip(head, (c.strip() for c in line.split("\t"))))

def clean(n):
    n = re.sub(r"\s*\(balance\)$", "", n)
    n = END.sub("", END.sub("", n)) if n.endswith("charter township") else END.sub("", n)
    n = {"Nashville-Davidson metropolitan government": "Nashville", "Nashville-Davidson": "Nashville", "Urban Honolulu": "Honolulu",
         "Louisville/Jefferson County": "Louisville", "Lexington-Fayette": "Lexington", "Augusta-Richmond County": "Augusta",
         "Athens-Clarke County": "Athens", "Macon-Bibb County": "Macon"}.get(n, n)
    return re.sub(r"[;,|]", " ", n)

def pt(r): return round(float(r["INTPTLAT"]) * 100), round(-float(r["INTPTLONG"]) * 100)

towns = {}
for r in rows("place"):
    if r["USPS"] in STATES: towns.setdefault((r["USPS"], "Boise" if r["NAME"] == "Boise City city" and r["USPS"] == "ID" else clean(r["NAME"])), pt(r))
for r in rows("cousubs"):
    if r["USPS"] in TOWNS and r["FUNCSTAT"] == "A": towns.setdefault((r["USPS"], clean(r["NAME"])), pt(r))
by = {}
for (s, n), (la, lo) in sorted(towns.items()): by.setdefault(s, []).append(f"{n},{la},{lo}")
(out / "towns.txt").write_text("\n".join(f"{s}|" + ";".join(v) for s, v in sorted(by.items())))
z = {}
for r in rows("zcta"):
    g = r["GEOID"]; la, lo = pt(r)
    if g[:2] in ("00",) and g[:3] in ("006", "007", "008", "009") or g[:3] == "969": continue   # not a US state
    z.setdefault(g[:3], []).append(f"{g[3:]},{la},{lo}")
(out / "zips.txt").write_text("\n".join(f"{p}|" + ";".join(v) for p, v in sorted(z.items())))
print(len(towns), "towns in", len(by), "states;", sum(map(len, z.values())), "ZIP codes")
