always @(posedge clk) begin
    if (button_debounced) begin
        led <= ~led;
    end
end