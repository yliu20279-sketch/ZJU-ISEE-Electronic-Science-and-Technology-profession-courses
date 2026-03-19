module mux2to1_if_else(
    input a, b, s,
    output reg y
);
    always @(*) begin
        if (~s)
            y = a;
        else
            y = b;
    end
endmodule