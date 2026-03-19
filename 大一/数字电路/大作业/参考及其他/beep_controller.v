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
    localparam BEEP_DURATION = 32'd50000000; // 假设50MHz时钟，1秒
    localparam WAIT_DURATION = 32'd250000000; // 假设50MHz时钟，5秒
    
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
            beep <= 1'b0;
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
            beep <= (state == BEEP_ON) ? 1'b1 : 1'b0;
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