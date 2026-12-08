# Francisco Medina — Applied AI Portfolio

[![GitHub](https://img.shields.io/badge/GitHub-med27--coder-181717?style=flat&logo=github&logoColor=white)](https://github.com/med27-coder)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Francisco_Medina-0A66C2?style=flat)](https://www.linkedin.com/in/francisco-medina-9b015b380/)
![Program](https://img.shields.io/badge/Program-Applied_AI_%26_Robotics-blueviolet?style=flat)
[![Capstone](https://img.shields.io/badge/Capstone-EverFlavor_AI-E0A526?style=flat)](./Capstone_ITAI2277/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Live_App-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://everflavor-ai-kitchen.streamlit.app/)
![Python](https://img.shields.io/badge/python-3.12-3776AB?style=flat&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/framework-PyTorch-EE4C2C?style=flat&logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/framework-TensorFlow-FF6F00?style=flat&logo=tensorflow&logoColor=white)
![scikit-learn](https://img.shields.io/badge/library-scikit--learn-F7931E?style=flat&logo=scikitlearn&logoColor=white)
![pandas](https://img.shields.io/badge/library-pandas-150458?style=flat&logo=pandas&logoColor=white)
![OpenCV](https://img.shields.io/badge/library-OpenCV-5C3EE8?style=flat&logo=opencv&logoColor=white)
![YOLOv8](https://img.shields.io/badge/model-YOLOv8-blueviolet?style=flat)
![CLIP/BLIP](https://img.shields.io/badge/model-CLIP_%2F_BLIP-0F766E?style=flat)
![Transformers](https://img.shields.io/badge/library-Hugging_Face_Transformers-FFD21E?style=flat&logo=huggingface&logoColor=black)
![LangChain](https://img.shields.io/badge/framework-LangChain-1C3C3C?style=flat&logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/framework-LangGraph-2F6F4F?style=flat)
![CrewAI](https://img.shields.io/badge/framework-CrewAI-4B0082?style=flat)
![Ollama](https://img.shields.io/badge/LLM-Ollama-000000?style=flat&logo=ollama&logoColor=white)
![Multi-Agent Systems](https://img.shields.io/badge/topic-Multi--Agent_Systems-6C63FF?style=flat)
![AI Safety](https://img.shields.io/badge/topic-AI_Safety_%26_Red_Teaming-B5532A?style=flat)
![Diffusion Models](https://img.shields.io/badge/topic-Diffusion_Models-9cf?style=flat)
![GANs](https://img.shields.io/badge/topic-GANs-ff69b4?style=flat)
![Reinforcement Learning](https://img.shields.io/badge/topic-Reinforcement_Learning-orange?style=flat)
![pytest](https://img.shields.io/badge/testing-pytest-0A9EDC?style=flat&logo=pytest&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/CI-GitHub_Actions-2088FF?style=flat&logo=githubactions&logoColor=white)
![Jupyter](https://img.shields.io/badge/tool-Jupyter-F37626?style=flat&logo=jupyter&logoColor=white)
![Google Colab](https://img.shields.io/badge/tool-Google_Colab-F9AB00?style=flat&logo=googlecolab&logoColor=white)
![Raspberry Pi](https://img.shields.io/badge/hardware-Raspberry_Pi-A22846?style=flat&logo=raspberrypi&logoColor=white)
![ONNX Runtime](https://img.shields.io/badge/runtime-ONNX_Runtime-005CED?style=flat&logo=onnx&logoColor=white)
![Snapdragon NPU](https://img.shields.io/badge/hardware-CPU_%2F_GPU_%2F_NPU_benchmarking-3253DC?style=flat&logo=qualcomm&logoColor=white)
[![License: MIT](https://img.shields.io/badge/license-MIT-green?style=flat)](./LICENSE)

---

## About Me

I am an Applied AI student at Houston Community College, specializing in computer vision, deep learning, and natural language processing. This portfolio documents my hands-on journey through the AI & Robotics program — from building neural networks by hand to training diffusion models, reinforcement learning agents, real-time CV systems, LLM-powered AI agents, and cross-industry AI case studies with original solution proposals. It culminates in **EverFlavor AI**, a team capstone: a live multi-agent recipe system that serves ~198,000 recipes and checks every one against the user's allergies and dietary rules in plain code.

> **Note:** Houston Community College and Houston City College are the same school. The college changed its name while this portfolio was being built, so earlier course pages use Houston Community College and the newer pages (the ITAI 2277 capstone and ITAI 3374) use Houston City College.

## Technical Skills

- **Languages:** Python, SQL (Oracle)
- **Deep Learning:** PyTorch, TensorFlow, Keras — including from-scratch implementation
- **Computer Vision:** OpenCV, YOLOv8, TensorFlow Hub, CLIP, BLIP, SSD MobileNet
- **Generative AI:** Diffusion Models (DDPM), GANs, Visual Language Models
- **NLP:** HuggingFace Transformers, LangChain, LangGraph, Gemini API, TF-IDF, GloVe
- **AI Agents:** PRA loop, LangGraph StateGraph, CrewAI multi-agent workflows, Ollama (local LLM), Claude API, RAG pipelines, Zone Analytics
- **Data Science:** Pandas, Parquet, Scikit-learn, Feature Engineering, Data Leakage Detection, multi-source data integration
- **Apps & Deployment:** Streamlit (live deployed app), Gradio
- **AI Hardware:** CPU, GPU and NPU benchmarking (ONNX Runtime with Qualcomm QNN), model sizing and quantization, storage and network throughput, BOM and 3-year TCO
- **Responsible AI:** NIST AI Risk Management Framework, fairness screening, prompt-injection testing
- **Software Quality:** pytest, Ruff, mypy, GitHub Actions CI, CodeQL, red-team testing
- **Research & Analysis:** Industry AI case studies, MLA 9 / APA technical writing, data visualization (matplotlib)
- **Tools:** Jupyter Notebooks, Google Colab, VS Code, Git, GitHub

---

## Capstone — EverFlavor AI (ITAI 2277)

**Multi-Agent Diet & Discovery System** · Team EverGlow (Chloe Tu, Eva Abou abou harb, Francisco Medina) · Fall 2026

**My role: Lead developer.** I wrote most of the code (about 92% of the commits): the safety engine, the Food Graph, the Streamlit app, the data pipeline, and the test suite. Chloe Tu created the project idea, and Chloe and Eva designed the sprites and managed and documented the process.

A user describes a meal in plain language (calories left, restrictions, cuisine, driving distance). EverFlavor returns a recipe, substitutions, nutrition, and nearby stores. Every recipe is checked ingredient by ingredient against allergies, religious rules, and ethical diets. Safety decisions come from plain back-end code and never from the AI model.

| Item | Details |
| --- | --- |
| **Repository** | [github.com/Chloe-Tu2/The-EverFlavor-AI](https://github.com/Chloe-Tu2/The-EverFlavor-AI) |
| **Live app** | [everflavor-ai-kitchen.streamlit.app](https://everflavor-ai-kitchen.streamlit.app/) |
| **Scale** | ~198,000 live recipes from 64 countries · 3,869 dishes in a sourced Food Graph |
| **Quality** | 1,095 automated tests · 202 red-team checks · CI on every push |
| **Stack** | Python · Streamlit · CrewAI · Ollama · scikit-learn · USDA FoodData Central · Open Food Facts |

**Inside the course folder:** [phase reports 01–05](./Capstone_ITAI2277/) · [notes & key resources](./Capstone_ITAI2277/Notes-and-Key-Resources/) · [team final presentation (PDF)](./Capstone_ITAI2277/Presentation/EverFlavor_AI_Capstone_Presentation_ITAI_2277.pdf)

> [View full capstone course folder](./Capstone_ITAI2277/)

---

## Courses & Projects

### Computer Vision — [ITAI 1378](https://eagleonline.hccs.edu/courses/317901)

#### Labs

| Lab | Description |
| --- | --- |
| [L02 — Image Processing](./CompVision_ITAI1378/Labs/L02-Image-Processing/) | OpenCV · filtering · histogram equalization · journal |
| [L03 — Classical ML Vision](./CompVision_ITAI1378/Labs/L03-Classical-ML-Vision/) | Feature engineering + Scikit-learn classifiers |
| [L04 — Neural Network Workshop](./CompVision_ITAI1378/Labs/L04-Neural-Network-Workshop/) | Feedforward NN with PyTorch · reflective journal |
| [L05 — CNN Chihuahua vs Muffin](./CompVision_ITAI1378/Labs/L05-CNN-Chihuahua-vs-Muffin/) | CNN classifier in PyTorch · includes journal |
| [L06 — Object Detection](./CompVision_ITAI1378/Labs/L06-Object-Detection/) | SSD MobileNet · IoU · Pascal VOC · 13-page journal |
| [L08 — Visual Language Models](./CompVision_ITAI1378/Labs/L08-Visual-Language-Models/) | CLIP (zero-shot) + BLIP (captioning & VQA) |
| [L09 — AI Agent with CV](./CompVision_ITAI1378/Labs/L09-AI-Agent-CV/) | YOLOv8 + PRA loop visual monitoring agent |
| [L10 — Agent Framework](./CompVision_ITAI1378/Labs/L10-Agent-Framework/) | Tools, memory, and workflow from scratch |
| [L11 — Object Tracking](./CompVision_ITAI1378/Labs/L11-Object-Tracking/) | Persistent IDs + zone-based event detection |

#### Assignments

| Assignment | Description |
| --- | --- |
| [A01 — Real-World CV Essay](./CompVision_ITAI1378/Assignments/A01-Real-World-CV-Essay/) | Self-driving cars · sensor fusion · ethical challenges |
| [A02 — Image Enhancement Skit](./CompVision_ITAI1378/Assignments/A02-Image-Enhancement-Skit/) | Creative quest: histogram eq, sharpening, noise reduction |

> [View full Computer Vision course folder](./CompVision_ITAI1378/)

---

### AI Applications — [ITAI 2372](https://eagleonline.hccs.edu/courses/332490)

Cross-industry study of applied AI: four in-depth case studies with original solution proposals, a group fraud-detection project, two guided module assignments, and six industry/topic reports (plus a combined master reference for the healthcare and agriculture material). All written work is fully cited (MLA 9) and delivered as formatted, professional documents.

**Case Studies** — each diagnoses a documented real-world problem and proposes a targeted AI solution

| Case Study | Description |
| --- | --- |
| [AI in Government](./AIApplications_ITAI2372/Case-Studies/AI_in_Government_CaseStudy_Medina.docx) | HMRC Connect fraud detection (£4.6B recovered in 2024/25) and the London ULEZ camera-vandalism backlash · proposed a Proactive Benefits Enrollment System redirecting the same data-matching toward £24B in unclaimed UK benefits · illustrated with the video game *Orwell: Keeping an Eye on You* |
| [AI in Manufacturing](./AIApplications_ITAI2372/Case-Studies/AI_in_Manufacturing_CaseStudy_Medina.docx) | Siemens Amberg (99.9990% quality) via a 2026 *Information Systems Journal* field study, contrasted with Tesla's 2018 over-automation admission · proposed an 8D-Aligned Explainable AI Quality Assistant targeting the documented worker-trust gap |
| [AGI in Transportation](./AIApplications_ITAI2372/Case-Studies/AGI_in_Transportation_CaseStudy_Medina.docx) | Narrow AI's long-tail edge-case wall vs. DeepMind's AGI framework · proposed an AGI-Orchestrated Logistics System reasoning across trucking, warehousing, and supply chains |
| [Ethical & Societal Implications of AI](./AIApplications_ITAI2372/Case-Studies/A09_Ethical_Societal_Implications_Medina.docx) | Facial recognition and predictive policing bias (ProPublica's COMPAS investigation, Detroit's 96% error-rate admission), analyzed through the Ubisoft *Watch Dogs* series as an extended narrative lens |

#### Projects

| Project | Description |
| --- | --- |
| [PayPal Fraud Detection (Group Anubis)](./AIApplications_ITAI2372/Projects/A04_Anubis_Francisco_Medina_ITAI2372.docx) | Group case study on PayPal's fraud detection pipeline: deep learning ensembles, graph neural networks, behavioral biometrics · 9 references |

**Guided Module Assignments** — structured research-and-reflection format scored against a fixed rubric

| Assignment | Description |
| --- | --- |
| [M03 #1 — Healthcare: Retina AI](./AIApplications_ITAI2372/Guided-Assignments/M03_Assignment1_Healthcare_Retina_AI_Medina.docx) | Google's diabetic retinopathy model (128,000 images, 54 ophthalmologists) · training bias · patient journey diagram · ethics reflection on data ownership and equity |
| [M03 #2 — Agriculture: Weather AI](./AIApplications_ITAI2372/Guided-Assignments/M03_Assignment2_Agriculture_Weather_AI_Medina.docx) | Hyperlocal AI forecasting for a 400-acre Texas wheat farm · frost-risk cost/benefit analysis · 14-day farm action plan · digital divide in agriculture |

#### Industry Reports

| Assignment | Description |
| --- | --- |
| [A02 — AI Advancements & Regulation](./AIApplications_ITAI2372/Industry-Reports/A02_AI_Advancements_Medina.docx) | EU AI Act vs. Australia · agentic AI, sparse attention, AI in space exploration |
| [A03 — Healthcare & Agriculture](./AIApplications_ITAI2372/Industry-Reports/A03_Healthcare_Agriculture_Medina.docx) | Retinal diagnostics (DeepMind, IDx-DR) · AI drug discovery (AlphaFold, Insilico) · precision agriculture |
| [A03 — Smart Cities: Healthcare & Agriculture](./AIApplications_ITAI2372/Industry-Reports/A03_SmartCities_Healthcare_Agriculture_Medina.docx) | Alternate draft covering the same healthcare diagnostics and precision agriculture material as the main A03 report |
| [A03 — Master Reference (Combined)](./AIApplications_ITAI2372/Industry-Reports/A03_Master_Healthcare_Agriculture_Medina.docx) | Comprehensive synthesis of both A03 reports into one document; 17 sources, zero overlap between the originals |
| [A06 — Media & Entertainment](./AIApplications_ITAI2372/Industry-Reports/A06_ClassNotes_AI_Media_Entertainment_Medina.docx) | AI music generation lab (MakeSong) · deepfakes · digital resurrection ethics |
| [A07 — AI & Blockchain](./AIApplications_ITAI2372/Industry-Reports/A07_ClassNotes_Blockchain_Integration_Medina.docx) | Full history, architecture, and consensus mechanisms · AI-in-blockchain integration · future of autonomous finance |
| [A08 — AI in Retail](./AIApplications_ITAI2372/Industry-Reports/A08_ClassNotes_AIRetail_Medina.docx) | Computer vision · conversational AI · AI search intent |

> [View full AI Applications course folder](./AIApplications_ITAI2372/)

---

### Natural Language Processing — [ITAI 2373](https://eagleonline.hccs.edu/courses/320853)

#### Labs

| Lab | Description |
| --- | --- |
| [Mod08 — StudyBot Agent](./NLP_ITAI2373/Labs/Mod08-StudyBot-Agent/) | LangChain + LangGraph agent · tools · memory · Ollama |

#### Assignments

| Assignment | Description |
| --- | --- |
| [Mod02 — Text Preprocessing](./NLP_ITAI2373/Assignments/Mod02-Text-Preprocessing/) | Cleaning · TF-IDF · GloVe word embeddings |
| [Mod04 — Prompt Engineering → PRD](./NLP_ITAI2373/Assignments/Mod04-Prompt-Engineering-PRD/) | Zero-shot → few-shot → CoT → persona+constraints |
| [MD13 — Privacy & AI Surveillance](./NLP_ITAI2373/Assignments/MD13-Privacy-AI-Surveillance/) | Argumentative essay · facial recognition · PEEL · MLA 9 |

> [View full NLP course folder](./NLP_ITAI2373/)

---

### Deep Learning — [ITAI 2376](https://eagleonline.hccs.edu/courses/325583)

#### Labs

| Lab | Description |
| --- | --- |
| [Module 02 — NN Foundations](./DeepLearning_ITAI2376/Labs/Module02-Neural-Network-Foundations/) | Build NNs from scratch · PyTorch vs TensorFlow |
| [Module 03 — CNN Puppy or Bagel](./DeepLearning_ITAI2376/Labs/Module03-CNN-Puppy-or-Bagel/) | CNN with data augmentation in Keras |
| [L05 — RNNs vs Transformers vs ViT](./DeepLearning_ITAI2376/Labs/L05-RNNs-Transformers-ViT/) | Architectural evolution: RNNs → BERT → Vision Transformer |
| [L08 — Diffusion Image Generation](./DeepLearning_ITAI2376/Labs/L08-Diffusion-Image-Generation/) | DDPM + U-Net on CelebA · includes analysis report |
| [L09 — RL Foundations: CartPole](./DeepLearning_ITAI2376/Labs/L09-RL-CartPole/) | Q-learning agent via reward signals |

#### Assignments

| Assignment | Description |
| --- | --- |
| [A01 — HuggingFace vs GPT-4 API](./DeepLearning_ITAI2376/Assignments/A01-HuggingFace-vs-GPT4/) | Comparative analysis: open-source vs proprietary LLM |
| [A02 — Neural Network Zoo: GANs](./DeepLearning_ITAI2376/Assignments/A02-GAN-Octopus/) | GAN Octopus presentation + written reflection |
| [A03 — Backpropagation for Kids](./DeepLearning_ITAI2376/Assignments/A03-Backpropagation-for-Kids/) | Group presentation for non-technical audience |
| [A04 — Arrival (2016) & NLP Limits](./DeepLearning_ITAI2376/Assignments/A04-Arrival-NLP-Analysis/) | Alien language as a worst-case NLP scenario |

> [View full Deep Learning course folder](./DeepLearning_ITAI2376/)

---

### Data Science & AI — [ITAI 2377](https://eagleonline.hccs.edu/courses/315700)

#### Labs

| Lab | Description |
| --- | --- |
| [L02 — Data Exploration](./DataScience_ITAI2377/Labs/L02-Data-Exploration/) | Pandas EDA · GitHub datasets · summary statistics |
| [L04 — DL Data Preprocessing](./DataScience_ITAI2377/Labs/L04-DL-Data-Preprocessing/) | Images · text · time series · video · audio · journal |
| [L05 — Preprocessing for GenAI](./DataScience_ITAI2377/Labs/L05-Preprocessing-for-GenAI/) | NLTK · GloVe · DistilBERT embeddings · BBC corpus · journal |
| [L08 — Video Game Sales Prediction](./DataScience_ITAI2377/Labs/L08-Video-Game-Sales-Prediction/) | Decision Tree · data leakage fix · class imbalance · journal |

> [View full Data Science course folder](./DataScience_ITAI2377/)

---

### On-Premises AI Hardware Platforms — ITAI 3374

Every lab was measured on my own Snapdragon X Elite laptop (CPU, Adreno GPU and Hexagon NPU, 16 GB shared memory, Windows on ARM64).

#### Labs

| Lab | Description |
| --- | --- |
| [L01 — System Inventory](./HardwarePlatforms_ITAI3374/Labs/L01-System-Inventory/) | Hardware inventory · model sizing math · Ollama baseline (0.450 s warm, 100% CPU) |
| [L02 — Reproducible Environment](./HardwarePlatforms_ITAI3374/Labs/L02-Reproducible-Environment/) | Pinned model digest and settings · classmate's result reproduced on ARM64 |
| [L02B — Stack and Hardware Fit](./HardwarePlatforms_ITAI3374/Labs/L02B-Stack-and-Hardware-Fit/) | Full AI stack map from app to CPU, GPU and NPU |
| [L03 — Storage and Network](./HardwarePlatforms_ITAI3374/Labs/L03-Storage-and-Network/) | Transfer-time math · NVMe benchmark · data path design rule |
| [L04 — CPU vs Accelerator](./HardwarePlatforms_ITAI3374/Labs/L04-CPU-vs-Accelerator/) | Matrix multiply on CPU, GPU and NPU via ONNX Runtime + QNN · NPU peak 1,978 GFLOP/s |
| [L05 — Verification and Risk](./HardwarePlatforms_ITAI3374/Labs/L05-Verification-and-Risk/) | Fairness audit · NIST AI RMF · prompt-injection test · decision: Reject |

#### Assignments

| Assignment | Description |
| --- | --- |
| [A01 — Hardware Mythbusters](./HardwarePlatforms_ITAI3374/Assignments/A01-Hardware-Mythbusters/) | "More TOPS means faster AI": busted as stated · NPU 9 to 12 times faster when conditions line up |
| [A02 — Research Brief: Fair Benchmarking](./HardwarePlatforms_ITAI3374/Assignments/A02-Research-Brief-Fair-Benchmarking/) | MLPerf and reporting rules tested against my own measurements |
| [A03 — Buyer Challenge: BOM and TCO](./HardwarePlatforms_ITAI3374/Assignments/A03-Buyer-Challenge-BOM-TCO/) | Three hardware tiers priced over three years · edge tier at $9,655 |

#### Final Capstone

| Project | Description |
| --- | --- |
| [Private Local Document Assistant](./HardwarePlatforms_ITAI3374/Final-Capstone-Private-Local-Document-Assistant/) | Team project with Chloe Tu · local RAG assistant on Ollama · my parts: ARM64 reproduction, accelerator study, injection checks, final assembly |

> [View full Hardware Platforms course folder](./HardwarePlatforms_ITAI3374/)

---

## Additional Portfolios

### Robotics — ITAI 1370 · Raspberry Pi Car 5

Development notes and project presentations covering the Raspberry Pi Car 5 and Robot HAT.

> [View Robotics Portfolio](./Robotics_Portfolio/README.md)

### Machine Learning — ITAI 1371

Coursework covering foundational machine learning concepts and applied assignments.

> [View Machine Learning Portfolio](./MachineLearning_Portfolio/README.md)

| Assignment | Folder |
| --- | --- |
| Assignment 1 | [View assignment](./MachineLearning_Portfolio/assignment-1/) |
| Assignment 2 | [View assignment](./MachineLearning_Portfolio/Assignment-2/) |
| Assignment 3 | [View assignment](./MachineLearning_Portfolio/assignment-3/) |

---

## License

My own code and documentation in this repository are released under the [MIT License](./LICENSE).
Team and group work (the EverFlavor AI capstone reports, team assignments, and co-authored presentations) belongs to all of its authors and is shared here as part of my portfolio.
The EverFlavor AI code has its own license in the [team repository](https://github.com/Chloe-Tu2/The-EverFlavor-AI).

---

## Contact

- **Email:** [franciscomed927@gmail.com](mailto:franciscomed927@gmail.com)
- **LinkedIn:** [Francisco Medina](https://www.linkedin.com/in/francisco-medina-9b015b380/)
- **GitHub:** [github.com/med27-coder](https://github.com/med27-coder)
