# Data

## Projects 8 to 10

```bash
python scripts/download_vehicles.py   # SRI, Ecuador: about 800 MB read, one 3 MB file saved
python scripts/download_payments.py   # Montgomery County, Maryland, open data
```

Project 10 simulates its own data and needs no download.

## Project 7: telecom

Two public files, not redistributed here:

- **Cell2Cell**: teaching case of the Teradata Center at Duke University, from a [public copy](https://github.com/janebunr/Cell2Cell). It has no explicit license.
- **Orange Belgium**: Verhelst, Mercier, Shrestha and Bontempi, [original repository](https://github.com/TheoVerhelst/Churn-Uplift-Dataset-Paper), CC BY-NC-ND, for noncommercial use.

```bash
python scripts/download_churn.py
```

## Project 6: ENEMDU

This file is public (INEC, Ecuador, CC BY 4.0). Download it with:

```bash
python scripts/download_enemdu.py
```

## Projects 1 to 5

The datasets are course material, so they are not stored in this repository. Download them from the Google Advanced Data Analytics certificate on Coursera and place them in `data/raw/` with these names:

| File | Used in | SHA-256 (first 12) |
|---|---|---|
| `HR_capstone_dataset.csv` | Employee retention | `af8c4cede39f` |
| `waze_dataset.csv` | Waze churn | `958330c53952` |
| `tiktok_dataset.csv` | TikTok claims | `94512709a3fe` |
| `2017_Yellow_Taxi_Trip_Data.csv` | Taxi fares, taxi tips | `252200044ec1` |

Check a file with `sha256sum data/raw/<file>` (`shasum -a 256` on macOS). The unit tests use small made-up examples and run without these files.
