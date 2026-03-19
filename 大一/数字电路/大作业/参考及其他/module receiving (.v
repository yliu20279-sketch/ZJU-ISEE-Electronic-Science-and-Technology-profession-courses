module receiving (
    input clk,
    input rst_n,
    input RxD,
    output reg [8:0] reg_data,
    output reg data_ready
);
    reg [1:0] state;
    reg [1:0] next_state;
    reg [3:0] n;
    reg [8:0] data;
    always @(posedge clk) begin
        if(~rst_n) begin
            state <= 2'b00;
            data <= 8'b00000000;
            data_ready <= 0;
        end else begin
            state <= next_state;
            if(state==2'b00) begin
                data_ready <= 0;
                data <= 0;
                n <= 0; 
            end
            if(state==2'b01) begin
                data <= {RxD, data[8:1]};
                n <= n+1;
            end
            if(state==2'b10) begin
                data_ready <= 1;
                reg_data <= data;
            end
        end
    end

    always @(*) begin
        case(state)
        2'b00: begin
            if(RxD==0)next_state=2'b01;
            else next_state=2'b00;
        end
        2'b01: begin
            if(n==4'b1000) next_state=2'b10;
            else next_state=2'b01;
        end
        2'b10: begin
            next_state=2'b00;
        end
        endcase
    end
endmodule