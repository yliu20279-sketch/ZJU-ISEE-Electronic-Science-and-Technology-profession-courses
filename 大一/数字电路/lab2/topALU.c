`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2025/03/18 15:51:01
// Design Name: 
// Module Name: top_ALU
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


module top_ALU(
    input [3:0] A,B,
    input [2:0] F,
    output [3:0] R
    );
    
    wire [3:0] add,sub,multi;
    wire [1:0] sel;
    
    adder_4bit adder(
        .a(A),
        .b(B),
        .y(add)
    );
    
    sub_4bit subtractor(
        .a(A),
        .b(B),
        .y(sub)
    );
    
    multi_4bit mutiplier(
        .a(A),
        .b(B),
        .y(multi)
    );
    
    assign sel = (F == 3'b000) ? 2'b00 : 
                 (F == 3'b001) ? 2'b01 :  
                 (F == 3'b010) ? 2'b10 :  
                 2'b11;
    
     
    mux3to1_4bit output_mux(
        .a(add),
        .b(sub),
        .c(multi),
        .s(sel),
        .y(R)
    );
    
endmodule
