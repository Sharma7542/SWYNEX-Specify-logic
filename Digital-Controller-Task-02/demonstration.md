# Demonstration and Validation Evidence

## 1. Demonstrated function
The controller output is high only when all four conditions are true:
- reset = 0
- enable = 1
- input_a = 1
- input_b = 1

Boolean expression:

`output_y = (~reset) & enable & input_a & input_b`

## 2. Demonstration using supplied data
The supplied practice file has 16 records. `T08` is the only record with expected output `1`; the other 15 records expect `0`.

## 3. Validation cases

| Test | Input / condition | Expected result | Observed / evidence |
|---|---|---|---|
| Normal | T08: reset=0, enable=1, input_a=1, input_b=1 | output_y=1 | Matches supplied expected output; covered by RTL testbench |
| Missing input | Blank `input_a` in CSV; RTL simulation uses `input_a=X` | CSV rejected; simulation output becomes X for this relevant input | `validate_csv.py` rejects blank/non-binary fields; `tb_controller.v` checks X propagation |
| Constraint violation | `input_a=2` | Reject as not binary | `validate_csv.py` reports that input_a must be 0 or 1 |

## 4. Reproducible commands

CSV validation:

```bash
python validate_csv.py practice-data.csv
```

Expected successful message:

```text
PASS: 16 record(s) checked; fields and expected outputs are valid.
```

Constraint-violation demonstration:

```bash
python validate_csv.py invalid-example.csv
```

This command should return a validation failure because `input_a=2` is outside the allowed binary range.

RTL simulation with Icarus Verilog:

```bash
iverilog -g2012 -o controller_test controller.v tb_controller.v
vvp controller_test
```

The testbench checks all 16 binary combinations and one unknown-input (`X`) case.
