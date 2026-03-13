# MIPS Processor Simulation and Scheduling System

This project implements a **simulation of a simplified multi-core MIPS processor** along with a **static task scheduling system**.  
It evaluates how different scheduling strategies affect processor performance using metrics such as execution time, throughput, and CPU utilization.

---

## 1. Project Overview

The system simulates multiple processor cores executing **MIPS-style instructions** while a scheduler assigns tasks to the available cores.

The simulator allows comparison of scheduling algorithms to understand their impact on system performance.

---

## 2. Features

1. Simulation of **multi-core MIPS processor execution**
2. Support for **basic MIPS instruction set**
3. Independent **register and memory state per core**
4. Implementation of **static task scheduling policies**
5. Performance evaluation using execution metrics

---

## 3. Supported MIPS Instructions

The simulator supports several common MIPS instructions.

1. Arithmetic: `add`, `sub`, `mul`, `addi`
2. Logical: `or`, `ori`, `andi`
3. Bitwise: `sll`, `srl`, `slt`
4. Memory operations: `load`, `store`, `loadi`
5. Control instructions: `beq`, `bne`, `blt`

---

## 4. Scheduling Algorithms

The system compares three scheduling strategies.

1. **Round Robin (RR)** – Tasks are distributed evenly across cores.
2. **Shortest Job First (SJF)** – Tasks are sorted by instruction count.
3. **First Come First Served (FCFS)** – Tasks execute in arrival order.

---

## 5. Performance Metrics

The simulator evaluates performance using:

1. Clock cycles  
2. Execution time  
3. CPU utilization  
4. Idle time  
5. Throughput (tasks per second)

These metrics help analyze how efficiently each scheduling policy performs. :contentReference[oaicite:0]{index=0}

---

## 6. Key Observations

1. **Shortest Job First (SJF)** achieved the lowest average execution time.
2. **Round Robin (RR)** and **FCFS** produced similar performance results.
3. CPU utilization varied across cores depending on task complexity.
4. Different scheduling policies provide trade-offs between fairness and efficiency.

---

## 7. Conclusion

This project demonstrates how **task scheduling strategies influence multi-core processor performance**.  
The simulator provides a simple framework for studying scheduling algorithms and analyzing their effects on execution efficiency.
