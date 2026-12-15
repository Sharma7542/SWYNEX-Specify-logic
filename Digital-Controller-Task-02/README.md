# Digital Controller — Verilog Task 02

This repository folder contains the task-specific Verilog working output, validation evidence, and a short explanation of decisions and limitations.

## Files
- `controller.v` — synthesizable combinational Verilog controller.
- `tb_controller.v` — testbench for all 16 binary combinations plus an unknown (`X`) input test.
- `practice-data.csv` — supplied practice input, preserved unchanged.
- `data-dictionary.csv` — supplied field dictionary, preserved unchanged.
- `validation-template-original.csv` — original validation template, if included.
- `validation-results.csv` — completed three-case validation record.
- `validate_csv.py` — validates CSV fields and expected outputs.
- `invalid-example.csv` — deliberate non-binary input example.
- `validation-command-output.txt` — captured validator output, if included.
- `demonstration.md` — how the result is demonstrated and reproduced.
- `decisions_and_limitations.md` — assumptions, decisions, and limitations.

## Logic
`output_y = (~reset) & enable & input_a & input_b`

The output is 1 only when reset=0 and enable, input_a, and input_b are all 1.

## Run
```bash
python validate_csv.py practice-data.csv
python validate_csv.py invalid-example.csv
iverilog -g2012 -o controller_test controller.v tb_controller.v
vvp controller_test
```

The invalid-example command is expected to report a validation failure. The supplied practice data should pass.
