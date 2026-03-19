module debounce(
    input clk,
    input button_in,
    output reg button_out
);
    reg [19:0] counter;
    reg button_sync;

    always @(posedge clk) begin
        button_sync <= button_in;
    end

    always @(posedge clk) begin
        if (button_sync != button_out) begin
            counter <= counter + 1;
            if (counter == 20'hFFFFF) begin
                button_out <= button_sync;
                counter <= 0;
            end
        end else begin
            counter <= 0;
        end
    end
endmodule