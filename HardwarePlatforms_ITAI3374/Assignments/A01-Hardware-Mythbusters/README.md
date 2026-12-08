# A01 — Hardware Mythbusters: Do More TOPS Always Mean Faster AI?

## What I Did

Tested the vendor claim that more TOPS means faster AI. I ran a local language model and a SigLIP 2 image encoder (float32 and an 8-bit quantized copy) on the CPU, GPU and NPU with the same inputs, timed runs, cool-downs, and power and memory logging, across native ARM64 and emulated x64 runs.

## What I Learned

The claim is busted as stated. TOPS is a theoretical peak at one precision and one operation type, so it predicts speed only when the model uses that precision, the software actually sends it to the accelerator, and compute is the bottleneck. When all three lined up, the NPU was the fastest and most consistent processor by a wide margin. When one was missing, the NPU did nothing at all.

**Key results:**

- NPU about 10.2 ms per image vs 92 to 122 ms on the CPU (9 to 12 times faster)
- NPU output matched the CPU with cosine similarity 0.9998

## Files

| File | Description |
| --- | --- |
| [`Mythbusters_Memo_Medina.pdf`](./Mythbusters_Memo_Medina.pdf) | Memo with claim, evidence, constraints and verdict tables |
