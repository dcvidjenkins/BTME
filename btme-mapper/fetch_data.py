#!/usr/bin/env python3
"""
Prefetch the overlays that should be STORED rather than live-fetched, and write
them into data/ so build.py can bake them into docs/index.html.

Run on a machine with internet access (Census / Overpass reachable):
    python3 fetch_data.py

Produces:
    data/zips.json    ZIP (ZCTA) boundaries, for red ZIP outlines
    data/peaks.json   OSM peaks + hills with elevation, for the binned peak search

Endpoints kept verbatim from the working build so they match what the app expects.
"""
import json, time, urllib.parse, urllib.request

UA = {"User-Agent": "btme-mapper/1.0 (personal use)"}

# --- ZIP / ZCTA boundaries -------------------------------------------------
# Treasure Valley 50-ZIP set used in the live version. Edit as needed.
ZIPS = ["83602","83604","83605","83607","83610","83611","83612","83615","83616","83617",
        "83619","83622","83623","83624","83626","83627","83628","83629","83631","83632",
        "83633","83634","83636","83637","83638","83639","83641","83642","83643","83644",
        "83645","83646","83647","83648","83650","83651","83654","83655","83656","83657",
        "83660","83661","83666","83669","83670","83672","83676","83677","83686","83687"]
ZIP_URL = ("https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/"
           "PUMA_TAD_TAZ_UGA_ZCTA/MapServer/4/query")

def fetch_zips():
    where = "GEOID IN ({})".format(",".join("'%s'" % z for z in ZIPS))
    q = {"where": where, "outFields": "GEOID", "returnGeometry": "true",
         "outSR": "4326", "geometryPrecision": "5", "f": "geojson"}
    url = ZIP_URL + "?" + urllib.parse.urlencode(q)
    print("fetching ZIP boundaries...")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        gj = json.load(r)
    json.dump(gj, open("data/zips.json", "w"))
    print("  wrote data/zips.json  (%d features)" % len(gj.get("features", [])))

# --- Peaks + hills ---------------------------------------------------------
# Wide western-US bbox; trim to taste. Includes natural=peak, volcano, hill.
PEAK_BBOX = (31.0, -125.0, 49.5, -104.0)   # S, W, N, E
OVERPASS = ["https://overpass-api.de/api/interpreter",
            "https://overpass.kumi.systems/api/interpreter"]

def fetch_peaks():
    s, w, n, e = PEAK_BBOX
    query = ('[out:json][timeout:180];'
             'node["natural"~"peak|volcano|hill"]["ele"](%f,%f,%f,%f);'
             'out body;' % (s, w, n, e))
    for host in OVERPASS:
        try:
            print("fetching peaks/hills from", host, "...")
            data = urllib.parse.urlencode({"data": query}).encode()
            req = urllib.request.Request(host, data=data, headers=UA)
            with urllib.request.urlopen(req, timeout=200) as r:
                js = json.load(r)
            feats = []
            for el in js.get("elements", []):
                try:
                    ele_m = float(el["tags"]["ele"])
                except (KeyError, ValueError):
                    continue
                feats.append({
                    "type": "Feature",
                    "properties": {"name": el["tags"].get("name", ""),
                                   "ele_m": round(ele_m, 1),
                                   "ele_ft": round(ele_m * 3.28084),
                                   "kind": el["tags"].get("natural", "peak")},
                    "geometry": {"type": "Point", "coordinates": [el["lon"], el["lat"]]},
                })
            gj = {"type": "FeatureCollection", "features": feats}
            json.dump(gj, open("data/peaks.json", "w"))
            print("  wrote data/peaks.json  (%d summits)" % len(feats))
            return
        except Exception as ex:
            print("  failed:", ex, "- trying next host")
            time.sleep(2)
    raise SystemExit("all Overpass hosts failed")

if __name__ == "__main__":
    fetch_zips()
    fetch_peaks()
    print("done. now run: python3 build.py")
