module send (
    input clk_sys,
    input rst,
    input start_query,
    output reg data = 1
);

    localparam CMD_LEN = 8;
    reg [7:0] cmd [0:CMD_LEN-1] = {
        8'h41, 8'h54, 8'h2B, 8'h41, 8'h44, 8'h44, 8'h52, 8'h3F  // "AT+ADDR?"
    };
    reg [3:0] cmd_index = 0;
    reg [3:0] cmd_col = 0;
    reg [1:0] tx_state = 0;
    parameter TX_IDLE = 0, TX_SEND = 1;

    always @(posedge clk_sys or negedge rst) begin
        if (!rst) begin
            tx_state <= TX_IDLE;
            cmd_index <= 0;
            cmd_col <= 0;
            data <= 1;
            ///sig <= 1'b0;
        end else begin
            case (tx_state)
                TX_IDLE: begin
                    if (start_query) begin 
                        data <= 0;  
                        tx_state <= TX_SEND;
                    end else data <= 1;
                end
                TX_SEND: begin
                    data <= cmd[cmd_index][cmd_col];
                    if (cmd_index == CMD_LEN - 1 && cmd_col == CMD_LEN - 1) begin
                        cmd_col <= 0;
                        cmd_index <= 0;
                        tx_state <= TX_IDLE;   
                    end 
                    else if (cmd_col == CMD_LEN - 1) begin
                        cmd_col <= 0;
                        cmd_index <= cmd_index + 1;
                    end
                    else begin
                        cmd_col <= cmd_col + 1;
                    end
                end
            endcase
        end
    end
endmodule