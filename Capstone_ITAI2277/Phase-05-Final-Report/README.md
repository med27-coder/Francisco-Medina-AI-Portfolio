# Phase 05 — Final Report and Project Package

**Team EverGlow:** Chloe Tu, Eva Abou abou harb, Francisco Medina  
**Submitted:** December 5, 2026 (updated after the 0.8.0 release)

## What It Covers

The final report documents the full project, from data to models to safety to testing to limits. EverFlavor AI reached **v0.8.0 beta *Atlas Foundations*** on November 30, 2026, and every release condition was met. Work merged after the release is live and leads to v0.9.0.

## Highlights

| Area | Result |
| --- | --- |
| Live data | ~198,000 publishable recipes from 64 countries (291,755 cleaned, 92 countries in total) |
| Food Graph | One sourced graph from world regions down to 3,869 dishes and every recipe |
| Testing | 1,095 automated tests, 202 red-team checks, 26 data-validation checks |
| Safety recall | Round 4 hand-labeled sample: 100% on 9 of 11 flags, 95% dairy, 94% gluten |
| Calorie calculator | 2.2% median error on 1,000 recipes with known grams |
| Performance | *Check my recipe* peak memory cut from 2.1 GB to 1.1 GB, first check from 5 s to 1 s |
| Ranking | Transparent 0–100 Recipe Quality Score shown on every card |

## Bugs Found and Fixed in Live Tests

- A model copied only 2 of 5 ingredient lines into the safety check
- A 1,424 kcal serving was planned for a 600 kcal budget
- The planner crashed while Ollama updated itself
- The red team found 31 missed food names, and all were added

## Lessons Learned

- **Measure first.** The first independent check found misses that an AI-labeled check had hidden.
- **Real labels are wrong.** Goat cheese was labeled vegan and coconut milk as dairy.
- **The model proposes and the code decides.** This held under every red-team round.
- **People make the final safety decisions.** An AI checking an AI is not independent.

## Files

| File | Description |
| --- | --- |
| `Capstone_Final_Report_EverGlow_ITAI_2277.pdf` | Capstone final report (17 pages) |
