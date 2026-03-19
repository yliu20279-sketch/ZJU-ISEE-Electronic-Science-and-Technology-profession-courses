`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2025/04/21 18:40:35
// Design Name: 
// Module Name: display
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



module display(
    input clk,
    input reset,
    output reg [6:0] seg,
    output reg [3:0] an
    );
    
    reg [3:0] state_seg;
    reg [6:0] seg_rom [0:16];

    initial begin
        seg_rom[0]  = 7'h6d; // 2
        seg_rom[1]  = 7'h7e; // 0
        seg_rom[2]  = 7'h6d; // 2
        seg_rom[3]  = 7'h5b; // 5
        seg_rom[4]  = 7'h00; // 空格
        seg_rom[5]  = 7'h7e; // 0
        seg_rom[6]  = 7'h79; // 3
        seg_rom[7]  = 7'h00; // 空格
        seg_rom[8]  = 7'h6d; // 2
        seg_rom[9]  = 7'h70; // 7
        seg_rom[10] = 7'h00; // 空格
        seg_rom[11] = 7'h3d; // d
        seg_rom[12] = 7'h3d;
        seg_rom[13] = 7'h30; // l
        seg_rom[14] = 7'h00;
        seg_rom[15] = 7'h00;
        seg_rom[16] = 7'h00;
    end 

    reg [27:0] seg_counter;
    wire clk_div = (seg_counter == 28'd199_999_999);
    always @(posedge clk) begin
        seg_counter <= (clk_div) ? 0:seg_counter + 1;
    end
    
    always @(posedge clk_div) begin
        if(state_seg ==13 || reset)
            state_seg <= 0;
        else
            state_seg <= state_seg + 1;
    end

    reg [1:0] state_an;

    reg [16:0] scan_counter;
    wire scan_clk = (scan_counter == 17'd19999); 
    always @(posedge clk) begin
        scan_counter <= (scan_clk) ? 0 : scan_counter + 1;
    end

    always @(posedge scan_clk) begin
        case (state_an)
            0: begin an = 4'b1000; seg = seg_rom[state_seg]; end // 显示第1个字符
            1: begin an = 4'b0100; seg = seg_rom[state_seg + 1]; end // 显示第2个字符
            2: begin an = 4'b0010; seg = seg_rom[state_seg + 2]; end // 显示第3个字符
            3: begin an = 4'b0001; seg = seg_rom[state_seg + 3]; end // 显示第4个字符
        endcase
        state_an <= state_an + 1;
    end
endmodule