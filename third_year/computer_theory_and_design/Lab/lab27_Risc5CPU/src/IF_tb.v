`timescale 1ns / 1ps
////////////////////////////////////////////////////////////////////////////////
// Company: ZJU
// Engineer: tangyi
////////////////////////////////////////////////////////////////////////////////
module IF_tb;
	// Inputs
	reg clk;
	reg reset;
	reg Branch;
	reg Jump;
	reg IFWrite;
	reg [31:0] JumpAddr;
	 parameter clkPeriod=40;
	// Outputs
	wire [31:0] Instruction_if;
	wire IF_flush;
	wire [31:0] PC;
	// Instantiate the Unit Under Test (UUT)
	IF1 uut (
		.clk(clk), 
		.reset(reset), 
		.Branch(Branch), 
		.Jump(Jump), 
		.IFWrite(IFWrite), 
		.JumpAddr(JumpAddr),		
		.Instruction_if(Instruction_if), 
		.IF_flush(IF_flush), 
		.PC(PC)
	);
	initial begin
		// Initialize Inputs
		reset = 1;
		Branch = 0; Jump = 0;
		IFWrite = 1;
		JumpAddr = 32'd20;
		
		// Wait 100 ns for global reset to finish
		#(clkPeriod) reset=0;

		// Add stimulus here
		#(clkPeriod*8) Branch = 1; Jump = 0;
		#(clkPeriod) Branch = 0; Jump = 0;
		#(clkPeriod*6) Branch = 0; Jump = 1; JumpAddr = 32'd40;
		#(clkPeriod) Branch = 0; Jump = 0;
		#(clkPeriod*2) IFWrite = 0;
		#(clkPeriod*4) $stop;	
	end
	 initial begin clk = 0;forever #(clkPeriod/2) clk = ~clk;end


      
endmodule

