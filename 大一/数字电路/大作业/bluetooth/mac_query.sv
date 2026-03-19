`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2025/05/22 11:25:49
// Design Name: 
// Module Name: mac_query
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

module mac_query (
    input clk,
    input rst,
    output uart_tx_pin,
    input start_query, 
    input uart_rx_pin,
    output [7:0] mac_address [5:0]  // 存储MAC地址的数组（6字节）
);

// --------------------------
// UART发送控制逻辑
// --------------------------
reg [7:0] tx_byte;
reg tx_start;
wire tx_done;

// 定义要发送的AT指令："AT+ADDR?\r\n"
localparam CMD_LEN = 8;
reg [7:0] cmd [0:CMD_LEN-1] = {
    8'h41, 8'h54, 8'h2B, 8'h41, 8'h44, 8'h44, 8'h52, 8'h3F  // "AT+ADDR?"
};

reg [3:0] cmd_index;

uart_tx uart_tx_inst (
    .clk(clk),
    .rst(rst),
    .tx_data(tx_byte),
    .tx_start(tx_start),
    .tx_done(tx_done),
    .tx_pin(uart_tx_pin)
);

// --------------------------
// UART发送控制逻辑（修正部分）
// --------------------------
// 发送状态机定义
typedef enum {TX_IDLE, TX_SEND, TX_WAIT} tx_ctrl_state_t;
tx_ctrl_state_t tx_state;

always @(posedge clk or posedge rst) begin
    if (rst) begin
        tx_state <= TX_IDLE;
        cmd_index <= 0;
        tx_start <= 1'b0;
    end else begin
        case (tx_state)
            TX_IDLE: begin
                if (start_query) begin  // 检测到外部触发信号
                    tx_byte <= cmd[0];  // 准备发送第一个字节（'A'）
                    tx_start <= 1'b1;   // 启动发送
                    tx_state <= TX_SEND;
                end
            end
            TX_SEND: begin
                tx_start <= 1'b0;       // 确保仅在一个周期内触发
                if (tx_done) begin      // 等待当前字节发送完成
                    if (cmd_index == CMD_LEN - 1) begin
                        cmd_index <= 0;
                        tx_state <= TX_IDLE;  // 返回空闲状态
                    end else begin
                        cmd_index <= cmd_index + 1;
                        tx_byte <= cmd[cmd_index + 1];  // 准备下一字节
                        tx_start <= 1'b1;               // 继续发送
                    end
                end
            end
        endcase
    end
end

// --------------------------
// UART接收解析逻辑
// --------------------------
wire [7:0] rx_data;
wire rx_done;
reg [5:0] mac_bytes_received;
reg [7:0] mac_buffer [5:0];

uart_rx uart_rx_inst (
    .clk(clk),
    .rst(rst),
    .rx_pin(uart_rx_pin),
    .rx_data(rx_data),
    .rx_done(rx_done)
);

// 解析状态机（示例：查找"OK+LADD:"后提取MAC地址）
typedef enum {RX_IDLE, WAIT_HEADER, READ_MAC} rx_parse_state_t;
rx_parse_state_t rx_state;
reg [3:0] header_index;
localparam HEADER = "OK+LADD:";
localparam HEADER_LEN = 8;

always @(posedge clk or posedge rst) begin
    if (rst) begin
        rx_state <= RX_IDLE;
        mac_bytes_received <= 0;
    end else if (rx_done) begin
        case (rx_state)
            RX_IDLE: begin
                if (rx_data == HEADER[0]) begin
                    header_index <= 1;
                    rx_state <= WAIT_HEADER;
                end
            end
            WAIT_HEADER: begin
                if (rx_data == HEADER[header_index]) begin
                    if (header_index == HEADER_LEN - 1) begin
                        rx_state <= READ_MAC;
                        mac_bytes_received <= 0;
                    end else begin
                        header_index <= header_index + 1;
                    end
                end else begin
                    rx_state <= RX_IDLE;
                end
            end
            READ_MAC: begin
                if (mac_bytes_received < 6) begin
                    mac_buffer[mac_bytes_received] <= rx_data;
                    mac_bytes_received <= mac_bytes_received + 1;
                end else begin
                    rx_state <= RX_IDLE;
                end
            end
        endcase
    end
end

// 输出MAC地址
assign mac_address = mac_buffer;

endmodule