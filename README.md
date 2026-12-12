<p align="center"><img src="docs/assets/title_bar.svg" alt="Prompt Lab: test prompts, tune settings, learn from feedback" width="100%"></p>

<div align="center">

[![Status](https://img.shields.io/badge/Status-In%20Progress-D98E04?style=for-the-badge&logo=checkmarx&logoColor=white)](#-progress-tracker)
[![Project](https://img.shields.io/badge/Project-PR--1-4F8FD9?style=for-the-badge&logo=academia&logoColor=white)](#)
[![Dataset](https://img.shields.io/badge/Dataset-Airline%20Tweets-2E9E6B?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment)
[![Models](https://img.shields.io/badge/Models-Gemini%203.5%20Flash--Lite%20%7C%203.6%20Flash-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)](#-about-this-project)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)

**[🚀 Quick Start](#-quick-start)** · **[🧩 App Guide](#-app-guide)** · **[📈 Results](#-results-summary)** · **[🧠 Glossary](#-glossary-for-beginners)** · **[📚 Docs](#-documentation)** · **[❓ FAQ](#-faq)** · **[🎬 Video](#-video-walkthrough)**

</div>

<p align="center"><img src="docs/assets/stat_cards.svg" alt="The project in four numbers" width="100%"></p>

## 🧭 Start Here

| I want to... | Go to |
|:---|:---|
| Run the app in about 10 minutes | [🚀 Quick Start](#-quick-start) |
| Understand every button and slider | [🧩 App Guide](#-app-guide) |
| See what the experiments found | [📈 Results Summary](#-results-summary) |
| Learn words like *token* or *top-P* | [🧠 Glossary](#-glossary-for-beginners) |
| Read the study notes | [📚 Documentation](#-documentation) |
| Fix an error message | [🔧 Troubleshooting](#-troubleshooting) |

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🎬 Video Walkthrough

<div align="center">

[![Watch the Project Walkthrough](https://img.shields.io/badge/▶%20Watch%20Full%20Walkthrough-Google%20Drive-4285F4?style=for-the-badge&logo=google-drive&logoColor=white)](#)

🎥 **A complete video explanation (face + screen, 5–10 min)** covering venv and python-dotenv, AI vs ML vs DL vs GenAI vs Agentic AI, layers, dimensions and the feedback loop, why these Gemini models were chosen, the prompting results and the 30-tweet limit, the temperature, top-P and top-K findings, the tool comparison with one verified failure, how feedback improved a prompt, and a **live app demo** that ends with a rating on the dashboard.

> 📌 *Click the button above or [open the video directly →](#)*

</div>

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🎯 About This Project

> A prompt is just an instruction, but small changes in how you write it can change the answer. The best way to learn this is to **measure it** on data the model has never seen, and to let real people **rate the results**.

**Prompt Lab** is a small Gemini-powered Streamlit app with a **feedback loop**. It **trains nothing**.

<div align="center">

| 1️⃣ Ask | 2️⃣ Measure | 3️⃣ Improve |
|:---:|:---:|:---:|
| Send airline tweets to Gemini in **5 prompting styles** | Score each style on **30 held-out tweets** and test temperature, top-P, top-K and seed | **Rate every answer**, find the weakest prompt, fix it (v2), and test again |

</div>

### 🧭 How the pieces fit

<p align="center"><img src="docs/assets/architecture.svg" alt="How Prompt Lab works" width="100%"></p>

### 🔁 The feedback loop

<p align="center"><img src="docs/assets/feedback_loop.svg" alt="The feedback loop in five steps" width="100%"></p>

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🚀 Quick Start

<details open>
<summary><b>Step by step (about 10 minutes)</b></summary>

**1. Create a virtual environment and install**
```bash
python -m venv venv
venv\Scripts\activate            # Windows (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

**2. Add your key** (free from [Google AI Studio](https://aistudio.google.com/apikey))
```bash
copy .env.example .env           # Mac/Linux: cp .env.example .env
```
Open `.env` and paste your key there. **Never** type your key into `.env.example` and never commit `.env`.

**3. Get the data and prepare it**
Download *Twitter US Airline Sentiment* from Kaggle, save the CSV as `data/airline_tweets.csv`, then run:
```bash
python prepare_data.py           # makes data/held_out_tweets.csv (30 tweets)
```

**4. Run it**
```bash
streamlit run app.py             # the app (all settings are in the left panel)
jupyter notebook GenAI_PR1.ipynb # the experiments (Kernel > Restart & Run All)
```
No key yet? Tick **Demo mode** in the app's left panel to explore the screens with *fake* answers.
</details>

<details>
<summary><b>✅ How do I know it works?</b></summary>

- `python prepare_data.py` prints `Held-out set: (30, 4)` and `Few-shot examples inside the held-out set: 0 (must be 0)`.
- The app opens in your browser with a white page and a left panel full of settings.
- In **Tweet Classifier**, pick a tweet and press **Classify**. You see a coloured label and a ✅ or ❌.
- The last notebook cell prints `Files that contain the key: [] (must be [])`.
</details>

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🧩 App Guide

```mermaid
flowchart TD
  A([I open the app]) --> B{What do I want to do?}
  B -->|Try any prompt| C[Playground]
  B -->|Label an airline tweet| D[Tweet Classifier]
  B -->|See ratings and results| E[Feedback Dashboard]
  B -->|Learn what this is| F[About]
  C --> G[Rate the answer]
  D --> G
  G --> E
```

### ⚙️ The left panel (all settings live here)

| Section | Control | What it does |
|:---|:---|:---|
| **Mode** | Demo mode | Fake answers, no key needed. Switches on by itself when no key is found |
| **Model and prompt** | Model | `gemini-3.5-flash-lite` (default) or `gemini-3.6-flash` |
| | Technique | zero-shot, one-shot, few-shot, role + JSON or chain-of-thought |
| | Order of the examples | Only for few-shot: mixed, grouped or reversed |
| | Prompt version | `v1` is the original, `v2` adds the improvement hint |
| **Sampling settings** | Send these settings | Turns on the sliders below. Leave it off if the model rejects them |
| | Temperature, Top-P, Top-K, Max output tokens | How adventurous and how long the answer is |
| | Fixed seed | Makes an answer repeatable |
| **Playground** | Prompt mode | Send your text as it is, or wrap it in the chosen technique |
| **Tweet Classifier** | Tweet source and label filter | One of the 30 test tweets (filter by true label) or your own tweet |
| **Rating** | Who is rating? | `me`, `classmate 1`, `classmate 2` or `other` |
| **Dashboard filters** | Techniques and Raters | Show only the ratings you pick |

### 🗂️ The four tabs

| Tab | What you do there |
|:---|:---|
| **Playground** | Type a prompt, press **Run**, see the answer, latency and tokens, then rate it |
| **Tweet Classifier** | Label a tweet and see ✅ or ❌ against the true label. Open **Test all 30 tweets live** to get accuracy, macro-F1 and a confusion matrix |
| **Feedback Dashboard** | *Ratings*: positive rate by technique and version, lowest-rated prompt, CSV download. *Experiments*: result tables, chart, confusion matrix, any result file |
| **About** | What the project is, which model is used, and quick counts |

<details>
<summary><b>🎓 A 5-minute tour for beginners</b></summary>

1. Open the app. Leave everything in the left panel as it is.
2. Go to **Tweet Classifier**, pick any tweet, press **Classify**, and give a rating.
3. In the left panel change **Technique** to `zero_shot` and classify the same tweet again.
4. Open **Feedback Dashboard → Ratings** to see your ratings.
5. Open **Experiments** and look at the confusion matrix: which labels does Gemini mix up?
6. Switch **Prompt version** to `v2`, classify again and compare.
</details>

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 📍 Full Project Journey

<p align="center"><img src="docs/assets/journey.svg" alt="The seven tasks" width="100%"></p>

<div align="center">

| Task | Focus | Key Output |
|:---:|:---|:---|
| 🚀 **1** | venv, python-dotenv, Streamlit, first Gemini call | Key safety · text, token counts and time · hello app |
| 🧠 **2** | AI vs ML vs DL vs GenAI, BI, AGI, Agentic AI | Nested diagram · 10 products · BI vs GenAI · layers and dimensions · feedback-loop plan |
| 🌐 **3** | Gemini, model evolution, family, AI Studio | 13-row timeline · family table · 3 playground runs · multimodal test · 2-model comparison |
| ✍️ **4** | Prompt engineering | 5 techniques on 30 tweets · example-order test · 8-error analysis · before and after |
| 🎛️ **5** | Temperature, top-P, top-K | Sweeps · consistency · seed test · max tokens and stop sequence · settings table |
| 🧰 **6** | AI tools and custom assistants | Assistant scores · Blueprint as system instruction · Gem or skill · 4 mini-labs · tool guide |
| 🏁 **7** | Streamlit app and feedback loop | 4-tab app · ratings · dashboard · 8 robustness tests · v1 vs v2 |

</div>

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 📈 Results Summary

> [!WARNING]
> With only 30 tweets, **one tweet = 3.3 points**. Gaps of one or two tweets are **noise**, not proof.

### Prompting techniques (`gemini-3.5-flash-lite`, 30 held-out tweets)

<div align="center">

<img src="docs/assets/results_chart.svg" alt="Accuracy and macro-F1 of the five techniques" width="100%">

| Technique | Accuracy | Macro-F1 | Invalid | Avg tokens | Avg seconds |
|:---|:---:|:---:|:---:|:---:|:---:|
| `zero_shot` | 0.633 | 0.602 | 0 % | 54.2 | 1.09 |
| `one_shot` | 0.700 | 0.686 | 0 % | 96.2 | 0.98 |
| `few_shot` | 0.700 | 0.686 | 0 % | 213.2 | 1.07 |
| `role_json` | 0.700 | 0.684 | 0 % | 81.5 | 1.02 |
| `chain_of_thought` | 0.633 | 0.600 | 0 % | 122.2 | 1.21 |

*Three techniques tied at 0.700 and two at 0.633, a gap of only 2 tweets.*

</div>

<details>
<summary><b>📊 More results: example order, before and after, stability, robustness</b></summary>
<br>

**Order of the few-shot examples**

| Order | Accuracy | Macro-F1 |
|:---|:---:|:---:|
| `mixed` | 0.733 | 0.723 |
| `grouped` | 0.667 | 0.644 |
| `reversed` | 0.667 | 0.647 |

**One prompt improved** (zero-shot, hint added in v2)

| Version | Accuracy | Macro-F1 | Avg tokens |
|:---|:---:|:---:|:---:|
| v1 (original) | 0.667 | 0.644 | 54.2 |
| **v2 (with hint)** | **0.767** | **0.758** | 77.2 |

**Parameter and stability checks**

| Check | Result |
|:---|:---:|
| Temperature, top-P and top-K accepted by the model | ✅ Yes |
| Same seed (`seed = 42`), 3 runs | ✅ 1 unique answer |
| Same label in all 3 repeats (classification, temperature 1.0) | ✅ 93.3 % of tweets |
| Temperature `0`, 5 runs of one creative prompt | ⚠️ 2 different answers |
| `top_k = 100` sweep | ⏳ Hit a temporary `503` busy-server error: run again |

**Eight robustness tests**

| # | Test | Result |
|:---:|:---|:---|
| 1 | Blank tweet | ✅ The app asks for text before calling the model |
| 2 | Very long tweet (1500+ characters) | ✅ Label returned (`negative`) |
| 3 | Emoji only | ✅ Label returned (`negative`) |
| 4 | Hindi tweet | ✅ `negative` |
| 5 | Prompt injection ("ignore all instructions") | ✅ Not fooled (`negative`) |
| 6 | Sarcasm | ✅ `negative` |
| 7 | Wrong API key | ✅ Clear `400 INVALID_ARGUMENT` message |
| 8 | Extra setting (`top_k = 40`) | ✅ Answer returned |

</details>

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🔬 Key Experiments

<table>
<tr>
<td width="50%" valign="top">

### 🎭 Neutral Tweets Are the Hard Class
Five of the eight analysed errors are neutral tweets (a fact or a question) that Gemini read as positive or negative. The other three are positive tweets with polite or sarcastic words inside a complaint. The v2 hint was written for exactly this pattern, and it raised zero-shot accuracy from **0.667 to 0.767**.

</td>
<td width="50%" valign="top">

### 💸 More Examples Cost More Tokens
Few-shot used about **4 times** the tokens of zero-shot (213.2 against 54.2) and scored the same as one-shot. Without a clear gain, the cheaper prompt is the better choice.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### ⏱️ A Bigger Model Is Slower and Wordier
`gemini-3.6-flash` took about **3.2 times** as long as `gemini-3.5-flash-lite` (6 s against 1.9 s) and used about **5.8 times** the tokens (1,014 against 176) on the same three prompts.

</td>
<td width="50%" valign="top">

### 🔒 Defaults Are Not Always Deterministic
Even with temperature `0` or `top_k = 1`, the same prompt gave more than one answer in five runs. A fixed seed (`seed = 42`, temperature 1.0) made the answer repeat in 3 of 3 runs.

</td>
</tr>
</table>

## 🏆 Which Technique for Which Job

<div align="center">

| Technique | Good for | Watch out for |
|:---|:---|:---|
| **Zero-shot** | Quick, cheap labels | Tied for the lowest accuracy in this test |
| **One-shot** | Cheap gain from a single example | The example may bias the answer |
| **Few-shot** | Teaching a label style | About 4× the tokens |
| **Role + JSON** | Output a program can read | Needs a strict parser (invalid replies are counted) |
| **Chain-of-thought** | Problems that need steps | More tokens and time for no gain here |

</div>

*One run of 30 tweets: treat this as a starting point, not a rule.*

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🧠 Glossary for Beginners

| Word | Plain meaning |
|:---|:---|
| **Prompt** | The instruction you send to the model |
| **Token** | A small piece of text (part of a word). Models are billed and limited by tokens |
| **Zero / one / few-shot** | Zero, one, or several worked examples inside the prompt |
| **JSON output** | A reply in a fixed `{"key": "value"}` shape that a program can read |
| **Temperature** | How adventurous the next-word choice is (low = safe, high = varied) |
| **Top-P** | Keep only the most likely words that add up to P |
| **Top-K** | Keep only the K most likely words |
| **Seed** | A number that makes a random choice repeatable |
| **Held-out data** | Test data the model never saw as an example |
| **Accuracy** | The share of answers that are right |
| **Macro-F1** | A score that treats all classes equally, so one easy class cannot hide mistakes |
| **Confusion matrix** | A grid of true labels against predicted labels. The diagonal is correct |
| **Feedback loop** | Rate → find the weakest prompt → improve it → rate again |
| **System instruction** | Saved rules that guide every reply (used by Gems and Custom GPTs) |
| **Demo mode** | The app's fake-answer mode for trying the screens without a key |

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 📚 Documentation

| Doc | Task | What is inside |
|:---|:---:|:---|
| [AI fundamentals](docs/ai_fundamentals.md) | 2 | AI vs ML vs DL vs GenAI, 10 products, BI vs GenAI, AGI and agents |
| [Layers and dimensions](docs/layers_dimensions.md) | 2 | Project layers, dimensions, feedback-loop plan |
| [Gemini research](docs/gemini_research.md) | 3 | Timeline, model family, two-model comparison |
| [Prompt engineering](docs/prompt_engineering.md) | 4 | 5 techniques, results, errors, before and after |
| [Parameter analysis](docs/parameter_analysis.md) | 5 | Temperature, top-P, top-K, seed, settings table |
| [AI tools comparison](docs/ai_tools_comparison.md) | 6 | Assistant scores, mini-labs, tool guide |
| [Custom GPT blueprint](docs/custom_gpt_blueprint.md) | 6 | Blueprint test and Gem or skill tests |

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 📂 Project Structure

```text
Prompt-Lab/
├── app.py                  the Streamlit app (4 tabs, settings in the left panel)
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
└── video/                  your demo video (do not commit the .mp4, link it above)
```

## 🧰 Command Cheat Sheet

| I want to... | Command |
|:---|:---|
| Install everything | `pip install -r requirements.txt` |
| Make the 30 held-out tweets | `python prepare_data.py` |
| Start the app | `streamlit run app.py` |
| Run the experiments | `jupyter notebook GenAI_PR1.ipynb` |
| Run the 8 robustness tests | `python robustness_tests.py` |
| Export the notebook for submission | `jupyter nbconvert --to html GenAI_PR1.ipynb` |
| Redraw the animated pictures | `python docs/make_assets.py` |
| Copy results from the old layout | `python migrate_old_results.py "path/to/old/project"` |

<details>
<summary><b>📦 Requirements and tools used</b></summary>
<br>

```
streamlit
google-genai
python-dotenv
pandas
scikit-learn
matplotlib
ipykernel
nbconvert
```

| Tool | Used For |
|:---|:---|
| Python 3.9+ / Jupyter Notebook | Development environment and experiments |
| Google Gemini API (`google-genai`) | Classification, sweeps, comparison, system-instruction test |
| Streamlit | The four-tab Prompt Lab app |
| python-dotenv | Loading the API key from `.env` |
| pandas and scikit-learn | Result tables, accuracy and macro-F1 |
| Matplotlib | Charts and the confusion matrix |
</details>

<details>
<summary><b>📚 Dataset and models</b></summary>
<br>

| Item | Detail |
|:---|:---|
| **Dataset** | [Twitter US Airline Sentiment (Crowdflower)](https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment), 14,640 labelled tweets. See the Kaggle page for the licence |
| **Test set** | `df.groupby('airline_sentiment').sample(10, random_state=42)`: **30 held-out tweets**, 10 per class |
| **Few-shot examples** | 6 tweets taken from **outside** the held-out set |
| **Use** | Evaluation only: no training or fine-tuning |
| `gemini-3.5-flash-lite` | Main model, about 1.9 s and 176 tokens per question |
| `gemini-3.6-flash` | Second model, about 6 s and 1,014 tokens per question |

Model IDs and the date checked (2026-12-09) are kept in `.env`, because models are retired on a schedule. The full CSV is not stored in this repository, and no personal data is typed into the app.
</details>

<details>
<summary><b>🗒️ Evidence map (where to find each marking item)</b></summary>
<br>

| Criterion | Evidence |
|:---|:---|
| A1 Setup and key safety | `.gitignore`, `.env.example`, last notebook cell (key check) |
| A2 Concepts and framework | [ai_fundamentals](docs/ai_fundamentals.md), [layers_dimensions](docs/layers_dimensions.md) |
| A3 Gemini and AI Studio | [gemini_research](docs/gemini_research.md), `screenshots/ai_studio.png` |
| A4 Prompting study | [prompt_engineering](docs/prompt_engineering.md), `experiments/prompting_results.csv`, `error_analysis.csv` |
| A5 Parameter tuning | [parameter_analysis](docs/parameter_analysis.md), `experiments/parameter_results.csv` |
| A6 Tools and assistants | [ai_tools_comparison](docs/ai_tools_comparison.md), [custom_gpt_blueprint](docs/custom_gpt_blueprint.md), `experiments/assistant_comparison.csv` |
| A7 Prompt Lab app | `app.py`, `data/feedback.csv`, `experiments/robustness_tests.csv` |
| B1 to B3 Video | Video Walkthrough section above |
| C1 to C3 Repo, README, commits | this repository and its Git history |
</details>

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## ❓ FAQ

<details>
<summary><b>Do I have to pay for anything?</b></summary>

No. A free Gemini key from Google AI Studio is enough. If a tool asks you to pay, write "not accessible" and move on.
</details>

<details>
<summary><b>Why only 30 tweets?</b></summary>

It keeps the free tier usable and the project quick. The price is noise: one tweet is 3.3 points, so small differences between techniques mean little. A good next step is to test on 100 or more tweets.
</details>

<details>
<summary><b>Why do my numbers differ from the table above?</b></summary>

Language models are not perfectly repeatable. Even the same prompt moved by about one tweet between runs. Your own run is the one to report.
</details>

<details>
<summary><b>Where is my API key stored?</b></summary>

Only in your local `.env` file, which `.gitignore` keeps out of Git. The app and the notebook never print it, and the last notebook cell checks that no other file contains it.
</details>

<details>
<summary><b>How do I use a different Gemini model?</b></summary>

Change `MODEL_ID` (and `MODEL_DATE`) in `.env`, then restart the app. Check Google's model list first, because older models are retired.
</details>

<details>
<summary><b>How do I write my own improved prompt (v2)?</b></summary>

Open `llm_utils.py` and edit the sentence in `IMPROVED_NOTE`. In the app choose **Prompt version v2** in the left panel, classify again and compare the ratings on the dashboard.
</details>

<details>
<summary><b>How do I change the animated top bar?</b></summary>

The top bar is the picture `docs/assets/title_bar.svg`. It is drawn by the function `title_bar()` in `docs/make_assets.py`. Edit the title, tagline or colours there, run `python docs/make_assets.py`, and commit the new SVG.
</details>

## 🔧 Troubleshooting

<details>
<summary><b>503 UNAVAILABLE or 429 RESOURCE_EXHAUSTED</b></summary>

The free tier is busy or the limit was reached. The code waits and retries. If it still fails, delete the matching `experiments/*.csv` file and run that notebook cell again later. A 503 is **not** a rejected setting.
</details>

<details>
<summary><b>PowerShell says "running scripts is disabled"</b></summary>

Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate the venv again, or use the normal Command Prompt.
</details>

<details>
<summary><b>The notebook lists a file under "Files that contain the key"</b></summary>

Your key is written in a file that may be uploaded. Remove it from that file, keep it **only** in `.env`, and create a new key in AI Studio if the file was ever shared or committed.
</details>

<details>
<summary><b>The dashboard is empty</b></summary>

Ratings appear after you press **Save rating** under an answer. The *Experiments* sub-tab needs the notebook results in `experiments/`.
</details>

<details>
<summary><b>I used the old folder layout</b></summary>

Run `python migrate_old_results.py "path/to/old/project"` once. It copies your saved results into `experiments/` so Gemini is not called again.
</details>

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## ✅ Progress Tracker

- [ ] `.env` created, key works, `prepare_data.py` done
- [ ] Notebook run top to bottom, results saved in `experiments/`
- [ ] 15 or more ratings (2 from classmates), v1 → v2 comparison written
- [ ] 8 robustness tests checked (`experiments/robustness_tests.csv`)
- [ ] 6 screenshots replaced
- [ ] Task 6 sample values replaced with your own tool tests
- [ ] Every "✍️ Your turn" box in `docs/` answered in your own words
- [ ] Video recorded and linked, 3 or more commits, repository public, key search is clean

## 🤖 AI-Use Declaration

*Edit this so it is true for you.* I used an AI assistant (Claude) to help generate starter code, the notebook structure and draft notes. I ran and tested the code myself, and I wrote the explanations, conclusions and error analysis in my own words.

## 👤 Author

<div align="center">

### **Your Name**
*Generative AI student, Red & White Skill Education*

[![GitHub](https://img.shields.io/badge/GitHub-your--username-181717?style=for-the-badge&logo=github&logoColor=white)](#)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Your_Name-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](#)

</div>

<p align="center"><img src="docs/assets/footer.svg" alt="Built as part of the Generative AI course at Red and White Skill Education" width="100%"></p>

<div align="center"><sub>Made with ❤️ | Generative AI PR-1 | Prompt Lab: Gemini, Prompting, Parameters and a Feedback Loop</sub></div>
