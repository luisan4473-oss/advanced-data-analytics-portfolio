"""Download supplier payments of a county health department (Montgomery County, MD, open data)."""

from __future__ import annotations

import urllib.parse
import urllib.request

from adaport.data import RAW_DIR

API = "https://data.montgomerycountymd.gov/resource/vpf9-6irq.csv"
GROUP = "payment_date, inv_date, expense_category"
QUERY = {
    "$select": f"{GROUP}, count(*) as lines, sum(amount) as amount",
    # October 2026 was still incomplete when this project was written
    "$where": "department = 'Health and Human Services' and category = 'Operating Expenses'"
    " and payment_date < '2026-10-01'",
    "$group": GROUP,
    "$order": GROUP,
    "$limit": 1_000_000,
}

if __name__ == "__main__":
    with urllib.request.urlopen(f"{API}?{urllib.parse.urlencode(QUERY)}", timeout=300) as response:
        content = response.read()
    (RAW_DIR / "montgomery_hhs_payments.csv").write_bytes(content)
    print(f"Saved {len(content.splitlines()) - 1:,} rows")
