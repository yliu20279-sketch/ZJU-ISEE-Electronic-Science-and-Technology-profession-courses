module mac_query (
    input clk,
    output tx,
    input start_query, 
    input rx,
    input rst  
);

    reg [7:0] mac_address [5:0];  // 存储MAC地址的数组（6字节）

    reg [7:0] tx_byte;
    reg sig;      //读入的完成信号，输出的开始信号
    wire tx_done;

    uart_t uart_t_1(
		.clk(clk),
		.tx(tx),
		.message(tx_byte),
		.run(sig),
        .tx_done(tx_done)
	);			//输出

    localparam CMD_LEN = 8;
    reg [7:0] cmd [0:CMD_LEN-1] = {
        8'h41, 8'h54, 8'h2B, 8'h41, 8'h44, 8'h44, 8'h52, 8'h3F  // "AT+ADDR?"
    };
    reg [3:0] cmd_index = 0;

    typedef enum {TX_IDLE, TX_SEND, TX_WAIT} tx_ctrl_state_t;
    tx_ctrl_state_t tx_state;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            tx_state <= TX_IDLE;
            cmd_index <= 0;
            sig <= 1'b0;
        end else begin
            case (tx_state)
                TX_IDLE: begin
                    if (start_query) begin  // 检测到外部触发信号
                        tx_byte <= cmd[0];  // 准备发送第一个字节（'A'）
                        sig <= 1'b1;   // 启动发送
                        tx_state <= TX_SEND;
                    end
                end
                TX_SEND: begin
                    sig <= 1'b0;       // 确保仅在一个周期内触发
                    if (tx_done) begin      // 等待当前字节发送完成
                        if (cmd_index == CMD_LEN - 1) begin
                            cmd_index <= 0;
                            tx_state <= TX_IDLE;  // 返回空闲状态
                        end else begin
                            cmd_index <= cmd_index + 1;
                            tx_byte <= cmd[cmd_index + 1];  // 准备下一字节
                            sig <= 1'b1;               // 继续发送
                        end
                    end
                end
            endcase
        end
    end

    wire [7:0] message;  ///rx,message分别是什么，搞混了、、、
    uart_r uart_r_1(
		.clk(clk),
		.rx(rx),
		.message(message),
		.over(sig)
	);		//读入

    typedef enum {RX_IDLE, WAIT_HEADER, READ_MAC} rx_parse_state_t;
    rx_parse_state_t rx_state;

    reg [5:0] mac_bytes_received = 0;
    reg [7:0] mac_buffer [5:0];
    reg [3:0] header_index;
    localparam HEADER = "OK+LADD:";
    localparam HEADER_LEN = 8;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            rx_state <= RX_IDLE;
            mac_bytes_received <= 0;
        end else if (sig) begin
            case (rx_state)
                RX_IDLE: begin
                    if (message == HEADER[0]) begin
                        header_index <= 1;
                        rx_state <= WAIT_HEADER;
                    end
                end
                WAIT_HEADER: begin
                    if (message == HEADER[header_index]) begin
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
                        mac_buffer[mac_bytes_received] <= message;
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

module uart_r(
	input clk,
	input wire rx,
	output reg [7:0] message,
	output reg over = 0
);                  									//clk为FPGA板载时钟（100MHz），rx为读入的串行信号，message为对应的并行信号，over的下降沿将表示读入转换完成
                                                
	reg [13:0] cnt_clk = 0;								//需要一个量来数clk的个数，每10416个clk，对应0.208us，即波特率9600对应的1bit占用的时常
	reg [4:0] cnt_message = 0;								//计数message的位数，表征传递进行到了第几位
	reg [7:0] message_mid = 0;								//message的前体，在over的下降沿传递给message，避免传递没结束，message就有输出值了
	reg r_start = 1;										//判断第一个0位，表示传递开始
	
	always @(posedge clk) begin
		if (rx==0 && r_start==1) begin
			cnt_clk <= cnt_clk+1;
			if (cnt_clk==5208 && rx==0) begin
				r_start <= 0;
				cnt_clk <= 0;
				cnt_message <= 0;
				message_mid <= 0;
			end
		end												//判断是否为开始位，是时开始计算clk，数5208下（0.5bit）即在开始位中间，开始读数
		else if (r_start==0) begin
			cnt_clk <= cnt_clk + 1;
			if (cnt_clk==10416) begin 					//每10416个clk读一次
				message_mid[cnt_message] <= rx;
				cnt_message <= cnt_message + 1;
				cnt_clk <= 0;
			end												
			else if (cnt_message==8) begin				//读完第8位不读了
				if (cnt_clk==6000) begin				//在数据位第8位的中间往右走5208个clk进入终止位（默认无奇偶校验位），在终止位中（往右走6000个clk和10000个clk之间）输出一个over信号
					over <= 1;
				end
				if (cnt_clk==10000) begin				//over下降沿，传递完成，message_mid赋值给message，所有信号还原
					over<=0;
					cnt_clk<=0;
					cnt_message<=0;
					r_start<=1;
					message<=message_mid;
					message_mid<=0;
				end
			end
		end												//开始读数，每10416个clk读一次
		else begin
			r_start<=1;
			over<=0;
		end
	end

endmodule

module uart_t(                                                       //查一下tx_done几个位置对不对、、、
	input wire [7:0] message,
	input clk,
	output reg tx = 1,
	input wire run,
	output reg tx_done = 0
);																	//大致思路与输入类似，tx连接蓝牙的rx，注意run信号为开始信号，连接的输入的over信号

	reg [12:0] cnt_clk = 0;
	reg [4:0] cnt_message = 0;
	reg t_start = 1;
	
	always @(posedge clk) begin
		if (run==1 && t_start==1) begin
			t_start <= 0;
			cnt_clk <= 0;
			tx_done <= 0;
		end
		else if (run==0 && t_start==0 && cnt_message==0) begin				//在run的下降沿开始输出
			tx <= 0;
			cnt_clk <= cnt_clk + 1;
            tx_done <= 0;
			if (cnt_clk==10416) begin
				tx <= message[cnt_message];
				cnt_clk <= 0;
				cnt_message <= 1;
				t_start <= 0;
			end
		end
		else if (cnt_message >= 1) begin
			cnt_clk <= cnt_clk+1;
			if (cnt_clk==10416) begin
				cnt_clk <= 0;
				if (cnt_message==8) begin
					tx <= 1;
					t_start <= 1;
					cnt_message <= 0;
					tx_done <= 1;
				end
				else begin
					tx <= message[cnt_message];
					cnt_message <= cnt_message + 1;
                    tx_done <= 0;
				end
			end
		end
		else begin
			tx <= 1;
            tx_done <= 0;
		end
	end
endmodule
