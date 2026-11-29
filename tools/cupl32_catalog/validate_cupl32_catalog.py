#!/usr/bin/env python3
"""Validate the CUPL 3.2 device catalogue against the bundled 0.LST.

This checks catalogue structure and exact device-library numeric metadata.
It deliberately does NOT claim to prove manufacturer ordering-code validity.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = ROOT / "CUPL32_devices.csv"
LST_PATH = ROOT / "apps_extracted" / "CUPL" / "0.LST"
CODED_VIEW_PATH = ROOT / "tools" / "cupl32_catalog" / "CUPL32_devices_with_order_codes.csv"
UNCODED_VIEW_PATH = ROOT / "tools" / "cupl32_catalog" / "CUPL32_devices_without_order_codes.csv"
EXPECTED_HEADER = ["arch", "tipus", "pterms", "fuses", "rendelesi kod"]
DEVICE_LINE = re.compile(
    r"^\s*([A-Za-z0-9][A-Za-z0-9_+./-]*)\s+"
    r"(\d{2})\s+(\d{1,3})\s+(\d+)\s+(\d+)\s*$"
)


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    for path in (CSV_PATH, LST_PATH):
        if not path.is_file():
            fail(f"Required file not found: {path.relative_to(ROOT)}")

    with CSV_PATH.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        try:
            header = next(reader)
        except StopIteration:
            fail("CUPL32_devices.csv is empty")
        if header != EXPECTED_HEADER:
            fail(f"CSV header mismatch: {header!r}")
        rows = list(reader)

    errors: list[str] = []
    catalog: dict[str, tuple[int, int, str, int]] = {}
    code_entries: list[str] = []
    code_to_devices: dict[str, list[str]] = defaultdict(list)

    for line_no, row in enumerate(rows, start=2):
        if len(row) != 5:
            errors.append(f"CSV line {line_no}: expected 5 columns, got {len(row)}")
            continue
        arch, device, pterms_text, fuses_text, order_text = row
        if not arch.strip() or not device.strip():
            errors.append(f"CSV line {line_no}: empty architecture or device mnemonic")
            continue
        if device in catalog:
            errors.append(f"CSV line {line_no}: duplicate device mnemonic {device}")
            continue
        try:
            pterms, fuses = int(pterms_text), int(fuses_text)
        except ValueError:
            errors.append(f"CSV line {line_no}: pterms/fuses must be integers")
            continue
        codes = [part.strip() for part in order_text.split(";")] if order_text else []
        if any(not part for part in codes):
            errors.append(f"CSV line {line_no}: empty item in semicolon-separated order codes")
        if len(codes) != len(set(codes)):
            errors.append(f"CSV line {line_no}: repeated order code within {device}")
        code_entries.extend(codes)
        for code in codes:
            if code:
                code_to_devices[code].append(device)
        catalog[device] = (pterms, fuses, arch, line_no)

    library: dict[str, tuple[int, int, int]] = {}
    source_duplicates: Counter[str] = Counter()
    for line in LST_PATH.read_text(encoding="latin-1").splitlines():
        match = DEVICE_LINE.match(line)
        if not match:
            continue
        device, _revision, _pins, fuses_text, pterms_text = match.groups()
        source_duplicates[device] += 1
        if device.lower() in {"virtual", "pld9000"}:
            continue
        library[device] = (int(pterms_text), int(fuses_text), int(_pins))

    duplicate_source_devices = sorted(
        device for device, count in source_duplicates.items()
        if count > 1 and device.lower() not in {"virtual", "pld9000"}
    )
    missing = sorted(set(library) - set(catalog))
    unexpected = sorted(set(catalog) - set(library))
    if missing:
        errors.append("Devices missing from CSV: " + ", ".join(missing))
    if unexpected:
        errors.append("CSV devices absent from physical 0.LST: " + ", ".join(unexpected))

    numeric_mismatches = []
    for device in sorted(set(library) & set(catalog)):
        expected_pterms, expected_fuses, _pins = library[device]
        actual_pterms, actual_fuses, _arch, line_no = catalog[device]
        if (actual_pterms, actual_fuses) != (expected_pterms, expected_fuses):
            numeric_mismatches.append(
                f"{device} (CSV line {line_no}): "
                f"pterms/fuses={actual_pterms}/{actual_fuses}, "
                f"0.LST={expected_pterms}/{expected_fuses}"
            )
    if numeric_mismatches:
        errors.append("Numeric metadata mismatches: " + "; ".join(numeric_mismatches))

    # The two published CSV views are generated partitions of the canonical
    # master. Check exact row order and contents so they cannot drift apart.
    split_views_match_master = True
    expected_views = (
        (CODED_VIEW_PATH, [row for row in rows if len(row) == 5 and row[4].strip()]),
        (UNCODED_VIEW_PATH, [row for row in rows if len(row) == 5 and not row[4].strip()]),
    )
    for view_path, expected_rows in expected_views:
        if not view_path.is_file():
            errors.append(f"Derived CSV view not found: {view_path.relative_to(ROOT)}")
            split_views_match_master = False
            continue
        with view_path.open(encoding="utf-8-sig", newline="") as handle:
            view_reader = csv.reader(handle)
            try:
                view_header = next(view_reader)
            except StopIteration:
                view_header = []
            view_rows = list(view_reader)
        if view_header != EXPECTED_HEADER:
            errors.append(
                f"{view_path.relative_to(ROOT)}: CSV header mismatch: {view_header!r}"
            )
            split_views_match_master = False
        if view_rows != expected_rows:
            errors.append(
                f"{view_path.relative_to(ROOT)}: rows do not exactly match "
                "the corresponding partition of CUPL32_devices.csv"
            )
            split_views_match_master = False

    shared_codes = sorted(code for code, count in Counter(code_entries).items() if count > 1)
    shared_code_metadata_conflicts = {
        code: [
            {
                "device": device,
                "pterms": catalog[device][0],
                "fuses": catalog[device][1],
            }
            for device in code_to_devices[code]
        ]
        for code in shared_codes
        if len({
            (catalog[device][0], catalog[device][1])
            for device in code_to_devices[code]
        }) > 1
    }
    summary = {
        "csv_rows": len(rows),
        "rows_with_order_codes": sum(1 for row in rows if len(row) == 5 and row[4].strip()),
        "rows_without_order_codes": sum(1 for row in rows if len(row) == 5 and not row[4].strip()),
        "split_views_match_master": split_views_match_master,
        "unique_catalog_devices": len(catalog),
        "unique_physical_0_lst_devices": len(library),
        "empty_order_code_rows": sum(1 for row in rows if len(row) == 5 and not row[4]),
        "order_code_entries": len(code_entries),
        "unique_order_codes": len(set(code_entries)),
        "shared_order_codes": len(shared_codes),
        "shared_order_code_details": {
            code: code_to_devices[code] for code in shared_codes
        },
        "shared_order_code_metadata_conflicts": shared_code_metadata_conflicts,
        "duplicate_0_lst_mnemonics": duplicate_source_devices,
        "numeric_mismatches": len(numeric_mismatches),
        "errors": errors,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
