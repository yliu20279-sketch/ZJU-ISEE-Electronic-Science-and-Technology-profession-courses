`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2026/10/13 10:42:22
// Design Name: 
// Module Name: carry_select_32bit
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




module carry_select_32bit(
    input  [31:0] A,
    input  [31:0] B,
    input         Cin,
    output [31:0] Sum,
    output        Cout
);

wire [8:0] carry;

assign carry[0] = Cin;

// Block 0: 最低4位直接使用CLA
cla_4bit u_adder_low (
    .A(A[3:0]),
    .B(B[3:0]),
    .Cin(carry[0]),
    .Sum(Sum[3:0]),
    .Cout(carry[1])
);

// Block 1~7: 每块采用两个CLA和一个MUX
genvar i;

generate
    for (i = 1; i < 8; i = i + 1) begin : GEN_CSLA

        wire [3:0] sum0, sum1;
        wire cout0, cout1;
        wire [4:0] selected;

        // 假设输入进位为0
        cla_4bit u_adder0 (
            .A(A[i*4 +: 4]),
            .B(B[i*4 +: 4]),
            .Cin(1'b0),
            .Sum(sum0),
            .Cout(cout0)
        );

        // 假设输入进位为1
        cla_4bit u_adder1 (
            .A(A[i*4 +: 4]),
            .B(B[i*4 +: 4]),
            .Cin(1'b1),
            .Sum(sum1),
            .Cout(cout1)
        );

        // 根据前一级进位选择正确结果
        mux2 #(.WIDTH(5)) u_mux (
            .d0({cout0, sum0}),
            .d1({cout1, sum1}),
            .sel(carry[i]),
            .y(selected)
        );

        assign {carry[i+1], Sum[i*4 +: 4]} = selected;

    end
endgenerate

assign Cout = carry[8];

endmodule
