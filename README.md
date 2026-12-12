# SWYNEX VLSI Design Internship
## Task 01 ΓÇô Specify Logic

### 1. Project Overview

This project specifies the behavior of a simulated digital controller
using the supplied practice dataset, data dictionary, and validation
template.

### 2. Input Files

- input/practice-data.csv
- input/data-dictionary.csv
- input/validation-template.csv

The original input files have been preserved unchanged.

### 3. Logic Specification

The controller output is HIGH only when:
- reset = 0
- enable = 1
- input_a = 1
- input_b = 1

Boolean equation:

Y = (~reset) AND enable AND input_a AND input_b

The implementation is specified as combinational logic because
the supplied dataset does not define clocked behavior.

### 4. Truth Table

The complete 16-record truth table is available at:

output/truth-table.csv

### 5. Validation

Validation was performed using Python.

Executed checks:
- All 16 original records matched the specified logic.
- T01: Normal input passed.
- T02: Missing or empty input was rejected.
- T03: Constraint violation was rejected.

### 6. Reproducibility

Run the following command from the project root:

python3 scripts/validate_data.py

### 7. Evidence

Validation output is stored in:

evidence/validation-log.txt

### 8. Assumptions

- Inputs are binary values (0 or 1).
- Reset is treated as active HIGH.
- Reset forces the output LOW.
- No clock or internal state is specified by the supplied dataset.

### 9. Project Scope

This submission covers Task 01: logic specification and validation.
Future RTL implementation and additional project integration are
outside the scope of this task.
