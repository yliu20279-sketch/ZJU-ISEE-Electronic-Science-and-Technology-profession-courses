`timescale 1ns / 1ps
module Risc5CPU_tb_v;
	// Inputs
	reg clk;
	reg reset;
	// Outputs
	wire [1:0]  JumpFlag;
	wire [31:0] Instruction_id;
	wire [31:0] ALU_A;
	wire [31:0] ALU_B;
	wire [31:0] ALUResult_ex;
	wire [31:0] PC;
	wire [31:0] MemDout_mem;
	wire Stall;
	parameter clkPeriod=40;

	// Instantiate the Unit Under Test (UUT)
	Risc5CPU uut (
		.clk(clk), 
		.reset(reset), 
		.JumpFlag(JumpFlag), 
		.Instruction_id(Instruction_id), 
		.ALU_A(ALU_A), 
		.ALU_B(ALU_B), 
		.ALUResult_ex(ALUResult_ex), 
		.PC(PC), 
		.MemDout_mem(MemDout_mem), 
		.Stall(Stall) );
		
        glbl glbl();

	initial 
	   begin
		// Initialize Inputs
		reset = 1;
         // Wait 100 ns for global reset to finish
	    #(clkPeriod*1.5+1) reset=0;
     	#(clkPeriod*22) $stop;
	   end
	
 initial begin clk = 0;forever #(clkPeriod/2) clk = ~clk;end
endmodule
