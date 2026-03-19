module receive (
	input data,
	input clk,
	input rst
	///output reg [7:0] mac_address [5:0]  // 存储MAC地址的数组（6字节）
);
	
    parameter RX_IDLE = 0, WAIT_HEADER = 1, READ_MAC =2;
    reg [1:0] rx_state = 0;

    reg [5:0] mac_bytes_received = 0;
    reg [7:0] mac_col = 0;
    reg [7:0] mac_buffer [0:5];
    reg [6:0] header_index;
    reg [7:0] HEADER [0:7]= {
        8'h4f, 8'h4b, 8'h2b, 8'h4c, 8'h41, 8'h44, 8'h44
    };///"OK+LADD:"
    localparam HEADER_LEN = 64;

    always @(posedge clk or negedge rst) begin
        if (rst) begin
            rx_state <= RX_IDLE;
            mac_bytes_received <= 0;
        end else begin
            case (rx_state)
                RX_IDLE: begin
                    if (data == HEADER[0]) begin
                        header_index <= 1;
                        rx_state <= WAIT_HEADER;
                    end
                end
                WAIT_HEADER: begin
                    if (data == HEADER[header_index]) begin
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
                    if (mac_bytes_received < 6 && mac_col < 8) begin
                        mac_buffer[mac_bytes_received][mac_col] <= data;
                        mac_col <= mac_col + 1;
                    end else if (mac_bytes_received < 6)begin
                        mac_bytes_received <= mac_bytes_received + 1;
                        mac_col <= 0;
                    end
                    end else begin
                        rx_state <= RX_IDLE;
                        mac_col <= 0;
                        mac_bytes_received <= 0;
                    end
                end
            endcase
        end
    end

endmodule