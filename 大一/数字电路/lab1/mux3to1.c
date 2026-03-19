`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2025/03/18 16:05:20
// Design Name: 
// Module Name: mux3to1_4bit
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


module mux3to1_4bit(
    input [3:0] a,b,c,
    input [1:0] s,
    output reg [3:0] y
    );
    always @(*)begin
        case(s)
            2'b00:y=a;
            2'b01:y=b;
            2'b10:y=c;
            default:y=4'b0;
        endcase
    end
endmodule
