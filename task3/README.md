# Task 3 — Simulate Testbench

## Objective
Build and verify a small simulated digital controller using the supplied fictional practice data. The package includes synthesizable Verilog RTL, a self-checking Verilog testbench, a Python reference checker, validation evidence, and documentation.

## Folder structure
- `rtl/digital_controller.v` — controller RTL.
- `tb/tb_digital_controller.v` — Verilog testbench for all 16 supplied vectors.
- `data/practice-data.csv` — unchanged supplied input.
- `data/data-dictionary.csv` — unchanged supplied field dictionary.
- `data/validation-template-original.csv` — unchanged supplied template.
- `results/working-output.csv` — expected vs observed output for all source rows.
- `results/validation-results.csv` — three required validation scenarios.
- `results/validation-template-completed.csv` — completed template.
- `results/validation-run.txt` — actual Python reference-check output.
- `run_reference_check.py` — reproducible reference checker.
- `run_iverilog.bat` — compile/run the HDL testbench if Icarus Verilog is installed.

## Assumed controller behavior
The source table has output 1 only for T08, where reset=0, enable=1, input_a=1, and input_b=1. All other supplied rows expect 0. The inferred Boolean function is:

`output_y = (~reset) & enable & input_a & input_b`

Assumptions:
1. `reset` is active-high and forces the output low.
2. Inputs and output are single-bit binary signals.
3. The controller is combinational because the supplied input table gives no clock, state, or timing requirements.
4. The supplied expected_output column is treated as the reference for the 16 source cases; no extra real-world behavior is assumed.

## Run the Python reference check
From this folder:
```bash
python run_reference_check.py
```
It checks all 16 supplied rows, rejects a missing input field, and rejects non-binary values.

## Run the Verilog testbench
Install Icarus Verilog, then run `run_iverilog.bat` on Windows, or manually:
```bash
iverilog -g2012 -o sim.out rtl/digital_controller.v tb/tb_digital_controller.v
vvp sim.out
```
Expected HDL testbench summary: `PASS - 16/16 supplied vectors`.

## Validation summary
- Normal case: T08 produces 1 as expected.
- Missing-input case: incomplete record is rejected.
- Constraint case: reset=2 is rejected because fields are binary.
The Python reference run is captured in `results/validation-run.txt`. The Verilog testbench source is included but was not executed in this environment because Icarus Verilog is not installed here. Run it locally to generate HDL simulator output.

## Limitations
- No clock, state machine, latency, or reset timing behavior was specified in the supplied files; this is a minimal combinational interpretation.
- The missing-input and invalid-value checks are performed by the Python input-validation harness because a 1-bit Verilog port cannot represent an absent field or the integer 2.
- This is a fictional practice exercise, not a real client design.
