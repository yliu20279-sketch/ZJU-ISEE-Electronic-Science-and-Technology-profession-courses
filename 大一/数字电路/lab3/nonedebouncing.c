module on_off_button(
    input clk,
    input button_raw,
    output reg led
);
    reg prev_button;
    always @(posedge clk) begin
        prev_button <= button_raw;
        if (button_raw && !prev_button) begin
            led <= ~led;
        end
    end
endmodule