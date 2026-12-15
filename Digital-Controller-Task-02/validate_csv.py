#!/usr/bin/env python3
"""Validate the supplied practice CSV against the documented controller rule."""
import csv
import sys

INPUT_FILE = sys.argv[1] if len(sys.argv) > 1 else "practice-data.csv"
FIELDS = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]
BIT_FIELDS = FIELDS[1:]

def main():
    errors = []
    checked = 0

    with open(INPUT_FILE, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            print("FAIL: CSV columns do not match required fields.")
            print("Expected:", FIELDS)
            print("Found:   ", reader.fieldnames)
            return 1

        for line_no, row in enumerate(reader, start=2):
            checked += 1
            if not row.get("case_id", "").strip():
                errors.append(f"line {line_no}: case_id is missing")
                continue

            values = {}
            row_bad = False
            for field in BIT_FIELDS:
                raw = (row.get(field) or "").strip()
                if raw not in ("0", "1"):
                    errors.append(
                        f"line {line_no} ({row['case_id']}): {field} must be 0 or 1; got {raw!r}"
                    )
                    row_bad = True
                else:
                    values[field] = int(raw)

            if row_bad:
                continue

            expected = (1 - values["reset"]) & values["enable"] & values["input_a"] & values["input_b"]
            if values["expected_output"] != expected:
                errors.append(
                    f"line {line_no} ({row['case_id']}): expected_output is "
                    f"{values['expected_output']}, controller rule gives {expected}"
                )

    if errors:
        print(f"FAIL: {len(errors)} validation error(s) in {INPUT_FILE}:")
        for error in errors:
            print("-", error)
        return 1

    print(f"PASS: {checked} record(s) checked; fields and expected outputs are valid.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
