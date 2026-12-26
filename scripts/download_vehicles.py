"""Download SRI's new-vehicle files (Ecuador, open data) and keep the private cars.

The yearly files add up to about 800 MB, so they are read one at a time and only the clean
result, about one million cars, is written to data/raw/sri_private_cars.csv.gz.
"""

from __future__ import annotations

import gzip
import io
import urllib.request

import pandas as pd

from adaport.data import RAW_DIR
from adaport.seasons import YEARS, private_cars, read_sri

URL = "https://descargas.sri.gob.ec/download/datosAbiertos/SRI_Vehiculos_Nuevos_{}.csv"


def download(year: int) -> bytes:
    request = urllib.request.Request(URL.format(year), headers={"Accept-Encoding": "gzip"})
    with urllib.request.urlopen(request, timeout=600) as response:
        content = response.read()
        if response.headers.get("Content-Encoding") == "gzip":
            content = gzip.decompress(content)
    return content


if __name__ == "__main__":
    parts = []
    for year in YEARS:
        content = download(year)
        encoding = "utf-8-sig" if content.startswith(b"\xef\xbb\xbf") else "latin-1"
        everything = read_sri(io.BytesIO(content), year, encoding)
        # a car can appear in two yearly files, so ids are compared at the end
        parts.append(private_cars(everything).join(everything[["vehicle_id", "processed"]]))
        print(f"{year}: {len(parts[-1]):,} private cars")
    cars = pd.concat(parts).sort_values("processed").drop_duplicates("vehicle_id")
    cars = cars.drop(columns=["vehicle_id", "processed"]).sort_values("bought")
    cars.to_csv(RAW_DIR / "sri_private_cars.csv.gz", index=False)
    print(f"Saved {len(cars):,} cars")
