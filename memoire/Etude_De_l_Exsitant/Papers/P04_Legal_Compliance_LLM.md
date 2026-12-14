# P4 — Rethinking Legal Compliance Automation: Opportunities with Large Language Models

| | |
|---|---|
| **Authors** | S. Hassani, M. Sabetzadeh, D. Amyot (University of Ottawa), J. Liao (New Software) |
| **Published** | IEEE RE 2024, RE@Next! track (short vision paper) — **peer-reviewed** · arXiv:2404.14356 |
| **Link** | https://doi.org/10.1109/re59067.2024.00051 · free: https://arxiv.org/abs/2404.14356 |
| **Code / data** | Dataset and scripts linked in the paper (bit.ly links) |
| **Read by** | Rahim (draft) + full text check |
| **Relevance** | 🔴 Supports two choices of our Method 2: paragraph-level passages and a "decision + justification" output |

---

## 1. In short

The paper checks whether Data Processing Agreements (DPAs) comply with GDPR Article 28 (46 rules). It shows that the traditional methods fall short and that a **generative LLM, given whole paragraphs instead of single sentences**, gives much better decisions **with a justification**. Results are explicitly called preliminary.

---

## 2. How it works (redrawn from the paper)

### 2.1 Approach overview (paper's Fig. 1)

```mermaid
flowchart LR
    DOC["Regulatory artifact<br/>(the DPA to check)"] --> C1["❶ Content chunking<br/>paragraphs, split at headings"]
    C1 --> PAS["Passages"]
    RULES["Compliance rules<br/>R1 … R46"] --> C2
    TPL["Prompt template"] --> C2
    PAS --> C2["❷ Prompt construction"]
    C2 --> PR["Prompt"]
    HP["Hyperparameters"] --> C3
    FT["Fine-tuning data<br/>(optional)"] --> C3
    PR --> C3["❸ LLM-based<br/>compliance checking"]
    C3 --> REP["Compliance report<br/>decision + explanation + justification"]
```

### 2.2 Prompt (paper's Fig. 2)

| Part | Sentence level ❶ | Paragraph level ❷ |
|---|---|---|
| Passage | One sentence | The whole paragraph, with its heading |
| Template | "You are a legal expert… answer only with the rule ID (e.g. R5), or R99 if none… then give your rationale" | Same, but "judge the {text} **within its {context}**" |
| Rules | R1 "The DPA shall contain the controller's identity…" … R46 | Same |

### 2.3 The strategies compared

| Strategy | Idea | Limit named by the paper |
|---|---|---|
| 1. Metadata / rules | Extract metadata, apply hand-written rules | Rigid, costly, breaks when the law changes |
| 2. Embedding similarity | Compare text and rule vectors | Misses legal nuance, no explanation |
| 3. BERT classifier | Classify each sentence | Cannot tell partial from full compliance, no explanation |
| **LLM (this paper)** | Zero-shot generative LLM on paragraphs | Preliminary results |

---

## 3. Results

| Model | Sentence level | Paragraph level | Gain |
|---|---|---|---|
| GPT-3.5-Turbo | 30% | 63% | +33 pts |
| Mixtral-8x7B | 33% | 69% | +36 pts |
| GPT-4 | 41% | **81%** | **+40 pts** |

- Small models (Phi-2, Mistral-7B, Zephyr-7B) **do not follow the output format**, even after fine-tuning.
- BERT baseline: F1 67% on two frequent rules; GPT-4's lowest F1 > 80% (the paper itself calls this comparison "tentative").
- Cost: about $0.27 per DPA with GPT-4; ~0.7 s per paragraph.

---

## 4. Strengths

- Peer-reviewed (RE 2024), with a clear and simple pipeline (Fig. 1).
- Shows with figures that **context matters**: going from sentences to paragraphs adds up to +40 points.
- Argues for a **decision with justification** rather than a bare classification, as we do (decision D10 "no chatbot").
- Warns that **small models do not respect the output format**.
- Close to our case: a document checked against a list of rules.

## 5. Weaknesses

- **Preliminary**: only mean accuracy, no per-rule F1, no repeated runs, dataset size not given.
- Binary labels (satisfied / not satisfied): no partial, no "insufficient evidence".
- No retrieval (RAG): the whole paragraph is given to the model.
- Justifications are not checked (no citation check, no expert review yet).
- Best results with cloud models (GPT-4); Mixtral-8x7B is the only good open model.
- GDPR / DPAs only.

---

## 6. Comparison with Audit Nostra

| Aspect | P4 | Audit Nostra (planned) |
|---|---|---|
| Document | DPA (contract) | Security evidence (policies, procedures, exports) |
| Rules | GDPR Art. 28, 46 rules | PCI DSS / GIE controls with criteria |
| Passages | Paragraphs split at headings | Passages with page / section (Docling) |
| Selection of passages | None (whole paragraph) | RAG: BGE-M3 + pgvector |
| Model | GPT-4 / Mixtral (cloud or large) | Local LLM 14–27B |
| Output | Rule ID + rationale (free text) | JSON: status, criteria, citations, missing elements, confidence |
| Labels | Satisfied / not satisfied | Conforme / Partiel / Non conforme / Insuffisant |
| Justification check | None | Citations checked against the document |

---

## 7. What we could integrate (to be decided after the presentation)

```mermaid
flowchart TB
    P4["P4"] --> U1["1. Structure-aware passages<br/>cut at headings / sections,<br/>keep the heading in the passage"]
    P4 --> U2["2. Justify 'status + justification'<br/>instead of a classifier"]
    P4 --> U3["3. Test the output format early<br/>small models break it →<br/>schema check + 1 retry"]
    P4 --> U4["4. Benchmark: sentence vs paragraph<br/>passages on our evidence"]
```

| Idea | Concretely | Where |
|---|---|---|
| Passages cut at headings | Docling already gives sections: keep one section (or paragraph + its heading) per passage | Method 2 pipeline, extraction step |
| Status + justification | Cite P4 to justify decision D10 | Thesis Ch. 1 and Ch. 3 |
| Output format | Measure the rate of invalid JSON per model in llm-benchmark | Benchmark |
| Context size test | Compare small passages vs sections on our ground truth | Benchmark (thesis Ch. 4) |

---

## 8. Use in the thesis

| Chapter | Content |
|---|---|
| Ch. 1 — AI for compliance | Limits of traditional methods (3 strategies) and the LLM approach |
| Ch. 3 — Design | Why passages follow the document structure; why the output is a justified decision |
| Ch. 4 — Testing | Our own sentence-vs-section comparison and invalid-output rate |

⚠️ Call the results **preliminary**, as the authors do.
