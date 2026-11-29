#!/usr/bin/env python3
"""Parse the original ABEL4 device-selector BDS sources and crosswalk compiler targets."""
from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path("apps_extracted/DATAIO/LIB4")
BDS_DIR = ROOT / "BDS"
DEVICES_TXT = ROOT / "DEVICES.TXT"
OUT = Path("build/abel4_bds")
EXPECTED_VENDOR_C2 = 4635
TARGET_SLICE = (52, 64)


def logical_lines(path: Path):
    """Join backslash-continued BDS directives, retaining the starting line number."""
    lines = path.read_text(encoding="latin-1").splitlines()
    i = 0
    while i < len(lines):
        start = i + 1
        value = lines[i].rstrip()
        i += 1
        while value.endswith("\\") and i < len(lines):
            value = value[:-1].rstrip() + " " + lines[i].strip()
            i += 1
        yield start, value


def tokens(line: str) -> list[str]:
    return line.strip().split()


def parse_c2(path: Path, line_no: int, line: str) -> dict[str, str]:
    parts = tokens(line)
    if len(parts) < 19:
        raise ValueError(f"{path}:{line_no}: expected at least 19 $C2 tokens, got {len(parts)}")
    _, manufacturer, part, kind, technology, package, device, pins, spec, erasable, preload, family, pinout, did = parts[:14]
    # The standard layout has five timing/cost fields after DID. Some ATM records
    # contain an additional numeric token before those five fields. Preserve such
    # tokens without guessing their meaning; anchor the documented trailing fields
    # from the right so their values do not shift.
    speed, setup, hold, power, price = parts[-5:]
    extra = parts[14:-5]
    return {
        "source_file": path.name,
        "source_line": str(line_no),
        "record_token_count": str(len(parts)),
        "extra_pre_timing_fields": " ".join(extra),
        "manufacturer": manufacturer,
        "part": part,
        "type": kind,
        "technology": technology,
        "package": package,
        "device_name": device,
        "pins": pins,
        "spec": spec,
        "erasable": erasable,
        "preload": preload,
        "family": family,
        "pinout": pinout,
        "device_id": did,
        "speed": speed,
        "setup": setup,
        "hold": hold,
        "power": power,
        "price": price,
    }

def norm(value: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", value.upper())


def write_csv(path: Path, rows: list[dict], columns: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    vendor_rows: list[dict[str, str]] = []
    arch_rows: list[dict[str, str]] = []
    hardwire_rows: list[dict[str, str]] = []
    alias_rows: list[dict[str, str]] = []
    alias_sentinels: list[str] = []
    source_files = sorted(p for p in BDS_DIR.glob("*.BDS") if p.name.upper() != "ARCH.BDS")

    for path in source_files:
        for line_no, line in logical_lines(path):
            if line.startswith("$C2 "):
                vendor_rows.append(parse_c2(path, line_no, line))

    arch_path = BDS_DIR / "ARCH.BDS"
    for line_no, line in logical_lines(arch_path):
        if line.startswith("$HARDWIRE "):
            parts = tokens(line)
            if len(parts) < 3:
                raise ValueError(f"{arch_path}:{line_no}: incomplete $HARDWIRE")
            hardwire_rows.append({
                "source_line": str(line_no),
                "name": parts[1],
                "numeric_parameter_count": str(len(parts) - 2),
                "numeric_parameters": " ".join(parts[2:]),
            })
        elif line.startswith("$ALIAS "):
            parts = tokens(line)
            if len(parts) == 2:
                alias_sentinels.append(parts[1])
                continue
            for alias in parts[2:]:
                alias_rows.append({
                    "source_line": str(line_no),
                    "canonical_name": parts[1],
                    "alias_name": alias,
                })
        elif line.startswith("$C2 "):
            arch_rows.append(parse_c2(arch_path, line_no, line))

    raw = DEVICES_TXT.read_text(encoding="utf-8-sig").splitlines()
    targets = sorted({line[TARGET_SLICE[0]:TARGET_SLICE[1]].strip()
                      for line in raw if line.strip()})

    # Each candidate carries its evidence class; normalized matches are explicitly
    # marked as suggestions and are never silently promoted to exact mappings.
    exact_index: dict[str, list[tuple[str, str]]] = defaultdict(list)
    normalized_index: dict[str, list[tuple[str, str]]] = defaultdict(list)

    def add(name: str, kind: str) -> None:
        if not name:
            return
        exact_index[name].append((kind, name))
        normalized_index[norm(name)].append((kind, name))

    for row in hardwire_rows:
        add(row["name"], "hardwire_exact")
    for row in arch_rows:
        add(row["part"], "architecture_part_exact")
        add(row["device_name"], "architecture_device_exact")
    for row in vendor_rows:
        if row["device_name"] != "NO_ABEL":
            add(row["device_name"], "vendor_device_exact")
    for row in alias_rows:
        add(row["canonical_name"], "alias_canonical_exact")
        add(row["alias_name"], "alias_member_exact")

    crosswalk: list[dict[str, str]] = []
    unresolved: list[dict[str, str]] = []
    alias_groups: dict[str, set[str]] = defaultdict(set)
    for row in alias_rows:
        alias_groups[row["canonical_name"]].add(row["alias_name"])

    for target in targets:
        matches = sorted(set(exact_index.get(target, [])))
        evidence = "exact"
        if not matches and "/" in target:
            # Some compiler mnemonics compact explicit BDS aliases into a slash
            # form (e.g. P5016A/S). Resolve only when every slash component is
            # represented by members of the same declared alias group.
            slash_matches: set[tuple[str, str]] = set()
            components = target.split("/")
            for canonical, members in alias_groups.items():
                for first in members:
                    if components[0] != first and norm(components[0]) != norm(first):
                        continue
                    valid = True
                    selected = [first]
                    for component in components[1:]:
                        candidates = []
                        for member in members:
                            common = 0
                            while common < min(len(first), len(member)) and first[common] == member[common]:
                                common += 1
                            if member[common:] == component and common > 0:
                                candidates.append(member)
                        if not candidates:
                            valid = False
                            break
                        selected.extend(candidates)
                    if valid:
                        slash_matches.update(("slash_alias_member_candidate", name) for name in selected)
            if slash_matches:
                matches = sorted(slash_matches)
                evidence = "explicit_alias_candidate"
        if not matches:
            matches = sorted(set(normalized_index.get(norm(target), [])))
            evidence = "normalized_candidate"
        if not matches:
            unresolved.append({"target": target, "evidence": "no_name_match"})
            crosswalk.append({"target": target, "evidence": "unresolved", "matched_name": "", "match_kind": ""})
        else:
            for kind, name in matches:
                crosswalk.append({
                    "target": target,
                    "evidence": evidence,
                    "matched_name": name,
                    "match_kind": kind,
                })

    OUT.mkdir(parents=True, exist_ok=True)
    write_csv(OUT / "manufacturer_parts.csv", vendor_rows, list(vendor_rows[0]))
    write_csv(OUT / "architecture_records.csv", arch_rows, list(arch_rows[0]))
    write_csv(OUT / "hardwire_definitions.csv", hardwire_rows, ["source_line", "name", "numeric_parameter_count", "numeric_parameters"])
    write_csv(OUT / "aliases.csv", alias_rows, ["source_line", "canonical_name", "alias_name"])
    write_csv(OUT / "target_crosswalk.csv", crosswalk, ["target", "evidence", "matched_name", "match_kind"])
    write_csv(OUT / "unmatched_targets.csv", unresolved, ["target", "evidence"])

    summary = {
        "manufacturer_bds_files": len(source_files),
        "manufacturer_c2_token_counts": dict(sorted(__import__("collections").Counter(row["record_token_count"] for row in vendor_rows).items())),
        "manufacturer_c2_records": len(vendor_rows),
        "expected_manufacturer_c2_records": EXPECTED_VENDOR_C2,
        "manufacturer_c2_count_valid": len(vendor_rows) == EXPECTED_VENDOR_C2,
        "architecture_c2_records": len(arch_rows),
        "hardwire_definitions": len(hardwire_rows),
        "alias_directives_expanded_to_pairs": len(alias_rows),
        "alias_sentinels": alias_sentinels,
        "compiler_targets": len(targets),
        "targets_with_any_match": len(targets) - len(unresolved),
        "unmatched_targets": len(unresolved),
        "crosswalk_rows": len(crosswalk),
        "no_abel_vendor_rows": sum(row["device_name"] == "NO_ABEL" for row in vendor_rows),
        "outputs": sorted([p.name for p in OUT.iterdir()] + ["summary.json"]),
        "matching_policy": {
            "exact": "literal name match to BDS/ARCH/alias source",
            "variable_c2_width": "tokens beyond the standard 19 are retained in extra_pre_timing_fields; trailing five documented timing/cost fields are right-anchored",
            "explicit_alias_candidate": "slash-separated compiler mnemonic expanded only when every component is supported by members of one explicit ARCH.BDS alias group",
            "normalized_candidate": "case/punctuation-insensitive match; candidate only",
            "unresolved": "no literal, explicit alias-group, or normalized source-name match",
            "no_abel": "excluded from vendor device-name index, retained in source CSV",
        },
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    if len(vendor_rows) != EXPECTED_VENDOR_C2:
        raise SystemExit("BDS record-count validation failed")


if __name__ == "__main__":
    main()
