# On-Premises AI Hardware Platforms — ITAI 3374

**Student:** Francisco Medina  
**Institution:** Houston City College  
**Course:** ITAI 3374 On-Premises AI Hardware Platforms · Monday section · Fall 2026 (second 8 weeks)  
**Machine:** Microsoft Surface Pro, Qualcomm Snapdragon X Elite X1E80100 (12-core CPU, Adreno X1-85 GPU, Hexagon NPU), 16 GB shared LPDDR5x, Windows 11 on ARM64

---

## About This Course

ITAI 3374 covers the hardware and software that AI runs on when it stays on site: CPUs, GPUs and NPUs, memory, storage and networks, and what they cost. Every lab was measured on my own laptop. I ran local language models with Ollama, measured the data path, benchmarked the CPU against the laptop's GPU and NPU through ONNX Runtime, priced three hardware tiers over three years, and signed off on an AI system with a verification and risk review.

The thread through the whole course is that headline numbers (TOPS, peak FLOPs, "fastest chip") only mean something when the workload, precision, software path and test conditions are controlled and reported.

---

## Labs

| Lab | Topic | Key result |
| --- | --- | --- |
| [L01](./Labs/L01-System-Inventory/) | System inventory and baseline AI benchmark | qwen2.5:0.5b warm median 0.450 s, about 156 tokens/s, 458 MB loaded, 100% CPU |
| [L02](./Labs/L02-Reproducible-Environment/) | Reproducible local AI environment | Pinned model digest and settings; a classmate's answer reproduced word for word on ARM64 |
| [L02B](./Labs/L02B-Stack-and-Hardware-Fit/) | Local AI stack and hardware fit audit | Full stack map, from the app down to the CPU, GPU, NPU and shared memory |
| [L03](./Labs/L03-Storage-and-Network/) | Storage and network throughput | SSD reads of 1,314 to 1,593 MiB/s, about 27 times what the NPU workload needs |
| [L04](./Labs/L04-CPU-vs-Accelerator/) | CPU vs accelerator benchmark | NPU peak 1,978 GFLOP/s (fp16) at size 2048; the choice of baseline changes the speedup |
| [L05](./Labs/L05-Verification-and-Risk/) | AI verification and risk approval | Selection ratio 0.857 passes the four-fifths rule, but unequal score cutoffs (79 vs 83) lead to Reject |

## Assignments

| Assignment | Topic | Key result |
| --- | --- | --- |
| [A01](./Assignments/A01-Hardware-Mythbusters/) | Hardware Mythbusters: do more TOPS always mean faster AI? | Busted as stated. The NPU ran 9 to 12 times faster than the CPU only when precision, software and operations all lined up |
| [A02](./Assignments/A02-Research-Brief-Fair-Benchmarking/) | Research Brief 1: fair hardware benchmarking for local AI | Two test-setup mistakes (thread contention, emulation) changed conclusions, not just numbers |
| [A03](./Assignments/A03-Buyer-Challenge-BOM-TCO/) | AI infrastructure buyer challenge: BOM and 3-year TCO | Edge tier recommended: $9,655 over three years, about 10% of the enterprise tier |

## Final Capstone

| Project | Team | Outcome |
| --- | --- | --- |
| [Private Local Document Assistant](./Final-Capstone-Private-Local-Document-Assistant/) | Chloe Tu, Francisco Medina | Approve with conditions. The NPU is 9 to 12 times faster on an image model, but Ollama runs the language model on the CPU only, so the CPU path stays |

---

## Skills and Tools

Ollama · llama.cpp (GGUF, Q4_K_M) · ONNX Runtime with the Qualcomm QNN Execution Provider · NumPy · Python on ARM64 and emulated x64 · Windows Task Manager and PowerShell for evidence · benchmarking method (warm-up, repeats, medians, baselines) · BOM and TCO modeling in Excel · NIST AI Risk Management Framework · fairness screening (four-fifths rule)

## Notes

- Screenshots in these reports have local file paths painted out.
- Course starter scripts, instructor materials and classmates' files are not included. The scripts here are the ones I wrote.
