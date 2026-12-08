# L02B — Local AI Stack and Hardware Fit Audit

## What I Did

Mapped every layer of my local AI stack for two paths: the Week 2 language model path (course scripts → Ollama 0.40.6 → qwen2.5:0.5b → CPU) and my NPU test path (my benchmark script → ONNX Runtime 1.31.1 with the Qualcomm QNN Execution Provider → SigLIP 2 image encoder → CPU, GPU or NPU).

## What I Learned

On this laptop the CPU, GPU and NPU share one pool of 16 GB LPDDR5x memory and there is no dedicated VRAM, so memory is the resource every processor competes for. Which processor runs a model is decided by the runtime, not the hardware: Ollama only uses the CPU here, while ONNX Runtime with QNN can target the GPU or NPU.

**Key results:**

- Stack map from application to hardware for both paths
- Hardware fit check of RAM, storage and accelerator against the workload

## Files

| File | Description |
| --- | --- |
| [`Lab_2B_Medina.pdf`](./Lab_2B_Medina.pdf) | Completed worksheet with figures |
