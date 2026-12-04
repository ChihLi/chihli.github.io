# Update the coordinates used by the talk map (talkmap/map.html).
#
# Run this from the _talks/ directory after adding a talk in a NEW city:
#
#     cd _talks
#     python talkmap.py
#
# It reads the `location:` field of every talk, looks up any location that is
# not yet in ../talkmap/org-locations.js (via OpenStreetMap's Nominatim service),
# and rewrites that file. Locations already listed are kept as they are, and
# "Virtual" talks are skipped. talkmap/map.html itself is never touched.
#
# Requires: geopy  (pip install geopy)

import glob
import json
import os
import re
import time

from geopy.geocoders import Nominatim

LOCATIONS_JS = os.path.join("..", "talkmap", "org-locations.js")
SKIP = {"", "virtual", "online"}


def read_existing(path):
    """Return {location: (lat, lng)} from an existing org-locations.js."""
    if not os.path.exists(path):
        return {}
    text = open(path, encoding="utf-8").read()
    data = json.loads(text[text.index("["): text.rindex("]") + 1])
    return {name: (lat, lng) for name, lat, lng in data}


def talk_locations():
    """Return the set of location strings used in the talk files."""
    found = set()
    for path in glob.glob("*.md"):
        text = open(path, encoding="utf-8").read()
        m = re.search(r'^location:\s*["\']?(.*?)["\']?\s*$', text, re.M)
        if m and m.group(1).strip().lower() not in SKIP:
            found.add(m.group(1).strip())
    return found


def main():
    known = read_existing(LOCATIONS_JS)
    wanted = talk_locations()
    geocoder = Nominatim(user_agent="chihli.github.io talk map")

    for loc in sorted(wanted - set(known)):
        result = geocoder.geocode(loc)
        time.sleep(1)  # Nominatim allows about one request per second
        if result is None:
            print("Could not find:", loc, "- edit org-locations.js by hand")
            continue
        known[loc] = (round(result.latitude, 7), round(result.longitude, 7))
        print("Added:", loc, known[loc])

    points = [[name, lat, lng] for name, (lat, lng) in sorted(known.items()) if name in wanted]
    with open(LOCATIONS_JS, "w", encoding="utf-8") as f:
        f.write("var addressPoints = " + json.dumps(points, indent=2, ensure_ascii=False) + ";\n")
    print("Wrote", len(points), "locations to", LOCATIONS_JS)


if __name__ == "__main__":
    main()
