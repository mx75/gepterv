#!/usr/bin/env python3
"""Validate the CUPL 4 catalogue against the bundled CUPL 4.0a 0DEV.LST."""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAT = ROOT / "tools" / "cupl4_catalog"
MASTER = CAT / "CUPL4_devices.csv"
CODED = CAT / "CUPL4_devices_with_order_codes.csv"
UNCODED = CAT / "CUPL4_devices_without_order_codes.csv"
DEVICE_LIST = ROOT / "apps_extracted" / "CUPL4" / "0DEV.LST"
FIELDS = ["arch", "mnemonic", "pins", "pterms", "fuses", "library_rev", "order_codes"]
ROW_RE = re.compile(r"^\s*([A-Za-z0-9][A-Za-z0-9_]*)\s+(\d{2})\s+(\d+)\s+(\d+)\s+(\d+)\s*$")
EXCLUDED = {"virtual", "pld9000"}


def fail(message):
    print("ERROR:", message, file=sys.stderr)
    raise SystemExit(1)


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            fail(f"{path.name}: expected columns {FIELDS}, got {reader.fieldnames}")
        rows = list(reader)
    return rows


def source_rows():
    result = {}
    for line in DEVICE_LIST.read_text(encoding="utf-8").splitlines():
        match = ROW_RE.match(line)
        if not match:
            continue
        mnemonic, revision, pins, fuses, pterms = match.groups()
        mnemonic = mnemonic.lower()
        if mnemonic in EXCLUDED:
            continue
        if mnemonic in result:
            fail(f"duplicate physical mnemonic in 0DEV.LST: {mnemonic}")
        result[mnemonic] = {
            "mnemonic": mnemonic, "library_rev": revision,
            "pins": pins, "fuses": fuses, "pterms": pterms,
        }
    return result


master = read_csv(MASTER)
coded = read_csv(CODED)
uncoded = read_csv(UNCODED)

names = [row["mnemonic"] for row in master]
if len(names) != len(set(names)):
    fail("duplicate mnemonic in canonical master")
if set(names) != set(source_rows()):
    fail("canonical mnemonic set differs from physical 0DEV.LST inventory")

for row in master:
    src = source_rows()[row["mnemonic"]]
    for field in ("pins", "pterms", "fuses", "library_rev"):
        if row[field] != src[field]:
            fail(f"{row['mnemonic']}: {field}={row[field]} but 0DEV.LST says {src[field]}")
    if not row["arch"]:
        fail(f"{row['mnemonic']}: architecture field must be explicit (use unclassified)")
    codes = [item.strip() for item in row["order_codes"].split(";") if item.strip()]
    if len(codes) != len(set(codes)):
        fail(f"{row['mnemonic']}: duplicate order code")
    if row["order_codes"].strip() and not codes:
        fail(f"{row['mnemonic']}: malformed order-code field")

expected_coded = [row for row in master if row["order_codes"].strip()]
expected_uncoded = [row for row in master if not row["order_codes"].strip()]
if coded != expected_coded:
    fail("coded view is not an exact ordered projection of the master")
if uncoded != expected_uncoded:
    fail("uncoded view is not an exact ordered projection of the master")

print(f"CUPL 4 catalogue valid: {len(master)} physical targets; "
      f"{len(coded)} coded; {len(uncoded)} unresolved.")
