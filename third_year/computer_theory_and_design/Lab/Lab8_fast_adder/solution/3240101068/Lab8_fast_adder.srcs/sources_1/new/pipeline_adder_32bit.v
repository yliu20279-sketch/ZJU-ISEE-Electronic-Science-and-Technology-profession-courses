`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2026/10/13 16:17:43
// Design Name: 
// Module Name: pipeline_adder_32bit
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


module pipeline_adder_32bit(
    input              clk,
    input              rst,
    input      [31:0]  A,
    input      [31:0]  B,
    input              Cin,
    output reg [31:0]  Sum,
    output reg         Cout
);

// 第1级寄存器
reg [7:0]  sum1;
reg        carry1;
reg [23:0] a1, b1;

// 第2级寄存器
reg [15:0] sum2;
reg        carry2;
reg [15:0] a2, b2;

// 第3级寄存器
reg [23:0] sum3;
reg        carry3;
reg [7:0]  a3, b3;

// 各级9位加法结果
wire [8:0] add1, add2, add3, add4;

// 第1级：计算最低8位
assign add1 = {1'b0, A[7:0]}
            + {1'b0, B[7:0]}
            + Cin;

// 第2级：计算第15:8位
assign add2 = {1'b0, a1[7:0]}
            + {1'b0, b1[7:0]}
            + carry1;

// 第3级：计算第23:16位
assign add3 = {1'b0, a2[7:0]}
            + {1'b0, b2[7:0]}
            + carry2;

// 第4级：计算最高8位
assign add4 = {1'b0, a3}
            + {1'b0, b3}
            + carry3;

// 四级流水线寄存器
always @(posedge clk) begin

    if (rst) begin
        sum1   <= 8'd0;
        carry1 <= 1'b0;
        a1     <= 24'd0;
        b1     <= 24'd0;

        sum2   <= 16'd0;
        carry2 <= 1'b0;
        a2     <= 16'd0;
        b2     <= 16'd0;

        sum3   <= 24'd0;
        carry3 <= 1'b0;
        a3     <= 8'd0;
        b3     <= 8'd0;

        Sum    <= 32'd0;
        Cout   <= 1'b0;
    end
    else begin

        // Pipeline Stage 1
        sum1   <= add1[7:0];
        carry1 <= add1[8];

        // 保存尚未计算的高24位
        a1 <= A[31:8];
        b1 <= B[31:8];

        // Pipeline Stage 2
        sum2   <= {add2[7:0], sum1};
        carry2 <= add2[8];

        // 保存尚未计算的高16位
        a2 <= a1[23:8];
        b2 <= b1[23:8];

        // Pipeline Stage 3
        sum3   <= {add3[7:0], sum2};
        carry3 <= add3[8];

        // 保存尚未计算的最高8位
        a3 <= a2[15:8];
        b3 <= b2[15:8];

        // Pipeline Stage 4
        Sum  <= {add4[7:0], sum3};
        Cout <= add4[8];

    end
end

endmodule

