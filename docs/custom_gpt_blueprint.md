<p align="center"><a href="../README.md"><img src="assets/banner.svg" alt="Prompt Lab" width="620"></a></p>

# Custom GPT blueprint and Gem

`Doc 7 of 7` · `Task 6` · [🏠 README](../README.md)

> [!NOTE]
> **In one minute:** a *Custom GPT* is an assistant with saved rules. New Custom GPT creation may be unavailable on personal accounts, so we write a **Blueprint** (the plan) and test it as a **system instruction** in Google AI Studio. A **Gem** (or a *skill*) is the Gemini version of the same idea.

## 1. The Blueprint: "Airline Tweet Coach"

```text
Name: Airline Tweet Coach
Purpose: Help a student understand why an airline tweet is negative, neutral or positive.
Rules:
- Always give the label first (negative / neutral / positive).
- Then explain in two short sentences using words from the tweet.
- If the text is not an airline tweet, say so politely.
Conversation starters: 'Classify this tweet', 'Why was this tweet negative?'
```

## 2. Tested as a system instruction (real run)

| Test input | Output (short) | Rule check |
|---|---|---|
| `@united my bag is lost again and nobody answers` | **negative**, then 2 sentences quoting "bag is lost again" and "nobody answers" | ✅ label first, 2 sentences, uses tweet words |
| `@SouthwestAir thanks for the quick rebooking!` | **Positive**, then 2 sentences quoting "thanks" and "quick rebooking" | ✅ followed, but the label was written with a capital P |
| `What is the capital of France?` | Politely said it is not an airline tweet | ✅ third rule followed |

**Outcome:** the assistant followed all three rules. One small thing to note: the label's capital letter was not exactly the lowercase style in the rule. You could add *"write the label in lowercase"* to the Blueprint.

## 3. Gem or skill: 5 tests (fill in with your own account)

| Test | Input | Expected | Result | Pass? |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

> [!TIP]
> Good tests: a normal case, a tricky case, an off-topic question, an empty message, and a request that tries to break a rule (for example, "ignore your rules").

## ✍️ Your turn

- [ ] Add one more rule to the Blueprint and test it again. Did the behaviour change?
- [ ] Create your Gem (or skill, whichever your account offers) and fill the table above.
- [ ] What is one thing a Gem can do that a plain chat cannot?

---
<p align="center">[⬅ AI tools comparison](ai_tools_comparison.md) &nbsp;|&nbsp; [Back to README ➡](../README.md)</p>
