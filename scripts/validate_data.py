import csv
from pathlib import Path

INPUT_FILE = Path("input/practice-data.csv")

def controller(reset, enable, input_a, input_b):
    return int((not reset) and enable and input_a and input_b)

def validate_binary(value, field):
    if value not in ("0", "1"):
        raise ValueError(f"{field} must be 0 or 1")

with INPUT_FILE.open(newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

assert len(rows) == 16, "Expected 16 input records"

for row in rows:
    for field in ("reset", "enable", "input_a", "input_b"):
        validate_binary(row[field], field)

    observed = controller(
        int(row["reset"]),
        int(row["enable"]),
        int(row["input_a"]),
        int(row["input_b"])
    )

    expected = int(row["expected_output"])

    assert observed == expected, (
        f"{row['case_id']}: expected {expected}, got {observed}"
    )

print("PASS: All 16 original records match the specified logic.")

# T01: Normal input
assert controller(0, 1, 1, 1) == 1
print("PASS: T01 - Normal input")

# T02: Missing input
try:
    validate_binary("", "input_a")
except ValueError:
    print("PASS: T02 - Missing input rejected")
else:
    raise AssertionError("T02 failed: missing input was accepted")

# T03: Constraint violation
try:
    validate_binary("2", "input_a")
except ValueError:
    print("PASS: T03 - Invalid binary input rejected")
else:
    raise AssertionError("T03 failed: invalid input was accepted")
