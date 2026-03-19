always @(posedge clk or posedge rst) begin
if (rst) begin
send_start_d <= 1'b0;
end else begin
send_start_d <= send_start;
end
end

// 状态机
always @(posedge clk or posedge rst) begin
if (rst) begin
state <= IDLE;
counter <= 32'b0;
repeat_count <= 2'b0;
beep <= 1'b0;
end else begin
state <= next_state;
if ((state == BEEP_ON && next_state != BEEP_ON)||(state == WAIT_5S && next_state != WAIT_5S)) begin
counter = 32'b0;
end else if(state ==BEEP_ON || state == WAIT_5S) begin
counter = counter+1;
end else begin
counter = 32'b0;
end

if (state == IDLE && send_start_rising) begin
repeat_count <= 2'b0;
end else if (next_state == BEEP_ON && state == WAIT_5S)
begin
repeat_count <= repeat_count + 1;
end
if (state == BEEP_ON) begin
beep <= 1'b1;
end else begin
beep <= 1'b0;
end
end
end
always @(*) begin
case (state)
IDLE: begin
if (send_start_rising || (repeat_count < 2 &&send_start_d)) begin
next_state = BEEP_ON;
end else if(repeat_count == 2) begin
next_state = IDLE;
end
end
BEEP_ON: begin
if (counter >= BEEP_DURATION) begin
next_state = BEEP_OFF;
end else begin
next_state = BEEP_ON;
end
end
BEEP_OFF: begin
next_state = WAIT_5S;
end
WAIT_5S: begin
if (counter >= WAIT_DURATION) begin
if (repeat_count == 2) begin
next_state = IDLE;
end else begin
next_state = BEEP_ON;
end
end
end
endcase
end
