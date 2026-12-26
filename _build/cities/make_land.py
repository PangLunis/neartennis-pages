# /// script
# requires-python = ">=3.11"
# dependencies = ["shapely>=2"]
# ///
"""Land inside a city's limits, for the map on its page. Census TIGERweb (public domain): city limits minus lakes, rivers and sea.
Run: uv run _build/cities/make_land.py LIMITS.geojson WATER.geojson OUT.geojson [DETAIL], DETAIL in degrees, 0.0002 unless the city is big"""
import json, sys
from shapely.geometry import shape, mapping
from shapely.ops import unary_union
from shapely import set_precision
lim, wat, out = sys.argv[1:4]; detail = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0002
g = shape(json.load(open(lim))["features"][0]["geometry"]).buffer(0)
w = unary_union([shape(f["geometry"]).buffer(0) for f in json.load(open(wat))["features"] if f["geometry"] and float(f["properties"].get("AREAWATER") or 0) > 60000])
land = g.difference(w).simplify(detail)
parts = [p for p in (land.geoms if land.geom_type == "MultiPolygon" else [land]) if p.area > 2e-6]
from shapely.geometry import MultiPolygon
json.dump({"type": "Feature", "properties": {"source": "US Census Bureau TIGERweb"}, "geometry": mapping(set_precision(MultiPolygon(parts), 0.00001))}, open(out, "w"), separators=(",", ":"))
print(len(parts), "pieces of land")
