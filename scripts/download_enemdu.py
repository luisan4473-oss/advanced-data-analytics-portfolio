"""Download the official ENEMDU 2025 person file (INEC, CC BY 4.0) to data/raw/."""

from __future__ import annotations

import io
import shutil
import urllib.request
import zipfile
from pathlib import Path

URL = (
    "https://www.ecuadorencifras.gob.ec/documentos/web-inec/EMPLEO/2025/anual/"
    "2_BDD_DATOS_ABIERTOS_ENEMDU_2025_CSV.zip"
)
MEMBER = "BDDenemdu_personas_2025_anual.csv"
OUT = Path(__file__).resolve().parents[1] / "data" / "raw" / MEMBER

if __name__ == "__main__":
    print("Downloading about 14 MB from INEC...")
    with urllib.request.urlopen(URL, timeout=300) as response:
        archive = zipfile.ZipFile(io.BytesIO(response.read()))
    with archive.open(MEMBER) as source, OUT.open("wb") as target:
        shutil.copyfileobj(source, target)
    print(f"Saved {OUT} ({OUT.stat().st_size / 1e6:.0f} MB)")
