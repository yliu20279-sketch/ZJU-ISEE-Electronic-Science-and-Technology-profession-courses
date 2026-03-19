module on_off_button(
    input clk,
    input button_raw,
    output reg led
);
    wire button_debounced;

    debounce debounce_inst(
        .clk(clk),
        .button_in(button_raw),
        .button_out(button_debounced)
    );

    reg prev_button;
    always @(posedge clk) begin
        prev_button <= button_debounced;
        if (button_debounced && !prev_button) begin
            led <= ~led;
        end
    end
endmodule