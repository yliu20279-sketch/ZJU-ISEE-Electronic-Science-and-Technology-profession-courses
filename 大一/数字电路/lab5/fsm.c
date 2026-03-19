module fsm(
    input clk,
    input N_odd,
    input N0,
    input clear,
    output reg Nload,
    output reg Count_load,
    output reg out,
    output reg N_input
);
    reg [2:0] s;
    reg [2:0] s_next;
    parameter [2:0] s0=0,s1=1,s2=2,s3=3,s4=4,s5=5;

    always @(posedge clk) begin
        s <= s_next;
    end

    always @(*) begin
        Nload = 0;
        Count_load = 0;
        out = 0;
        N_input = 0;
        s_next = s;
        if(clear) begin
            s_next = s0;
        end else begin
            case(s)
                s0:begin
                    s_next = s1;
                    Nload = 1;
                    Count_load = 0;
                    out = 0;
                    N_input = 1;
                end
                s1:begin
                    if(N0) begin
                        s_next = s2;
                    end else begin
                        s_next = s3;
                    end
                    Nload = 0;
                    Count_load = 0;
                    out = 0;
                    N_input = 0;
                end
                s2:begin
                    s_next = s2;
                    Nload = 0;
                    Count_load = 0;
                    out = 1;
                    N_input = 0;
                end
                s3:begin
                    if(N_odd)begin
                        s_next = s5;
                    end else begin
                        s_next = s4;
                    end
                    Nload = 0;
                    Count_load = 0;
                    out = 0;
                    N_input = 0;
                end
                s4:begin
                    s_next = s1;
                    Nload = 1;
                    Count_load = 0;
                    out = 1;
                    N_input = 0;
                end
                s5:begin
                    s_next = s4;
                    Nload = 0;
                    Count_load = 1;
                    out = 0;
                    N_input = 0;
                end
            endcase
        end
    end
endmodule