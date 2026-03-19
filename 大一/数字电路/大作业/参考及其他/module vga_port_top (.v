module vga_port_top (
    input clk,
    input rst_rec,
    input rst_trigger,
    input rst_vga,
    input RxD,
    input done,
    output beep,
    output confirm,
    input           eat_assure,
    output          vga_hsync ,//行同步信号
    output          vga_vsync ,//场同步信号
    output  [11:0]  vga_rgb    //数据输出（红绿蓝）
    
);
    reg [7:0] heart_rate;
    reg [8:0] reg_data;
    reg fall;
    wire data_ready;

    top uutop(
        .clk(clk),
        .rst_trigger(rst_trigger),
        .rst_vga(rst_vga),
        .done(done),
        .beep(beep),
        .confirm(confirm),
        .eat_assure(eat_assure),
        .vga_hsync(vga_hsync),
        .vga_vsync(vga_vsync),
        .vga_rgb(vga_rgb),
        .heart_rate(heart_rate),
        .fall(fall)
    );

    receiving uurec(
        .clk(clk),
        .rst_n(rst_rec),
        .RxD(RxD),
        .reg_data(reg_data),
        .data_ready(data_ready)
    );
    
    always @(posedge clk or posedge rst_rec) begin
        heart_rate <= reg_data[8:1];
        fall <= reg_data[0];
    end
endmodule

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