# PACE Streamlit — Validation Explorer

Standalone condensed PACE/AERONET matchup viewer. No HUB5 imports or credentials required.

## Run

From this directory (or standalone repository root):

```bash
python -m pip install -r requirements.txt
streamlit run explorer/app.py
```

Place approved compact `*.csv` files in `explorer/data/`, or set `MAPOL_DATA_DIR` to an absolute data directory. No upload widget. Dataset files are discovered at startup, including the bundled experiment named below. To reduce an original CSV:

```bash
python compact_csv.py /path/to/aot550_matchups.csv explorer/data/aot550_matchups.csv
```

Required columns: station, latitude, longitude, time (UTC), reference, satellite. Optional fields include surface, product, reference_aod550, valid_pixel_fraction (0–1), n_pixels, n_pixels_available, n_reference, chi2, nv_ref, nv_dolp, country, city, meets_requirement. Missing coverage is excluded only when a positive minimum is selected. Data are existing matchup averages, not pixel-level input. Bias is retrieval minus reference; RMSD is square root of mean squared error. Statistics are matchup-weighted. Station locations are arithmetic mean latitude and circular mean longitude. Map scales are shared for reference/retrieval, symmetric for bias, fixed across temporal bins; colors clip at the 98th percentile. Station time series show only matched measurements. Country/city are displayed in the ranking if provided, not inferred. Plotly map basemap may require internet access. Map point selection support depends on browser/Plotly/Streamlit; station search is always available. Scatter lasso/box selects exact matchup rows; corresponding station markers are highlighted. Ranking selects whole stations. Focus and selection do not filter the population.

## Publish to a separate GitHub account

HUB5 is the source of truth for code and approved bundled data. The bundled file is:

`explorer/data/mapol_harp2_v5_aeronet_box21_dt180m_test01_202608_aot550.csv`

Naming: instrument HARP2, requested product label v5, AERONET, 21×21 pixels, temporal tolerance ±180 minutes, test01, August 2026, AOT550. The version and experiment labels follow the requested naming convention. Other CSVs remain ignored unless explicitly allowlisted after review. Never publish original provenance-rich validation CSVs.

For an **empty** standalone repository, from the HUB5 root after committing the module:

```bash
git remote add streamlit git@github.com:YOUR_ACCOUNT/pace-streamlit.git
git subtree push --prefix=modules/pace-streamlit streamlit main
```

Repeat the subtree push after committing updates. If you previously published from `modules/mapol-streamlit`, the changed subtree prefix may produce a different split history. Do not force-push; use a new empty repository or synchronize via a deployment checkout that preserves the existing remote history. If the standalone repository already has unrelated commits, do not force-push; use a separate deployment checkout and synchronize the module instead. Subtree exports module history, so review that history and data release permissions before public publishing. Streamlit Community Cloud: branch `main`, entry point `explorer/app.py`. No separate upload is required. Keep credentials out of Git.

Coverage sensitivity holds the other screening rules fixed and reports RMSD, bias and retained matchups across thresholds.

## Tests

```bash
python -m unittest discover -s tests -v
```
