<p align="center"><a href="../README.md"><img src="assets/banner.svg" alt="Prompt Lab" width="620"></a></p>

# Layers, dimensions and the feedback loop

`Doc 2 of 7` · `Task 2` · [🏠 README](../README.md)

> [!IMPORTANT]
> **TODO:** the PR asks you to use the **exact class names** from your course slides. I do not have your slides, so the "Course class name" column is empty. Fill it in before you submit.

## 1. Layers of this project

```mermaid
flowchart TB
  U[User] --> A[App layer: Streamlit app.py]
  A --> P[Prompt layer: 5 techniques in llm_utils.py]
  P --> M[Model layer: Gemini, MODEL_ID]
  M --> L[Label layer: parse the reply]
  L --> D[Data layer: data/ and experiments/]
  D --> F[Feedback layer: ratings, dashboard]
  F -. better prompt .-> P
```

| Layer | What it does here | Files | Course class name |
|---|---|---|---|
| App | Screens, buttons, sliders | `app.py` | *paste exact name* |
| Prompt | Builds the 5 prompt styles | `llm_utils.py` | *paste exact name* |
| Model | Gemini answers the prompt | `.env` (key, MODEL_ID) | *paste exact name* |
| Label | Turns the reply into a label | `llm_utils.py` | *paste exact name* |
| Data | Tweets, ratings, results | `data/`, `experiments/` | *paste exact name* |
| Feedback | Ratings improve the prompt | `data/feedback.csv`, dashboard | *paste exact name* |

## 2. Dimensions of this project (draft)

| Dimension | In Prompt Lab | Course class name |
|---|---|---|
| Input type | Text (airline tweets) | *paste exact name* |
| Output type | A label and short text | *paste exact name* |
| Autonomy | Low: a human rates and decides | *paste exact name* |
| Data | 14,640 tweets, 30 held out | *paste exact name* |
| How we measure | Accuracy, macro-F1, human ratings | *paste exact name* |

## 3. The feedback loop

<p align="center"><img src="assets/feedback_loop.svg" alt="Feedback loop with five steps" width="100%"></p>

1. People rate each answer from **1 to 5** in the app. Ratings go to `data/feedback.csv`.
2. The **Feedback Dashboard** shows the positive rate (4 or 5 stars) per technique.
3. You find the **lowest rated** technique and read its comments.
4. You improve the prompt (**v2**): edit `IMPROVED_NOTE` in `llm_utils.py`.
5. People rate **v2**. You compare the positive rate of v1 and v2.

> [!TIP]
> In this project the v2 hint ("a tweet that only asks a question or states a fact is neutral") moved zero-shot accuracy from **0.667 to 0.767** on the 30 tweets. That is 3 more tweets right, which is promising but still small. See [prompt engineering](prompt_engineering.md).

## ✍️ Your turn

- [ ] Fill the *Course class name* columns with the exact names from your slides.
- [ ] Redraw the course roadmap with those names and mark where Prompt Lab fits.
- [ ] Write half a page on your own feedback loop: who rated, what was lowest, what you changed, what happened.

---
<p align="center">[⬅ AI fundamentals](ai_fundamentals.md) &nbsp;|&nbsp; [Gemini research ➡](gemini_research.md)</p>
