"""Step 0: make the 30 held-out test tweets.

Run once:  python prepare_data.py
Needs data/airline_tweets.csv (Kaggle 'Twitter US Airline Sentiment').
"""
import pandas as pd
from llm_utils import FEWSHOT_EXAMPLES

df = pd.read_csv("data/airline_tweets.csv")

# The 30 held-out tweets (10 per class), exactly as the PR says
test = df.groupby("airline_sentiment").sample(10, random_state=42)
test = test[["tweet_id", "airline", "airline_sentiment", "text"]]
test.to_csv("data/held_out_tweets.csv", index=False)

print("Held-out set:", test.shape, test["airline_sentiment"].value_counts().to_dict())

# Safety check: the few-shot examples must NOT be inside the held-out set
overlap = [text for text, label in FEWSHOT_EXAMPLES if text in set(test["text"])]
print("Few-shot examples inside the held-out set:", len(overlap), "(must be 0)")
