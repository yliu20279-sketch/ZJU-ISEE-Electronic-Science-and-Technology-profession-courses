`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2026/10/13 16:15:41
// Design Name: 
// Module Name: adder_4bits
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



module adder_4bits(
    input  [3:0] a,
    input  [3:0] b,
    input        ci,
    output [3:0] s,
    output       co
);

cla_4bit u_cla (
    .A(a),
    .B(b),
    .Cin(ci),
    .Sum(s),
    .Cout(co)
);

endmodule
