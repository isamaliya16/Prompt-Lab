"""make_assets.py - makes the animated SVG pictures used in README.md and docs/.

Run from the project folder:    python docs/make_assets.py
It writes 4 files into docs/assets/. The results chart is drawn from
experiments/prompting_results.csv, so run it again after new experiments.
(All colours are light. SVG animations play on GitHub and in any browser.)
"""
import os
import sys
import pandas as pd

OUT = "docs/assets"
os.makedirs(OUT, exist_ok=True)

INK = "#24364B"      # text colour
SOFT = "#4A6078"
BLUE = "#7FB3E6"
GREEN = "#9ED9B5"
FONT = "font-family='Segoe UI, Helvetica, Arial, sans-serif'"


def save(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", os.path.join(OUT, name))


# --------------------------------------------------------------
# 1) Banner: bubbles rise from a flask
# --------------------------------------------------------------
def banner():
    bubbles = ""
    for i, (x, delay) in enumerate([(92, 0), (112, 0.8), (132, 1.6), (102, 2.4), (122, 3.2)]):
        bubbles += f"""
  <circle cx="{x}" cy="120" r="{5 + i % 3 * 2}" fill="#FFFFFF" stroke="{BLUE}" opacity="0">
    <animate attributeName="cy" values="120;40" dur="4s" begin="{delay}s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;1;0" dur="4s" begin="{delay}s" repeatCount="indefinite"/>
  </circle>"""
    chips = ""
    for i, name in enumerate(["Gemini", "Streamlit", "Prompting", "Feedback loop"]):
        x = 260 + i * 150
        chips += f"""
  <g>
    <rect x="{x}" y="132" width="132" height="30" rx="15" fill="#FFFFFF" stroke="{BLUE}"/>
    <text x="{x + 66}" y="152" text-anchor="middle" {FONT} font-size="14" fill="{INK}">{name}</text>
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{(0.3 + i * 0.3) / 2.4:.3f};{(0.9 + i * 0.3) / 2.4:.3f};1" dur="2.4s" fill="freeze"/>
  </g>"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 200" width="100%" role="img" aria-label="Prompt Lab banner">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#EAF3FC"><animate attributeName="stop-color" values="#EAF3FC;#E6F6EC;#EAF3FC" dur="8s" repeatCount="indefinite"/></stop>
      <stop offset="100%" stop-color="#F6FBF8"><animate attributeName="stop-color" values="#F6FBF8;#EEF4FD;#F6FBF8" dur="8s" repeatCount="indefinite"/></stop>
    </linearGradient>
  </defs>
  <rect width="900" height="200" rx="18" fill="url(#bg)" stroke="#CFE2F7"/>
  <path d="M100 100 L100 62 L124 62 L124 100 L146 148 Q150 158 140 158 L84 158 Q74 158 78 148 Z"
        fill="#FFFFFF" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round"/>
  <path d="M86 140 L138 140 L144 152 Q146 156 140 156 L84 156 Q78 156 80 152 Z" fill="{GREEN}" opacity="0.8"/>{bubbles}
  <text x="260" y="95" {FONT} font-size="48" font-weight="700" fill="{INK}">Prompt Lab</text>
  <text x="262" y="122" {FONT} font-size="17" fill="{SOFT}">Try prompts on Gemini, rate the answers, make them better.</text>{chips}
</svg>
"""


# --------------------------------------------------------------
# 2) Feedback loop: a dot travels round the 5 steps
# --------------------------------------------------------------
def feedback_loop():
    steps = [("1", "Rate the", "answer"), ("2", "Open the", "dashboard"),
             ("3", "Find the", "lowest rated"), ("4", "Improve the", "prompt (v2)"),
             ("5", "Compare", "v1 and v2")]
    fills = ["#EAF3FC", "#DFF5E6", "#FFF6D9", "#F3ECFA", "#FDE3E3"]
    nodes = ""
    for i, ((num, a, b), fill) in enumerate(zip(steps, fills)):
        x = 30 + i * 190
        nodes += f"""
  <g>
    <rect x="{x}" y="80" width="170" height="70" rx="14" fill="{fill}" stroke="{BLUE}" stroke-width="2"/>
    <circle cx="{x + 22}" cy="100" r="13" fill="#FFFFFF" stroke="{BLUE}"/>
    <text x="{x + 22}" y="105" text-anchor="middle" {FONT} font-size="14" font-weight="700" fill="{INK}">{num}</text>
    <text x="{x + 96}" y="110" text-anchor="middle" {FONT} font-size="15" fill="{INK}">{a}</text>
    <text x="{x + 96}" y="130" text-anchor="middle" {FONT} font-size="15" font-weight="600" fill="{INK}">{b}</text>
  </g>"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 300" width="100%" role="img" aria-label="The feedback loop in 5 steps">
  <rect width="980" height="300" rx="18" fill="#FFFFFF" stroke="#CFE2F7"/>
  <text x="490" y="40" text-anchor="middle" {FONT} font-size="22" font-weight="700" fill="{INK}">The feedback loop</text>
  <path id="track" d="M115 115 L875 115 C960 115 960 250 875 250 L115 250 C30 250 30 115 115 115 Z"
        fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="8 8">
    <animate attributeName="stroke-dashoffset" from="0" to="-32" dur="1.5s" repeatCount="indefinite"/>
  </path>{nodes}
  <text x="490" y="242" text-anchor="middle" {FONT} font-size="14" fill="{SOFT}">then go round again with the better prompt</text>
  <circle r="9" fill="#F2B94B" stroke="#FFFFFF" stroke-width="2">
    <animateMotion dur="9s" repeatCount="indefinite"><mpath href="#track"/></animateMotion>
  </circle>
</svg>
"""


# --------------------------------------------------------------
# 3) How the project works (data flow)
# --------------------------------------------------------------
def architecture():
    boxes = [("Tweet", "or prompt"), ("Prompt builder", "5 techniques"), ("Gemini", "MODEL_ID"),
             ("Label parser", "negative / neutral / positive"), ("App + Notebook", "Streamlit, Jupyter"),
             ("Saved files", "data/ + experiments/")]
    fills = ["#EAF3FC", "#DFF5E6", "#FFF6D9", "#F3ECFA", "#EAF3FC", "#DFF5E6"]
    nodes = ""
    for i, ((a, b), fill) in enumerate(zip(boxes, fills)):
        x = 20 + i * 165
        small = 11 if len(b) > 20 else 12
        nodes += f"""
  <rect x="{x}" y="75" width="135" height="70" rx="12" fill="{fill}" stroke="{BLUE}" stroke-width="2"/>
  <text x="{x + 67}" y="107" text-anchor="middle" {FONT} font-size="14" font-weight="700" fill="{INK}">{a}</text>
  <text x="{x + 67}" y="127" text-anchor="middle" {FONT} font-size="{small}" fill="{SOFT}">{b}</text>"""
    dots = ""
    for k in range(3):
        dots += f"""
  <circle r="7" cy="110" fill="#F2B94B" stroke="#FFFFFF" stroke-width="2">
    <animate attributeName="cx" values="30;950" dur="6s" begin="{k * 2}s" repeatCount="indefinite"/>
  </circle>"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 990 200" width="100%" role="img" aria-label="How Prompt Lab works">
  <rect width="990" height="200" rx="18" fill="#FFFFFF" stroke="#CFE2F7"/>
  <text x="495" y="40" text-anchor="middle" {FONT} font-size="22" font-weight="700" fill="{INK}">How Prompt Lab works</text>
  <line x1="30" y1="110" x2="960" y2="110" stroke="{BLUE}" stroke-width="3" stroke-dasharray="8 8">
    <animate attributeName="stroke-dashoffset" from="0" to="-32" dur="1.5s" repeatCount="indefinite"/>
  </line>{nodes}{dots}
  <text x="495" y="180" text-anchor="middle" {FONT} font-size="14" fill="{SOFT}">Your key stays in .env and is never sent anywhere except to Google.</text>
</svg>
"""


# --------------------------------------------------------------
# 4) Results chart: bars grow when the page opens
# --------------------------------------------------------------
def results_chart(csv_path):
    table = pd.read_csv(csv_path)
    top, bottom, left = 70, 270, 60      # chart area (y of 1.0, y of 0, x start)
    height = bottom - top
    grid = ""
    for value in [0, 0.25, 0.5, 0.75, 1.0]:
        y = bottom - value * height
        grid += (f'<line x1="{left}" y1="{y}" x2="730" y2="{y}" stroke="#E3EBF4"/>'
                 f'<text x="{left - 8}" y="{y + 4}" text-anchor="end" {FONT} font-size="12" fill="{SOFT}">{value}</text>')
    bars = ""
    total = 2.4  # seconds for the whole animation
    for i, row in enumerate(table.itertuples()):
        x = left + 25 + i * 130
        for j, (value, color) in enumerate([(row.accuracy, BLUE), (row.macro_f1, GREEN)]):
            h = value * height
            bx = x + j * 42
            start = (i * 0.15 + j * 0.08) / total          # when this bar starts growing
            grown = start + 0.8 / total                      # when it is fully grown
            times = f"0;{start:.3f};{grown:.3f};1"
            bars += f"""
  <rect x="{bx}" y="{bottom - h:.1f}" width="38" height="{h:.1f}" rx="4" fill="{color}">
    <animate attributeName="height" values="0;0;{h:.1f};{h:.1f}" keyTimes="{times}" dur="{total}s" fill="freeze"/>
    <animate attributeName="y" values="{bottom};{bottom};{bottom - h:.1f};{bottom - h:.1f}" keyTimes="{times}" dur="{total}s" fill="freeze"/>
  </rect>
  <text x="{bx + 19}" y="{bottom - h - 6:.1f}" text-anchor="middle" {FONT} font-size="12" fill="{INK}">{value:.2f}
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{grown:.3f};{min(grown + 0.12, 0.99):.3f};1" dur="{total}s" fill="freeze"/>
  </text>"""
        label = str(row.technique).replace("_", " ")
        bars += (f'<text x="{x + 40}" y="{bottom + 22}" text-anchor="middle" {FONT} '
                 f'font-size="13" fill="{INK}">{label}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 340" width="100%" role="img" aria-label="Accuracy and macro-F1 of the five prompting techniques">
  <rect width="760" height="340" rx="18" fill="#FFFFFF" stroke="#CFE2F7"/>
  <text x="380" y="34" text-anchor="middle" {FONT} font-size="20" font-weight="700" fill="{INK}">Prompting techniques on 30 held-out tweets</text>
  <rect x="270" y="46" width="12" height="12" rx="3" fill="{BLUE}"/><text x="288" y="57" {FONT} font-size="13" fill="{INK}">Accuracy</text>
  <rect x="370" y="46" width="12" height="12" rx="3" fill="{GREEN}"/><text x="388" y="57" {FONT} font-size="13" fill="{INK}">Macro-F1</text>
  {grid}{bars}
  <text x="380" y="320" text-anchor="middle" {FONT} font-size="12" fill="{SOFT}">One tweet = 3.3 points, so small gaps between techniques are noise.</text>
</svg>
"""


if __name__ == "__main__":
    csv_file = sys.argv[1] if len(sys.argv) > 1 else "experiments/prompting_results.csv"
    save("banner.svg", banner())
    save("feedback_loop.svg", feedback_loop())
    save("architecture.svg", architecture())
    if os.path.exists(csv_file):
        save("results_chart.svg", results_chart(csv_file))
    else:
        print("Skipped results_chart.svg (no", csv_file, "yet). Run the notebook Task 4 first.")
