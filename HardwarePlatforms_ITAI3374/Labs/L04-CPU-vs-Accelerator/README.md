# L04 — CPU vs Accelerator Benchmark

## What I Did

Ran the course's CPU matrix-multiplication benchmark, then wrote a companion script that runs the same workload (same sizes, seeds, warm-up and repeats) on my laptop's CPU, Adreno GPU and Hexagon NPU through ONNX Runtime with the QNN Execution Provider. Every number was measured on my own laptop.

## What I Learned

Speedup depends on what you compare against. The GPU and NPU do not run float64, so I report speedup against both the official float64 CPU and a fair float32 CPU in the same runtime. A first run was distorted by thread contention, which made the CPU look much slower than it was; turning ONNX Runtime's thread spinning off and timing each device alone fixed it.

**Key results:**

- NPU peak 1,978 GFLOP/s (fp16) at size 2048
- GPU and NPU times include copying data to and from the device
- Error against the float64 answer recorded for every device

## Files

| File | Description |
| --- | --- |
| [`Lab4_Report_Medina.pdf`](./Lab4_Report_Medina.pdf) | Lab report with evidence screenshots |
| [`accel_matrix_benchmark.py`](./accel_matrix_benchmark.py) | My companion benchmark for CPU, GPU and NPU |
| [`lab4.csv`](./lab4.csv) | Official CPU baseline results |
| [`lab4_lab2env.csv`](./lab4_lab2env.csv) | Official baseline in the Lab 2 environment |
| [`lab4_accel.csv`](./lab4_accel.csv) | Companion run 1 |
| [`lab4_accel_run2.csv`](./lab4_accel_run2.csv) | Companion run 2 (clean run used in the report) |
