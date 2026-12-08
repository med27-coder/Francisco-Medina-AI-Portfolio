# A02 — Research Brief 1: Fair Hardware Benchmarking for Local AI

## What I Did

Argued that a fair hardware comparison is about controlling conditions, not finding the fastest chip. I drew on MLPerf Inference, Hoefler and Belli's rules for reporting performance, and vendor documentation, then tested those ideas against my own CPU, GPU and NPU measurements.

## What I Learned

A fair comparison uses a real workload that is identical across devices, fixes the quality target, isolates and repeats runs, names its baseline and shows its spread. Two pitfalls changed my own conclusions: thread contention made the CPU look about 28 times slower at one size, and running Python under x64 emulation quietly changed the results.

**Key results:**

- Fairness checklist based on MLPerf and Hoefler and Belli
- My own results moved by 3 times or more because of setup choices, not hardware

## Files

| File | Description |
| --- | --- |
| [`Research_Brief_1_Medina.pdf`](./Research_Brief_1_Medina.pdf) | Research brief with figures and works cited |
| [`RB1_protocol_diagram.png`](./RB1_protocol_diagram.png) | Benchmark protocol diagram |
