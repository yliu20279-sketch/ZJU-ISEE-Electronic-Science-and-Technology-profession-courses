module amount_counter(
    input clk,
    input rst,
    input eat_assure,
    output reg [2:0] amount_A  // 假设 amount_A 是8位值
);

// 初始化值参数
parameter INITIAL_VALUE = 3'd7;

// 边沿检测寄存器
reg eat_assure_prev;

always @(posedge clk or posedge rst) begin
    if (rst) begin
        // 复位状态
        eat_assure_prev <= 0;
        amount_A <= INITIAL_VALUE;
    end else begin
        // 保存当前状态用于下一周期的边沿检测
        eat_assure_prev <= eat_assure;
        
        // 检测 eat_assure 的上升沿
        if (eat_assure && !eat_assure_prev) begin
            // 只在上升沿触发减一操作
            if (amount_A > 0) begin  // 防止下溢
                amount_A <= amount_A - 1;
            end
        end
        
    end
end

endmodule