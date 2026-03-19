module on_off_button(
    input clk,
    input button,
    output reg led
);
always @(posedge clk) begin
    if (button)
        led <= ~led;
end
endmodule