# L08 — Diffusion Image Generation

## What I Did

Built and trained a Denoising Diffusion Probabilistic Model (DDPM) in PyTorch to generate realistic face images from pure Gaussian noise. Used the CelebA dataset and a U-Net with time-step conditioning. Evaluated generated outputs with CLIP scoring.

**Also includes:** `L08_Report_Francisco_Medina_ITAI2376.docx` — a detailed written analysis of the model architecture, training dynamics, and CLIP evaluation results.

## What I Learned

- Diffusion reframes image generation as a denoising problem: learn to remove noise one small step at a time
- U-Net's skip connections are essential — they restore spatial detail that downsampling compression would otherwise destroy
- Time embeddings tell the model where it is in the 100-step denoising process so it adjusts its corrections accordingly
- After just 1 epoch: loss dropped to 0.0607 vs ~1.0 untrained baseline; CLIP rated 40% of outputs as good quality

## Challenges

The sinusoidal time embedding was the hardest piece to understand. It's essentially giving the network a unique mathematical fingerprint for each of the 100 timesteps so it behaves differently at each step — making large rough corrections near pure noise and tiny precise adjustments near a clean image.

## Technologies Used

Python · PyTorch · `einops` · U-Net architecture · CelebA dataset · CLIP evaluation · Google Colab (A100 GPU)

## How to Run

Open `L08_Francisco_Medina_ITAI2376.ipynb` in [Google Colab](https://colab.research.google.com/) with GPU enabled (T4 or A100) and run all cells in order.

## Files

| File | Description |
| --- | --- |
| `L08_Francisco_Medina_ITAI2376.ipynb` | Full diffusion model notebook |
| `L08_Report_Francisco_Medina_ITAI2376.docx` | Written analysis report |

> **Note:** The notebook's cell outputs (generated images) are cleared here because the full run is 121 MB, over GitHub's 100 MB file limit. Running the notebook regenerates them, and the report shows the results.
