// Task 3 - Simulated digital controller
// Assumption: reset is active-high and forces output low.
// Boolean behavior inferred from the supplied practice-data.csv:
// output = ~reset & enable & input_a & input_b
module digital_controller (
    input  wire reset,
    input  wire enable,
    input  wire input_a,
    input  wire input_b,
    output wire output_y
);
    assign output_y = (~reset) & enable & input_a & input_b;
endmodule
