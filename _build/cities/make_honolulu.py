"""City and County of Honolulu Department of Parks and Recreation courts -> _build/cities/hi-honolulu.json, which build_city_pages.py reads.
Parks, court counts, lights, backboards, phones and court rules: the city's tennis page. Addresses and districts: its page of parks. Closed hours: its park hours page.
Pickleball: its pickleball page, which also names 'Ewa Mahiko's tennis courts. Permits: its park permit page.
Every court was counted by eye on aerial photos from December 2024 to July 2025. The city says 198 at 48 parks; we count 196 there (Ka'ala 1, not 2; Moanalua 2, not 3), plus 4 at 'Ewa Mahiko and 1 at Geiger. Pins are ours. All read Dec 26, 2026.
School, military, condo and association courts are left out.
Run: python3 -I _build/cities/make_honolulu.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
DPR = "https://www.honolulu.gov/dpr/"
TENNIS, PICKLE, HOURS, PARKS, PERMIT = (DPR + p + "/" for p in ("tennis-courts", "pickleball-courts", "park-closure-hours", "our-parks", "park-use-permit"))
EAST, WEST, LEE, WIND, CENTRAL = "East Honolulu", "West Honolulu to ʻAiea", "Leeward Oʻahu", "Windward and North Shore", "Central Oʻahu"
Y, P, U = True, "partial", None      # lights on the city's tennis list: yes, "partial", or none listed
B, N = True, False                   # backboard: the * on the city's tennis list
TWO = "The city's tennis list shows no lights here, but its pickleball list does"

# name, lat, lon, address, town, courts, lights, backboard, phone, note, park page
ROWS = {EAST: [
  ("ʻĀina Haina Community Park", 21.27902, -157.75776, "827 West Hind Drive", "Honolulu", 2, Y, N, "808-768-6716"),
  ("Donald A. Andrews Diamond Head Tennis Center", 21.26302, -157.8179, None, "Honolulu", 10, U, N, "808-768-4623", "Lines for 5 pickleball courts. " + TWO),
  ("Hahaʻione Valley Neighborhood Park", 21.30332, -157.70911, None, "Honolulu", 2, U, N, "808-768-6718", "Near Kahena Street in Hawaiʻi Kai"),
  ("Kāhala Community Park", 21.27279, -157.78371, "4495 Pahoa Avenue", "Honolulu", 2, U, N, "808-768-6710"),
  ("Kaimukī Community Park", 21.28313, -157.80129, "3521 Waiʻalae Avenue", "Honolulu", 2, Y, B, "808-768-6722"),
  ("Kānewai Community Park", 21.29374, -157.8117, "2695 Dole Street", "Honolulu", 2, U, N, "808-768-6724"),
  ("Kapāolono Community Park", 21.27626, -157.80299, "701 11th Avenue", "Honolulu", 2, Y, N, "808-768-6711"),
  ("Kapiʻolani Park", 21.26667, -157.82067, None, "Honolulu", 4, Y, N, "808-768-4623", "Across from the aquarium", DPR + "kapiolani-regional-park/"),
  ("Kīlauea District Park", 21.26909, -157.79478, "4109 Kīlauea Avenue", "Honolulu", 4, Y, N, "808-768-6713"),
  ("Koko Head District Park", 21.27785, -157.69555, "423 Kaumakani Street", "Honolulu", 6, Y, B, "808-768-6718"),
  ("Kuliʻouʻou Neighborhood Park", 21.29593, -157.72475, None, "Honolulu", 2, U, N, "808-768-8948", "Near Kuliʻouʻou Road"),
  ("Mānoa Valley District Park", 21.31511, -157.80968, "2721 Kaʻaipū Avenue", "Honolulu", 5, Y, B, "808-768-6704"),
  ("Maunalani Community Park", 21.29566, -157.79009, None, "Honolulu", 1, U, B, "808-768-6727", "Near the top of Wilhelmina Rise"),
  ("Niu Valley Neighborhood Park", 21.28441, -157.74142, None, "Honolulu", 2, U, N, "808-768-8948", "Near Hawaiʻi Loa Street"),
  ("Pālolo Valley District Park", 21.29892, -157.79618, "2007 Pālolo Avenue", "Honolulu", 2, U, N, "808-768-6727"),
  ("Petrie Community Park", 21.27629, -157.79103, None, "Honolulu", 2, Y, B, "808-768-6713", "Near Harding Avenue"),
], WEST: [
  ("ʻAiea District Park", 21.3838, -157.92915, "99-350 ʻAiea Heights Drive", "ʻAiea", 2, Y, B, "808-768-6736", "Lines for 3 pickleball courts"),
  ("Ala Moana Regional Park", 21.29118, -157.85082, "1201 Ala Moana Boulevard", "Honolulu", 10, Y, B, "808-768-4604", "Plus a practice court with pickleball lines", DPR + "ala-moana-regional-park/"),
  ("Ala Puʻumalu Community Park", 21.35641, -157.90424, "1575 Ala Puʻumalu Street", "Honolulu", 4, U, N, "808-768-6738", "Park closes at 8 pm"),
  ("Hālawa District Park", 21.37458, -157.91562, "99-795 ʻIwaʻiwa Street", "ʻAiea", 2, Y, B, "808-768-6751"),
  ("Kalākaua District Park", 21.32826, -157.87757, "720 McNeill Street", "Honolulu", 4, Y, B, "808-768-6757"),
  ("Kalihi Valley District Park", 21.34312, -157.8699, "1911 Kamehameha IV Road", "Honolulu", 3, Y, B, "808-768-8962"),
  ("Kamāmalu Neighborhood Park", 21.31328, -157.85471, None, "Honolulu", 2, U, N, "808-768-6765"),
  ("Keʻehi Lagoon Beach Park", 21.33086, -157.90107, None, "Honolulu", 8, Y, B, "808-768-6749", "Near Lagoon Drive. 12 pickleball courts beside them"),
  ("Makiki District Park", 21.30273, -157.83684, "1527 Keʻeaumoku Street", "Honolulu", 4, Y, B, "808-768-9290"),
  ("Moanalua Community Park", 21.35074, -157.89419, "2900 Moanalua Road", "Honolulu", 2, Y, B, "808-768-6754", "The city's list says 3. We see 2 on a photo from May 2025"),
], LEE: [
  ("Asing Community Park", 21.35204, -158.02533, "91-1450 Renton Road", "ʻEwa Beach", 4, Y, N, "808-768-6769"),
  ("Bill Balfour Jr. Waipahū District Park", 21.38834, -158.00035, "94-230 Paiwa Street", "Waipahū", 4, Y, B, "808-768-6798"),
  ("ʻEwa Beach Community Park", 21.31497, -158.00684, "91-955 North Road", "ʻEwa Beach", 4, Y, B, "808-768-6770"),
  ("ʻEwa Mahiko District Park", 21.33776, -158.03666, "91-1145 Renton Road", "ʻEwa Beach", 4, U, N, "808-768-6771", "Lines for 8 pickleball courts. Only the city's pickleball list has these courts, not its tennis list"),
  ("Geiger Community Park", 21.33374, -158.02844, None, "ʻEwa Beach", 1, U, N, None, "Near Kapolei Parkway. Not on the city's tennis list, but we see it on a photo from March 2025"),
  ("Hoʻaeʻae Community Park", 21.39062, -158.02658, "94-709 Kaʻaholo Street", "Waipahū", 4, Y, N, "808-768-6802"),
  ("Makakilo Community Park", 21.36360, -158.08604, "92-1120 Makakilo Drive", "Kapolei", 4, Y, N, "808-768-6774"),
  ("Waiʻanae District Park", 21.45037, -158.19482, "85-601 Farrington Highway", "Waiʻanae", 8, P, B, "808-696-5039", "The city lists lights on some of these courts. Lines for 2 pickleball courts"),
], CENTRAL: [
  ("George Fred Wright Wahiawā District Park", 21.50046, -158.02295, "1139-A Kilani Avenue", "Wahiawā", 4, Y, B, "808-768-6779"),
  ("Kaʻala Neighborhood Park", 21.49456, -158.03718, None, "Wahiawā", 1, Y, N, "808-768-6889", "Near Kilani Avenue. The city's list says 2, but we see 1 tennis court and 2 pickleball courts"),
  ("Lehua Community Park", 21.38819, -157.9707, None, "Pearl City", 8, Y, N, "808-453-7558"),
  ("Mililani District Park", 21.44098, -158.01927, "94-1150 Lanikuhana Avenue", "Mililani", 4, Y, B, "808-768-6777"),
  ("Mililani Neighborhood Park", 21.453, -158.01861, None, "Mililani", 2, U, B, "808-768-6889", "Near Kaloapau Street. Lines for 3 pickleball courts. Park closes at 8 pm. " + TWO),
  ("Mililani Waena Neighborhood Park", 21.45440, -158.01104, None, "Mililani", 2, Y, N, "808-768-6889", "Near Kipapa Drive"),
  ("Pacific Palisades Community Park", 21.42445, -157.95305, "2282 ʻAuhuhu Street", "Pearl City", 2, U, B, "808-768-6793", TWO),
  ("Patsy T. Mink Central Oʻahu Regional Park", 21.41548, -158.00887, "94-801 Kamehameha Highway", "Waipahū", 20, P, N, "808-677-8849", "Jarand M.W. Iwase Tennis Complex. The city lists lights on some of these courts"),
  ("Pearl City District Park", 21.40223, -157.96264, "785 Hoʻomaemae Street", "Pearl City", 2, Y, B, "808-768-6788"),
  ("Pearl Ridge Community Park", 21.38863, -157.94293, None, "ʻAiea", 6, Y, B, "808-677-8849"),
], WIND: [
  ("Kailua District Park", 21.39562, -157.7399, "21 South Kainalu Drive", "Kailua", 8, Y, B, "808-768-6824", "4 pickleball courts beside them, and lines for 4 more on the tennis courts"),
  ("Kāneʻohe District Park", 21.4108, -157.81074, "45-660 Keaʻahala Road", "Kāneʻohe", 6, Y, N, "808-768-8991"),
  ("Maunawili Valley Neighborhood Park", 21.37214, -157.76321, None, "Kailua", 2, Y, N, "808-768-6839", "Near Maunawili Road"),
  ("Sunset Beach Neighborhood Park", 21.66426, -158.05023, "59-360 Kamehameha Highway", "Haleʻiwa", 2, U, N, "808-638-7213"),
  ("Waialua District Park", 21.57566, -158.12245, "67-180 Goodale Avenue", "Waialua", 4, Y, B, "808-637-9721", "Tennis courts are closed from 9:30 pm to 7 am"),
  ("Waimānalo District Park", 21.3424, -157.71648, "41-415 Hihimanu Street", "Waimānalo", 4, Y, B, "808-768-6840"),
]}
OFF = {"Fort DeRussy": "Army land; two courts now lined for pickleball", "Royal Kunia, Newtown Estates": "not city parks on the city's lists", "Volleyball and basketball parks": "34 city parks some maps call tennis have no tennis court on the 2025 photos"}

parks = []
for area, rows in ROWS.items():
    for name, lat, lon, address, town, courts, lights, board, phone, *rest in rows:
        note, url = (rest + [None, None])[:2]
        r = {"name": name, "area": area, "lat": lat, "lon": lon, "address": address, "town": town, "courts": courts, "lit": courts if lights is True else 0, "reserve": 0, "walkon": 0}
        if lights is True: r["lights"] = True
        if board: r["backboard"] = True
        if note: r["note"] = note
        if phone: r["phone"] = phone
        if url: r["url"] = url
        if not address: del r["address"]
        parks.append(r)
city = {"city": "Honolulu", "state": "HI", "gov": "the City and County of Honolulu", "checked": "2026-12-26", "parks_word": "city parks",
  "groups": list(ROWS), "locality": {a: "Honolulu" for a in ROWS},
  "words": {"title": "Public tennis courts in Honolulu and on Oʻahu: map, lights, rules",
    "desc": "{courts} public tennis courts at {parks} city parks in Honolulu and across Oʻahu, HI: where they are, which have lights and how taking turns works. Checked {date}.",
    "lead": "{courts} public outdoor courts at {parks} city parks across Oʻahu.", "sub": "The City and County of Honolulu covers the whole island. You wait your turn at the court and play for up to 45 minutes. To reserve a court you need a written city permit."},
  "book": {"url": TENNIS, "text": "City tennis page", "phone": "808-768-3440", "more": [["Park permits", PERMIT]]},
  "rules": [
    ["Taking turns", "The limit is 45 minutes, singles or doubles, and that includes your warm-up. You have to wait for a court in person. If others are waiting, you can't play two turns in a row or stay on a court alone."],
    ["Reserving", "The city reserves courts only by written permit, and you have to show the signed permit at the court. Its Permits Office wants the application at least three weeks ahead. Call 808-768-3440, Monday to Friday, 8 am to 4 pm."],
    ["Lights", "The city's tennis list shows lights at 33 of these parks, and on some of the courts at 2 more: Patsy T. Mink and Waiʻanae. For the Diamond Head Tennis Center, Mililani Neighborhood Park and Pacific Palisades, its tennis list and its pickleball list disagree, so call before you play there at night."],
    ["Hours", "Most of these parks are closed from 10 pm to 5 am. Ala Puʻumalu and Mililani Neighborhood Park close at 8 pm, and Kalihi Valley at 9:30 pm. At Waialua District Park the tennis courts close at 9:30 pm and open at 7 am."],
    ["Pickleball", "The city is turning some courts into pickleball courts. Its list of parks still to come includes ʻEwa Mahiko, Hahaʻione Valley, Kamāmalu, Mānoa Valley, Maunawili Valley, Pacific Palisades, Pālolo Valley and Waimānalo. It doesn't say which courts it means at each park."],
    ["Not counted here", "Courts at schools, military bases, condos, hotels and community associations."]],
  "sources": [["The city's tennis page", TENNIS], ["its pickleball page", PICKLE], ["its park hours", HOURS], ["its park addresses", PARKS], ["its permit page", PERMIT]],
  "source_note": "The city says it has 198 tennis courts at 48 parks. We counted every court on aerial photos from December 2024 to July 2025 and found 196 at those parks, plus 5 at two parks its tennis list leaves out: ʻEwa Mahiko and Geiger. Parks without an address here aren't on the city's address list, so use Directions.",
  "labels": [["Waikīkī", 21.2790, -157.8290], ["Downtown", 21.3080, -157.8610], ["Airport", 21.3250, -157.9250], ["Hawaiʻi Kai", 21.2830, -157.7050], ["Kailua", 21.4000, -157.7400], ["Kāneʻohe", 21.4150, -157.8000], ["Pearl City", 21.3970, -157.9730], ["Mililani", 21.4510, -158.0150], ["Wahiawā", 21.5030, -158.0240], ["Kapolei", 21.3350, -158.0700], ["Waiʻanae", 21.4430, -158.1850], ["Haleʻiwa", 21.5930, -158.1030], ["Kahuku", 21.6780, -157.9500]],
  "parks": parks, "schools": [], "left_off": OFF}
courts = sum(r["courts"] for r in parks); names = {r["name"].split(",")[0] for r in parks}; lit = [r for r in parks if r["lit"]]
assert (courts, len(names), len(parks), len(lit)) == (201, 50, 50, 33), (courts, len(names), len(parks), len(lit))
(HERE / "hi-honolulu.json").write_text(json.dumps(city, ensure_ascii=False, indent=1) + "\n")
print(len(names), "parks", courts, "courts", len(lit), "parks with lights", sum(r["lit"] for r in lit), "lit", {a: sum(x[5] for x in v) for a, v in ROWS.items()})
