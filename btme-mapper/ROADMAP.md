# Roadmap — requested changes

Captured from the working session. Grouped so they can be committed in logical chunks.

## Left menu cleanup (remove controls; make behavior default-on)
- [ ] Remove **Intersections** control — keep the feature ON by default, no checkbox.
- [ ] Remove **Edge-pan** control — keep ON by default, no checkbox.
- [ ] Remove **Elevation at cursor** entirely (Topo basemap already shows elevation).
- [ ] Remove **Book casts** function.
- [ ] Remove **Book labels** toggle (not needed).
- [ ] Remove **Outside BTME Map** toggle.
- [ ] **Book map locations**: show by default, no checkbox.

## Focus Areas
- [ ] Remove **Mexico** and **Canada** as checkboxes; render them dimmed by default.
- [ ] Search must **not exclude states** unless that state is checked under Focus Areas.
      (Today the focus filter over-restricts geocoder results.)

## Peaks (rework)
- [ ] Provide a **range search in BOTH feet and meters** (unit toggle or two fields).
- [ ] Include **lower hills**, not just major peaks — pull all `natural=peak` (and
      `natural=hill`) so smaller summits appear.
- [ ] Convention: bucket every **100 ft / 100 m**; user picks **from ___ to ___**.
- [ ] **Prefetch and STORE** peak data (do not Overpass-fetch on every view). Bake a
      peaks GeoJSON into the build via `fetch_data.py`.

## ZIP codes
- [ ] Load ZIP boundaries for the **full map**, **stored as an overlay** (prefetched,
      baked in — not fetched each toggle).
- [ ] ZIP boundary lines should be **red**.

## Lat/Long grid
- [ ] Draw lat/long lines on screen at **user-selected intervals**.
- [ ] Build the graticule **once and store as an overlay** (toggle visibility,
      do not regenerate each time).

## Water (replace current Snake-centric set)
- [ ] River selections: **Snake River, Columbia River, Missouri River, Rio Grande,
      Colorado River**.
- [ ] Single **"Include creeks and streams"** sub-option.

## Basemap
- [ ] OpenTopoMap renders orange-tinted — switch to a **normal-color** topo basemap
      (e.g. USGS Topo, OpenStreetMap, or Esri World Topo) or color-correct it.

## Search quality
- [ ] Fix geocoder: searching e.g. **"Sunlight Basin"** returns only "Sunlight",
      "Sunlight Peak", etc. Improve query construction / result ranking so the
      intended place resolves (bias by viewport, prefer exact/locality matches,
      pass full query through, widen result count).

## Build / hosting (this migration)
- [x] Repo scaffold: `build.py`, `data/`, `docs/`, README, this roadmap.
- [x] Builder writes to `docs/index.html`; relative data paths.
- [ ] Enable GitHub Pages (Settings → Pages → /docs).
- [ ] (Optional) CI auto-build+deploy on push — see `.github/workflows/pages.yml`.
