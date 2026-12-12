<p align="center"><a href="../README.md"><img src="assets/banner.svg" alt="Prompt Lab" width="620"></a></p>

# Gemini research

`Doc 3 of 7` · `Task 3` · [🏠 README](../README.md)

> [!NOTE]
> **In one minute:** Gemini is Google's family of AI models. New models arrive every few months and old ones are switched off, so always **check the date** before you pick a model.

## 1. Timeline

Rows marked **yes** were checked on Google's own pages on 2026-12-09. For rows marked **check**, open the Google announcement and paste the exact link before you submit.

| Date | What happened | Source | Verified |
|---|---|---|---|
| Dec 2023 | Gemini 1.0 announced (Ultra, Pro, Nano) | Google blog (find link) | check |
| Feb 2024 | Gemini 1.5 Pro, long context | Google blog (find link) | check |
| May 2024 | Gemini 1.5 Flash | Google I/O 2024 (find link) | check |
| Dec 2024 | Gemini 2.0 Flash (experimental) | Google blog (find link) | check |
| Jun 2025 | Gemini 2.5 Pro / Flash generally available | ai.google.dev/gemini-api/docs/deprecations and... | yes |
| Jul 2025 | Gemini 2.5 Flash-Lite | ai.google.dev/gemini-api/docs/deprecations and... | yes |
| Nov 18, 2025 | Gemini 3 Pro (preview) | ai.google.dev/gemini-api/docs/deprecations and... | yes |
| Dec 17, 2025 | Gemini 3 Flash (preview) | ai.google.dev/gemini-api/docs/deprecations and... | yes |
| Feb 19, 2026 | Gemini 3.1 Pro (preview) | ai.google.dev/gemini-api/docs/deprecations and... | yes |
| May 7, 2026 | Gemini 3.1 Flash-Lite generally available | ai.google.dev/gemini-api/docs/deprecations and... | yes |
| May 19, 2026 | Gemini 3.5 Flash generally available | ai.google.dev/gemini-api/docs/deprecations and... | yes |
| Jul 21, 2026 | Gemini 3.6 Flash and 3.5 Flash-Lite | ai.google.dev/gemini-api/docs/deprecations and... | yes |
| Aug 2026 | Gemini 3.7 Flash generally available | ai.google.dev/gemini-api/docs/deprecations and... | yes |

## 2. Model family (checked 2026-12-09)

| Model ID | Released | Best for | Date checked | Note |
|---|---|---|---|---|
| gemini-3.7-flash | Aug 2026 | Newest Flash, strongest of the fast models | 2026-12-09 |  |
| gemini-3.6-flash | Jul 21, 2026 | Fast, lower cost than 3.5 Flash | 2026-12-09 | Used as 2nd model |
| gemini-3.5-flash | May 19, 2026 | General purpose, agent and coding tasks | 2026-12-09 |  |
| gemini-3.5-flash-lite | Jul 21, 2026 | Cheapest, lowest latency | 2026-12-09 | Used for the 30-tweet runs |
| gemini-3.1-flash-lite | May 7, 2026 | Earlier Lite model (shutdown listed May 2027) | 2026-12-09 |  |
| gemini-3.1-pro-preview | Feb 19, 2026 | Pro tier, preview | 2026-12-09 |  |

**My choice (from the notebook):** `gemini-3.5-flash-lite` for the 30-tweet runs, and `gemini-3.6-flash` as the second model.

> [!WARNING]
> Models are retired on a schedule. Write the exact `MODEL_ID` and the date you ran your experiments in the README.

## 3. Two models, same prompts (real run)

| model | prompt | seconds | tokens |
|---|---|---|---|
| gemini-3.5-flash-lite | Explain what a token is to a 12 year old | 1.9 | 65 |
| gemini-3.6-flash | Explain what a token is to a 12 year old | 5.01 | 815 |
| gemini-3.5-flash-lite | Write a Python function that checks if a | 2.34 | 234 |
| gemini-3.6-flash | Write a Python function that checks if a | 6.78 | 1159 |
| gemini-3.5-flash-lite | Give three tips to write a good prompt. | 1.48 | 229 |
| gemini-3.6-flash | Give three tips to write a good prompt. | 6.26 | 1068 |

**What this shows:** the bigger `gemini-3.6-flash` was about **3 times slower** and used about **8 to 10 times more tokens** on the same questions (its answers were longer). The Lite model is the better fit for 30 quick classification runs.

## 4. AI Studio evidence (add your own)

- [ ] `screenshots/ai_studio.png`: annotate the model picker, system instruction, temperature and Run button
- [ ] 3 playground runs and the **Get code** for each (use the table below)
- [ ] 1 multimodal test (put a photo in `data/sample_image.jpg` and run the notebook cell)

| Run | Prompt | Settings | What I noticed |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

## ✍️ Your turn

- [ ] Why did you choose a Flash-Lite model for this project? Use cost, speed and the task.
- [ ] What happens to your project if the model you chose is switched off next year?
- [ ] What did the multimodal test get right and wrong?

---
<p align="center">[⬅ Layers, dimensions and the feedback loop](layers_dimensions.md) &nbsp;|&nbsp; [Prompt engineering ➡](prompt_engineering.md)</p>
