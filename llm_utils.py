"""llm_utils.py - small helper functions used by the notebook AND the app.

Everything is plain functions with comments, so it is easy to read.
Sections:
  1. Settings (key, model names)
  2. Talking to Gemini (ask_gemini, count_tokens)
  3. Demo mode (fake answers so you can test without a key)
  4. Prompts for the 5 techniques
  5. Running + scoring the tweet classifier
  6. Parameter experiments (diversity, Jaccard)
  7. Feedback file (data/feedback.csv)
"""
import os
import re
import json
import time
import random
import zlib
from datetime import datetime

import pandas as pd
from dotenv import load_dotenv
from sklearn.metrics import accuracy_score, f1_score

# ---------------------------------------------------------------
# 1. Settings
# ---------------------------------------------------------------
load_dotenv()  # reads the .env file (the key is NEVER printed anywhere)

MODEL_ID = os.getenv("MODEL_ID", "gemini-3.5-flash-lite")
SECOND_MODEL_ID = os.getenv("SECOND_MODEL_ID", "gemini-3.6-flash")
MODEL_DATE = os.getenv("MODEL_DATE", "not set")

LABELS = ["negative", "neutral", "positive"]
TECHNIQUES = ["zero_shot", "one_shot", "few_shot", "role_json", "chain_of_thought"]

AIRLINE_FILE = "data/airline_tweets.csv"      # the full Kaggle file
TEST_FILE = "data/held_out_tweets.csv"        # the 30 held-out tweets
FEEDBACK_FILE = "data/feedback.csv"           # ratings from the app
EXPERIMENTS_FOLDER = "experiments"            # all result files


def is_demo():
    """True when DEMO_MODE=1. Demo answers are FAKE sample data."""
    return os.getenv("DEMO_MODE") == "1"


def result_path(name):
    """Where to save a results file (inside experiments/). Demo files get a
    DEMO_ prefix so they can never be mixed up with your real results."""
    os.makedirs(EXPERIMENTS_FOLDER, exist_ok=True)
    prefix = "DEMO_" if is_demo() else ""
    return os.path.join(EXPERIMENTS_FOLDER, prefix + name)


def load_experiment(name):
    """Read a saved results file from experiments/. Returns None if missing."""
    path = result_path(name)
    if not os.path.exists(path):
        return None
    return pd.read_csv(path, keep_default_na=False)


def key_is_set():
    return bool(os.getenv("GEMINI_API_KEY"))


# ---------------------------------------------------------------
# 2. Talking to Gemini
# ---------------------------------------------------------------
def get_client():
    """Make the Gemini client. Raises a clear error if the key is missing."""
    from google import genai  # imported here so demo mode works without it

    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise ValueError("GEMINI_API_KEY is missing. Put it in your .env file.")
    return genai.Client(api_key=key)


def count_tokens(text, model_id=None):
    """Ask Gemini how many tokens a text has."""
    client = get_client()
    reply = client.models.count_tokens(model=model_id or MODEL_ID, contents=text)
    return reply.total_tokens


def ask_gemini(prompt, model_id=None, temperature=None, top_p=None, top_k=None,
               max_tokens=None, stop=None, seed=None, system=None):
    """Send one prompt to Gemini. ALWAYS returns a dictionary:
        text, input_tokens, output_tokens, total_tokens, seconds, error
    If something goes wrong, 'error' holds the message (so the app never
    crashes and you can copy the message for Task 5)."""
    model_id = model_id or MODEL_ID

    if is_demo():
        return _demo_answer(prompt, model_id, temperature, top_p, top_k, seed)

    from google.genai import types

    client = get_client()  # missing key -> clear ValueError

    # Only send the settings you actually chose
    settings = {}
    if temperature is not None:
        settings["temperature"] = temperature
    if top_p is not None:
        settings["top_p"] = top_p
    if top_k is not None:
        settings["top_k"] = top_k
    if max_tokens is not None:
        settings["max_output_tokens"] = max_tokens
    if stop:
        settings["stop_sequences"] = stop if isinstance(stop, list) else [stop]
    if seed is not None:
        settings["seed"] = seed
    if system:
        settings["system_instruction"] = system
    config = types.GenerateContentConfig(**settings)

    answer = {"text": "", "input_tokens": 0, "output_tokens": 0,
              "total_tokens": 0, "seconds": 0.0, "error": ""}

    for attempt in range(3):  # retry if the free tier is busy
        start = time.time()
        try:
            response = client.models.generate_content(
                model=model_id, contents=prompt, config=config)
            answer["seconds"] = round(time.time() - start, 2)
            answer["text"] = response.text or ""
            usage = response.usage_metadata
            if usage is not None:
                answer["input_tokens"] = usage.prompt_token_count or 0
                answer["output_tokens"] = usage.candidates_token_count or 0
                answer["total_tokens"] = usage.total_token_count or 0
            answer["error"] = ""
            break
        except Exception as problem:
            message = str(problem)
            answer["seconds"] = round(time.time() - start, 2)
            busy = ("429" in message or "RESOURCE_EXHAUSTED" in message
                    or "503" in message or "UNAVAILABLE" in message)
            if busy and attempt < 2:  # rate limit or busy server: wait, retry
                time.sleep(20)  # wait, then try again
                continue
            answer["error"] = message
            break
    return answer


# ---------------------------------------------------------------
# 3. Demo mode (FAKE answers, only for testing the code)
# ---------------------------------------------------------------
BAD_WORDS = ["delay", "late", "lost", "rude", "worst", "never", "cancel", "wait",
             "broken", "stuck", "unhelpful", "terrible", "wasted", "hours", "bags"]
GOOD_WORDS = ["thank", "great", "love", "awesome", "amazing", "best", "good",
              "appreciate", "helpful", "happy"]
DEMO_WORDS = ["sky", "cloud", "plane", "ticket", "gate", "seat", "coffee", "wing",
              "ocean", "river", "story", "light", "dream", "road", "bridge",
              "garden", "storm", "music", "window", "journey", "paper", "lamp"]


def _demo_label(tweet, prompt):
    """A tiny keyword rule that pretends to be a model."""
    low = tweet.lower()
    if any(w in low for w in GOOD_WORDS):
        label = "positive"
    elif any(w in low for w in BAD_WORDS):
        label = "negative"
    else:
        label = "neutral"
    # Flip about 1 in 5 answers so the sample results are not perfect
    if zlib.crc32(prompt.encode()) % 5 == 0:
        label = random.Random(len(prompt)).choice(LABELS)
    return label


def _demo_answer(prompt, model_id, temperature, top_p, top_k, seed):
    """Make a fake reply. NOT a real model. Used only when DEMO_MODE=1."""
    if top_k is not None:
        return {"text": "", "input_tokens": 0, "output_tokens": 0,
                "total_tokens": 0, "seconds": 0.1,
                "error": "DEMO sample error: top_k is not accepted by this model."}

    if "Tweet:" in prompt:  # a classification prompt
        tweet = prompt.rsplit("Tweet:", 1)[1].split("\n")[0].strip().strip('"')
        label = _demo_label(tweet, prompt)
        if "JSON" in prompt:
            text = json.dumps({"sentiment": label})
        elif "step by step" in prompt:
            text = f"The tweet talks about the flight experience. Final answer: {label}"
        else:
            text = label
    else:  # a creative prompt: more temperature = more different words
        temp = 1.0 if temperature is None else temperature
        size = 3 + int(temp * 10)
        if top_p is not None:
            size = 3 + int(top_p * 10)
        # temperature 0 or a fixed seed -> the same text every time
        fixed = seed is not None or temp == 0
        rng = random.Random(seed if seed is not None else 0) if fixed else random.Random()
        text = " ".join(rng.choice(DEMO_WORDS[:size]) for _ in range(8))

    return {"text": text,
            "input_tokens": len(prompt.split()) + 5,
            "output_tokens": len(text.split()) + 2,
            "total_tokens": len(prompt.split()) + len(text.split()) + 7,
            "seconds": round(0.3 + (zlib.crc32(prompt.encode()) % 50) / 100, 2),
            "error": ""}


# ---------------------------------------------------------------
# 4. Prompts for the 5 techniques
# ---------------------------------------------------------------
INSTRUCTION = ("Classify the sentiment of this airline tweet as "
               "negative, neutral or positive.")

# Prompt version v2: after you read your feedback, edit this sentence
# (this is the "feedback loop" step). v1 does not use it.
IMPROVED_NOTE = ("Hint: a tweet that only asks a question or states a fact, "
                 "without a clear feeling, is neutral.")


def load_test_tweets():
    return pd.read_csv(TEST_FILE)


# 6 examples taken from tweets that are NOT in the 30 held-out tweets
FEWSHOT_EXAMPLES = [
    ("@SouthwestAir @fly2midway 45 minute wait for my bags. Just what I needed on a Sunday night.", "negative"),
    ("@USAirways but need to confirm please help", "neutral"),
    ("@USAirways thank you for refunding me on my baggage ! really appreciate it", "positive"),
    ("@JetBlue how do we watch the oscars though right now?! No abc on flight :( #missingtheoscars", "negative"),
    ("@VirginAmerica you know I'm flying virgin for the fight #MayweatherPacquiao", "neutral"),
    ("@AmericanAir thank you for the confirmation.", "positive"),
]


def get_examples(order="mixed", how_many=6):
    """Few-shot examples. order = 'mixed' | 'grouped' | 'reversed'
    (used for the example-order test)."""
    examples = FEWSHOT_EXAMPLES[:how_many]
    if order == "grouped":
        examples = sorted(examples, key=lambda pair: LABELS.index(pair[1]))
    elif order == "reversed":
        examples = examples[::-1]
    return examples


def build_prompt(technique, tweet, example_order="mixed", version="v1"):
    """Return the full prompt text for one tweet."""
    if technique == "zero_shot":
        prompt = f'{INSTRUCTION} Answer with one word only.\n\nTweet: "{tweet}"'

    elif technique in ("one_shot", "few_shot"):
        how_many = 1 if technique == "one_shot" else 6
        shown = ""
        for text, label in get_examples(example_order, how_many):
            shown += f'Tweet: "{text}"\nSentiment: {label}\n\n'
        prompt = (f"{INSTRUCTION} Answer with one word only.\n\n"
                  f'Examples:\n{shown}Now your turn.\nTweet: "{tweet}"')

    elif technique == "role_json":
        prompt = ("You are an expert customer-experience analyst for airlines. "
                  f"{INSTRUCTION}\n"
                  'Reply with JSON only, like {"sentiment": "negative"}.\n\n'
                  f'Tweet: "{tweet}"')

    elif technique == "chain_of_thought":
        prompt = (f"{INSTRUCTION} Think step by step in two short sentences, "
                  "then finish with a last line that looks like "
                  "'Final answer: negative'.\n\n"
                  f'Tweet: "{tweet}"')
    else:
        raise ValueError("Unknown technique: " + technique)

    if version == "v2":
        # put the hint BEFORE the tweet so the tweet stays last
        head, last = prompt.rsplit("Tweet:", 1)
        prompt = head + IMPROVED_NOTE + "\n\nTweet:" + last
    return prompt


def parse_label(text, technique):
    """Turn the model's reply into negative / neutral / positive / invalid."""
    text = (text or "").strip().lower()
    label = ""
    if technique == "role_json":
        found = re.search(r"\{.*\}", text, re.S)
        if found:
            try:
                label = str(json.loads(found.group(0)).get("sentiment", "")).strip().lower()
            except Exception:
                label = ""
    elif technique == "chain_of_thought":
        found = re.search(r"final answer:\s*\**\s*([a-z]+)", text)
        label = found.group(1) if found else ""
    else:
        words = re.findall(r"[a-z]+", text)
        label = words[0] if words else ""
    return label if label in LABELS else "invalid"


# ---------------------------------------------------------------
# 5. Run + score the classifier
# ---------------------------------------------------------------
def classify_one(tweet, technique, model_id=None, example_order="mixed",
                 version="v1", **settings):
    """Classify one tweet. Returns a dictionary with the label and the stats."""
    prompt = build_prompt(technique, tweet, example_order, version)
    reply = ask_gemini(prompt, model_id=model_id, **settings)
    reply["label"] = parse_label(reply["text"], technique)
    reply["prompt"] = prompt
    return reply


def run_technique(technique, tweets, model_id=None, example_order="mixed",
                  version="v1", pause=None, **settings):
    """Run one technique over a table of tweets. Returns one row per tweet."""
    if pause is None:
        pause = 0 if is_demo() else float(os.getenv("PAUSE_SECONDS", "2"))
    rows = []
    for _, row in tweets.iterrows():
        reply = classify_one(row["text"], technique, model_id, example_order,
                             version, **settings)
        rows.append({
            "tweet_id": row["tweet_id"],
            "true": row["airline_sentiment"],
            "pred": reply["label"],
            "raw_reply": reply["text"],
            "input_tokens": reply["input_tokens"],
            "output_tokens": reply["output_tokens"],
            "total_tokens": reply["total_tokens"],
            "seconds": reply["seconds"],
            "error": reply["error"],
        })
        time.sleep(pause)  # be gentle with the free-tier rate limit
    return pd.DataFrame(rows)


def score(results):
    """Accuracy, macro-F1, invalid %, average tokens, average seconds.
    An 'invalid' answer counts as wrong."""
    true = results["true"]
    pred = results["pred"]
    return {
        "accuracy": round(float(accuracy_score(true, pred)), 3),
        "macro_f1": round(float(f1_score(true, pred, labels=LABELS, average="macro",
                                         zero_division=0)), 3),
        "invalid_pct": round(float((pred == "invalid").mean() * 100), 1),
        "avg_tokens": round(float(results["total_tokens"].mean()), 1),
        "avg_seconds": round(float(results["seconds"].mean()), 2),
        "api_errors": int((results["error"] != "").sum()),
    }


def confusion_table(results):
    """Rows = true label, columns = predicted label (counts)."""
    table = pd.crosstab(results["true"], results["pred"])
    return table.reindex(index=LABELS, columns=LABELS + ["invalid"], fill_value=0)


# ---------------------------------------------------------------
# 6. Parameter experiments
# ---------------------------------------------------------------
def jaccard(text_a, text_b):
    """How similar are two texts? 1 = same words, 0 = no shared words."""
    a = set(text_a.lower().split())
    b = set(text_b.lower().split())
    if not a and not b:
        return 1.0
    return len(a & b) / len(a | b)


def average_jaccard(texts):
    """Average Jaccard over every pair of texts (high = very similar)."""
    scores = []
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            scores.append(jaccard(texts[i], texts[j]))
    return round(sum(scores) / len(scores), 3) if scores else 1.0


def sweep(parameter, values, prompt, runs=5, model_id=None, pause=None, **fixed):
    """Try one parameter (temperature / top_p / top_k) at several values.
    Runs the same prompt several times per value and measures diversity.
    If the model rejects the parameter, the error message is saved."""
    if pause is None:
        pause = 0 if is_demo() else 2
    table = []
    for value in values:
        texts, error = [], ""
        for _ in range(runs):
            reply = ask_gemini(prompt, model_id=model_id,
                               **{parameter: value}, **fixed)
            if reply["error"]:
                error = reply["error"]
                break
            texts.append(reply["text"])
            time.sleep(pause)
        table.append({
            "parameter": parameter,
            "value": value,
            "runs_ok": len(texts),
            "unique_outputs": len(set(t.strip().lower() for t in texts)),
            "avg_jaccard": average_jaccard(texts) if texts else None,
            "error": error,
        })
    return pd.DataFrame(table)


def consistency(result_tables):
    """Given several result tables for the same tweets (repeats), return the
    % of tweets that got the SAME label every time."""
    labels = pd.concat([t["pred"].reset_index(drop=True) for t in result_tables], axis=1)
    same = labels.nunique(axis=1) == 1
    return round(same.mean() * 100, 1)


# ---------------------------------------------------------------
# 7. Feedback file
# ---------------------------------------------------------------
FEEDBACK_COLUMNS = ["time", "rater", "technique", "prompt_version", "tweet",
                    "prediction", "rating", "comment"]


def save_feedback(rater, technique, prompt_version, tweet, prediction, rating, comment):
    """Add one rating (1-5) to feedback.csv."""
    new_row = pd.DataFrame([{
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "rater": rater,
        "technique": technique,
        "prompt_version": prompt_version,
        "tweet": tweet,
        "prediction": prediction,
        "rating": rating,
        "comment": comment,
    }], columns=FEEDBACK_COLUMNS)
    os.makedirs(os.path.dirname(FEEDBACK_FILE), exist_ok=True)
    new_row.to_csv(FEEDBACK_FILE, mode="a", index=False,
                   header=not os.path.exists(FEEDBACK_FILE))


def load_feedback():
    if not os.path.exists(FEEDBACK_FILE):
        return pd.DataFrame(columns=FEEDBACK_COLUMNS)
    return pd.read_csv(FEEDBACK_FILE)


def positive_rate_table(feedback):
    """Positive = rating 4 or 5. Grouped by technique and prompt version."""
    if feedback.empty:
        return pd.DataFrame(columns=["technique", "prompt_version", "ratings", "positive_rate_%"])
    feedback = feedback.copy()
    feedback["positive"] = feedback["rating"] >= 4
    table = (feedback.groupby(["technique", "prompt_version"])["positive"]
             .agg(["count", "mean"]).reset_index())
    table.columns = ["technique", "prompt_version", "ratings", "positive_rate_%"]
    table["positive_rate_%"] = (table["positive_rate_%"] * 100).round(1)
    return table
