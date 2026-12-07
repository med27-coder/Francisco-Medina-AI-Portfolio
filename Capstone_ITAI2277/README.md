# AI Capstone — ITAI 2277

**Student:** Francisco Medina  
**Instructor:** Professor Anna Devarakonda  
**Institution:** Houston City College | Applied AI & Robotics  
**Course:** Artificial Intelligence Resources ITAI 2277 | Fall 2026  

[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)](https://www.python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-Live_App-FF4B4B?logo=streamlit)](https://everflavor-ai-kitchen.streamlit.app/)
[![CrewAI](https://img.shields.io/badge/CrewAI-Multi--Agent-6C63FF)](https://docs.crewai.com)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikit-learn)](https://scikit-learn.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-CV-EE4C2C?logo=pytorch)](https://pytorch.org)
[![Tests](https://img.shields.io/badge/tests-1095_passing-2E7D32)](https://github.com/Chloe-Tu2/The-EverFlavor-AI)

> **Project repository:** [github.com/Chloe-Tu2/The-EverFlavor-AI](https://github.com/Chloe-Tu2/The-EverFlavor-AI)  
> **Live app:** [everflavor-ai-kitchen.streamlit.app](https://everflavor-ai-kitchen.streamlit.app/)  
> **Team final presentation:** [EverFlavor_AI_Capstone_Presentation_ITAI_2277.pdf](./Presentation/EverFlavor_AI_Capstone_Presentation_ITAI_2277.pdf)

---

## Course Overview

ITAI 2277 is the capstone course of the Applied AI & Robotics program. It takes one team project from idea to deployed system in five phases: proposal, data pipeline, trained models, an integrated prototype, and a final presentation.

My team, **EverGlow** (Chloe Tu, Eva Abou abou harb, and me), built **EverFlavor AI**. It is a live multi-agent recipe system. A person describes a meal in plain language, and it returns a recipe they can safely eat, with nutrition and a place to buy the ingredients.

The code lives in the team repository linked above. This folder holds the reports for each phase, my notes on the key topics, the resources we used, and the team's final presentation.

---

## Featured Project — EverFlavor AI

| Item | Details |
| --- | --- |
| **System** | Conversational multi-agent recipe assistant (CrewAI + local Ollama models) |
| **Agents** | Nutritionist & Preference · Chef · Sourcing, plus a safety gate written in code |
| **Cuisine families** | Asian · European · Latin American · African · Middle Eastern |
| **Live data** | ~198,000 publishable recipes from 64 countries (291,755 cleaned in total) |
| **Trained models** | Cuisine classifier · nutrition estimator · country of origin · food freshness (CV) |
| **Quality** | 1,095 automated tests · 202 red-team checks · CI on every push |
| **Release** | v0.8.0 beta *Atlas Foundations* (Nov 30, 2026), with v0.9.0 work live |
| **Safety rule** | The model proposes and the code decides. An LLM never makes a safety call. |

> [Full project summary](./Capstone-EverFlavor-AI/)

---

## My Role — Lead Developer

I was the lead developer on Team EverGlow and wrote most of the system's code: **494 of the 536 commits** (about 92%) in the [team repository](https://github.com/Chloe-Tu2/The-EverFlavor-AI), from September 9 to December 4, 2026.

What I built:

- **Safety engine:** the allergen and diet flags (`flags.py`), the safety gate (`safety.py`), and the recommender (`recommend.py`, with contributions from Eva)
- **Food Graph:** the sourced graph from world regions down to every recipe (`domain/food_graph.py`)
- **The live app:** *EverFlavor Kitchen* in Streamlit (`app/`), including the code that draws the team's pixel-art kitchens and chefs
- **Data pipeline:** the acquisition notebook, knowledge scripts and knowledge files behind ~198,000 live recipes
- **Testing and releases:** the full test suite and red-team checks, data audits, the changelog, and versioned releases up to v0.8.0

### Team Roles

| Member | Role |
| --- | --- |
| **Francisco Medina** | Lead developer: architecture, code, testing, and releases |
| **Chloe Tu** | Project concept and idea; sprite and visual design; project management and documentation; hosts the repository |
| **Eva Abou abou harb** | Sprite and visual design; project management and documentation |

---

## Project Directory

| Folder | Phase | Description |
| --- | --- | --- |
| [Phase-01-Capstone-Proposal](./Phase-01-Capstone-Proposal/) | 01 · Week 3 | Problem, user personas, three-agent design, planned stack |
| [Phase-02-Data-Pipeline-and-EDA](./Phase-02-Data-Pipeline-and-EDA/) | 02 · Weeks 4–6 | Data sources, cleaning, feature engineering, EDA, privacy notes |
| [Phase-03-Trained-Models-and-Evaluation](./Phase-03-Trained-Models-and-Evaluation/) | 03 · Weeks 7–10 | Four trained models, local LLM agent tests, safety gate |
| [Phase-04-Integrated-Prototype-MVP](./Phase-04-Integrated-Prototype-MVP/) | 04 · Weeks 11–13 | Live Streamlit app *EverFlavor Kitchen*, testing, deployment |
| [Phase-05-Final-Report](./Phase-05-Final-Report/) | 05 · Final | Final report: v0.8.0 release, safety results, limits, lessons |
| [Capstone-EverFlavor-AI](./Capstone-EverFlavor-AI/) | Full arc | The whole project on one page: start here |
| [Notes-and-Key-Resources](./Notes-and-Key-Resources/) | Reference | Notes on the key topics and links to every resource used |
| [Presentation](./Presentation/) | Final | The team's 17-slide final presentation (PDF and PowerPoint) |

---

## Key Learning Outcomes

- **Multi-agent system design:** split one plain-language request across agents with clear roles and tools.
- **Safety by code:** dietary and allergy rules live in deterministic code that a language model cannot override.
- **Data before models:** combining and cleaning sources with different licenses mattered more than any model choice.
- **Honest evaluation:** every model has a validation set, a model card, and its limits written down.
- **Shipping:** a live app with CI, tests, red-team checks, and release notes. The work goes past notebooks.

---

## Tools & Frameworks

| Category | Tools |
| --- | --- |
| Language & data | Python 3.12 · pandas · Parquet |
| Machine learning | scikit-learn · PyTorch · torchvision |
| Agents & LLMs | CrewAI · Ollama (llama3.2, granite4.1:3b) |
| App & deployment | Streamlit · Streamlit Community Cloud |
| Data access | Kaggle · Hugging Face datasets · USDA FoodData Central · Open Food Facts · Wikidata · Google Places |
| Quality | pytest · Ruff · mypy · GitHub Actions · CodeQL |
| Workspace | Google Colab · VS Code · Jupyter · Git & GitHub |

---

## Contact

- **Email:** [franciscomed927@gmail.com](mailto:franciscomed927@gmail.com)
- **LinkedIn:** [Francisco Medina](https://www.linkedin.com/in/francisco-medina-9b015b380/)
- **GitHub:** [github.com/med27-coder](https://github.com/med27-coder)
