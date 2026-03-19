`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2025/06/03 16:28:09
// Design Name: 
// Module Name: beep_trigger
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


module trigger_top(
    input clk,
    input rst,
    input done,
    output reg beep,
    output reg confirm,
    output reg eat_assure,
    output [4:0] cur_hour,
    output [5:0] cur_min
    );

    wire [5:0] cur_sec;
    wire send_start;

    reg [3:0] state;
    reg [3:0] next_state;
    reg [26:0] cnt;
    always @(posedge clk or posedge rst) begin
        if(rst) begin
            state <= 4'b0000;
            beep <= 1;
            confirm <= 1;
            eat_assure <= 1;
            cnt <= 27'b0;
        end else begin
            state <= next_state;
            if(state == 4'b0001)begin
                beep <= 0;
                confirm <= 1;
                eat_assure <= 0;
            end
            if(state == 4'b0010)begin
                beep <= 1;
                confirm <= 1;
                eat_assure <= 0;
                cnt <= cnt+1;
            end
            if(state == 4'b0011)begin
                beep <= 1;
                confirm <= 0;
                eat_assure <= 0;
                cnt <= 27'b0;
            end
            if(state == 4'b0100)begin
                beep <= 1;
                confirm <= 1;
                eat_assure <= 0;
                cnt <= cnt+1;
            end            
            if(state == 4'b0101)begin
                beep <= 1;
                confirm <= 1;
                eat_assure <= 1;
                cnt <= 27'b0;
            end
        end
    end

    always @(*) begin
        case(state) 
            4'b0000: begin
                if(send_start) next_state = 4'b0001;
                else next_state = 4'b0000;
            end
            4'b0001: begin
                next_state = 4'b0010;
            end
            4'b0010: begin
                if(done) next_state = 4'b0011;
                else if(cnt < 27'b1_00000_00000_00000_00000_000000) next_state = 4'b0010;
                else next_state = 4'b0001;
            end
            4'b0011: begin
                next_state = 4'b0100;
            end
            4'b0100: begin
                if(done) next_state = 4'b0101;
                else if(cnt < 27'b1_00000_00000_00000_00000_000000) next_state = 4'b0100;
                else next_state = 4'b0101;
            end
            4'b0101: begin
                next_state = 4'b0000;
            end
        endcase
    end

    clock absolute_clk(
        .clk(clk),
        .rst(rst),
        .cur_sec(cur_sec),
        .cur_min(cur_min),
        .cur_hour(cur_hour)
    );

    // beep_controller uut(
    //     .clk(clk),
    //     .rst(rst),
    //     .send_start(send_start),
    //     .beep(beep)
    // );

    send_st uus(
        .clk(clk),
        .rst(rst),
        .cur_hour(cur_hour),
        .cur_min(cur_min),
        .send_start(send_start)
    );
    // confirm_beep conf(
    //     .clk(clk),
    //     .button_raw(done),
    //     .beep(confirm)
    // );
endmodule

module clock(
    input clk,
    input rst,
    output reg [5:0] cur_sec,
    output reg [5:0] cur_min,
    output reg [4:0] cur_hour
);

    reg [28:0] counter;
    reg second_pulse;

        always @(*) begin
        second_pulse = (counter == 29'd99_999_999);  // 组合逻辑检测
    end
        

    // 分频+时间进位整合
    always @(posedge clk or posedge rst) begin
        if (rst) begin
            counter <= 29'd0;
            cur_sec <= 6'd0;
            cur_min <= 6'd0;
            cur_hour <= 5'd0;
        end
        else begin
            // 分频计数器
            if (counter == 29'd99_999_999) 
                counter <= 0;
            else
                counter <= counter + 1;
            
            // 秒脉冲触发时间更新
            if (second_pulse) begin
                if (cur_sec == 59) begin
                    cur_sec <= 0;
                    // 分钟进位时保留原始值判断
                    if (cur_min == 59) begin
                        cur_min <= 0;
                        cur_hour <= (cur_hour == 23) ? 0 : cur_hour + 1;
                    end
                    else
                        cur_min <= cur_min + 1;
                end
                else
                    cur_sec <= cur_sec + 1;
            end
        end
    end
endmodule

module send_st(
    input clk,
    input rst,
    input wire [5:0] cur_min,
    input wire [4:0] cur_hour,
    output reg send_start
);
    localparam tri_min_1 = 6'd0;
    localparam tri_hour_1 = 5'd0;
    localparam tri_min_2 = 6'd0;
    localparam tri_hour_2 = 5'd0;
    
    always @(posedge clk or posedge rst) begin
        if(rst) begin
            send_start = 0;
        end else begin
        if(tri_min_1 == cur_min && tri_hour_2 == cur_hour ||
        tri_min_2 == cur_min && tri_hour_2 == cur_hour)
            send_start <= 1;
        else
            send_start <= 0;
        end
    end
endmodule

module beep_controller (
    input wire clk,
    input wire rst,
    input wire send_start,
    output reg beep
);

    // 状态定义
    localparam IDLE     = 2'b00;
    localparam BEEP_ON  = 2'b01;
    localparam BEEP_OFF = 2'b10;
    localparam WAIT_5S  = 2'b11;
    
    // 常量定义
    localparam BEEP_DURATION = 32'd50000000; 
    localparam WAIT_DURATION = 32'd1500_000_000; // 15秒
    
    // 信号声明
    reg [1:0] state, next_state;
    reg [31:0] counter;
    reg [1:0] repeat_count;
    reg send_start_d;
    wire send_start_rising;
    
    // 输入信号打拍
    always @(posedge clk or posedge rst) begin
        if (rst) begin
            send_start_d <= 1'b0;
        end else begin
            send_start_d <= send_start;
        end
    end
    
    // 上升沿检测
    assign send_start_rising = send_start & (~send_start_d);
    
    // 主状态机 - 时序逻辑
    always @(posedge clk or posedge rst) begin
        if (rst) begin
            state <= IDLE;
            counter <= 32'b0;
            repeat_count <= 2'b0;
            beep <= 1'b1;
        end else begin
            state <= next_state;
            
            // 计数器控制
            if ((state == BEEP_ON && next_state != BEEP_ON) || 
                (state == WAIT_5S && next_state != WAIT_5S)) begin
                counter <= 32'b0; // 状态退出时清零计数器
            end else if (state == BEEP_ON || state == WAIT_5S) begin
                counter <= counter + 1; // 计时状态下递增计数器
            end
            
            // 重复次数控制
            if (state == IDLE && send_start_rising) begin
                repeat_count <= 2'b0; // 新请求重置计数
            end else if (state == WAIT_5S && next_state == BEEP_ON) begin
                repeat_count <= repeat_count + 1; // 每次循环增加计数
            end
            
            // 蜂鸣器输出控制
            beep <= (state == BEEP_ON) ? 1'b0 : 1'b1;
        end
    end
    
    // 次态逻辑 - 组合逻辑
    always @(*) begin
        case (state)
            IDLE: begin
                if (send_start_rising || (repeat_count < 2 && send_start_d)) begin
                    next_state = BEEP_ON; // 启动蜂鸣器
                end else begin
                    next_state = IDLE; // 保持空闲
                end
            end
            
            BEEP_ON: begin
                if (counter >= BEEP_DURATION) begin
                    next_state = BEEP_OFF; // 蜂鸣时间结束
                end else begin
                    next_state = BEEP_ON; // 继续蜂鸣
                end
            end
            
            BEEP_OFF: begin
                next_state = WAIT_5S; // 进入等待状态
            end
            
            WAIT_5S: begin
                if (counter >= WAIT_DURATION) begin
                    if (repeat_count >= 2) begin
                        next_state = IDLE; // 完成3次循环后返回空闲
                    end else begin
                        next_state = BEEP_ON; // 继续下一次循环
                    end
                end else begin
                    next_state = WAIT_5S; // 继续等待
                end
            end
            
            default: begin
                next_state = IDLE; // 默认状态为空闲
            end
        endcase
    end

endmodule   


module confirm_beep(
    input clk,
    input rst,
    input button_raw,
    output reg beep
);
    wire button_debounced;

    debounce debounce_inst(
        .clk(clk),
        .button_in(button_raw),
        .button_out(button_debounced)
    );

    reg prev_button;
    always @(posedge clk) begin
        prev_button <= button_debounced;
        if (button_debounced && !prev_button) begin
            beep <= ~beep;
        end
    end
endmodule

module debounce(
    input clk,
    input button_in,
    output reg button_out
);
    reg [19:0] counter;
    reg button_sync;

    always @(posedge clk) begin
        button_sync <= button_in;
    end

    always @(posedge clk) begin
        if (button_sync != button_out) begin
            counter <= counter + 1;
            if (counter == 20'hFFFFF) begin
                button_out <= button_sync;
                counter <= 0;
            end
        end else begin
            counter <= 0;
        end
    end
endmodule



