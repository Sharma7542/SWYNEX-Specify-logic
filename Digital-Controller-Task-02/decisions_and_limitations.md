# Assumptions, Decisions, and Limitations

## Project
Digital controller (simulated) — SWYNEX VLSI Design Internship, Task 02.

## Decisions made from the supplied practice data
- Kept the supplied input field names: `case_id`, `reset`, `enable`, `input_a`, `input_b`, and `expected_output`.
- Examined all 16 supplied practice records.
- The output is `1` only for `reset=0`, `enable=1`, `input_a=1`, and `input_b=1`.
- Implemented the Boolean rule as `output_y = (~reset) & enable & input_a & input_b`.
- Used a combinational module because the supplied data does not specify a clock, state, or sequential behavior.
- Kept the original practice CSV and data dictionary as supplied; no real client data or credentials are used.

## Assumptions
- `reset` is interpreted as active-high because every supplied row with `reset=1` has expected output `0`.
- All five signal/value fields (`reset`, `enable`, `input_a`, `input_b`, `expected_output`) must be binary (`0` or `1`).
- A missing CSV value is invalid and must not be silently converted to zero.
- In RTL simulation, an unavailable/unknown one-bit signal is represented by `X`; a relevant unknown can propagate through the Boolean expression.

## Validation decisions
- Normal case: use supplied row `T08`, where output should be `1`.
- Missing-input case: check that the CSV validator rejects a blank input and that the RTL testbench demonstrates `X` propagation.
- Constraint-violation case: check that a non-binary value such as `input_a=2` is rejected.
- Also validate all 16 supplied records against the derived Boolean rule.

## Limitations
- This is a simulated practice assignment, not a real client controller.
- The dataset contains only 16 binary combinations and does not specify timing, clocking, reset synchronization, or physical I/O behavior.
- No FPGA/ASIC synthesis, place-and-route, or hardware-board demonstration is claimed.
- `X` is a four-state simulation value; synthesized hardware is implemented using physical logic levels.
