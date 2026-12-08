# L01 — System Inventory and Baseline AI Benchmark

## What I Did

Recorded the full hardware and software inventory of my Snapdragon X Elite laptop, worked out model sizes by hand (raw weights = parameters × bits ÷ 8), then ran a fixed baseline benchmark of qwen2.5:0.5b in Ollama on the CPU.

## What I Learned

Model size on disk and in memory is bigger than the raw-weight math. The 0.5B model at 4-bit should be 0.25 GB, but the real download was 0.40 GB (Q4_K_M keeps scale data and some layers at higher precision) and it held 458 MB once loaded (KV cache, buffers and the runner). The first call is about 4 times slower than a warm call because most of it is loading weights from the SSD.

**Key results:**

- Warm median 0.450 s for a 64-token answer, about 156 tokens per second
- First call after unload 1.792 s, of which 1.200 s was model load
- 100% CPU in `ollama ps`, 458 MB loaded, identical answer on every run

## Files

| File | Description |
| --- | --- |
| [`Lab_1_Report_Medina.pdf`](./Lab_1_Report_Medina.pdf) | Lab report with evidence screenshots |
