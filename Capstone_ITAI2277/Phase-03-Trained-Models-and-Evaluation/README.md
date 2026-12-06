# Phase 03 — Trained Models and Evaluation

**Team EverGlow:** Chloe Tu, Eva Abou abou harb, Francisco Medina  
**Submitted:** October 26, 2026 (Weeks 7–10)

## What We Did

We trained the task-specific models, tested local language-model agents, and built the safety gate. The system has three layers:

```text
Layer 1 — Trained models      cuisine · nutrition · country of origin · freshness
Layer 2 — Local LLM agents    Nutritionist & Preference → Chef → Sourcing (CrewAI + Ollama)
Layer 3 — Safety gate          deterministic code; the LLM can never override it
```

No large language model was fine-tuned. We tested existing local models and built the tools and checks around them.

## Results

| Component | Method | Headline result |
| --- | --- | --- |
| Cuisine classifier | Ingredient counts + class-balanced Logistic Regression | Val accuracy **0.77**, macro F1 **0.62** |
| Nutrition estimator | TF-IDF + Ridge, then HistGradientBoosting with USDA features | Typical error ~102 kcal |
| Origin model (37 countries) | TF-IDF of title + ingredients, Logistic Regression, 70% confidence cutoff | **89.3%** correct on the 74.7% of recipes that pass the cutoff |
| Freshness models | Small pretrained image network fine-tuned per food group | **98.8%** produce, **87.4%** fish |
| Local LLM agents | 33 test questions on 2 models | 0 problems in 66 answers |

## How the Agents Work

The Chef writes a recipe as structured data, then the safety gate checks it. If it fails, the Chef gets the problems back and retries at most twice before a safe fallback is shown. An answer guard removes any sentence naming a food the user must avoid. The user's allergies and diets come from the app form, never from the model.

## What I Learned

Match each problem to the simplest method you can check and explain. Linear models on word counts gave inspectable baselines. Calories needed official USDA values. Food safety was too important to hand to a language model.

## Files

| File | Description |
| --- | --- |
| `Phase_03_EverGlow_ITAI_2277.pdf` | Trained model & evaluation report (16 pages) |
