module datapath(
    input Nload,
    input Count_load,
    input out,
    input clear,
    input clk,
    input N_input,
    input [7:0] N_initial,
    output N_odd,
    output N0,
    output result
);
    
    reg [7:0] N;
    reg [3:0] count;

    always @(posedge clk) begin
        if(clear) begin
            N <= 8'b0;
        end else if (N_input && Nload) begin
            N <= N_initial;
        end else if(Nload) begin
            N <= N>>1;
        end
    end

    always @(posedge clk) begin
        if(clear) begin
            count <= 4'b0;
        end else if(Count_load) begin
            count <= count +1;
        end
    end

    assign result=(count==4);
    assign N0=(N==0);
    assign N_odd=(N[0]);
endmodule