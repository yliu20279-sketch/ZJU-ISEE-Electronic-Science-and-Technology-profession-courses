module mux2to1(
    input a, b, s,
    output y
);
    assign y = (~s & a) | (s & b);
endmodule
module mux4to1(
    input a, b, c, d,    
    input [1:0] s, 
    output y 
);
    wire out0, out1; 
    
    mux2to1 mux0(  
        .a(a), 
        .b(b), 
        .s(s[0]), 
        .y(out0)
    );
    mux2to1 mux1(    
        .a(c), 
        .b(d), 
        .s(s[0]), 
        .y(out1)
    );
    
    mux2to1 mux2(
        .a(out0), 
        .b(out1), 
        .s(s[1]), 
        .y(y)
    );
endmodule