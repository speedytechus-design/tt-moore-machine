/*
 * Moore machine (1101 sequence detector), Lab Manual Part 2, Lab 4 (Islam and Singh).
 * Assignment 22, Talha Ali (ho9759).
 * States a=000, b=010, c=110, d=100, e=011. The machine reaches state e after the input
 * sequence 1,1,0,1 and the output z1 is high in state e (y[3] = 1), during the low half of the clock.
 */
`default_nettype none

module tt_um_ali_talha_moore (
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

  wire x1 = ui_in[0];          // serial input
  wire z1;                     // detector output
  reg [1:3] y;                 // present state
  reg [1:3] next_state;

  parameter state_a = 3'b000,
            state_b = 3'b010,
            state_c = 3'b110,
            state_d = 3'b100,
            state_e = 3'b011;

  // state register, synchronous active-low reset
  always @(posedge clk) begin
    if (~rst_n) y <= state_a;
    else        y <= next_state;
  end

  // Moore output: depends only on the state (gated with the low half of the clock, as in the manual)
  assign z1 = ~clk & y[3];

  // next-state logic
  always @(y or x1) begin
    case (y)
      state_a: next_state = x1 ? state_b : state_a;
      state_b: next_state = x1 ? state_c : state_a;
      state_c: next_state = x1 ? state_c : state_d;
      state_d: next_state = x1 ? state_e : state_a;
      state_e: next_state = x1 ? state_c : state_a;
      default: next_state = state_a;
    endcase
  end

  assign uo_out  = {4'b0000, z1, y[3], y[2], y[1]};
  assign uio_out = 8'b0;
  assign uio_oe  = 8'b0;

  // List all unused inputs to prevent warnings
  wire _unused = &{ena, ui_in[7:1], uio_in, 1'b0};

endmodule
