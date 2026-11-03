`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2026/10/13 16:19:07
// Design Name: 
// Module Name: pipeline_adder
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



module pipeline_adder(
    input             clk,
    input      [31:0] a,
    input      [31:0] b,
    input             ci,
    output reg [31:0] s,
    output reg        co
);

// Stage 1 registers
reg [7:0] sum1;
reg carry1;
reg [23:0] a1, b1;

// Stage 2 registers
reg [15:0] sum2;
reg carry2;
reg [15:0] a2, b2;

// Stage 3 registers
reg [23:0] sum3;
reg carry3;
reg [7:0] a3, b3;

// 8-bit adders with carry
wire [8:0] add1, add2, add3, add4;

assign add1 = {1'b0, a[7:0]}
            + {1'b0, b[7:0]} + ci;

assign add2 = {1'b0, a1[7:0]}
            + {1'b0, b1[7:0]} + carry1;

assign add3 = {1'b0, a2[7:0]}
            + {1'b0, b2[7:0]} + carry2;

assign add4 = {1'b0, a3}
            + {1'b0, b3} + carry3;

// Four pipeline stages
always @(posedge clk) begin

    // Stage 1
    sum1   <= add1[7:0];
    carry1 <= add1[8];
    a1     <= a[31:8];
    b1     <= b[31:8];

    // Stage 2
    sum2   <= {add2[7:0], sum1};
    carry2 <= add2[8];
    a2     <= a1[23:8];
    b2     <= b1[23:8];

    // Stage 3
    sum3   <= {add3[7:0], sum2};
    carry3 <= add3[8];
    a3     <= a2[15:8];
    b3     <= b2[15:8];

    // Stage 4
    s  <= {add4[7:0], sum3};
    co <= add4[8];

end

endmodule

