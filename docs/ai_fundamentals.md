<p align="center"><a href="../README.md"><img src="assets/banner.svg" alt="Prompt Lab" width="620"></a></p>

# AI fundamentals

`Doc 1 of 7` · `Task 2` · [🏠 README](../README.md)

> [!NOTE]
> **In one minute:** AI is the big idea. Machine learning, deep learning and generative AI are smaller circles inside it. Everything on this page is a **DRAFT** written in simple words. Rewrite it in **your own words** before you submit.

## 1. The big picture

```mermaid
flowchart TB
  subgraph AI["Artificial Intelligence (AI): machines doing smart tasks"]
    subgraph ML["Machine Learning (ML): learns patterns from data"]
      subgraph DL["Deep Learning (DL): many-layer neural networks"]
        GEN["Generative AI: creates new text, images, code"]
      end
    end
  end
```

| Term | Simple meaning | Everyday example |
|---|---|---|
| **AI** | Computers doing tasks that need human-like thinking | A chess program |
| **ML** | The computer learns rules from examples, so nobody writes the rules | Spam filter in your mail |
| **DL** | ML with very big neural networks (many layers) | Face unlock on a phone |
| **GenAI** | DL models that **create** new content | Gemini writing a reply |
| **BI** | Reports about what **already happened** | A Power BI sales dashboard |
| **AGI** | A machine that can learn *any* human task (does not exist yet) | Science fiction, for now |
| **Agentic AI** | An AI that plans steps and uses tools to reach a goal | An assistant that books a trip |

## 2. Ten real products

| Product | Best label | Why |
|---|---|---|
| Gemini | GenAI (built with DL) | Writes new text from a prompt |
| Midjourney | GenAI | Creates images |
| Gmail spam filter | ML | Learns spam patterns from labelled mail |
| Netflix recommendations | ML | Predicts what you may watch next |
| Phone face unlock | DL | A neural network recognises your face |
| Stockfish chess engine | AI | Searches moves with rules (classic AI) |
| Power BI dashboard | BI | Shows past data, learns nothing |
| Tesla Autopilot | DL | Neural networks read camera images |
| Claude Code / AutoGPT-style tools | Agentic AI | Plans, uses tools, checks results |
| Google Translate | DL | Neural translation models |

## 3. BI vs GenAI

| Question | Business Intelligence | Generative AI |
|---|---|---|
| Main job | Show what **happened** | **Create** something new |
| Input | Clean tables | Text, images, almost anything |
| Output | Charts and numbers | Text, code, images |
| Same answer every time? | Yes | Not always (see [parameter analysis](parameter_analysis.md)) |
| Example | Power BI sales report | Gemini summarising a report |

## 4. AGI and Agentic AI

- **AGI (draft):** an AI that could learn and do *any* thinking task a person can. Today's tools are **narrow**: very good at some tasks, weak at others.
- **Agentic AI (draft):** an AI that does not only answer, it **acts**: it makes a plan, calls tools, looks at the result and tries again.

```mermaid
flowchart LR
  A[Goal] --> B[Make a plan] --> C[Pick a tool] --> D[Do the step] --> E{Goal reached?}
  E -- no --> B
  E -- yes --> F[Stop and report]
```

**Two risks (draft):**
1. **Wrong action with real effects:** the agent may send an email or delete a file by mistake.
2. **Data leaks:** connected tools may expose private data.

<details>
<summary>💡 Why this project is "GenAI" but not "agentic"</summary>

Prompt Lab only answers one prompt at a time and a **human** decides what happens next (rating, improving the prompt). It never plans or uses tools on its own, so it is GenAI, not agentic AI.
</details>

## ✍️ Your turn (answer in your own words)

- [ ] Explain, in 3 lines, why ML is *inside* AI and not the other way round.
- [ ] Pick one product from the table and say why the label fits. Can it have **two** labels?
- [ ] In your own words, what makes a system "agentic"?
- [ ] Write one more risk of agentic AI that is not listed above.

---
<p align="center">[⬅ README](../README.md) &nbsp;|&nbsp; [Layers, dimensions and the feedback loop ➡](layers_dimensions.md)</p>
