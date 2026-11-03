`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2026/10/13 15:21:48
// Design Name: 
// Module Name: carry_select_32bit_timing_tb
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


module carry_select_32bit_timing_tb;

reg  [31:0] A;
reg  [31:0] B;
reg         Cin;

wire [31:0] Sum;
wire        Cout;

reg [32:0] expected;

integer errors;
integer tests;
integer i;

// 实例�?32位进位�?�择加法�?
carry_select_32bit uut (
    .A(A),
    .B(B),
    .Cin(Cin),
    .Sum(Sum),
    .Cout(Cout)
);

// 自动�?查任�?
task check;
    input [31:0] a_in;
    input [31:0] b_in;
    input        cin_in;
    begin
        A = a_in;
        B = b_in;
        Cin = cin_in;

        // 使用33位计算，保留�?高位进位
        expected = {1'b0, a_in}
                 + {1'b0, b_in}
                 + {32'b0, cin_in};

        #100;

        tests = tests + 1;

        if ({Cout, Sum} !== expected) begin
            $display(
                "ERROR at %0t: A=%h B=%h Cin=%b Actual=%h Expected=%h",
                $time, A, B, Cin, {Cout, Sum}, expected
            );
            errors = errors + 1;
        end
    end
endtask

initial begin
    A = 0;
    B = 0;
    Cin = 0;
    errors = 0;
    tests = 0;

    // 1. 基本加法测试
    check(32'h00000000, 32'h00000000, 0);
    check(32'h00000001, 32'h00000001, 0);
    check(32'h12345678, 32'h87654321, 0);

    // 2. �?高位进位测试
    check(32'hFFFFFFFF, 32'h00000001, 0);
    check(32'hFFFFFFFF, 32'hFFFFFFFF, 1);

    // 3. 4位分块边界进位测�?
    check(32'h0000000F, 32'h00000001, 0);
    check(32'h000000FF, 32'h00000001, 0);
    check(32'h00000FFF, 32'h00000001, 0);
    check(32'h0000FFFF, 32'h00000001, 0);
    check(32'h000FFFFF, 32'h00000001, 0);
    check(32'h00FFFFFF, 32'h00000001, 0);
    check(32'h0FFFFFFF, 32'h00000001, 0);

    // 4. 连续跨越全部8�?4位块
    check(32'hFFFFFFFF, 32'h00000000, 1);

    // 5. 随机测试1000�?
    for (i = 0; i < 1000; i = i + 1) begin
        check($random, $random, $random);
    end

    // 6. 输出测试结果
    if (errors == 0)
        $display("PASS: All %0d tests passed", tests);
    else
        $display("FAIL: %0d errors in %0d tests", errors, tests);

    $finish;
end

endmodule
