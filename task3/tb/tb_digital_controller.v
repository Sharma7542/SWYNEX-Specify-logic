`timescale 1ns/1ps
module tb_digital_controller;
    reg reset, enable, input_a, input_b;
    wire output_y;
    integer errors;
    integer i;

    digital_controller dut (
        .reset(reset), .enable(enable),
        .input_a(input_a), .input_b(input_b),
        .output_y(output_y)
    );

    // Supplied practice-data.csv: {reset, enable, input_a, input_b, expected_output}
    reg [4:0] vectors [0:15];

    initial begin
        vectors[0]  = 5'b00000; // T01
        vectors[1]  = 5'b00010; // T02
        vectors[2]  = 5'b00100; // T03
        vectors[3]  = 5'b00110; // T04
        vectors[4]  = 5'b01000; // T05
        vectors[5]  = 5'b01010; // T06
        vectors[6]  = 5'b01100; // T07
        vectors[7]  = 5'b01111; // T08
        vectors[8]  = 5'b10000; // T09
        vectors[9]  = 5'b10010; // T10
        vectors[10] = 5'b10100; // T11
        vectors[11] = 5'b10110; // T12
        vectors[12] = 5'b11000; // T13
        vectors[13] = 5'b11010; // T14
        vectors[14] = 5'b11100; // T15
        vectors[15] = 5'b11110; // T16

        errors = 0;
        $display("case_id,reset,enable,input_a,input_b,expected,observed,status");
        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = vectors[i][4:1];
            #10;
            if (output_y === vectors[i][0])
                $display("T%02d,%0d,%0d,%0d,%0d,%0d,%0d,PASS",
                    i+1, reset, enable, input_a, input_b, vectors[i][0], output_y);
            else begin
                $display("T%02d,%0d,%0d,%0d,%0d,%0d,%0d,FAIL",
                    i+1, reset, enable, input_a, input_b, vectors[i][0], output_y);
                errors = errors + 1;
            end
        end

        if (errors == 0)
            $display("SUMMARY: PASS - 16/16 supplied vectors");
        else
            $display("SUMMARY: FAIL - %0d mismatch(es)", errors);
        $finish;
    end
endmodule
