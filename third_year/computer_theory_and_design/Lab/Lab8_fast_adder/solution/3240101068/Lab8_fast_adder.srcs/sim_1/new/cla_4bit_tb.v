`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2026/10/12 21:30:01
// Design Name: 
// Module Name: cla_4bit_tb
// Project Name: 
// Target Devices: 
// Tool Versions: 
// Description: 
// 
// Dependencies: 
// 
// Revision:
// Revision 0.01 - File Created
// Additional Comments:
// 
//////////////////////////////////////////////////////////////////////////////////


module cla_4bit_tb;

reg [3:0] A, B;
reg Cin;

wire [3:0] Sum;
wire Cout;

integer i, j, k;
integer errors;

reg [4:0] expected;

cla_4bit uut (
    .A(A),
    .B(B),
    .Cin(Cin),
    .Sum(Sum),
    .Cout(Cout)
);

initial begin
    A = 0;
    B = 0;
    Cin = 0;
    errors = 0;

    for (i = 0; i < 16; i = i + 1) begin
        for (j = 0; j < 16; j = j + 1) begin
            for (k = 0; k < 2; k = k + 1) begin

                A = i;
                B = j;
                Cin = k;

                expected = {1'b0, A}
                         + {1'b0, B}
                         + Cin;

                #10;

                if ({Cout, Sum} !== expected) begin
                    $display("ERROR: A=%h B=%h Cin=%b",
                             A, B, Cin);
                    errors = errors + 1;
                end

            end
        end
    end

    if (errors == 0)
        $display("PASS: All 512 tests passed");
    else
        $display("FAIL: %0d errors", errors);

    $finish;
end

endmodule
