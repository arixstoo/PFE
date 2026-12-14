# P13 — Enabling Large Language Models to Generate Text with Citations (ALCE)

| | |
|---|---|
| **Authors** | T. Gao, H. Yen, J. Yu, D. Chen (Princeton University) |
| **Published** | EMNLP 2023, pp. 6465–6488 — **peer-reviewed** · arXiv:2305.14627 |
| **Link** | https://doi.org/10.18653/v1/2023.emnlp-main.398 · free: https://arxiv.org/abs/2305.14627 |
| **Code / data** | Public: https://github.com/princeton-nlp/ALCE |
| **Read by** | Rahim (draft) + full text check |
| **Relevance** | 🔴 Shows that "the cited passage exists" is not enough: it must also **support** the statement |

---

## 1. In short

ALCE is a benchmark for LLMs that answer a question **with citations** to retrieved passages ([1], [2]). It measures answer quality and **citation quality** separately, using an NLI model to check that cited passages really support each statement. Main finding: even the best models leave about **half** of their answers without full support on the hardest dataset.

---

## 2. How it works (redrawn from the paper)

### 2.1 Task (paper's Fig. 1)

```mermaid
flowchart LR
    Q["Question"] --> RET["Retriever<br/>GTR / BM25<br/>top-100 passages"]
    CORP[("Corpus<br/>passages of 100 words")] --> RET
    RET --> K["Top-k passages<br/>[1] … [5]"]
    K --> LLM["LLM"]
    Q --> LLM
    LLM --> ANS["Answer<br/>statement 1 [1][2]<br/>statement 2 [3]"]
```

### 2.2 Citation check (paper's Fig. 3)

```mermaid
flowchart TB
    S["Statement s3 cites [2][4][5]"] --> R{"Do [2]+[4]+[5] together<br/>support s3? (NLI)"}
    R -->|no| R0["Citation recall = 0<br/>statement not supported"]
    R -->|yes| R1["Citation recall = 1"]
    R1 --> P{"For each citation:<br/>useless if it supports nothing alone<br/>AND the others are enough without it"}
    P --> PR["Citation precision"]
```

- **Citation recall**: is each statement supported by its citations taken together?
- **Citation precision**: are there irrelevant citations?
- The automatic check agrees with humans **85%** of the time for recall, 78% for precision.

### 2.3 Prompting strategies compared (from Rahim's draft)

| Strategy | What goes into the prompt | Flow |
|---|---|---|
| **VANILLA** | Top-k passages, verbatim | One pass |
| SUMM | ChatGPT summaries of the top-10 passages | One pass |
| SNIPPET | Extracted spans of the top-10 passages | One pass |
| INTERACT | Summaries, full text shown on demand ("Check: Document [i]") | Several steps |
| INLINESEARCH | No passages; the model searches during writing | Several steps |
| CLOSEDBOOK + POSTCITE | No passages; citations added afterwards | One pass + post-hoc |
| + RERANK | Generate 4 answers, keep the best-cited one | 4× cost |

---

## 3. Results (ChatGPT, ASQA dataset)

| Strategy | Citation recall | Citation precision |
|---|---|---|
| **VANILLA (5 passages)** | 73.6 | 72.5 |
| VANILLA + RERANK | **84.8** | **81.6** |
| SUMM (10 passages) | 68.9 | 61.8 |
| SNIPPET (10 passages) | 65.3 | 57.4 |
| INLINESEARCH | 58.3 | 58.2 |
| CLOSEDBOOK + POSTCITE | **26.7** | 26.7 |

```mermaid
flowchart LR
    A["Verbatim passages in the prompt<br/>(VANILLA)"] -->|"best simple method"| OK["73.6"]
    B["Answer first, cite afterwards<br/>(POSTCITE)"] -->|"collapse"| KO["26.7"]
    C["Summaries / snippets"] -->|"more passages but<br/>less faithful citations"| MID["65–69"]
```

- On ELI5 (open questions), only about **50%** of answers are fully supported.
- Open models cite much worse: LLaMA-13B 10.6, Vicuna-13B 51.1, LLaMA-2-70B-Chat 62.9 (ASQA recall).
- More passages do not help ChatGPT (citation quality stops improving at 3 passages); instructions + 1–2 examples help.

---

## 4. Strengths

- Peer-reviewed (EMNLP 2023), very cited (~1 200), public code and data.
- Separates **"is the answer right?"** from **"do the citations support it?"**.
- Automatic citation check, validated against human judgment.
- Clear comparison of prompting strategies, with a simple winner (verbatim passages in the prompt).

## 5. Weaknesses (for us)

- Open questions on Wikipedia / Reddit, in English: not compliance.
- The NLI checker (T5-11B) is heavy for a local server and cannot detect **partial** support.
- 2023 models; open models were small (13B) and weak at citing.
- Correctness metrics (long answers) do not transfer to a status; the citation metrics do.

---

## 6. Comparison with Audit Nostra

| Aspect | ALCE | Audit Nostra (planned) |
|---|---|---|
| Output | Long text with [n] citations | Status + justification with [E1], [E2] |
| Passages in prompt | Verbatim, top-k | Verbatim extracts with ID and page (top-k from pgvector) |
| Citation check | **Support** (NLI entailment) | **Existence** (the quoted extract is in the document) |
| Compression | Tested (SUMM / SNIPPET): hurts citations | None planned |
| Post-hoc citations | Tested: very bad | Not used (citations come with the answer) |
| Model | ChatGPT / GPT-4 / 13–70B open | Local 14–27B |

---

## 7. What we could integrate (to be decided after the presentation)

### Option A — Check that the citation supports the criterion, not only that it exists

```mermaid
flowchart LR
    R["LLM answer<br/>criterion C1 = satisfied [E3]"] --> X{"Does E3 exist<br/>in the document?"}
    X -->|no| BAD["Invalid citation"]
    X -->|yes| Y{"Does E3 support C1?<br/>(small local NLI model<br/>or second LLM call)"}
    Y -->|no| WEAK["Unsupported → confidence ↓<br/>flagged for the auditor"]
    Y -->|yes| OK["Supported citation"]
```

The existence check (already planned) stays as a cheap first filter. The support check adds one model call per cited criterion.

### Option B — Measure citation recall / precision in the benchmark
Add the two ALCE citation metrics to llm-benchmark, next to status accuracy and the false-COMPLIANT rate. Validate the automatic check on a small sample labelled by us.

### Option C — Design rules confirmed by the paper (no extra cost)
- Put **verbatim** passages in the prompt; do not summarise evidence before analysis.
- Never let the model decide first and cite afterwards.
- Keep k small (3–5 good passages beat 20).
- Give 1–2 examples in the prompt.

---

## 8. Use in the thesis

| Chapter | Content |
|---|---|
| Ch. 1 — AI reliability | Citation quality ≠ answer quality; ~50% unsupported answers |
| Ch. 3 — Design | Verbatim passages, no post-hoc citations, small k |
| Ch. 4 — Testing | Citation recall / precision in our evaluation (if option B adopted) |

⚠️ Its results are on open questions, not compliance: use them as an order of magnitude.
