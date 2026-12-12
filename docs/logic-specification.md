# Digital Controller – Logic Specification

## 1. Inputs and Output

| Signal | Type | Description |
|---|---|---|
| reset | Input | Reset control |
| enable | Input | Enable control |
| input_a | Input | Data input A |
| input_b | Input | Data input B |
| expected_output | Output reference | Expected controller output |

## 2. Boolean Equation

Y = (~reset) AND enable AND input_a AND input_b

## 3. Functional Description

The output is HIGH only when reset is LOW and enable,
input_a, and input_b are all HIGH.

For all other input combinations, the output is LOW.

## 4. Design Assumptions

1. All four inputs are binary signals (0 or 1).
2. Reset is interpreted as active HIGH because output
   remains LOW whenever reset is 1 in the supplied dataset.
3. Reset has priority over enable.
4. The design is combinational because no clock or
   sequential behavior is specified in the supplied data.
5. No internal state or memory is required.

## 5. Verification Reference

The original practice-data.csv contains 16 input
combinations. The RTL implementation must match all
16 expected_output values.

Additional validation will cover:
- Normal input.
- Missing or empty input.
- Constraint violation.
