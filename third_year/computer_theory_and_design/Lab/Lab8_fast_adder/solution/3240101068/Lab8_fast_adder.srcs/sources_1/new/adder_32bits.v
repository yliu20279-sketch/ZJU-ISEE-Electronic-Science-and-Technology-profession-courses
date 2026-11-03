`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2026/10/13 16:16:18
// Design Name: 
// Module Name: adder_32bits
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



module adder_32bits(
    input  [31:0] a,
    input  [31:0] b,
    input         ci,
    output [31:0] s,
    output        co
);

carry_select_32bit u_csla (
    .A(a),
    .B(b),
    .Cin(ci),
    .Sum(s),
    .Cout(co)
);

endmodule

