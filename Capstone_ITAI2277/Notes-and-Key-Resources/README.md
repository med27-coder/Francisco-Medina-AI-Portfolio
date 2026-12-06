# Notes and Key Resources

**ITAI 2277 · Fall 2026** · My notes on the key topics of the capstone, and the resources we actually used to build EverFlavor AI.

---

## Notes on Key Topics

### 1. Multi-agent systems

- An **agent** is a language model with a role, tools, and a goal. A **crew** runs agents in order and passes context between them.
- Split by responsibility: Nutritionist & Preference (understand the request), Chef (write the recipe), Sourcing (find ingredients).
- Agents call **tools** (recommend, substitute, calorie, safety) instead of answering from memory. Tool results are facts the model cannot invent.
- Keep a retry limit: the Chef gets two attempts to fix a failed recipe, then the user sees a safe fallback.

### 2. Safety by design (guardrails)

- **The model proposes and the code decides.** Allergy, religious and diet rules are deterministic code, not a prompt.
- The user profile comes from the app form and is never taken from model output, so prompt injection cannot change it.
- Flags only ever **add** caution. Diet labels say "friendly", never "certified".
- An answer guard removes any sentence that names a food the user must avoid.
- **Red teaming**: disguised words, foreign words and prompt injection run as tests on every push. A fake model that gives in to every attack makes the build fail if a defense weakens.

### 3. Data engineering and provenance

- Use only open-license or research-use data, and record each source's license and access date.
- `raw → interim → processed`: never edit raw downloads.
- Normalize ingredient text before any check. Safety depends on reading "parmesan" as dairy.
- **Map evidence, never infer.** Each recipe-to-country link keeps its provenance, and conflicts are recorded for people to review instead of being overwritten.

### 4. Model training and evaluation

- Start with simple baselines you can inspect: word counts with Logistic Regression for cuisine and origin.
- Use a **confidence cutoff** to only show predictions the model is sure about (70% for the origin model).
- Report macro F1 as well as accuracy, because small classes (African, Middle Eastern) hide behind a good average.
- Write a **model card** for each model: data, metrics, failure cases, limits.

### 5. Local LLMs

- **Ollama** runs models such as llama3.2 on a laptop, with no API key and no data leaving the machine.
- Evaluate models with the same fixed question set, scored by code (33 questions × 2 models).
- Plan for the model being unavailable. The app falls back to a rules router when no local model is running.

### 6. Shipping and software quality

- **Streamlit** turns Python into a web app. Fragments update part of a page instead of rerunning everything.
- CI on every push: pytest, Ruff (style), mypy (types), Markdown checks, and CodeQL (security).
- A lock file pins every library to a tested version so the live site matches what was tested.
- Release notes and versioning (v0.8.0 → v0.9.0) let users and graders see what changed.

### 7. Ethics and privacy

- No personal data in the pipeline. The user's cookbook stays in their own browser.
- Never scrape forums, social media, or behind logins.
- Giving credit is not the same as having permission. Recipe text is shown only where its license allows it.
- People sign off on safety decisions, and every policy records who approved it.

---

## Key Resources

### Agents and models

| Resource | Used for |
| --- | --- |
| [CrewAI documentation](https://docs.crewai.com) | Multi-agent workflow (Nutritionist → Chef → Sourcing) |
| [Ollama](https://ollama.com) | Running local language models (llama3.2, granite4.1:3b) |
| [scikit-learn](https://scikit-learn.org/stable/) | Cuisine, nutrition and origin models |
| [PyTorch](https://pytorch.org) / [torchvision](https://pytorch.org/vision/stable/) | Fine-tuned food freshness image models |

### App, testing and deployment

| Resource | Used for |
| --- | --- |
| [Streamlit docs](https://docs.streamlit.io) | The *EverFlavor Kitchen* web app |
| [Streamlit Community Cloud](https://streamlit.io/cloud) | Free hosting of the live app |
| [pytest](https://docs.pytest.org) | 1,095 automated tests |
| [Ruff](https://docs.astral.sh/ruff/) · [mypy](https://mypy.readthedocs.io) | Code style and type checks |
| [GitHub Actions](https://docs.github.com/actions) · [CodeQL](https://codeql.github.com) | CI on every push, security scanning |

### Data sources

| Resource | Used for |
| --- | --- |
| [USDA FoodData Central](https://fdc.nal.usda.gov/) | Official ingredient calories and nutrients |
| [Open Food Facts](https://world.openfoodfacts.org) | Packaged products and allergens |
| [Food.com Recipes (Kaggle)](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions) | Main recipe dataset |
| [Food.com Recipes & Reviews (Kaggle, CC0)](https://www.kaggle.com/datasets/irkaal/foodcom-recipes-and-reviews) | Facts-only recipe data on the live site |
| [Recipes with Nutrition (Hugging Face)](https://huggingface.co/datasets/datahiveai/recipes-with-nutrition) | Exact nutrition and diet labels |
| [CulinaryDB](https://cosylab.iiitd.edu.in/culinarydb/) | African and Middle Eastern recipes, 22 regions |
| [TheMealDB](https://www.themealdb.com) | Recipes with full instructions |
| [Wikibooks Cookbook](https://en.wikibooks.org/wiki/Cookbook:Table_of_Contents) | CC BY-SA recipes with credit |
| [Wikidata Query Service](https://query.wikidata.org) | Dish families and regional variants for the Food Graph |
| [Wikimedia Commons](https://commons.wikimedia.org) | Free-license dish photos |
| [OpenStreetMap](https://www.openstreetmap.org/copyright) | Houston map data |
| [Google Places API](https://developers.google.com/maps/documentation/places/web-service) | Specialty grocery stores |

### Project links

- **Team repository:** [github.com/Chloe-Tu2/The-EverFlavor-AI](https://github.com/Chloe-Tu2/The-EverFlavor-AI)
- **Live app:** [everflavor-ai-kitchen.streamlit.app](https://everflavor-ai-kitchen.streamlit.app/)
