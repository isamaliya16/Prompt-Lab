<p align="center"><img src="docs/assets/banner.svg" alt="Prompt Lab banner" width="100%"></p>

<p align="center">
<b>Generative AI · PR 1</b> · Red &amp; White Skill Education<br>
Student: <i>your name</i> · Grid ID: <i>your GRID</i>
</p>

> [!NOTE]
> **Prompt Lab** is a small Gemini-powered Streamlit app with a **feedback loop**. It measures prompting techniques and sampling settings, and compares today's AI tools. You can run it with a free Gemini key.

## ✨ What you can do

| | Feature | Where |
|---|---|---|
| 🎛️ | **Playground**: try 5 prompting techniques and the sampling sliders, see latency and tokens | `app.py` tab 1 |
| 🏷️ | **Tweet Classifier**: label a tweet and see ✅ or ❌ against the true label | tab 2 |
| ⭐ | **Animated ratings**: stars pop in when you rate (balloons for 5 stars) | tabs 1 and 2 |
| 📊 | **Feedback Dashboard**: positive rate by technique and prompt version, CSV download | tab 3 |
| 🔬 | **Experiment report**: results table, chart and **confusion matrix** | tab 3 |
| 📓 | **Notebook**: 7 tasks, results are saved and reloaded so you save free-tier calls | `GenAI_PR1.ipynb` |

## 🚀 Quick start

<details open>
<summary><b>Step by step (about 10 minutes)</b></summary>

**1. Create a virtual environment and install**
```bash
python -m venv venv
venv\Scripts\activate            # Windows (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

**2. Add your key** (free from https://aistudio.google.com/apikey)
```bash
copy .env.example .env           # Mac/Linux: cp .env.example .env
```
Open `.env` and paste your key. **Never** type your key into `.env.example` and never commit `.env`.

**3. Get the data and prepare it**
Download *Twitter US Airline Sentiment* from Kaggle and save the CSV as `data/airline_tweets.csv`, then run:
```bash
python prepare_data.py           # makes data/held_out_tweets.csv (30 tweets)
```

**4. Run it**
```bash
streamlit run app.py             # the app
jupyter notebook GenAI_PR1.ipynb # the experiments
```
No key yet? Tick **Demo mode** in the app sidebar to explore the screens with *fake* answers.
</details>

## 🧭 How it works

<p align="center"><img src="docs/assets/architecture.svg" alt="How Prompt Lab works" width="100%"></p>

## 🔁 The feedback loop

<p align="center"><img src="docs/assets/feedback_loop.svg" alt="The feedback loop" width="100%"></p>

## 📈 Results at a glance

Model: `gemini-3.5-flash-lite` (second model `gemini-3.6-flash`) · date checked: **2026-12-09** · test set: **30 held-out tweets**

<p align="center"><img src="docs/assets/results_chart.svg" alt="Accuracy and macro-F1 by technique" width="100%"></p>

| technique | accuracy | macro_f1 | invalid_pct | avg_tokens | avg_seconds |
|---|---|---|---|---|---|
| zero_shot | 0.633 | 0.602 | 0.0 | 54.2 | 1.09 |
| one_shot | 0.7 | 0.686 | 0.0 | 96.2 | 0.98 |
| few_shot | 0.7 | 0.686 | 0.0 | 213.2 | 1.07 |
| role_json | 0.7 | 0.684 | 0.0 | 81.5 | 1.02 |
| chain_of_thought | 0.633 | 0.6 | 0.0 | 122.2 | 1.21 |

> [!WARNING]
> One tweet = 3.3 points, so gaps of 1 or 2 tweets are **noise**. Details and the 8-error analysis: [docs/prompt_engineering.md](docs/prompt_engineering.md).

**Highlights**
- Zero-shot to **v2 hint**: accuracy 0.667 → **0.767** (3 more tweets right).
- Most errors are **neutral tweets read as positive or negative** (5 of 8).
- The model **accepted** temperature, top-P and top-K. Same seed gave the same answer; labels stayed the same for **93.3 %** of tweets over 3 repeats.

## 📚 Documentation

| Doc | Task | What is inside |
|---|---|---|
| [AI fundamentals](docs/ai_fundamentals.md) | 2 | AI vs ML vs DL vs GenAI, 10 products, BI vs GenAI, AGI and agents |
| [Layers and dimensions](docs/layers_dimensions.md) | 2 | Project layers, dimensions, feedback-loop plan |
| [Gemini research](docs/gemini_research.md) | 3 | Timeline, model family, two-model comparison |
| [Prompt engineering](docs/prompt_engineering.md) | 4 | 5 techniques, results, errors, before and after |
| [Parameter analysis](docs/parameter_analysis.md) | 5 | Temperature, top-P, top-K, seed, settings table |
| [AI tools comparison](docs/ai_tools_comparison.md) | 6 | Assistant scores, mini-labs, tool guide |
| [Custom GPT blueprint](docs/custom_gpt_blueprint.md) | 6 | Blueprint test and Gem or skill tests |

## 🗂️ Project structure

```text
Prompt-Lab/
├── app.py                  the Streamlit app (4 tabs)
├── llm_utils.py            helper functions (Gemini, prompts, scoring, feedback)
├── prepare_data.py         makes the 30 held-out tweets
├── robustness_tests.py     the 8 robustness tests
├── migrate_old_results.py  one-time helper for the old folder layout (delete after use)
├── requirements.txt
├── .env.example            copy to .env and add your key (never commit .env)
├── .gitignore
├── GenAI_PR1.ipynb         the 7 tasks
├── data/                   airline_tweets.csv, held_out_tweets.csv, feedback.csv
├── experiments/            prompting_results.csv, parameter_results.csv,
│                           assistant_comparison.csv, error_analysis.csv (+ extras)
├── docs/                   7 study notes, assets/ (animated pictures), make_assets.py
├── screenshots/            6 app screenshots
└── video/                  your demo video (do not commit the .mp4, link it below)
```

## 🖼️ Screenshots

> [!IMPORTANT]
> These six pictures are **placeholders**. Replace each file in `screenshots/` with your own screenshot (same file name).

| Playground | Tweet Classifier | Feedback Dashboard |
|---|---|---|
| ![Playground](screenshots/playground.png) | ![Classifier](screenshots/classifier.png) | ![Dashboard](screenshots/feedback_dashboard.png) |

| About | AI Studio | Experiments |
|---|---|---|
| ![About](screenshots/about.png) | ![AI Studio](screenshots/ai_studio.png) | ![Experiments](screenshots/experiments.png) |

## ✅ Marking map (where to find the evidence)

| Criterion | Evidence |
|---|---|
| A1 Setup and key safety | `.gitignore`, `.env.example`, last notebook cell (key check) |
| A2 Concepts and framework | [ai_fundamentals](docs/ai_fundamentals.md), [layers_dimensions](docs/layers_dimensions.md) |
| A3 Gemini and AI Studio | [gemini_research](docs/gemini_research.md), `screenshots/ai_studio.png` |
| A4 Prompting study | [prompt_engineering](docs/prompt_engineering.md), `experiments/prompting_results.csv`, `error_analysis.csv` |
| A5 Parameter tuning | [parameter_analysis](docs/parameter_analysis.md), `experiments/parameter_results.csv` |
| A6 Tools and assistants | [ai_tools_comparison](docs/ai_tools_comparison.md), [custom_gpt_blueprint](docs/custom_gpt_blueprint.md), `experiments/assistant_comparison.csv` |
| A7 Prompt Lab app | `app.py`, `data/feedback.csv`, `experiments/robustness_tests.csv` |
| B1 to B3 Video | link below |
| C1 to C3 Repo, README, commits | this repo and its Git history |

## 🧪 Progress tracker (tick as you go)

- [ ] `.env` created, key works, `prepare_data.py` done
- [ ] Notebook Tasks 1 to 7 run, results saved in `experiments/`
- [ ] 15+ ratings (2 from classmates), v1 → v2 comparison written
- [ ] 8 robustness tests checked (`experiments/robustness_tests.csv`)
- [ ] 6 screenshots replaced
- [ ] All `✍️ Your turn` boxes in `docs/` answered in your own words
- [ ] Video recorded and linked, 3+ commits, repo public, key search is clean

## 🛠️ Troubleshooting

<details>
<summary><b>503 UNAVAILABLE or 429 RESOURCE_EXHAUSTED</b></summary>

The free tier is busy or you used up the limit. The code waits and retries. If it still fails, delete the matching `experiments/*.csv` file and run that cell again later. A 503 is **not** a rejected setting.
</details>

<details>
<summary><b>PowerShell says "running scripts is disabled"</b></summary>

Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate the venv again, or use the normal Command Prompt.
</details>

<details>
<summary><b>The notebook says "Files that contain the key"</b></summary>

Your key is written in a file that may be uploaded. Remove it from that file, put it **only** in `.env`, and create a new key in AI Studio if the file was ever shared or committed.
</details>

<details>
<summary><b>I used the old folder layout</b></summary>

Run `python migrate_old_results.py "path/to/old/project"` once. It copies your saved results into `experiments/` so you do not call Gemini again.
</details>

## 🤖 AI-use declaration

*Edit this so it is true for you.* I used an AI assistant (Claude) to help generate starter code, the notebook structure and draft notes. I ran and tested the code myself, and I wrote the explanations, conclusions and error analysis in my own words.

## 🎬 Video

Link (Drive or YouTube, unlisted): *paste here* · File name: `GenAI_PR1_YourName_GRID.mp4`

---
<p align="center"><sub>Made for Generative AI PR 1 · Red &amp; White Skill Education</sub></p>
