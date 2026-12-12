"""make_assets.py - makes the animated SVG pictures used in README.md and docs/.

Run from the project folder:    python docs/make_assets.py
It writes the animated pictures into docs/assets/. The results chart is drawn from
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
  <circle r="7" cx="30" cy="110" fill="#F2B94B" stroke="#FFFFFF" stroke-width="2">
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



# --------------------------------------------------------------
# 5) NEW top title bar: dot grid, waves, flask, rotating tagline, mini pipeline
# --------------------------------------------------------------
def title_bar():
    taglines = ["Generative AI · PR 1 · Red &amp; White Skill Education",
                "Gemini + Streamlit + a rating feedback loop",
                "30 held-out tweets · 5 techniques · measured honestly"]
    tag_svg = ""
    for i, text in enumerate(taglines):
        # each line is visible for one third of the 15 s cycle
        a, b, c, d = i / 3, i / 3 + 0.04, (i + 1) / 3 - 0.04, (i + 1) / 3
        values = "0;1;1;0;0" if i == 0 else "0;0;1;1;0;0"
        if i == 0:
            keys = f"0;{b:.3f};{c:.3f};{d:.3f};1"
            base = 1
        else:
            keys = f"0;{a:.3f};{b:.3f};{c:.3f};{d:.3f};1"
            base = 0
        tag_svg += f"""
  <text x="200" y="214" {FONT} font-size="21" fill="#4A6078" opacity="{base}">{text}
    <animate attributeName="opacity" values="{values}" keyTimes="{keys}" dur="15s" repeatCount="indefinite"/>
  </text>"""

    chips = ""
    for i, name in enumerate(["Gemini", "Streamlit", "Python", "Feedback loop"]):
        x = 200 + i * 142
        chips += f"""
  <g>
    <rect x="{x}" y="238" width="128" height="30" rx="15" fill="#FFFFFF" stroke="{BLUE}"/>
    <text x="{x + 64}" y="258" text-anchor="middle" {FONT} font-size="14" fill="{INK}">{name}</text>
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{(0.2 + i * 0.25) / 2.4:.3f};{(0.8 + i * 0.25) / 2.4:.3f};1" dur="2.4s" fill="freeze"/>
  </g>"""

    bubbles = ""
    for i, (x, delay) in enumerate([(92, 0), (114, 1.0), (136, 2.0), (104, 3.0)]):
        bubbles += f"""
  <circle cx="{x}" cy="150" r="{5 + i % 3 * 2}" fill="#FFFFFF" stroke="{BLUE}" opacity="0">
    <animate attributeName="cy" values="150;60" dur="4s" begin="{delay}s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;1;0" dur="4s" begin="{delay}s" repeatCount="indefinite"/>
  </circle>"""

    floaters = ""
    for i, (x, y, r) in enumerate([(700, 50, 6), (760, 250, 5), (1160, 60, 7), (1120, 255, 5), (640, 160, 4)]):
        floaters += f"""
  <circle cx="{x}" cy="{y}" r="{r}" fill="{GREEN if i % 2 else BLUE}" opacity="0.55">
    <animate attributeName="cy" values="{y};{y - 12};{y}" dur="{4 + i}s" repeatCount="indefinite"/>
  </circle>"""

    wave = "M0 262 Q 150 232 300 262 T 600 262 T 900 262 T 1200 262 T 1500 262 T 1800 262 T 2100 262 T 2400 262 L2400 300 L0 300 Z"
    wave2 = "M0 274 Q 150 252 300 274 T 600 274 T 900 274 T 1200 274 T 1500 274 T 1800 274 T 2100 274 T 2400 274 L2400 300 L0 300 Z"

    nodes = ""
    for i, (label, fill) in enumerate([("Prompt", "#EAF3FC"), ("Gemini", "#DFF5E6"), ("Rating", "#FFF6D9")]):
        x = 800 + i * 130
        nodes += f"""
  <rect x="{x}" y="105" width="104" height="48" rx="12" fill="{fill}" stroke="{BLUE}" stroke-width="2"/>
  <text x="{x + 52}" y="135" text-anchor="middle" {FONT} font-size="16" font-weight="600" fill="{INK}">{label}</text>"""

    stars = ""
    for i in range(5):
        stars += f"""<text x="{842 + i * 30}" y="196" {FONT} font-size="24" fill="#F2B94B">★
    <animate attributeName="opacity" values="0.35;1;0.35" dur="2.5s" begin="{i * 0.25}s" repeatCount="indefinite"/></text>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="100%" role="img" aria-label="Prompt Lab title bar">
  <defs>
    <linearGradient id="barBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFFFFF"/><stop offset="55%" stop-color="#EEF5FC"/><stop offset="100%" stop-color="#E9F7EF"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#3F7FCB"/><stop offset="100%" stop-color="#2E9E6B"/>
    </linearGradient>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="#CFE2F7"/></pattern>
    <clipPath id="barClip"><rect width="1200" height="300" rx="22"/></clipPath>
  </defs>
  <g clip-path="url(#barClip)">
    <rect width="1200" height="300" fill="url(#barBg)"/>
    <rect width="1200" height="300" fill="url(#dots)" opacity="0.9"/>{floaters}
    <path d="{wave}" fill="{BLUE}" opacity="0.18">
      <animateTransform attributeName="transform" type="translate" from="0 0" to="-1200 0" dur="16s" repeatCount="indefinite"/>
    </path>
    <path d="{wave2}" fill="{GREEN}" opacity="0.25">
      <animateTransform attributeName="transform" type="translate" from="-1200 0" to="0 0" dur="12s" repeatCount="indefinite"/>
    </path>
  </g>
  <rect width="1200" height="300" rx="22" fill="none" stroke="#CFE2F7" stroke-width="2"/>
  <path d="M104 78 L104 40 L128 40 L128 78 L152 128 Q156 140 144 140 L88 140 Q76 140 80 128 Z" fill="#FFFFFF" stroke="{BLUE}" stroke-width="3.5" stroke-linejoin="round"/>
  <path d="M88 122 L144 122 L150 134 Q152 138 146 138 L86 138 Q80 138 82 134 Z" fill="{GREEN}" opacity="0.85"/>{bubbles}
  <text x="198" y="150" {FONT} font-size="72" font-weight="800" fill="url(#titleGrad)">Prompt Lab</text>
  <text x="200" y="184" {FONT} font-size="23" fill="{INK}">Test prompts · Tune settings · Learn from feedback</text>{tag_svg}{chips}
  <line x1="852" y1="129" x2="904" y2="129" stroke="{BLUE}" stroke-width="3" stroke-dasharray="6 6">
    <animate attributeName="stroke-dashoffset" from="0" to="-24" dur="1.2s" repeatCount="indefinite"/></line>
  <line x1="982" y1="129" x2="1034" y2="129" stroke="{BLUE}" stroke-width="3" stroke-dasharray="6 6">
    <animate attributeName="stroke-dashoffset" from="0" to="-24" dur="1.2s" repeatCount="indefinite"/></line>{nodes}
  <circle r="7" cx="810" cy="129" fill="#F2B94B" stroke="#FFFFFF" stroke-width="2">
    <animate attributeName="cx" values="810;1120" dur="4s" repeatCount="indefinite"/></circle>{stars}
</svg>
"""


# --------------------------------------------------------------
# 6) Thin animated divider between sections
# --------------------------------------------------------------
def divider():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 30" width="100%" role="img" aria-label="divider">
  <defs><linearGradient id="dv" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="{BLUE}" stop-opacity="0"/><stop offset="50%" stop-color="{BLUE}"/><stop offset="100%" stop-color="{GREEN}" stop-opacity="0"/>
  </linearGradient></defs>
  <path d="M0 15 Q 50 3 100 15 T 200 15 T 300 15 T 400 15 T 500 15 T 600 15 T 700 15 T 800 15 T 900 15 T 1000 15 T 1100 15 T 1200 15"
        fill="none" stroke="url(#dv)" stroke-width="3" stroke-dasharray="14 8">
    <animate attributeName="stroke-dashoffset" from="0" to="-44" dur="2s" repeatCount="indefinite"/>
  </path>
</svg>
"""


# --------------------------------------------------------------
# 7) Four stat cards (numbers come from the project files)
# --------------------------------------------------------------
def stat_cards(values):
    cards = [(values["tweets"], "held-out test tweets", BLUE), (values["techniques"], "prompting techniques", GREEN),
             (values["best"], "best accuracy so far", "#F6C79B"), (values["tabs"], "app tabs, settings on the left", "#C9B6E8")]
    out = ""
    for i, (number, label, color) in enumerate(cards):
        x = 12 + i * 296
        out += f"""
  <g>
    <rect x="{x}" y="14" width="272" height="122" rx="16" fill="#FFFFFF" stroke="#CFE2F7" stroke-width="2"/>
    <rect x="{x}" y="14" width="272" height="9" rx="4" fill="{color}"/>
    <text x="{x + 136}" y="82" text-anchor="middle" {FONT} font-size="46" font-weight="800" fill="{INK}">{number}</text>
    <text x="{x + 136}" y="114" text-anchor="middle" {FONT} font-size="16" fill="{SOFT}">{label}</text>
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{i * 0.12 / 1.6:.3f};{(i * 0.12 + 0.5) / 1.6:.3f};1" dur="1.6s" fill="freeze"/>
  </g>"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 150" width="100%" role="img" aria-label="Project in numbers">{out}
</svg>
"""


# --------------------------------------------------------------
# 8) Journey strip: 7 tasks, a glow travels along them
# --------------------------------------------------------------
def journey():
    tasks = [("1", "Setup"), ("2", "Concepts"), ("3", "Gemini"), ("4", "Prompting"),
             ("5", "Parameters"), ("6", "AI tools"), ("7", "App")]
    fills = ["#EAF3FC", "#DFF5E6", "#FFF6D9", "#F3ECFA", "#FDE3E3", "#EAF3FC", "#DFF5E6"]
    stations = ""
    for i, ((num, name), fill) in enumerate(zip(tasks, fills)):
        x = 90 + i * 170
        stations += f"""
  <circle cx="{x}" cy="90" r="26" fill="{fill}" stroke="{BLUE}" stroke-width="3">
    <animate attributeName="r" values="26;30;26" dur="1.4s" begin="{i * 0.9:.1f}s" repeatCount="indefinite"/>
  </circle>
  <text x="{x}" y="98" text-anchor="middle" {FONT} font-size="22" font-weight="700" fill="{INK}">{num}</text>
  <text x="{x}" y="145" text-anchor="middle" {FONT} font-size="16" fill="{INK}">{name}</text>"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 170" width="100%" role="img" aria-label="The seven tasks of the project">
  <rect width="1200" height="170" rx="18" fill="#FFFFFF" stroke="#CFE2F7"/>
  <line x1="90" y1="90" x2="1110" y2="90" stroke="{BLUE}" stroke-width="4" stroke-dasharray="10 8">
    <animate attributeName="stroke-dashoffset" from="0" to="-36" dur="1.6s" repeatCount="indefinite"/></line>{stations}
  <circle r="9" cx="-20" cy="90" fill="#F2B94B" stroke="#FFFFFF" stroke-width="2">
    <animate attributeName="cx" values="90;1110" dur="6.3s" repeatCount="indefinite"/></circle>
</svg>
"""


# --------------------------------------------------------------
# 9) Footer with waves and a rotating thank-you
# --------------------------------------------------------------
def footer():
    wave = "M0 70 Q 150 40 300 70 T 600 70 T 900 70 T 1200 70 T 1500 70 T 1800 70 T 2100 70 T 2400 70 L2400 140 L0 140 Z"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 140" width="100%" role="img" aria-label="Footer">
  <defs><clipPath id="fc"><rect width="1200" height="140" rx="18"/></clipPath></defs>
  <g clip-path="url(#fc)">
    <rect width="1200" height="140" fill="#F4F9FE"/>
    <path d="{wave}" fill="{BLUE}" opacity="0.2"><animateTransform attributeName="transform" type="translate" from="0 0" to="-1200 0" dur="14s" repeatCount="indefinite"/></path>
    <path d="{wave}" fill="{GREEN}" opacity="0.25" transform="translate(0 14)"><animateTransform attributeName="transform" type="translate" from="-1200 14" to="0 14" dur="10s" repeatCount="indefinite"/></path>
  </g>
  <text x="600" y="52" text-anchor="middle" {FONT} font-size="20" font-weight="600" fill="{INK}">Built as part of the Generative AI course at Red &amp; White Skill Education</text>
  <text x="600" y="84" text-anchor="middle" {FONT} font-size="17" fill="{SOFT}" opacity="1">Thank you for reviewing this project!
    <animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.4;0.5;0.9;1" dur="8s" repeatCount="indefinite"/></text>
  <text x="600" y="84" text-anchor="middle" {FONT} font-size="17" fill="{SOFT}" opacity="0">★ Star the repo if you found it useful ★
    <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.4;0.5;0.9;1" dur="8s" repeatCount="indefinite"/></text>
</svg>
"""



if __name__ == "__main__":
    csv_file = sys.argv[1] if len(sys.argv) > 1 else "experiments/prompting_results.csv"
    save("banner.svg", banner())
    save("title_bar.svg", title_bar())
    save("divider.svg", divider())
    save("journey.svg", journey())
    save("footer.svg", footer())
    save("feedback_loop.svg", feedback_loop())
    save("architecture.svg", architecture())

    # numbers for the stat cards come from the project files
    held_out = "data/held_out_tweets.csv"
    tweets = len(pd.read_csv(held_out)) if os.path.exists(held_out) else "30"
    if os.path.exists(csv_file):
        table = pd.read_csv(csv_file)
        save("results_chart.svg", results_chart(csv_file))
        techniques, best = len(table), "%.2f" % table["accuracy"].max()
    else:
        print("Skipped results_chart.svg (no", csv_file, "yet). Run the notebook Task 4 first.")
        techniques, best = "5", "n/a"
    save("stat_cards.svg", stat_cards({"tweets": tweets, "techniques": techniques,
                                       "best": best, "tabs": "4"}))
