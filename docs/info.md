<!---
This file is used to generate your project datasheet.
-->

## How it works

This is the Moore machine from Lab 4 of the Verilog to Digital Chip lab manual (Part 2). It has five states coded on y[1:3]: a = 000, b = 010, c = 110, d = 100 and e = 011. The input x1 is sampled on each rising clock edge:

| Present state | x1 = 0 | x1 = 1 | z1 |
|---|---|---|---|
| a (000) | a | b | 0 |
| b (010) | a | c | 0 |
| c (110) | d | c | 0 |
| d (100) | a | e | 0 |
| e (011) | a | c | 1 |

The machine reaches state e only after the input sequence 1, 1, 0, 1, so it is a 1101 sequence detector (overlapping sequences are also found, because e goes back to c on a 1). As in any Moore machine, the output depends only on the state: z1 = y[3] in state e, gated with the low half of the clock (z1 = clk' · y[3]) exactly as in the lab manual. rst_n low puts the machine back in state a on the next clock edge.

## How to test

Hold rst_n low for a few clocks, then release it. Drive ui[0] (x1) with a bit sequence and watch the state on uo[0] to uo[2] (y[1], y[2], y[3]). After the bits 1, 1, 0, 1, the state is e (011) and uo[3] (z1) pulses high during the low half of each clock. The cocotb test uses the lab manual's input pattern followed by a longer sequence that contains three 1101 patterns, and checks the state and z1 after every clock.

## External hardware

None. A slow clock, a switch on ui[0] and LEDs on uo[0] to uo[3] are enough to step through the states.
