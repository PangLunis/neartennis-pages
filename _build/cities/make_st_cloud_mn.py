"""St. Cloud, Minnesota public courts -> _build/cities/mn-st-cloud.json, which build_city_pages.py reads.
Counts: the park table in the city's 2025 parks annual report (as of March 31, 2026) says which parks have tennis; we counted the courts on aerial photos from July 28 and September 26, 2025. Lights: the city says nothing about lights at the tennis courts and we couldn't confirm any, so none are claimed.
The table lists tennis at 11 parks. Four aren't counted because no clear tennis lines show on either photo (looked twice): Central, Lions, Seberger, Southwood Heights.
Cimarron and McKinley have extra lines we couldn't identify, so no pickleball lines are claimed. All pages read Dec 31, 2026. Pins are ours (the middle of the courts).
Re-check spring 2027: those four parks, the worn courts (Wilson, McKinley, Cimarron), Sta FIT's rates each September, the university's membership prices each August.
Run: python3 -I _build/cities/make_st_cloud_mn.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = "https://www.ci.stcloud.mn.us/"
F = S + "Facilities/Facility/Details/"
TABLE = S + "ArchiveCenter/ViewFile/Item/2348"
PB = S + "205/Pickleball"
STA = "https://www.stafitnow.com/indoor-tennis-pickleball-facility"
SCSU = "https://www.stcloudstate.edu/campusrec/"
GOOD, WORN = "Courts with clear lines", "Courts with worn lines"

# name, lat, lon, address, zip, courts, city page, note
ROWS = {
GOOD: [
  ("Hester Park", 45.5720075, -94.1683308, "1020 6th Ave N", "56303", 2, None, "On the west side of the Mississippi, north of downtown"),
  ("Riverside Park", 45.5481192, -94.1432023, "1725 Kilian Blvd", "56304", 2, "Riverside-Park-25", None),
  ("Centennial Park", 45.569075, -94.17921, "1725 Centennial Dr", "56303", 1, None, "Beside the basketball court"),
  ("Rotary West Park", 45.543301, -94.187267, "1507 Goettens Way", "56301", 1, None, "Next to the splash pad"),
], WORN: [
  ("Wilson Park", 45.5738196, -94.161743, "625 Riverside Dr NE", "56304", 2, "Wilson-Park-24", "Very faint lines"),
  ("Cimarron Park", 45.5195065, -94.1685589, "3112 Crescent Ridge Trail", "56301", 1, None, "Has other lines painted on it too"),
  ("McKinley Park", 45.5482721, -94.1740554, "1009 McKinley Pl S", "56301", 1, None, "Has other lines painted on it too"),
]}
OFF = {
  "Central Park, Lions Park, Seberger Park, Southwood Heights Park": "The city lists tennis, but we saw no clear tennis lines on 2025 photos",
  "Carlin Park": "The court is gone",
  "West Whitney Park": "No tennis court now",
  "Woodland Hills Park": "Basketball hoops, no tennis lines",
  "Apollo High, Technical High, South Junior High, Talahi and Oak Hill schools": "No word on public hours",
  "St. Cloud State University outdoor courts": "No word on public hours",
  "Waite Park and Sartell courts": "Outside the city",
}
parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, z, courts, slug, note in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "zip": z, "courts": courts, "lit": 0, "lights": False, "reserve": 0, "walkon": 0}
        if slug: r["url"] = F + slug
        if note: r["note"] = note
        parks.append(r)

city = {"city": "St. Cloud", "state": "MN", "gov": "the City of St. Cloud", "checked": "2026-12-31", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {a: "St. Cloud" for a in ROWS},
  "words": {"title": "Public tennis courts in St. Cloud, Minnesota: map and indoor courts",
    "desc": "{courts} public tennis courts at {parks} city parks in St. Cloud, Minnesota: which have clear lines, which are worn, and where to play indoors in winter. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks in St. Cloud, Minnesota. Hester Park and Riverside Park have two each with clear lines.",
    "sub": "We found no fee and no booking page for the city's tennis courts. In winter there are indoor courts just north of the city and at St. Cloud State."},
  "indoor_pages": [["Minnesota", "/indoor-tennis/minnesota/"]],
  "book": {"url": S, "text": "City of St. Cloud", "phone": "320-255-7276", "more": [["Pickleball courts", PB]]},
  "rules": [
    ["Hours", "City parks are open 6 a.m. to 10 p.m. every day."],
    ["Cost and booking", "We found no fee and no booking page for the tennis courts. The parks office is at 320-255-7276."],
    ["Lights", "The city doesn't say whether any tennis court has lights, and we couldn't confirm any on aerial photos. Plan to play in daylight."],
    ["Worn courts", "The lines at Wilson Park were very faint in September 2025. The courts at Cimarron Park and McKinley Park look worn too. For a match, start with Hester, Riverside, Centennial or Rotary West."],
    ["Check before you go", "The city also lists tennis at Central, Lions, Seberger and Southwood Heights parks. We saw no clear tennis lines there on photos from 2025, so we didn't count them. Call the parks office if one of them is your closest."],
    ["Schools and the university", "Apollo High, Technical High and St. Cloud State have outdoor courts. We found no public hours for them, so they aren't counted here."],
    ["Pickleball", "Calvary Hill Park and the Whitney Sports Complex have free pickleball courts, open 8 a.m. to dusk from mid-April to mid-October. A new complex with eight courts opened at Whitney in October 2026."],
    ["Indoor courts at Stā FIT", "Five courts in Sartell, just north of the city. If you aren't a member you can book for the same day only. From fall to spring a court is $36 an hour from 8 a.m. to 3 p.m., $46 from 3 to 8 p.m. on weekdays and $32 after 8 p.m. on weekdays. Each guest pass is $10. Before 8 a.m. it's $28 with no guest pass."],
    ["Indoor courts at St. Cloud State", "The Fieldhouse has six indoor courts, shared with basketball and volleyball. You need a Campus Recreation membership, which any adult can buy: $90 a semester or $160 a year. Call 320-308-3325 to ask when the tennis nets can go up."]],
  "sources": [["parks report, with a table of every park", TABLE], ["Riverside Park", F + "Riverside-Park-25"], ["Wilson Park", F + "Wilson-Park-24"], ["city pickleball courts", PB], ["new pickleball courts at Whitney", "https://wjon.com/st-cloud-pickleball-complex-opens/"], ["Stā FIT court rates", STA], ["St. Cloud State Fieldhouse", SCSU + "facilities/fieldhouse.aspx"], ["St. Cloud State memberships", SCSU + "memberships/default.aspx"]],
  "source_from": "the City of St. Cloud, Stā FIT and St. Cloud State University",
  "source_note": "The city says which parks have tennis but not how many courts, so we counted them on aerial photos from July and September 2025.",
  "sources_differ": ["Central, Lions, Seberger and Southwood Heights parks: the city's table lists tennis, but we saw no clear tennis lines on the photos."],
  "labels": [["Division St", 45.5533, -94.1935], ["33rd Ave N", 45.5705, -94.1982], ["Hwy 10", 45.5615, -94.1345], ["33rd St S", 45.5151, -94.1876], ["Cooper Ave S", 45.5320, -94.1772]],
  "parks": parks, "schools": [], "left_off": OFF}
got = (sum(r["courts"] for r in parks), len(parks), sum(r["lit"] for r in parks), sum(r.get("pickleball", 0) for r in parks))
assert got == (10, 7, 0, 0), got
(HERE / "mn-st-cloud.json").write_text(json.dumps(city, indent=1, ensure_ascii=False) + "\n")
print(got[0], "courts,", got[1], "parks")
