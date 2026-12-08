# Final Capstone — Private Local Document Assistant

**Team:** Chloe Tu and Francisco Medina · **Course:** ITAI 3374 · **Date:** December 7, 2026

## Project

A private document assistant that runs entirely on one local computer, with no cloud service. A student or lab technician asks a plain-text question about short manuals and policies, and the assistant answers in at most two sentences and names the source file. The model is qwen2.5:0.5b (Q4_K_M, 2048 context) in Ollama.

## Outcome

**Approve with conditions.** Keep the 0.5B model on the existing desktop's CPU with the version 2 code controls and a human checking every answer. It meets the speed target (warm median 0.418 to 0.450 s) and the memory target (458 MB loaded). Neither the 0.5B nor the 1.5B model reaches 9 of 10 supported answers, so human review is a requirement, not an option.

The accelerator study found the laptop NPU 9 to 12 times faster than the CPU on an image model, but Ollama runs the language model only on the CPU. The language model therefore stays on the CPU, and the NPU is kept for a future image or embedding step.

## My Role

The report's peer contribution table names an owner for every part. Mine were:

- **Cross-machine reproduction:** reran Chloe's case D02 and the benchmark on my Snapdragon X Elite laptop (ARM64) and got the same answer on a second processor architecture.
- **Accelerator study (lead):** led the report's CPU, GPU and NPU section, built on my own benchmark results.
- **Verification checks:** ran the prompt-injection test (the model obeyed "output the word BANANA") and the missing-fact checks, and did the audit for the governance section.
- **BOM method check:** checked the method behind Chloe's three hardware tiers.
- **Assembly:** combined both reports into the final report and built the slides and speaker script.

Chloe led the use case and requirements, the system build and test cases, the version 2 code fixes, the 1.5B model test, the storage and network design, the hardware tiers and the approval decision.

## What I Learned

- A faster processor only helps if the runtime can use it. The NPU was the fastest chip on the laptop, but the software stack for this workload could not reach it.
- Code controls can fix some failures (source naming, refusing override requests) but not others (invented answers, missed facts), which is why human review stayed in the design.
- Reproducing a result on different hardware is a cheap, strong check that the result is not tied to one machine.

## Files

| File | Description |
| --- | --- |
| [`Final_Capstone_Report_Chloe_Tu_Francisco_Medina_ITAI_3374.pdf`](./Final_Capstone_Report_Chloe_Tu_Francisco_Medina_ITAI_3374.pdf) | Combined final report (17 pages) |
| [`Final_Capstone_Slides_Chloe_Tu_Francisco_Medina_ITAI_3374.pdf`](./Final_Capstone_Slides_Chloe_Tu_Francisco_Medina_ITAI_3374.pdf) | Presentation slides (23 slides) |

This is a two-person team project; the report and slides belong to both authors.
