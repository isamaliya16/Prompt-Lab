<p align="center"><a href="../README.md"><img src="assets/banner.svg" alt="Prompt Lab" width="620"></a></p>

# AI tools comparison

`Doc 6 of 7` · `Task 6` · [🏠 README](../README.md)

> [!NOTE]
> **In one minute:** different AI tools are good at different jobs. Test the **same 4 prompts** in each assistant, score them 1 to 5, and **always check at least one answer yourself**. If a tool is not accessible or costs money, write `not accessible`. Do not pay.

> [!IMPORTANT]
> The scores below are **empty on purpose**: they must come from **your own** tests. Fill them in `experiments/assistant_comparison.csv` (the notebook, Task 6, saves it) and copy the numbers here.

## 1. Score 3+ assistants on 4 prompts (1 = poor, 5 = great)

| Prompt | ChatGPT | Gemini | Claude |
|---|---|---|---|
| 1 Summarise a paragraph | | | |
| 2 Write a Python function | | | |
| 3 Explain a concept to a 10-year-old | | | |
| 4 A question with a trap (check the facts) | | | |
| **Average** | | | |

## 2. Four mini-labs

| Tool | What to do | One output I verified and how |
|---|---|---|
| **NotebookLM** | Upload the PR PDF, ask 3 questions | |
| **Copilot** | Ask for 3 unit tests (see below) | |
| **Quadratic AI** | Analyse `data/held_out_tweets.csv` | |
| **Text2SQL.ai** | 5 questions to 5 SQL queries (see below) | |

### Copilot mini-lab: the function to test

```python
import re

def clean_tweet(text):
    """Remove @mentions and links, make lowercase."""
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"http\S+", "", text)
    return " ".join(text.lower().split())
```

Three example tests (already pass): `"@united Hello"` gives `"hello"`, `"Look http://t.co/abc now"` gives `"look now"`, `"GREAT   Flight"` gives `"great flight"`. Ask Copilot for its own 3 tests, run them, and write down if any were wrong.

### Text2SQL.ai mini-lab: reference answers (checked by running them)

The notebook loads `data/airline_tweets.csv` into SQLite. Paste the SQL that Text2SQL.ai writes, run it, and compare with these **verified** results:

| # | Question | Verified answer |
|---|---|---|
| 1 | How many tweets does each airline have? | United 3822, US Airways 2913, American 2759, Southwest 2420, Delta 2222, Virgin America 504 |
| 2 | Which airline has the highest share of negative tweets? | US Airways (77.7 %) |
| 3 | Top 5 negative reasons? | Customer Service Issue 2910, Late Flight 1665, Can't Tell 1190, Cancelled Flight 847, Lost Luggage 724 |
| 4 | Average retweets of positive tweets per airline? | American 0.045, Delta 0.121, Southwest 0.1, US Airways 0.037, United 0.014, Virgin America 0.059 |
| 5 | Neutral Delta tweets that mention "bag"? | 16 |

## 3. Tool-selection guide (draft, edit with your own experience)

| Task | Best tool | Why |
|---|---|---|
| Quick general question | ChatGPT, Gemini or Claude | Fast, good all-round answers |
| Work with my own PDFs and notes | NotebookLM | Answers come from my uploaded sources |
| Write or fix code in the editor | Copilot | Sees my files and suggests code |
| Analyse a spreadsheet by chatting | Quadratic AI | Works inside the sheet |
| Turn a question into SQL | Text2SQL.ai | Writes queries (always verify them) |
| Test an API and tune settings | Google AI Studio | Sliders, system instruction, Get code |
| Repeatable helper with fixed rules | Gem, skill or Custom GPT | Saved instructions |
| Latest news and sources | Assistant with web search | Can cite pages (check them) |

## 4. One verified failure (required)

> *Which tool gave a wrong or made-up answer? What was it, how did you notice, how did you check?*

## ✍️ Your turn

- [ ] Fill the score table with your own scores and add the average row.
- [ ] Write the "verified" column for all 4 mini-labs.
- [ ] Describe one verified failure in 4 to 5 lines.

---
<p align="center">[⬅ Parameter analysis](parameter_analysis.md) &nbsp;|&nbsp; [Custom GPT blueprint and Gem ➡](custom_gpt_blueprint.md)</p>
