# Assumptions and decisions

| Item | Decision | Reason / limitation |
|---|---|---|
| Reset polarity | Active-high | Inferred from all reset=1 supplied rows expecting output 0. |
| Output function | `~reset & enable & input_a & input_b` | Matches all 16 supplied expected_output values. |
| Logic type | Combinational | No clock, state, or timing fields are supplied. |
| Signal width | 1 bit per input/output | The dictionary examples are binary 0/1 values. |
| Missing field | Reject record | Learning guide says not to silently replace missing values. |
| Out-of-domain value | Reject non-binary values | Documented binary signal constraint. |
| Evidence | Python reference checker executed; HDL testbench provided | Icarus Verilog was not available in the build environment. |
