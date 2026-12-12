<p align="center"><a href="../README.md"><img src="assets/banner.svg" alt="Prompt Lab" width="620"></a></p>

# Prompt engineering

`Doc 4 of 7` · `Task 4` · [🏠 README](../README.md)

> [!NOTE]
> **In one minute:** A *prompt* is the instruction you give the model. We tested **5 ways of writing the same instruction** on **30 airline tweets** the model has never seen (10 negative, 10 neutral, 10 positive).

> [!WARNING]
> **Honest caveat:** with only 30 tweets, **one tweet = 3.3 points**. A gap of 1 or 2 tweets is **noise**, not proof.

## 1. The five techniques

| # | Technique | Idea in one line |
|---|---|---|
| 1 | Zero-shot | Just ask. No examples |
| 2 | One-shot | Show **1** example first |
| 3 | Few-shot | Show **6** examples first |
| 4 | Role + JSON | Give the model a job title and ask for JSON |
| 5 | Chain-of-thought | Ask it to think in short steps, then answer |

<details>
<summary>👀 See the real prompt for each technique (sample tweet)</summary>

**Zero-shot**
```text
Classify the sentiment of this airline tweet as negative, neutral or positive. Answer with one word only.

Tweet: "@united my bag is lost again and nobody answers"
```
**Role + JSON**
```text
You are an expert customer-experience analyst for airlines. Classify the sentiment of this airline tweet as negative, neutral or positive.
Reply with JSON only, like {"sentiment": "negative"}.

Tweet: "@united my bag is lost again and nobody answers"
```
**Chain-of-thought**
```text
Classify the sentiment of this airline tweet as negative, neutral or positive. Think step by step in two short sentences, then finish with a last line that looks like 'Final answer: negative'.

Tweet: "@united my bag is lost again and nobody answers"
```
**Few-shot** (6 examples, none from the 30 test tweets)
```text
Classify the sentiment of this airline tweet as negative, neutral or positive. Answer with one word only.

Examples:
Tweet: "@SouthwestAir @fly2midway 45 minute wait for my bags. Just what I needed on a Sunday night."
Sentiment: negative

Tweet: "@USAirways but need to confirm please help"
Sentiment: neutral

Tweet: "@USAirways thank you for refunding me on my baggage ! really appreciate it"
Sentiment: positive

Tweet: "@JetBlue how do we watch the oscars though right now?! No abc on flight :( #missingtheoscars"
Sentiment: negative

Tweet: "@VirginAmerica you know I'm flying virgin for the fight #MayweatherPacquiao"
Sentiment: neutral

Tweet: "@AmericanAir thank you for the confirmation."
Sentiment: positive

Now your turn.
Tweet: "@united my bag is lost again and nobody answers"
```
</details>

## 2. Results on the 30 held-out tweets (real run, `gemini-3.5-flash-lite`)

<p align="center"><img src="assets/results_chart.svg" alt="Accuracy and macro-F1 by technique" width="100%"></p>

| technique | accuracy | macro_f1 | invalid_pct | avg_tokens | avg_seconds |
|---|---|---|---|---|---|
| zero_shot | 0.633 | 0.602 | 0.0 | 54.2 | 1.09 |
| one_shot | 0.7 | 0.686 | 0.0 | 96.2 | 0.98 |
| few_shot | 0.7 | 0.686 | 0.0 | 213.2 | 1.07 |
| role_json | 0.7 | 0.684 | 0.0 | 81.5 | 1.02 |
| chain_of_thought | 0.633 | 0.6 | 0.0 | 122.2 | 1.21 |

**How to read it:** *accuracy* is the share of tweets labelled right. *Macro-F1* gives the three classes equal weight. *Invalid %* is the share of replies we could not read as a label (0 here, so all five techniques gave clean answers).

- Three techniques tied at **0.70** and two at **0.63**. The gap is **2 tweets**, which is within noise.
- **Few-shot used about 4 times more tokens** than zero-shot for the same accuracy as one-shot, so it cost more without a clear gain.

## 3. Does the order of the examples matter?

| example_order | accuracy | macro_f1 | avg_tokens |
|---|---|---|---|
| mixed | 0.733 | 0.723 | 213.2 |
| grouped | 0.667 | 0.644 | 213.2 |
| reversed | 0.667 | 0.647 | 213.2 |

Mixed order scored 0.733 and the other two 0.667. That is a 2-tweet gap, so treat it as a hint to test again, not a rule.

## 4. Error analysis: 8 wrong answers

| text | true | pred |
|---|---|---|
| JetBlue reading the NYTimes. “@JetBlue: Our fl... | neutral | positive |
| @SouthwestAir flt 3260 out of mht. Have fun wi... | neutral | positive |
| @united 4 open seats in 1st class on UA 2065. ... | neutral | negative |
| @JetBlue going to San Juan! | neutral | positive |
| @JetBlue my mom always said to never settle. I... | neutral | positive |
| @JetBlue you don't remember our date Monday ni... | positive | negative |
| @AmericanAir thanks for forcing me to check -i... | positive | negative |
| @SouthwestAir thanks do yall expect to be oper... | positive | neutral |

**Pattern:** **5 of the 8** are *neutral* tweets that the model read as positive or negative. Neutral tweets often state a fact or ask something, but the model "finds" a feeling anyway. The other 3 are *positive* tweets with sarcasm or polite words in a complaint ("thanks for forcing me to check in...").

## 5. One prompt improved: before and after

Hint added in v2 (`IMPROVED_NOTE` in `llm_utils.py`): *"Hint: a tweet that only asks a question or states a fact, without a clear feeling, is neutral."*

| technique | version | accuracy | macro_f1 | avg_tokens |
|---|---|---|---|---|
| zero_shot | v1 | 0.667 | 0.644 | 54.2 |
| zero_shot | v2 | 0.767 | 0.758 | 77.2 |

v2 got **3 more tweets right** (+10 points). The same v1 prompt scored 0.633 in an earlier run and 0.667 here, so run-to-run noise is about **1 tweet**. The gain is bigger than the noise, but 30 tweets is still too few to be sure. A good next step: test on 100+ tweets.

## ✍️ Your turn (conclusions must be yours)

- [ ] Which technique would you use and why? Think about accuracy, tokens and time together.
- [ ] Is a 0.70 vs 0.63 gap real? How many more tweets would you need to be sure?
- [ ] Fill the `why_wrong` column in `experiments/error_analysis.csv` for all 8 errors.
- [ ] Why does the model struggle with neutral tweets? Write one idea and one test to check it.

---
<p align="center">[⬅ Gemini research](gemini_research.md) &nbsp;|&nbsp; [Parameter analysis ➡](parameter_analysis.md)</p>
