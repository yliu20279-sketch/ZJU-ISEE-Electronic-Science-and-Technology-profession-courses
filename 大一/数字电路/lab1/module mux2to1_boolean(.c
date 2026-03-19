module mux2to1_boolean(
    input a, b, s,
    output y
);
    assign y = (~s & a) | (s & b);
endmodule