# Phase 02 — Data Pipeline and Exploratory Analysis

**Team EverGlow:** Chloe Tu, Eva Abou abou harb, Francisco Medina  
**Submitted:** October 1, 2026 (Weeks 4–6)

## What We Did

We collected, cleaned and explored the data EverFlavor needs: recipes, nutrition, packaged products and store locations. Every nutrition claim is grounded in public, verifiable sources, never in model-generated knowledge.

| Source | Use |
| --- | --- |
| USDA FoodData Central | Official calories and nutrients per ingredient |
| Open Food Facts | Packaged and specialty products with allergens |
| Food.com (Kaggle) | Primary recipe dataset: ingredients, steps, calories, tags |
| Hugging Face recipes-with-nutrition | Nutrition and diet/health labels |
| CulinaryDB | Structured recipes across 22 world regions |
| Google Places API | Specialty grocery stores for the Sourcing Agent |

## Pipeline

- **Storage:** a `raw → interim → processed` layout; raw downloads are never edited
- **Cleaning:** drop records missing critical fields, normalize ingredient text and units, remove duplicates, flag outliers
- **Features:** cuisine family label, dietary restriction flags (`contains_pork`, `contains_gluten`, `contains_dairy`, vegetarian, vegan), nutrition per serving, cleaned ingredient lists, a recipe complexity proxy
- **Splits:** 70 / 15 / 15 train / validation / test, stratified by cuisine family
- **Documentation:** sources list, data dictionary, and an ethics & privacy note

## Key Findings

- Cuisine coverage is uneven: one source had **no** African recipes, so more sources were needed
- Many recipes lack full nutrition, so USDA lookups are essential for accurate calories
- Ingredient names vary a lot. Normalizing them is required before any safety check can be trusted
- Shorter ingredient lists track simpler preparation, which is useful when a user is tired or short on time

## What I Learned

Data work was the foundation of the whole project. A safety filter is only as good as the ingredient text it reads, so normalization and documentation (what each source is, its license, and its access date) came before any modeling.

## Files

| File | Description |
| --- | --- |
| `Phase_02_EverGlow_ITAI_2277.pdf` | Data report & pipeline (9 pages) |
