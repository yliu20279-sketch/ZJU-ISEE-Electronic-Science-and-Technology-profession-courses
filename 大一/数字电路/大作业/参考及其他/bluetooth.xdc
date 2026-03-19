// 输入缓冲器
IBUF IBUF_rst_i0   (.I(rst_pin),    .O(rst_i));
IBUF IBUF_rxd_i0   (.I(rxd_pin),    .O(rxd_i));
IBUF IBUF_lb_sel_i0(.I(lb_sel_pin), .O(lb_sel_i));

// 输出缓冲器
OBUF OBUF_txd      (.I(txd_o),      .O(txd_pin));
OBUF OBUF_led_i0   (.I(led_o[0]),   .O(led_pins[0]));
OBUF OBUF_led_i1   (.I(led_o[1]),   .O(led_pins[1]));
OBUF OBUF_led_i2   (.I(led_o[2]),   .O(led_pins[2]));
OBUF OBUF_led_i3   (.I(led_o[3]),   .O(led_pins[3]));
OBUF OBUF_led_i4   (.I(led_o[4]),   .O(led_pins[4]));
OBUF OBUF_led_i5   (.I(led_o[5]),   .O(led_pins[5]));
OBUF OBUF_led_i6   (.I(led_o[6]),   .O(led_pins[6]));
OBUF OBUF_led_i7   (.I(led_o[7]),   .O(led_pins[7]));
OBUF OBUF_led_i8   (.I(led_o[8]),   .O(led_pins[8]));
OBUF OBUF_led_i9   (.I(led_o[9]),   .O(led_pins[9]));
OBUF OBUF_led_i10  (.I(led_o[10]),  .O(led_pins[10]));
OBUF OBUF_led_i11  (.I(led_o[11]),  .O(led_pins[11]));
OBUF OBUF_led_i12  (.I(led_o[12]),  .O(led_pins[12]));
OBUF OBUF_led_i13  (.I(led_o[13]),  .O(led_pins[13]));
OBUF OBUF_led_i14  (.I(led_o[14]),  .O(led_pins[14]));
OBUF OBUF_led_i15  (.I(led_o[15]),  .O(led_pins[15]));

set_property IOSTANDARD LVCMOS33 [get_ports beep]
set_property IOSTANDARD LVCMOS33 [get_ports clk]
set_property IOSTANDARD LVCMOS33 [get_ports rst]
set_property PACKAGE_PIN B16 [get_ports beep]
set_property PACKAGE_PIN P17 [get_ports clk]
set_property PACKAGE_PIN P5 [get_ports rst]
