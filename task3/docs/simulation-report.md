# Task 3 — Testbench Simulation Report

## 1. Inputs and workflow
The original `practice-data.csv`, `data-dictionary.csv`, and `validation-template.csv` are preserved in `data/`. The practice input contains 16 records and six fields: `case_id`, `reset`, `enable`, `input_a`, `input_b`, and `expected_output`.

Workflow: supplied CSV → inferred Boolean behavior → Verilog RTL → Verilog testbench → observed-output comparison → validation evidence.

## 2. Design decision
The supplied table asserts output 1 only when reset=0 and all of enable, input_a, and input_b are 1. The inferred function is `output_y = (~reset) & enable & input_a & input_b`. Reset is assumed active-high. No clock or sequential behavior is present in the supplied specification, so the implementation is combinational.

## 3. Validation
The Python reference checker compared all 16 source records with the inferred function; all 16 matched. It also checked a normal input (T08), a missing-input record, and an invalid binary value (`reset=2`). The two malformed records were rejected as intended. See `results/validation-run.txt` and `results/validation-results.csv`.

## 4. Evidence and reproducibility
`rtl/digital_controller.v` and `tb/tb_digital_controller.v` form the HDL design and testbench. Run `run_iverilog.bat` after installing Icarus Verilog to execute the HDL testbench. The current environment did not have Icarus Verilog installed, so the included HDL testbench has not been executed here; the recorded 16/16 result is from the Python reference checker, not an HDL simulator.

## 5. Limitations
The source files do not specify a clock, state transitions, timing, or detailed reset protocol. The combinational behavior and active-high reset are documented assumptions, not additional facts from the task brief.
