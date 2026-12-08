# L02 — Reproducible Local AI Environment

## What I Did

Pinned everything needed to rerun my local AI setup: OS and architecture, Python and Ollama versions, the exact model tag and SHA-256 digest, license, and fixed generation settings (temperature 0, seed 42, 2048 context, 64-token limit). Ran five document question cases and reproduced a classmate's case on my machine.

## What I Learned

A result is only reproducible when the model digest and settings are written down, not just the model name. With those fixed, a classmate's answer came back word for word on a different processor architecture (ARM64). I also hit and documented real setup problems, such as a DNS failure on the first model pull.

**Key results:**

- Same model digest and settings give the same answer on every run
- Classmate's case D02 reproduced word for word on ARM64
- All five document cases finished without hitting the token limit

## Files

| File | Description |
| --- | --- |
| [`Lab_2_Report_Medina.pdf`](./Lab_2_Report_Medina.pdf) | Lab report with evidence screenshots |
