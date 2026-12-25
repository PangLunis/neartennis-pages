#!/usr/bin/env python3
"""Tell Bing (and the search engines that share its list) which pages are new or changed.

The key is public by design: a text file at the root of the site that proves the list comes from us.
Run it after a publish. Without --send it only shows what it would send.
"""
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOST = "neartennis.com"
key = next(p.stem for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem))
urls = re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text())
assert urls and all(u.startswith(f"https://{HOST}/") for u in urls)
body = {"host": HOST, "key": key, "keyLocation": f"https://{HOST}/{key}.txt", "urlList": urls}

if "--send" not in sys.argv:
    print(f"would send {len(urls)} pages, first {urls[0]}, last {urls[-1]}")
    sys.exit()
live = urllib.request.urlopen(body["keyLocation"], timeout=20).read().decode().strip()
if live != key:
    sys.exit("the key file isn't live yet")
req = urllib.request.Request(
    "https://www.bing.com/indexnow",
    json.dumps(body).encode(),
    {"Content-Type": "application/json; charset=utf-8"},
)
with urllib.request.urlopen(req, timeout=30) as r:
    print(f"{len(urls)} pages sent, answer {r.status}")
