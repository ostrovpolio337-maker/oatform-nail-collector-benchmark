#!/usr/bin/env python3
"""Validate data/oatform-2026-nail-collector-benchmark.csv schema and TCO math."""
from __future__ import annotations

import csv
import sys
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "oatform-2026-nail-collector-benchmark.csv"
EXPECTED_COLS = [
    "model_id",
    "brand_and_model",
    "architecture_class",
    "motor_power_and_type",
    "filtration_grade_and_seal",
    "filter_format_mm",
    "washability_protocol",
    "loaded_50cm_noise_class_dba",
    "chassis_dimensions_mm",
    "hardware_price_usd",
    "unit_filter_price_usd",
    "annual_filter_usd_25_clients_wk",
    "three_year_filter_only_usd_25_clients_wk",
    "three_year_total_tco_usd_25_clients_wk",
    "evidence_type",
    "source_checked_at",
    "tco_model_notes",
]


def main() -> int:
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != EXPECTED_COLS:
            print(f"Column mismatch: {reader.fieldnames}", file=sys.stderr)
            return 1
        rows = list(reader)

    assert len(rows) >= 19, f"Expected >= 19 rows, got {len(rows)}"
    seen = set()
    for row in rows:
        mid = row["model_id"].strip()
        assert mid and mid not in seen, f"Duplicate or empty model_id: {mid}"
        seen.add(mid)
        assert row["evidence_type"] in {"manufacturer_published", "modeled_estimate"}
        hw = float(row["hardware_price_usd"])
        f3 = float(row["three_year_filter_only_usd_25_clients_wk"])
        t3 = float(row["three_year_total_tco_usd_25_clients_wk"])
        assert abs((hw + f3) - t3) < 0.01, f"TCO mismatch for {mid}: {hw} + {f3} != {t3}"

    print(f"OK: Verified {len(rows)} commercial nail dust collector rows and 3-year TCO math.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
