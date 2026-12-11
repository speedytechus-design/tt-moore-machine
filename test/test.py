# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0
# Assignment 22, Talha Ali: Moore machine (1101 detector) test.
# Uses the same input pattern as the lab manual testbench, then a longer sequence with overlapping 1101s,
# and checks the state y and the output z1 against a Python model after every clock.

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge, RisingEdge, Timer

A, B, C, D, E = 0b000, 0b010, 0b110, 0b100, 0b011
NEXT = {A: (A, B), B: (A, C), C: (D, C), D: (A, E), E: (A, C)}
NAME = {A: "a", B: "b", C: "c", D: "d", E: "e"}


def state_of(dut):
    v = int(dut.uo_out.value)
    return ((v & 1) << 2) | (((v >> 1) & 1) << 1) | ((v >> 2) & 1)   # y[1] y[2] y[3]


@cocotb.test()
async def test_moore(dut):
    dut._log.info("Start")
    clock = Clock(dut.clk, 20, unit="ns")   # 50 MHz, as in info.yaml
    cocotb.start_soon(clock.start())
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 3)
    await FallingEdge(dut.clk)
    assert state_of(dut) == A, "reset should give state a (000)"
    dut.rst_n.value = 1

    manual = [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0]
    extra = [1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0]
    model, hits = A, 0
    for x in manual + extra:
        dut.ui_in.value = x                # change x1 while the clock is low
        await RisingEdge(dut.clk)
        model = NEXT[model][x]
        await Timer(5, unit="ns")          # clk is high here, so z1 must be 0
        assert (int(dut.uo_out.value) >> 3) & 1 == 0
        await FallingEdge(dut.clk)
        await Timer(1, unit="ns")          # clk low: z1 = y[3]
        y = state_of(dut)
        z = (int(dut.uo_out.value) >> 3) & 1
        assert y == model, f"x1={x}: state {y:03b}, expected {model:03b}"
        assert z == (1 if model == E else 0)
        hits += z
        dut._log.info(f"x1={x}  state={NAME[y]} ({y:03b})  z1={z}")
    dut._log.info(f"1101 detected {hits} times")
    assert hits == 3
