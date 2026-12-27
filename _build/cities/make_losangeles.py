"""City of Los Angeles Recreation and Parks courts -> _build/cities/ca-los-angeles.json, which build_city_pages.py reads.
Parks, addresses and lights: the city's pay tennis and open play (free) lists and its page for each park. Free courts on Griffith Park Drive: the city's Griffith Park activities page.
Prices: the city's pay tennis page, "Effective July 1, 2026". Booking: the same page and its tennis permits page.
Courts were counted by eye on aerial photos from April 8 and 9, 2026. Pins are ours. All read Dec 26, 2026.
County parks, other cities' courts and private courts inside the outline are left out.
Run: python3 -I _build/cities/make_losangeles.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SITE = "https://www.laparks.org"
PAY, FREE = SITE + "/sports/tennis/pay", SITE + "/sports/tennis/free"
PERMITS, GRIFFITH = SITE + "/node/996", "https://laparks.org/griffithpark/activities"
RESERVE = "https://recreation.parks.lacity.gov/discover-activities?reserve=true&location="
CENTERS, WEST, CENTRAL, VALLEY, SOUTH, HARBOR = "Pay courts", "Westside", "Central and northeast", "San Fernando Valley", "South Los Angeles", "Harbor"
Y, N, U = True, False, None      # lights: the city's pages say yes, say no, or don't say
PICKLE = "2 pickleball courts beside them"
FEE = "$10 to $14 an hour"

# name, lat, lon, address, courts, lights, courts with pickleball lines, note, the city's page, then phone and booking name for pay courts
ROWS = {CENTERS: [
  ("Balboa Tennis Courts", 34.17348, -118.50203, "5651 Balboa Blvd, Encino", 14, Y, 0, FEE + ". 8 pickleball courts beside them", "/sports/tennis/facility/balboa", "818-995-6570", "BalboaPayTennis"),
  ("Cheviot Hills Tennis Courts", 34.04394, -118.40681, "2551 Motor Ave", 14, Y, 0, FEE, "/sports/tennis/facility/cheviot-hills", "310-836-8879", "Cheviot Hills Pay Tennis"),
  ("Griffith Park, Riverside Drive", 34.11688, -118.27001, "3401 Riverside Dr", 12, Y, 0, FEE, "/node/991", "323-661-5318", "Riverside Courts Pay Tennis"),
  ("Griffith Park, Vermont Canyon", 34.12108, -118.29324, "2715 Vermont Canyon Rd", 12, N, 0, FEE + ". No lights", "/node/993", "323-664-3521", "Vermont Canyon Pay Tennis"),
  ("Palisades Tennis Courts", 34.04127, -118.52415, "851 Alma Real Dr, Pacific Palisades", 8, Y, 0, "The park is being rebuilt after the January 2025 fire. Check with the city before you go", "/reccenter/palisades", "310-230-0495", "Palisades RC"),
  ("Poinsettia Tennis Courts", 34.08808, -118.34895, "7341 Willoughby Ave", 8, Y, 0, FEE, "/sports/tennis/facility/poinsettia", "323-876-5237", "Poinsettia Pay Tennis"),
  ("Van Nuys-Sherman Oaks Tennis Courts", 34.16118, -118.44373, "14201 Huston St, Sherman Oaks", 8, Y, 2, FEE + ". " + PICKLE, "/node/992", "213-268-1920", "VNSO Pay Tennis"),
  ("Westchester Tennis Courts", 33.95932, -118.41521, "7000 W Manchester Ave", 8, Y, 2, FEE, "/node/994", "310-338-1260", "Westchester Pay Tennis"),
  ("Westwood Tennis Courts", 34.05445, -118.44653, "1350 Sepulveda Blvd", 8, Y, 2, FEE + ". One city page says closed on weekdays, another says open 5 to 9 pm, so call first", "/node/995", "310-575-8299", "Westwood Pay Tennis"),
], WEST: [
  ("Barrington Recreation Center", 34.06084, -118.46906, "333 S Barrington Ave", 4, Y, 4, None, "/node/36"),
  ("Bill Rosendahl Del Rey Park", 33.98377, -118.43099, "4601 Alla Rd", 2, U, 0, "Also called Glen Alla Park. 3 smaller paddle tennis courts beside them", "/node/315"),
  ("Mar Vista Recreation Center", 34.01869, -118.42612, "11430 Woodbine Ave", 6, Y, 0, None, "/node/108"),
  ("Penmar Recreation Center", 34.0072, -118.45618, "1341 Lake St, Venice", 6, Y, 2, None, "/node/127"),
  ("Rustic Canyon Recreation Center", 34.03927, -118.51428, "601 Latimer Rd, Pacific Palisades", 6, N, 0, "No lights", "/node/143"),
  ("Stoner Recreation Center", 34.03839, -118.45488, "1835 Stoner Ave", 6, U, 0, "Courts 1 to 3 are mainly for park programs. Courts 4 to 6 are first come, first served, one hour if others are waiting", "/node/157"),
], CENTRAL: [
  ("Eagle Rock Recreation Center", 34.14266, -118.18702, "1100 Eagle Vista Dr", 3, N, 0, "No lights", "/node/61"),
  ("Echo Park Recreation Center", 34.0689, -118.26059, "1632 Bellevue Ave", 6, Y, 0, None, "/node/62"),
  ("El Sereno Recreation Center", 34.07589, -118.18212, "4721 Klamath Pl", 2, Y, 0, "Basketball lines too", "/node/64"),
  ("Glassell Park Recreation Center", 34.11545, -118.2341, "3650 Verdugo Rd", 2, Y, 0, None, "/node/75"),
  ("Griffith Park, Griffith Park Drive", 34.13322, -118.28263, "Park Center, near the Merry-Go-Round", 4, Y, 0, "One set or one hour if others are waiting. Surface looked worn", GRIFFITH),
  ("Hermon Park", 34.10537, -118.18587, "5566 Via Marisol", 11, Y, 0, "Arroyo Seco Park on the city's tennis list", "/node/246"),
  ("Lincoln Park", 34.06783, -118.19899, "3501 Valley Blvd", 4, N, 0, "No lights. 2 courts looked worn", "/node/103"),
  ("Montecito Heights Recreation Center", 34.09586, -118.20423, "4545 Homer St", 1, N, 0, "No lights. 2 pickleball courts beside it", "/node/111"),
  ("Queen Anne Recreation Center", 34.05154, -118.33214, "1240 West Blvd", 4, Y, 0, None, "/node/129"),
  ("Rio de Los Angeles State Park", 34.10081, -118.23669, "1900 N San Fernando Rd", 2, Y, 0, None, "/reccenter/rio-de-los-angeles-state"),
  ("Shatto Recreation Center", 34.06736, -118.29026, "3191 W 4th St", 4, Y, 0, None, "/node/148"),
  ("Sycamore Grove Park", 34.10146, -118.2015, "4702 N Figueroa St", 2, Y, 0, None, "/node/442"),
  ("Yosemite Recreation Center", 34.13306, -118.20733, "1840 Yosemite Dr", 2, Y, 0, None, "/node/180"),
], VALLEY: [
  ("Branford Recreation Center", 34.23292, -118.42272, "13310 Branford St, Arleta", 2, Y, 0, None, "/node/42"),
  ("Chatsworth Park South", 34.26034, -118.6161, "22360 Devonshire St, Chatsworth", 1, U, 0, "2 pickleball courts beside it", "/reccenter/chatsworth"),
  ("Dearborn Park", 34.23685, -118.50777, "17141 Nordhoff St, Northridge", 2, Y, 0, None, "/park/dearborn"),
  ("Encino Park", 34.16146, -118.50308, "16953 Ventura Blvd, Encino", 2, U, 0, None, "/node/493"),
  ("Granada Hills Recreation Center", 34.2614, -118.49754, "16730 Chatsworth St, Granada Hills", 4, Y, 1, "Also called Petit Park", "/reccenter/granada-hills-recreation-center-aka-petit-park"),
  ("John Quimby Park", 34.19913, -118.5876, "7008 De Soto Ave, Canoga Park", 2, N, 0, "No lights", "/node/406"),
  ("Knapp Ranch Park", 34.18902, -118.65834, "25000 Kittridge St, West Hills", 4, Y, 0, None, "/node/344"),
  ("Lake View Terrace Recreation Center", 34.2758, -118.37149, "11075 Foothill Blvd, Lake View Terrace", 2, Y, 0, None, "/node/98"),
  ("Lanark Recreation Center", 34.21697, -118.60207, "21816 Lanark St, Canoga Park", 4, Y, 0, None, "/node/99"),
  ("McGroarty Park", 34.25111, -118.29776, "7570 McGroarty Terrace, Tujunga", 1, N, 0, "No lights", "/park/mcgroarty"),
  ("North Hollywood Recreation Center", 34.16631, -118.37985, "5301 Tujunga Ave, North Hollywood", 5, Y, 0, None, "/node/116"),
  ("Northridge Recreation Center", 34.25265, -118.53356, "18300 Lemarsh St, Northridge", 4, Y, 0, None, "/node/118"),
  ("Panorama Recreation Center", 34.22823, -118.44096, "8600 Hazeltine Ave, Panorama City", 4, N, 0, "No lights", "/node/124"),
  ("Reseda Recreation Center", 34.18718, -118.53289, "18411 Victory Blvd, Reseda", 4, Y, 0, None, "/node/134"),
  ("Ritchie Valens Recreation Center", 34.26618, -118.43886, "10736 Laurel Canyon Blvd, Pacoima", 2, Y, 0, None, "/reccenter/ritchie-valens"),
  ("Runnymede Park", 34.20506, -118.57292, "20200 Runnymede St, Winnetka", 4, N, 0, "No lights", "/node/417"),
  ("Sepulveda Recreation Center", 34.22867, -118.4581, "8801 Kester Ave, Panorama City", 4, Y, 0, None, "/node/146"),
  ("Studio City Recreation Center", 34.15257, -118.40753, "12621 Rye St, Studio City", 4, N, 0, "No lights", "/node/38"),
  ("Sun Valley Recreation Center", 34.2186, -118.3729, "8133 Vineland Ave, Sun Valley", 2, Y, 0, None, "/node/158"),
  ("Sunland Recreation Center", 34.26118, -118.32345, "8651 Foothill Blvd, Sunland", 2, Y, 0, None, "/node/159"),
  ("Sylmar Recreation Center", 34.3084, -118.44724, "13109 Borden Ave, Sylmar", 2, Y, 0, None, "/reccenter/sylmar"),
  ("Valley Plaza Recreation Center", 34.1891, -118.40035, "12240 Archwood St, North Hollywood", 4, Y, 0, None, "/node/164"),
  ("Van Nuys Recreation Center", 34.19561, -118.44456, "14301 Vanowen St, Van Nuys", 2, Y, 0, None, "/node/167"),
  ("Victory-Vineland Recreation Center", 34.1878, -118.37307, "11112 Victory Blvd, North Hollywood", 1, Y, 1, None, "/node/170"),
  ("Woodland Hills Recreation Center", 34.17589, -118.61074, "5858 Shoup Ave, Woodland Hills", 2, U, 0, None, "/node/149"),
], SOUTH: [
  ("Algin Sutton Recreation Center", 33.95795, -118.28603, "8800 S Hoover St", 2, Y, 0, None, "/node/7"),
  ("Arthur Ashe Center", 34.02217, -118.34965, "5001 Rodeo Rd", 12, Y, 0, "At the Rancho Cienega sports complex", "/node/1050"),
  ("Green Meadows Recreation Center", 33.95623, -118.26883, "431 E 89th St", 2, Y, 0, None, "/node/77"),
  ("Jackie Tatum/Harvard Recreation Center", 33.98364, -118.30307, "1535 W 62nd St", 8, Y, 0, None, "/node/90"),
  ("Jim Gilliam Recreation Center", 34.01419, -118.35496, "4000 S La Brea Ave", 4, Y, 0, None, "/node/91"),
  ("Loren Miller Recreation Center", 34.03057, -118.30359, "2717 Halldale Ave", 2, Y, 0, None, "/node/105"),
  ("Martin Luther King Jr. Park", 34.013, -118.30799, "3916 S Western Ave", 1, Y, 0, None, "/park/martin-luther-king-jr"),
  ("Ross Snyder Recreation Center", 34.00884, -118.24682, "1501 E 41st St", 2, Y, 0, None, "/node/141"),
  ("St. Andrews Recreation Center", 33.95963, -118.31159, "8701 S St. Andrews Pl", 3, Y, 1, None, "/node/154"),
  ("Van Ness Recreation Center", 33.9907, -118.31769, "5720 2nd Ave", 2, Y, 0, None, "/node/165"),
], HARBOR: [
  ("Banning Recreation Center", 33.79098, -118.25687, "1331 Eubank St, Wilmington", 4, Y, 4, None, "/node/34"),
  ("Daniels Field", 33.73305, -118.29655, "845 W 12th St, San Pedro", 4, Y, 0, None, "/node/54"),
  ("Peck Park", 33.75125, -118.30603, "560 N Western Ave, San Pedro", 4, U, 0, "8 pickleball courts beside them", "/node/399"),
]}
OFF = {"109th Street Recreation Center": "on the city's free list; no tennis court on the photo", "Lafayette Park": "on the city's free list; soccer now", "Oakwood Recreation Center": "on the city's free list; basketball only",
  "Hazard Recreation Center": "on the city's free list; two old courts now painted for basketball, no clear nets", "Elysian Park": "courts seen at two spots, but the city's page doesn't mention tennis",
  "El Cariso Park and Jesse Owens Park": "county parks", "Playa Vista courts": "not on the city's lists", "Oberrieder Park": "small court, not tennis size", "Venice Beach": "small paddle tennis courts", "Oakridge Estate Park": "clay court without lines or a net"}

parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, courts, lights, pickle, note, page, *pay in rows:
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "courts": courts, "lit": courts if lights else 0, "reserve": 0, "walkon": 0, "url": page if page.startswith("http") else SITE + page}
        if lights: r["lights"] = True
        if pickle: r["pickleball"] = pickle
        if note: r["note"] = note
        if pay: r["phone"], r["book"] = pay[0], RESERVE + pay[1].replace(" ", "%20")
        parks.append(r)
pay_courts = sum(r["courts"] for r in parks if r["area"] == CENTERS)

city = {"city": "Los Angeles", "state": "CA", "gov": "the City of Los Angeles", "checked": "2026-12-26", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {a: "Los Angeles" for a in ROWS},
  "words": {"title": "Public tennis courts in Los Angeles: map, lights, how to reserve",
    "desc": "{courts} public tennis courts at {parks} city parks in Los Angeles, CA: which are free, which you can reserve, and which have lights. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks.", "sub": f"{pay_courts} are pay courts you can reserve, from $10 an hour. The city's other courts are free, first come, first served."},
  "book": {"url": PAY, "text": "Reserve a pay court", "phone": "323-644-3536", "more": [["Free courts list", FREE]]},
  "rules": [
    ["Reserving", "The city's pay courts can be reserved online, up to a week ahead and until an hour before. You can change or cancel until 11:55 pm the night before. For permits and questions, call 323-644-3536."],
    ["Price", "Pay courts cost $10 an hour on weekdays before 4 pm, and $14 after 4 pm, on weekends and on holidays. The city set these prices on July 1, 2026. An older page on its site still shows lower ones."],
    ["Free courts", "The city says its open play courts are free and first come, first served. Six parks here aren't on its free list, but their own pages mention tennis: Chatsworth, Dearborn, Granada Hills, Martin Luther King Jr., McGroarty and Sylmar."],
    ["Hours", "Each pay court keeps its own hours, and they change with the season. Some open only in the evening on weekdays, so check before you go."],
    ["Lights", "Parks marked with lights are the ones the city's own pages say have them. We haven't checked that they all work."],
    ["Not counted here", "Los Angeles County parks and nearby cities such as Santa Monica, Beverly Hills and Burbank have courts of their own."]],
  "sources": [["The city's pay tennis page", PAY], ["its free courts list", FREE], ["its reservation rules", PERMITS], ["its Griffith Park page", GRIFFITH]],
  "source_note": "Each park's own page is linked above. Four parks on the city's free list no longer have a tennis court we could see, so we counted what is there on aerial photos from April 2026.",
  "labels": [["Downtown", 34.0450, -118.2500], ["Hollywood", 34.1000, -118.3270], ["Venice", 33.9900, -118.4600], ["Westwood", 34.0650, -118.4400], ["Van Nuys", 34.1850, -118.4600], ["Northridge", 34.2300, -118.5400], ["Woodland Hills", 34.1650, -118.6200], ["Sylmar", 34.3050, -118.4300], ["Eagle Rock", 34.1380, -118.2100], ["LAX", 33.9420, -118.4080], ["San Pedro", 33.7400, -118.2900], ["Watts", 33.9400, -118.2430]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); names = {r["name"].split(",")[0] for r in parks}
assert (courts, len(names), len(parks), pay_courts) == (289, 64, 66, 92), (courts, len(names), len(parks), pay_courts)
(HERE / "ca-los-angeles.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(names), "parks", len(parks), "rows", courts, "courts", sum(1 for r in parks if r["lit"]), "rows with lights", sum(r["lit"] for r in parks), "lit", {a: sum(x[4] for x in v) for a, v in ROWS.items()})
