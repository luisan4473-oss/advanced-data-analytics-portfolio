"""Download the two public telecom files of project 7 to data/raw/ and check their content."""

from __future__ import annotations

import hashlib
import urllib.request
from pathlib import Path

FILES = {
    "cell2celltrain.csv": (
        "https://raw.githubusercontent.com/janebunr/Cell2Cell/"
        "d646177d0c23e7dd7cde532ee7a5162c768fe963/Data%20files/cell2celltrain.csv",
        "3f6b8ff0b8e8f5975aa0de9f1f54967e6c8cb867a9bec6cbb64f4c8990f9a645",
    ),
    "churn_uplift_anonymized.csv.gz": (
        "https://github.com/maks-sh/scikit-uplift-data/releases/download/"
        "orange-v1/churn_uplift_anonymized.csv.gz",
        "029179b40f33423cc29e590e41149d3842c264e6127dd8a4fe7eafc8093f112b",
    ),
}
RAW = Path(__file__).resolve().parents[1] / "data" / "raw"

if __name__ == "__main__":
    for name, (url, expected) in FILES.items():
        with urllib.request.urlopen(url, timeout=300) as response:
            content = response.read()
        if hashlib.sha256(content).hexdigest() != expected:
            raise SystemExit(f"{name}: the file changed since this project was written")
        (RAW / name).write_bytes(content)
        print(f"Saved {name} ({len(content) / 1e6:.0f} MB)")
