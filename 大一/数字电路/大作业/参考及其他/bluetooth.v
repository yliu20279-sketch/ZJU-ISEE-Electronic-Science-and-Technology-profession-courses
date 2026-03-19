`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2025/05/12 17:20:08
// Design Name: 
// Module Name: bluetooth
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


module bluetooth(
    input clk_0,        // 主时钟输入
    input rst_pin,      // 复位按钮
    input [7:0] data,   // 输入数据
    input send_pin,     // 发送触发信号
    output tx_pin,      // UART TX输出
    output led          // 状态指示灯
);

wire clk_9600;
wire tx_busy;

// 生成9600Hz时钟（若需精确波特率）
clock_divider #(
    .DIVISOR(10416)     // 100MHz / 9600 ≈ 10416
) u_clock_div (
    .clk_in(clk_0),
    .rst(rst_pin),
    .clk_out(clk_9600)
);

uart_tx u_uart_tx (
    .clk(clk_9600),
    .rst(rst_pin),
    .data(data),
    .send(send_pin),
    .tx(tx_pin),
    .busy(tx_busy)
);

assign led = tx_busy;   // LED显示发送状态

endmodule

module uart_tx (
    input clk,          // 主时钟 (e.g., 100MHz)
    input rst,          // 高电平复位
    input [7:0] data,   // 待发送数据
    input send,         // 发送使能信号
    output reg tx,      // 串行输出
    output reg busy     // 发送忙标志
);

localparam CLK_FREQ = 100_000_000;    // 输入时钟频率
localparam BAUD_RATE = 9600;          // 目标波特率
localparam DIVISOR = CLK_FREQ / BAUD_RATE;

reg [15:0] clk_counter = 0;
reg [3:0] bit_index = 0;
reg [7:0] tx_data = 0;

// 状态机定义
parameter IDLE=0, START_BIT=1, DATA_BITS=2, STOP_BIT=3;
reg [1:0] state = 2'b0;

always @(posedge clk) begin
    if (rst) begin
        state <= IDLE;
        tx <= 1'b1;
        busy <= 1'b0;
    end else begin
        case (state)
            IDLE: begin
                tx <= 1'b1;
                if (send) begin
                    tx_data <= data;
                    state <= START_BIT;
                    busy <= 1'b1;
                    clk_counter <= 0;
                end else begin
                    busy <= 1'b0;
                end
            end
            
            START_BIT: begin
                tx <= 1'b0;         // 起始位
                if (clk_counter >= DIVISOR-1) begin
                    clk_counter <= 0;
                    state <= DATA_BITS;
                    bit_index <= 0;
                end else begin
                    clk_counter <= clk_counter + 1;
                end
            end
            
            DATA_BITS: begin
                tx <= tx_data[bit_index];   // LSB-first
                if (clk_counter >= DIVISOR-1) begin
                    clk_counter <= 0;
                    if (bit_index == 7) begin
                        state <= STOP_BIT;
                    end else begin
                        bit_index <= bit_index + 1;
                    end
                end else begin
                    clk_counter <= clk_counter + 1;
                end
            end
            
            STOP_BIT: begin
                tx <= 1'b1;         // 停止位
                if (clk_counter >= DIVISOR-1) begin
                    clk_counter <= 0;
                    state <= IDLE;
                end else begin
                    clk_counter <= clk_counter + 1;
                end
            end
        endcase
    end
end

endmodule

module clock_divider #(
    parameter DIVISOR = 10416
)(
    input clk_in,
    input rst,
    output reg clk_out
);

reg [15:0] counter = 0;

always @(posedge clk_in) begin
    if (rst) begin
        counter <= 0;
        clk_out <= 0;
    end else begin
        if (counter >= DIVISOR-1) begin
            counter <= 0;
            clk_out <= ~clk_out;
        end else begin
            counter <= counter + 1;
        end
    end
end

endmodule

