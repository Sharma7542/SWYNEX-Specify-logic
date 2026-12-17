#!/usr/bin/env python3
"""Independent Python reference check for Task 3 supplied practice vectors."""
import csv

def controller(reset, enable, input_a, input_b):
    return int((1 - reset) * enable * input_a * input_b)

def validate_record(record):
    required = ["reset", "enable", "input_a", "input_b"]
    for field in required:
        if field not in record or record[field] is None or str(record[field]).strip() == "":
            raise ValueError(f"missing required field {field}")
    values = {}
    for field in required:
        try:
            values[field] = int(record[field])
        except (TypeError, ValueError):
            raise ValueError(f"{field} must be 0 or 1")
        if values[field] not in (0, 1):
            raise ValueError(f"{field}={values[field]} is not binary")
    return controller(**values)

with open("data/practice-data.csv", newline="") as f:
    rows = list(csv.DictReader(f))

passed = 0
print("case_id,expected,observed,status")
for row in rows:
    observed = validate_record(row)
    expected = int(row["expected_output"])
    status = "PASS" if observed == expected else "FAIL"
    print(f'{row["case_id"]},{expected},{observed},{status}')
    passed += status == "PASS"
print(f"SUMMARY: {passed}/{len(rows)} supplied vectors passed")

try:
    validate_record({"reset":"0","enable":"1","input_b":"1"})
except ValueError as exc:
    print(f"MISSING_INPUT_REJECTED: {exc}")
else:
    raise SystemExit("ERROR: missing input was not rejected")

try:
    validate_record({"reset":"2","enable":"1","input_a":"1","input_b":"1"})
except ValueError as exc:
    print(f"INVALID_BINARY_REJECTED: {exc}")
else:
    raise SystemExit("ERROR: invalid binary value was not rejected")

if passed != len(rows):
    raise SystemExit("FAIL: one or more source vectors mismatched")
print("REFERENCE CHECK: PASS")
