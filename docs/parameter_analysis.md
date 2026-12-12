<p align="center"><a href="../README.md"><img src="assets/banner.svg" alt="Prompt Lab" width="620"></a></p>

# Parameter analysis

`Doc 5 of 7` · `Task 5` · [🏠 README](../README.md)

> [!NOTE]
> **In one minute:** these three settings change how *adventurous* the model is when it picks the next word. Think of a bag of word-cards: **temperature** controls how much it dares to pick unlikely cards, **top-P** keeps only the most likely cards that add up to P, and **top-K** keeps only the K most likely cards.

## 1. What each setting does

| Setting | Low value | High value | Simple picture |
|---|---|---|---|
| Temperature | Safe, repeats itself | Surprising, varied | A thermostat for creativity |
| Top-P (0 to 1) | Few word choices | Many word choices | Keep the top P% of likely words |
| Top-K | Very few choices | Many choices | Keep only the K best words |

## 2. The sweeps (real run)

Prompt: *"Write one short, creative tagline for a new airline."* Each value was run **5 times**. *Unique outputs* counts different taglines (1 = always the same, 5 = always different). *Jaccard* is word overlap between taglines (1 = identical, 0 = nothing shared).

| parameter | value | runs_ok | unique_outputs | avg_jaccard | note |
|---|---|---|---|---|---|
| temperature | 0 | 5 | 2 | 0.733 |  |
| temperature | 0.5 | 5 | 3 | 0.442 |  |
| temperature | 1 | 5 | 3 | 0.440 |  |
| temperature | 1.5 | 5 | 3 | 0.370 |  |
| temperature | 2 | 5 | 2 | 0.673 |  |
| top_p | 0.1 | 5 | 2 | 0.600 |  |
| top_p | 0.5 | 5 | 3 | 0.576 |  |
| top_p | 0.9 | 5 | 2 | 0.600 |  |
| top_p | 0.95 | 5 | 4 | 0.242 |  |
| top_p | 1 | 5 | 5 | 0.251 |  |
| top_k | 1 | 5 | 2 | 0.733 |  |
| top_k | 10 | 5 | 4 | 0.439 |  |
| top_k | 40 | 5 | 3 | 0.473 |  |
| top_k | 100 | 3 | 3 | 0.232 | busy-server error (503): only 3 of 5 runs finished, run again |

> [!WARNING]
> **The `top_k = 100` row is incomplete.** Google's server answered `503 UNAVAILABLE` (too busy), which is a **temporary** error and **not** a rejected setting. Delete `experiments/sweep_top_k.csv` and run that notebook cell again. In fact, the model **accepted** temperature, top-P and top-K.

**What we can say:**
- Temperature `0` still gave **2** different taglines in 5 runs, so even `0` is **not** perfectly repeatable.
- The pattern is **not a straight line**: temperature `2.0` gave *less* variety than `1.5`. With only 5 runs per value, noise is large.
- Top-P `0.95` and `1.0` gave the most variety (4 and 5 unique taglines).

## 3. Other tests

| Test | Result | What it means |
|---|---|---|
| Consistency (classification, 3 repeats, temperature 1.0) | **93.3 %** of tweets got the same label every time | Classification is fairly stable even at temperature 1.0 |
| Seed test (`seed=42`, 3 runs) | **1 unique output** out of 3 | A fixed seed made the answer repeatable |
| `max_tokens = 30` | Reply stopped after **26 tokens**, mid-sentence | A low limit cuts answers short |
| `stop = ["."]` | Reply ended at the **first full stop** | A stop sequence cuts the text where you choose |

## 4. Settings table for 5 use cases (draft, edit with your findings)

| Use case | Temperature | Top-P | Top-K | Why |
|---|---|---|---|---|
| Sentiment classification | 0 | 1.0 | 1 | Same answer every time |
| Writing code | 0.2 | 0.95 | 40 | Correct, little variation |
| Summarising a document | 0.3 | 0.9 | 40 | Stay faithful to the source |
| Creative taglines | 1.0 | 0.95 | 64 | Many different ideas |
| Brainstorming names | 1.5 | 1.0 | 100 | Very wide range of ideas |

## ✍️ Your turn

- [ ] Re-run `top_k = 100` and update the table.
- [ ] Why can temperature `0` still give different answers? Give one idea.
- [ ] Which setting would you change first to make an answer *more* repeatable?
- [ ] If your model had **rejected** a setting, where would you copy the error message?

---
<p align="center">[⬅ Prompt engineering](prompt_engineering.md) &nbsp;|&nbsp; [AI tools comparison ➡](ai_tools_comparison.md)</p>
