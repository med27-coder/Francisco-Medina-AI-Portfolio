# EverFlavor AI — Multi-Agent Diet & Discovery System

**Course:** ITAI 2277 Capstone | Fall 2026  
**Professor:** Anna Devarakonda  
**Institution:** Houston City College  
**Team:** EverGlow — Chloe Tu, Eva Abou abou harb, Francisco Medina  
**My role:** Lead developer ([details](../README.md#my-role--lead-developer))  

> **Repository:** [github.com/Chloe-Tu2/The-EverFlavor-AI](https://github.com/Chloe-Tu2/The-EverFlavor-AI)  
> **Live app:** [everflavor-ai-kitchen.streamlit.app](https://everflavor-ai-kitchen.streamlit.app/)

The code lives in the team repository above (hosted by Chloe Tu). This folder links to it rather than copying it.

---

## What It Is

EverFlavor AI helps people decide what to cook, and only suggests food they can actually eat. A user describes a meal in plain language. For example: *550 calories left, no pork, something bold from Middle Eastern or Latin American cuisine, within a 15-minute drive.* The system returns:

| Output | What the user receives |
| --- | --- |
| Recipe | A complete step-by-step recipe from one of five cuisine families (Asian, European, Latin American, African, Middle Eastern) |
| Substitutions | Ingredient swaps when something is missing or restricted |
| Nutrition | Calories and macronutrients per serving |
| Store | Shops likely to stock the specialty ingredients |
| Safety | Every recipe checked ingredient by ingredient against allergies, religious rules, ethical diets, and calorie goals |

**The core design rule: the model proposes, the code decides.** Safety decisions come from rules written in plain back-end code and never from an AI model. Every fact about a dish comes from a cited source (Wikipedia, Wikidata, USDA).

---

## Project Timeline

| Phase | Weeks | Date | Deliverable |
| --- | --- | --- | --- |
| [Phase 01](../Phase-01-Capstone-Proposal/) | Week 3 | Sep 10, 2026 | Project proposal: the idea, target users, and three-agent design |
| [Phase 02](../Phase-02-Data-Pipeline-and-EDA/) | Weeks 4–6 | Oct 1, 2026 | Data pipeline and exploratory analysis across recipe, nutrition, and product sources |
| [Phase 03](../Phase-03-Trained-Models-and-Evaluation/) | Weeks 7–10 | Oct 26, 2026 | Trained models and evaluation: cuisine classifier, nutrition estimator, country of origin, food freshness |
| [Phase 04](../Phase-04-Integrated-Prototype-MVP/) | Weeks 11–13 | Nov 16, 2026 | Working prototype: *EverFlavor Kitchen*, a live pixel-art Streamlit app with themed kitchens, a waiter guide, and a safety gate |
| [Final](../Phase-05-Final-Report/) | — | Dec 5, 2026 | Final report and presentation: v0.8.0 beta release and v0.9.0 work, [17-slide deck](../Presentation/EverFlavor_AI_Capstone_Presentation_ITAI_2277.pdf), live demos |

---

## Highlights

- **Release:** v0.8.0 beta *Atlas Foundations* (Nov 30, 2026), with post-release work on main leading to v0.9.0
- **Live data:** ~198,000 publishable recipes from 64 countries. The full cleaned table has 291,755 recipes from 92 countries.
- **Food Graph:** a single graph from the world down to each recipe (regions → countries → 3,869 dishes → recipes), and every edge records its source
- **Agents:** a sequential CrewAI workflow (Nutritionist & Preference → Chef → Sourcing), with a code-only safety filter that the LLM cannot override
- **Testing:** 1,095 automated tests passing, 202 red-team checks, 26 data-validation checks, and security checks, all run in CI on every push
- **Models:** a cuisine-family baseline (macro F1 0.62), a country-of-origin model (~90% validation accuracy), and a USDA-based calorie calculator (2.2% median error)
- **Recipe ranking:** a transparent 0–100 Recipe Quality Score (photo, completeness, provenance, cuisine mapping), shown on every card

---

## Technologies

Python 3.12 · pandas · Parquet · scikit-learn · Streamlit · CrewAI · Ollama (llama3.2, granite4.1:3b) · Hugging Face datasets · USDA FoodData Central · Open Food Facts · Google Places · pytest · Ruff · mypy · GitHub Actions · CodeQL

**Data sources:** Food.com (Kaggle, CC0), Hugging Face recipes with nutrition, CulinaryDB, TheMealDB, Wikibooks Cookbook, USDA FoodData Central, Open Food Facts, Wikimedia Commons, and OpenStreetMap. Only open-license or research-use data is used; forums and social media are never scraped.

---

## Lessons Learned

- **Measure first.** The first independent check found real misses that an AI-labeled check had hidden.
- **Real labels are wrong.** Goat cheese was labeled vegan and coconut milk as dairy, so a stored diet label must never bypass the ingredient check.
- **The model proposes and the code decides.** This rule held up under every red-team round.
- **Real people have several rules at once.** Tests must combine restrictions instead of checking them one at a time.
- **People make the final safety decisions.** An AI checking an AI is not independent.
