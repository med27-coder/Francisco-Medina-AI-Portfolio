# Phase 04 — Integrated System Prototype (MVP)

**Team EverGlow:** Chloe Tu, Eva Abou abou harb, Francisco Medina  
**Submitted:** November 16, 2026 (Weeks 11–13)  
**Live app:** [everflavor-ai-kitchen.streamlit.app](https://everflavor-ai-kitchen.streamlit.app/)

## What We Built

**EverFlavor Kitchen**: a live web app that anyone can open from a phone or computer. It is a pixel-art kitchen with a chef who reads out each result.

| Feature | What the user gets |
| --- | --- |
| First-visit setup | Three questions (foods to avoid, diets, calories) that form the safety profile |
| Find recipes | Recipes near the calorie target that passed the safety gate, with filters and sorting |
| Check my recipe | Paste any recipe and the gate explains each problem in plain English |
| Dish page | Step timings, cookware and method, plus pronunciation help for 65 dish names |
| Houston map | Places to buy specialty ingredients |
| Kitchens & chefs | Seven themed kitchens with region-specific greetings and cooking tips |
| Waiter | Walter or Nathalie tells where a dish comes from, using sourced facts only |
| Cookbook | Saved recipes stay in the browser on that device, with no server-side user database |

## Testing & Deployment

- **314 test functions (579 test cases)** ran on every push; clean run on November 14
- **200+ red-team attacks**: disguised and foreign words, prompt injection
- Ruff, mypy and PyMarkdown in CI, plus a pre-commit hook
- Deployed on **Streamlit Community Cloud**, with a lock file pinning every library to a tested version
- Clicks update the page in about 0.05 s instead of a 1.5 s full rerun

## What I Learned

Turning models into a product is its own body of work. The waiter follows strict rules: it never decides safety, never invents a fact, and says so when it has no sourced answer. Keeping user data in the browser protected privacy and kept hosting simple.

## Files

| File | Description |
| --- | --- |
| `Phase_04_EverGlow_ITAI_2277.pdf` | Working prototype / MVP report (24 pages) |
