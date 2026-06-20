#!/usr/bin/env python3
"""
Prefetch the overlays that should be STORED rather than live-fetched, and write
them into data/ so build.py can bake them into docs/index.html.

Run on a machine with internet access (Census / Overpass / ArcGIS reachable):
    python3 fetch_data.py

Produces:
    data/zips.json         ZIP (ZCTA) boundaries (optional; not baked by default)
    data/peaks.json        OSM peaks/volcanoes with elevation, for the peak band search
    data/trailheads.json   USGS designated trailheads (points)
    data/access.json       PAD-US limited-access lands (RA/XA) polygons
    data/tribal.json       Census tribal / AIANNHA lands polygons

Coverage = continental western "hunt" states (WA OR CA NV ID MT WY UT CO AZ NM).
Endpoints kept verbatim from the working build so they match what the app expects.
"""
import json, time, urllib.parse, urllib.request

UA = {"User-Agent": "btme-mapper/1.0 (personal use)"}

# Continental western extent: S, W, N, E
EXTENT = (31.0, -125.0, 49.5, -102.0)


def _get_json(url, data=None, timeout=200):
    req = urllib.request.Request(url, data=data, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def arcgis_geojson_all(base, extra, page=1000, label=""):
    """Page through an ArcGIS query layer and merge all features as GeoJSON."""
    s, w, n, e = EXTENT
    env = "%f,%f,%f,%f" % (w, s, e, n)
    feats, offset = [], 0
    while True:
        q = {"f": "geojson", "returnGeometry": "true", "outSR": "4326",
             "inSR": "4326", "geometryType": "esriGeometryEnvelope",
             "spatialRel": "esriSpatialRelIntersects", "geometry": env,
             "geometryPrecision": "5",
             "resultOffset": offset, "resultRecordCount": page}
        q.update(extra)
        url = base + "?" + urllib.parse.urlencode(q)
        g = _get_json(url, timeout=180)
        fs = g.get("features", []) or []
        feats.extend(fs)
        exceeded = g.get("exceededTransferLimit") or \
            (g.get("properties") or {}).get("exceededTransferLimit")
        print("  %s: +%d (total %d)" % (label, len(fs), len(feats)))
        if not fs or (not exceeded and len(fs) < page):
            break
        offset += len(fs)
        time.sleep(0.5)
    return {"type": "FeatureCollection", "features": feats}


# --- ZIP / ZCTA boundaries (optional; not baked by default) ----------------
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
    gj = _get_json(url, timeout=120)
    json.dump(gj, open("data/zips.json", "w"))
    print("  wrote data/zips.json  (%d features)" % len(gj.get("features", [])))


# --- Peaks (OSM via Overpass) ----------------------------------------------
OVERPASS = ["https://overpass-api.de/api/interpreter",
            "https://overpass.kumi.systems/api/interpreter"]


def fetch_peaks():
    s, w, n, e = EXTENT
    query = ('[out:json][timeout:180];'
             'node["natural"~"peak|volcano"]["ele"](%f,%f,%f,%f);'
             'out body;' % (s, w, n, e))
    for host in OVERPASS:
        try:
            print("fetching peaks from", host, "...")
            data = urllib.parse.urlencode({"data": query}).encode()
            js = _get_json(host, data=data, timeout=200)
            feats = []
            for el in js.get("elements", []):
                try:
                    ele_m = float(str(el["tags"]["ele"]).replace(",", "."))
                except (KeyError, ValueError):
                    continue
                feats.append({
                    "type": "Feature",
                    "properties": {"name": el["tags"].get("name",
                                   el["tags"].get("name:en", "")),
                                   "ele_m": round(ele_m, 1),
                                   "ele_ft": round(ele_m * 3.28084),
                                   "kind": el["tags"].get("natural", "peak")},
                    "geometry": {"type": "Point",
                                 "coordinates": [el["lon"], el["lat"]]},
                })
            gj = {"type": "FeatureCollection", "features": feats}
            json.dump(gj, open("data/peaks.json", "w"))
            print("  wrote data/peaks.json  (%d summits)" % len(feats))
            return
        except Exception as ex:
            print("  failed:", ex, "- trying next host")
            time.sleep(2)
    raise SystemExit("all Overpass hosts failed")


# --- Trailheads (USGS structures layer 61, points) -------------------------
TH_URL = ("https://carto.nationalmap.gov/arcgis/rest/services/"
          "structures/MapServer/61/query")


def fetch_trailheads():
    print("fetching trailheads...")
    gj = arcgis_geojson_all(TH_URL, {"where": "1=1", "outFields": "Name"},
                            label="trailheads")
    json.dump(gj, open("data/trailheads.json", "w"))
    print("  wrote data/trailheads.json  (%d features)"
          % len(gj.get("features", [])))


# --- Limited-access lands (PAD-US Public Access RA/XA, polygons) ------------
ACCESS_URL = ("https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/"
              "services/PADUS_Public_Access/FeatureServer/0/query")


def fetch_access():
    print("fetching limited-access lands...")
    gj = arcgis_geojson_all(ACCESS_URL,
                            {"where": "Pub_Access IN ('RA','XA')",
                             "outFields": "Pub_Access",
                             "maxAllowableOffset": "0.002"},
                            label="access")
    json.dump(gj, open("data/access.json", "w"))
    print("  wrote data/access.json  (%d features)"
          % len(gj.get("features", [])))


# --- Tribal / AIANNHA lands (Census, polygons) -----------------------------
TRIBAL_URL = ("https://tigerweb.geo.census.gov/arcgis/rest/services/"
              "TIGERweb/AIANNHA/MapServer/2/query")


def fetch_tribal():
    print("fetching tribal lands...")
    gj = arcgis_geojson_all(TRIBAL_URL, {"where": "1=1", "outFields": "NAME"},
                            label="tribal")
    json.dump(gj, open("data/tribal.json", "w"))
    print("  wrote data/tribal.json  (%d features)"
          % len(gj.get("features", [])))


if __name__ == "__main__":
    fetch_peaks()
    fetch_trailheads()
    fetch_access()
    fetch_tribal()
    # fetch_zips()  # optional; ZIPs remain live in the app
    print("done. now run: python3 build.py")
