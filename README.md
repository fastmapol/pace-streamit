# PACE Validation Explorer

PACE-Streamit is a lightweight, interactive scientific application for exploring satellite retrievals against AERONET reference measurements. The first example uses HARP2 FastMAPOL aerosol optical thickness at 550 nm (AOT550). It is a research visualization tool, not an official NASA data distribution service or a retrieval processor.

## Getting started

Use Python 3.12 (recommended) in an isolated environment. From the repository root:

```bash
python -m pip install -r requirements.txt
python -m streamlit run explorer/app.py
```

Open the local URL shown in the terminal (normally http://localhost:8501). The bundled dataset loads automatically; no credentials or file uploads are needed. Internet access may be needed for Plotly's geographical basemap.

For Streamlit Community Cloud, use `explorer/app.py` as the entry point and the root `requirements.txt` for dependencies.

## Explore the data

| View | Features |
| --- | --- |
| Overview | Global station maps of reference, retrieval, signed bias and RMSD; linear or logarithmic scatter; station ranking; coverage sensitivity; filtered CSV export. |
| Temporal | Daily, weekly, monthly or yearly statistics; time slider and global map; mean reference and retrieval, bias, RMSD and sampling counts. |
| Station | Search AERONET stations, inspect validation statistics and matched time series, plot signed differences and export station matchups. |

The sidebar controls the dataset, surface, UTC date range, minimum spatial coverage and available advanced screening variables. Station search focuses a site without filtering the overall population. Scatter box/lasso selections highlight associated map locations; ranked selections highlight whole stations. Map point selection depends on browser and plotting-library support; station search is always available.

## Example dataset

`explorer/data/mapol_harp2_v5_aeronet_box21_dt180m_test01_202608_aot550.csv`

| Field | Description |
| --- | --- |
| Instrument / algorithm | HARP2 / FastMAPOL |
| Product | AOT550 |
| Reference | AERONET |
| Observation period | August 2026 |
| Spatial neighborhood | 21 × 21 pixels (up to 441 candidate pixels) |
| Temporal tolerance | ±180 minutes (six-hour total window) |
| Labels | v5, test01 (experiment identifiers, not a certification of an official release) |

The file contains 4,547 retained matchups from 404 sites. It contains matchup averages, not individual satellite pixels or the complete AERONET observation record. Results describe the supplied sample and screening choices, not all possible satellite observations.

### Data format

Add reviewed compact CSV files to `explorer/data/`, or set `MAPOL_DATA_DIR` to an absolute directory containing them. The application discovers `*.csv` files automatically. Use one product and validation experiment per file. Suggested naming convention:

```text
<algorithm>_<instrument>_<version>_<reference>_box<N>_dt<M>m_<test>_<YYYYMM>_<product>.csv
```

Here `N` is the spatial window width in pixels and `M` is the one-sided temporal tolerance in minutes.

| Required column | Meaning |
| --- | --- |
| `station` | Reference site identifier |
| `latitude`, `longitude` | Coordinates in decimal degrees |
| `time` | Matchup timestamp in UTC, preferably ISO 8601 |
| `reference` | Reference measurement (AERONET for the example) |
| `satellite` | Corresponding satellite retrieval in the same units |

Optional columns: `product`, `surface`, `reference_aod550`, `valid_pixel_fraction` (0–1), `n_pixels`, `n_pixels_available`, `n_reference`, `chi2`, `nv_ref`, `nv_dolp`, `country`, `city`, and `meets_requirement`. Country and city are shown if provided, not inferred. Missing optional diagnostics are not fabricated.

To produce a compact file from a compatible matchup CSV:

```bash
python compact_csv.py input.csv explorer/data/example_aot550.csv
```

Review release permissions and contents before sharing data. Do not include credentials, internal paths, restricted data or full processing provenance. Other CSVs are ignored by default; add an explicit allowlist entry in `explorer/data/.gitignore` only for reviewed datasets intended for distribution.

## Scientific conventions

- Bias is the mean of retrieval minus reference; RMSD is the square root of the mean squared difference. Statistics are matchup-weighted.
- Spatial coverage is 100 × valid satellite pixels / available pixels, or 100 × the provided valid pixel fraction. Missing coverage is excluded when a positive minimum is selected. Coverage screening filters existing matchup averages; it does not recompute pixel averages.
- Coverage sensitivity varies the minimum coverage threshold while holding other screening rules fixed, reporting bias, RMSD and the retained matchup fraction.
- Station coordinates use mean latitude and circular mean longitude. Reference and retrieval maps share a scale; bias uses a symmetric scale. Colors clip at the 98th percentile, and temporal map scales stay fixed across time bins.
- Temporal statistics can change because of geographical sampling, not just retrieval behavior. Station time series show matched measurements only.

## Contributing

Issues and pull requests are welcome, especially improvements to scientific visualization, accessibility, data handling, reproducibility and documentation. Describe the scientific motivation and expected behavior, include a small reproducible example when possible, and keep changes focused. For new datasets, document source, units, matchup configuration, screening and release permissions. Do not attach restricted or provenance-rich files to issues.

| Path | Responsibility |
| --- | --- |
| `explorer/app.py` | Interface, screening and interactive selection |
| `explorer/data.py` | CSV discovery, normalization and filtering |
| `explorer/metrics.py` | Validation and temporal statistics |
| `explorer/plots.py` | Plotly visualizations |
| `compact_csv.py` | Compact dataset preparation |
| `tests/` | Regression and unit tests |

Run the tests from the repository root before submitting a change:

```bash
python -m unittest discover -s tests -v
```

For interface changes, also run the app locally and check station search, scatter selection, date and coverage filters, and temporal plots. Preserve the scientific definitions above or explain and test any proposed change. Cite the relevant data providers and scientific publications when using results in research.
