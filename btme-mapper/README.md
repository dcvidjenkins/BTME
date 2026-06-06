# Beyond the Map's Edge — Alignment Mapper

Single-file interactive Leaflet map for exploring alignments, water flow, peaks,
and other spatial leads. Personal-use tooling.

## How it builds

`build.py` is the source of truth. It injects the JSON data files from `data/`
into an HTML template and writes the finished single-file app to `docs/index.html`.

```bash
python3 build.py        # -> writes docs/index.html
```

Open `docs/index.html` in a browser. (It pulls live map tiles + some live data,
so it must run in a real browser tab, not inside an embedded preview pane.)

## Hosting (permanent link)

GitHub Pages serves from the `docs/` folder:

1. Push this repo to GitHub.
2. Repo **Settings → Pages → Source: Deploy from a branch**, branch `main`, folder `/docs`.
3. Your map is live at `https://<you>.github.io/<repo>/`.

A workflow in `.github/workflows/pages.yml` rebuilds `docs/index.html` and deploys
on every push to `main`, so you never hand-build or re-download again.

## Data files (`data/`)

Baked in at build time: `states_all.json`, `canada.json`, `mexico.json`,
`tz_pacific.json`, `tz_mountain.json`, `snake_main.json`, `snake_trib.json`.

Some overlays currently fetch **live at runtime** (ZIP boundaries, OSM peaks,
NHD creeks). The plan (see ROADMAP) is to **prefetch and store** them with
`fetch_data.py` so they load instantly and work offline.

```bash
python3 fetch_data.py   # pulls ZIP + peaks GeoJSON into data/ (needs internet)
```

> Note: prefetching only works on a machine with network access to Census /
> USGS / Overpass. (It could not be done in the original build sandbox, which is
> why those layers were live-fetched before.)

## Architecture notes

- Rhumb-line geometry in EPSG:3857; fixed magnetic declination DECL = 13.0.
- `EsriDyn` = a `L.TileLayer` subclass that reads an `exp` option for dynamic
  ArcGIS export queries (reused by trails, NHD, etc.).
- Overlays should be built **once** into `L.layerGroup`s and toggled by
  add/removeLayer — not re-fetched on every toggle.

See `ROADMAP.md` for the active change list.
