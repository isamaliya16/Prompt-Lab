"""Prompt Lab - a simple Streamlit app for Gemini.

Run it with:   streamlit run app.py

Layout:  all settings are in the LEFT panel, the results are in the main area.
Tabs:    Playground | Tweet Classifier | Feedback Dashboard | About
Needs:   llm_utils.py (same folder), data/ and experiments/ folders.
"""
import os
import glob
import time
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import llm_utils as u

st.set_page_config(page_title="Prompt Lab", page_icon="🧪", layout="wide")

# A little styling: white page, thin borders, small animations
st.markdown("""
<style>
#MainMenu, footer {visibility: hidden;}
.label-box {border-radius:10px; padding:12px; text-align:center; font-size:1.6rem;
            font-weight:600; color:#24364B; animation: fadeIn 0.5s ease;}
.verdict {padding:8px 14px; border-radius:8px; margin-top:8px; color:#24364B;}
.verdict.good {background:#E6F6EC;}
.verdict.bad {background:#FDEAEA;}
.thanks {border:1px solid #E1EAF3; border-radius:10px; padding:10px 16px;
         text-align:center; color:#24364B; animation: fadeIn 0.5s ease;}
.stars span {display:inline-block; font-size:1.8rem; color:#F2B94B;
             animation: pop 0.4s ease both;}
.stars span.off {color:#D6DFEA;}
@keyframes fadeIn {from {opacity:0; transform:translateY(6px);} to {opacity:1; transform:none;}}
@keyframes pop {0% {transform:scale(0.2); opacity:0;} 70% {transform:scale(1.3);}
                100% {transform:scale(1); opacity:1;}}
@media (prefers-reduced-motion: reduce) {* {animation: none !important;}}
</style>
""", unsafe_allow_html=True)

LABEL_COLORS = {"negative": "#FDEAEA", "neutral": "#EEF2F7",
                "positive": "#E6F6EC", "invalid": "#FFF7DD"}
MAX_CHARS = 1000      # longest text we accept


# ------------------------------------------------------------
# Left panel: every setting lives here
# ------------------------------------------------------------
def build_sidebar():
    """Draw the left panel and return the user's choices in one dictionary."""
    side = st.sidebar
    side.title("🧪 Prompt Lab")

    side.header("Mode")
    demo = side.checkbox("Demo mode (fake answers)", value=not u.key_is_set(),
                         help="Only to explore the screens. Demo answers are NOT real Gemini output.")
    os.environ["DEMO_MODE"] = "1" if demo else "0"
    if u.key_is_set():
        side.caption("🔑 API key found in .env")
    else:
        side.caption("⚠️ No API key found. Add GEMINI_API_KEY to .env")

    side.header("Model and prompt")
    model = side.selectbox("Model", [u.MODEL_ID, u.SECOND_MODEL_ID])
    side.caption("Date checked: " + u.MODEL_DATE)
    technique = side.selectbox("Technique", u.TECHNIQUES, index=2)

    example_order = "mixed"
    if technique == "few_shot":
        example_order = side.selectbox("Order of the examples", ["mixed", "grouped", "reversed"])

    version = side.selectbox("Prompt version", ["v1", "v2"],
                             help="v2 adds the improvement hint written in llm_utils.py")
    if version == "v2":
        side.caption("Hint: " + u.IMPROVED_NOTE)

    side.header("Sampling settings")
    use_settings = side.checkbox(
        "Send these settings", value=False,
        help="Some models reject temperature, top-P or top-K. If you get an error, copy the message.")
    temperature = side.slider("Temperature", 0.0, 2.0, 1.0, 0.1, disabled=not use_settings)
    top_p = side.slider("Top-P", 0.0, 1.0, 0.95, 0.05, disabled=not use_settings)
    top_k = side.slider("Top-K", 1, 100, 40, disabled=not use_settings)
    max_tokens = side.slider("Max output tokens", 20, 1000, 300, 10, disabled=not use_settings)
    use_seed = side.checkbox("Use a fixed seed", value=False, disabled=not use_settings)
    seed = side.number_input("Seed", value=42, step=1, disabled=not (use_settings and use_seed))

    settings = {}
    if use_settings:
        settings = {"temperature": temperature, "top_p": top_p,
                    "top_k": top_k, "max_tokens": max_tokens}
        if use_seed:
            settings["seed"] = int(seed)

    side.header("Playground")
    play_mode = side.radio("Prompt mode", ["Free prompt", "Use the technique template"])

    side.header("Tweet Classifier")
    tweet_source = side.radio("Tweet source", ["One of the 30 test tweets", "My own tweet"])
    label_filter = "all"
    if tweet_source.startswith("One"):
        label_filter = side.selectbox("Show tweets with true label",
                                      ["all", "negative", "neutral", "positive"])

    side.header("Rating")
    rater = side.selectbox("Who is rating?", ["me", "classmate 1", "classmate 2", "other"])

    side.header("Dashboard filters")
    feedback = u.load_feedback()
    all_techniques = sorted(feedback["technique"].astype(str).unique())
    chosen_techniques = side.multiselect("Techniques", all_techniques, default=all_techniques)
    all_raters = sorted(feedback["rater"].astype(str).unique())
    chosen_raters = side.multiselect("Raters", all_raters, default=all_raters)

    return {"demo": demo, "model": model, "technique": technique,
            "example_order": example_order, "version": version, "settings": settings,
            "play_mode": play_mode, "tweet_source": tweet_source, "label_filter": label_filter,
            "rater": rater, "techniques_filter": chosen_techniques, "raters_filter": chosen_raters}


# ------------------------------------------------------------
# Small helper functions
# ------------------------------------------------------------
def empty_reply(message):
    """A reply that carries an error message (so the page never crashes)."""
    return {"text": "", "error": message, "seconds": 0, "input_tokens": 0,
            "output_tokens": 0, "total_tokens": 0, "label": "invalid", "prompt": ""}


def ask_model(prompt, choices):
    """Send a free prompt to Gemini."""
    try:
        return u.ask_gemini(prompt, model_id=choices["model"], **choices["settings"])
    except ValueError as problem:          # for example: missing key
        return empty_reply(str(problem))


def classify_tweet(tweet, choices):
    """Classify one tweet with the technique chosen in the left panel."""
    try:
        return u.classify_one(tweet, choices["technique"], model_id=choices["model"],
                              example_order=choices["example_order"],
                              version=choices["version"], **choices["settings"])
    except ValueError as problem:
        return empty_reply(str(problem))


def show_label(label):
    color = LABEL_COLORS.get(label, "#FFF7DD")
    st.markdown('<div class="label-box" style="background:' + color + ';">'
                + label.upper() + '</div>', unsafe_allow_html=True)


def show_stars(rating):
    """Small animated thank-you card."""
    stars = ""
    for place in range(5):
        if place < rating:
            stars += '<span style="animation-delay:' + str(place * 0.1) + 's">★</span>'
        else:
            stars += '<span class="off" style="animation-delay:' + str(place * 0.1) + 's">☆</span>'
    if rating >= 4:
        message = "Thank you! Glad this answer helped."
    elif rating == 3:
        message = "Thanks! Your comment helps us improve."
    else:
        message = "Thanks for being honest. This shows what to fix next."
    st.markdown('<div class="thanks"><div class="stars">' + stars + '</div>'
                '<div>' + message + '</div></div>', unsafe_allow_html=True)
    if rating == 5:
        st.balloons()


def rating_box(form_key, technique, version, tweet, prediction, rater):
    """Rating form. Saves one row to data/feedback.csv."""
    with st.form(form_key):
        st.markdown("**Rate this answer**")
        rating = st.slider("Rating (1 = bad, 5 = great)", 1, 5, 4)
        comment = st.text_input("Comment (optional, no names or personal details)")
        if st.form_submit_button("Save rating"):
            u.save_feedback(rater, technique, version, tweet, prediction, rating, comment)
            show_stars(rating)
            st.caption("Saved as '" + rater + "' in " + u.FEEDBACK_FILE)


def draw_confusion(matrix, title):
    """Draw a confusion matrix in light colours (white to soft blue)."""
    soft_blue = LinearSegmentedColormap.from_list("soft", ["#FFFFFF", "#7FB3E6"])
    fig, ax = plt.subplots(figsize=(4.5, 3.4))
    ax.imshow(matrix.values, cmap=soft_blue)
    ax.set_xticks(range(len(matrix.columns)))
    ax.set_xticklabels(matrix.columns, rotation=20)
    ax.set_yticks(range(len(matrix.index)))
    ax.set_yticklabels(matrix.index)
    ax.set_xlabel("Predicted by Gemini")
    ax.set_ylabel("True label")
    ax.set_title(title)
    ax.grid(False)
    for row in range(matrix.shape[0]):
        for col in range(matrix.shape[1]):
            ax.text(col, row, int(matrix.values[row, col]), ha="center", va="center",
                    color="#24364B", fontsize=11)
    st.pyplot(fig)
    plt.close(fig)


def show_metrics(pairs):
    """Show a row of metrics. pairs = list of (name, value)."""
    columns = st.columns(len(pairs))
    for column, (name, value) in zip(columns, pairs):
        column.metric(name, value)


# ------------------------------------------------------------
# Tab 1: Playground
# ------------------------------------------------------------
def show_playground(choices):
    st.subheader("Playground")
    if choices["play_mode"] == "Free prompt":
        st.caption("Your text is sent to Gemini as it is. Change the settings in the left panel.")
        default_text = "Write a short tagline for a friendly airline."
    else:
        st.caption("Your text is a tweet. It is wrapped in the '" + choices["technique"]
                   + "' template chosen in the left panel.")
        default_text = "@united my flight was delayed again"

    text = st.text_area("Your text", default_text, height=110, key="play_text")

    if st.button("Run", type="primary", key="play_run"):
        if text.strip() == "":
            st.warning("Please type some text first.")
        else:
            text = text[:MAX_CHARS]
            if choices["play_mode"] == "Free prompt":
                prompt = text
                rated_as = "playground:free_prompt"
            else:
                prompt = u.build_prompt(choices["technique"], text,
                                        choices["example_order"], choices["version"])
                rated_as = "playground:" + choices["technique"]
            with st.spinner("Asking Gemini..."):
                reply = ask_model(prompt, choices)
            reply["prompt"] = prompt
            reply["input_text"] = text
            reply["rated_as"] = rated_as
            st.session_state["play"] = reply

    play = st.session_state.get("play")
    if play is None:
        return
    if play["error"] != "":
        st.error("The model returned an error:\n\n" + play["error"])
        return

    st.markdown("**Answer**")
    st.info(play["text"] if play["text"] != "" else "(empty answer)")
    show_metrics([("Latency (s)", play["seconds"]), ("Input tokens", play["input_tokens"]),
                  ("Output tokens", play["output_tokens"])])
    with st.expander("See the full prompt that was sent"):
        st.code(play["prompt"], language="text")
    rating_box("play_rating", play["rated_as"], choices["version"],
               play["input_text"], play["text"][:80], choices["rater"])


# ------------------------------------------------------------
# Tab 2: Tweet Classifier
# ------------------------------------------------------------
def pick_tweet(choices):
    """Return (tweet text, true label or None) from the chosen source."""
    if choices["tweet_source"].startswith("One"):
        tests = u.load_test_tweets()
        if choices["label_filter"] != "all":
            tests = tests[tests["airline_sentiment"] == choices["label_filter"]]
        texts = list(tests["text"])
        picked = st.selectbox("Choose a test tweet", texts, format_func=shorten)
        true_label = tests[tests["text"] == picked].iloc[0]["airline_sentiment"]
        return picked, true_label
    tweet = st.text_area("Type a tweet", "@united my flight was delayed again", height=90)
    return tweet, None


def shorten(text):
    """Shorter text for long dropdown lists."""
    return text[:110]


def batch_test(choices):
    """Classify all 30 test tweets live and return the results."""
    tests = u.load_test_tweets()
    pause = 0 if u.is_demo() else 2
    rows = []
    bar = st.progress(0, text="Classifying 30 tweets...")
    for number in range(len(tests)):
        row = tests.iloc[number]
        reply = classify_tweet(row["text"], choices)
        rows.append({"tweet_id": row["tweet_id"], "true": row["airline_sentiment"],
                     "pred": reply["label"], "total_tokens": reply["total_tokens"],
                     "seconds": reply["seconds"], "error": reply["error"]})
        bar.progress((number + 1) / len(tests), text="Classified " + str(number + 1) + " of 30")
        time.sleep(pause)
    bar.empty()
    return pd.DataFrame(rows)


def show_classifier(choices):
    st.subheader("Tweet Classifier")
    st.caption("Technique: " + choices["technique"] + " · prompt " + choices["version"]
               + " · model: " + choices["model"])

    tweet, true_label = pick_tweet(choices)

    if st.button("Classify", type="primary", key="clf_run"):
        if tweet.strip() == "":
            st.warning("Please type a tweet first.")
        else:
            if len(tweet) > MAX_CHARS:
                st.warning("The tweet was longer than " + str(MAX_CHARS) + " characters, so it was cut.")
                tweet = tweet[:MAX_CHARS]
            with st.spinner("Asking Gemini..."):
                reply = classify_tweet(tweet, choices)
            reply["tweet"] = tweet
            reply["true_label"] = true_label
            reply["technique"] = choices["technique"]
            reply["version"] = choices["version"]
            st.session_state["clf"] = reply

    result = st.session_state.get("clf")
    if result is not None:
        if result["error"] != "":
            st.error("The model returned an error:\n\n" + result["error"])
        else:
            show_label(result["label"])
            if result["label"] == "invalid":
                st.info("The reply could not be read as a label. Raw reply: " + result["text"][:200])
            if result["true_label"] is not None:
                if result["label"] == result["true_label"]:
                    st.markdown('<div class="verdict good">✅ Matches the true label.</div>',
                                unsafe_allow_html=True)
                else:
                    st.markdown('<div class="verdict bad">❌ The true label is <b>'
                                + result["true_label"] + '</b>.</div>', unsafe_allow_html=True)
            st.caption(str(result["seconds"]) + " s · " + str(result["total_tokens"]) + " tokens")
            with st.expander("See the prompt that was sent"):
                st.code(result["prompt"], language="text")
            rating_box("clf_rating", result["technique"], result["version"],
                       result["tweet"], result["label"], choices["rater"])

    st.divider()
    with st.expander("Test all 30 tweets live (about one minute)"):
        st.caption("Uses the technique, prompt version and settings from the left panel.")
        if st.button("Start live test", key="batch_run"):
            st.session_state["batch"] = batch_test(choices)
            st.session_state["batch_name"] = choices["technique"] + " " + choices["version"]

        batch = st.session_state.get("batch")
        if batch is not None:
            scores = u.score(batch)
            st.markdown("**Result for " + st.session_state["batch_name"] + "**")
            show_metrics([("Accuracy", scores["accuracy"]), ("Macro-F1", scores["macro_f1"]),
                          ("Invalid %", scores["invalid_pct"]), ("Errors", scores["api_errors"])])
            draw_confusion(u.confusion_table(batch), "Live test")
            st.caption("One tweet = 3.3 points, so small differences are noise.")


# ------------------------------------------------------------
# Tab 3: Feedback Dashboard
# ------------------------------------------------------------
def show_ratings(choices):
    feedback = u.load_feedback()
    if feedback.empty:
        st.info("No ratings yet. Rate an answer in the Playground or Tweet Classifier tab.")
        return

    # Apply the filters from the left panel
    shown = feedback[feedback["technique"].astype(str).isin(choices["techniques_filter"])]
    shown = shown[shown["rater"].astype(str).isin(choices["raters_filter"])]
    if shown.empty:
        st.warning("No ratings match the filters in the left panel.")
        return

    positive = round((shown["rating"] >= 4).mean() * 100, 1)
    show_metrics([("Ratings", len(shown)), ("Average", round(shown["rating"].mean(), 2)),
                  ("Positive (4-5 stars)", str(positive) + " %")])

    table = u.positive_rate_table(shown)
    st.markdown("**Positive rate by technique and prompt version**")
    st.dataframe(table, hide_index=True)
    chart = table.pivot(index="technique", columns="prompt_version", values="positive_rate_%")
    st.bar_chart(chart.fillna(0))

    average = shown.groupby("technique")["rating"].mean().sort_values()
    st.info("Lowest rated: **" + average.index[0] + "** (average " + str(round(average.iloc[0], 2))
            + "). Improve this prompt, choose v2 in the left panel and rate again.")

    with st.expander("All ratings"):
        st.dataframe(shown, hide_index=True)
    st.download_button("Download feedback.csv", shown.to_csv(index=False),
                       file_name="feedback.csv", mime="text/csv")


def show_experiments():
    summary = u.load_experiment("prompting_results.csv")
    raw = u.load_experiment("prompting_raw.csv")
    if summary is None and raw is None:
        st.info("No experiment files yet. Run the notebook (Task 4) and come back.")
        return

    if summary is not None:
        st.markdown("**Prompting techniques (30 held-out tweets)**")
        st.dataframe(summary, hide_index=True)
        st.bar_chart(summary.set_index("technique")[["accuracy", "macro_f1"]])
        st.caption("One tweet = 3.3 points, so small gaps are noise.")

    if raw is not None:
        technique = st.selectbox("Confusion matrix for", u.TECHNIQUES, index=2, key="cm_pick")
        part = raw[raw["technique"] == technique]
        draw_confusion(u.confusion_table(part), technique)
        st.caption("Each row is the TRUE label. Numbers on the diagonal are correct answers.")

    folder = os.path.dirname(u.result_path("x.csv"))
    files = sorted(glob.glob(os.path.join(folder, "*.csv")))
    if len(files) > 0:
        picked = st.selectbox("Open any result file", files, key="file_pick",
                              format_func=os.path.basename)
        st.dataframe(pd.read_csv(picked, keep_default_na=False), hide_index=True)


def show_dashboard(choices):
    st.subheader("Feedback Dashboard")
    ratings_tab, experiments_tab = st.tabs(["Ratings", "Experiments"])
    with ratings_tab:
        show_ratings(choices)
    with experiments_tab:
        show_experiments()


# ------------------------------------------------------------
# Tab 4: About
# ------------------------------------------------------------
def show_about(choices):
    st.subheader("About")
    st.markdown("**Prompt Lab** (Generative AI PR 1, Red & White Skill Education) tests prompting "
                "techniques on airline tweets and improves them with a rating feedback loop.")

    feedback = u.load_feedback()
    folder = os.path.dirname(u.result_path("x.csv"))
    show_metrics([("Model", choices["model"]), ("Date checked", u.MODEL_DATE),
                  ("Ratings saved", len(feedback)),
                  ("Result files", len(glob.glob(os.path.join(folder, "*.csv"))))])

    st.markdown("""
**How to use it**
1. Set the model, technique and settings in the **left panel**.
2. Try a prompt in **Playground**, or label a tweet in **Tweet Classifier**.
3. Rate the answer. Ratings are saved in `data/feedback.csv`.
4. Open **Feedback Dashboard** to see which technique is rated lowest, improve its prompt (v2), and compare.

**Good to know**
- The API key stays in `.env` and is never shown here.
- Free-tier content may be used by Google, so please do not type personal data.
- With 30 tweets, one tweet is worth 3.3 points.
""")


# ------------------------------------------------------------
# Main page
# ------------------------------------------------------------
choices = build_sidebar()

st.title("Prompt Lab")
if choices["demo"]:
    st.warning("Demo mode is on: answers are fake sample data, not real Gemini results.")

tab1, tab2, tab3, tab4 = st.tabs(["Playground", "Tweet Classifier", "Feedback Dashboard", "About"])
with tab1:
    show_playground(choices)
with tab2:
    show_classifier(choices)
with tab3:
    show_dashboard(choices)
with tab4:
    show_about(choices)
