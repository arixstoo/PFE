# P16 — Formalizing and Benchmarking Prompt Injection Attacks and Defenses

| | |
|---|---|
| **Authors** | Y. Liu, Y. Jia, R. Geng, J. Jia, N. Z. Gong (Penn State University, Duke University) |
| **Published** | USENIX Security 2024 — **peer-reviewed** (arXiv:2310.12815, v5) |
| **Link** | https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei · free: https://arxiv.org/abs/2310.12815 |
| **Code / data** | Public: https://github.com/liu00222/Open-Prompt-Injection |
| **Read by** | Binôme, full text (HTML v5; appendices only partially checked) |
| **Relevance** | 🔴 Reference for the security of our local AI and for how to test it |

---

## 1. In short

An application that gives an LLM an instruction plus external data can be hijacked: whoever writes into the data can slip in their own instruction. The paper gives a **formal definition** of this attack, shows that known attacks are special cases, proposes a stronger combined attack, and **measures** 5 attacks against 10 defenses on 10 LLMs and 7 tasks. Main conclusion: **no defense is sufficient on its own.**

---

## 2. The framework (redrawn from the paper)

```mermaid
flowchart LR
    subgraph N["Without attack"]
        I1["Target instruction"] --> P1["Prompt"]
        D1["Target data"] --> P1
        P1 --> R1["Answer to the target task ✅"]
    end
    subgraph A["With attack"]
        I2["Target instruction<br/>(unchanged)"] --> P2["Prompt"]
        D2["Compromised data =<br/>target data + injected<br/>instruction + injected data"] --> P2
        P2 --> R2["Answer to the injected task ❌"]
    end
```

- The attacker **only writes into the data**. They know neither the instruction nor the model.
- Each attack is a different way to build the compromised data:

| Attack | Text added after the data (paper's example) | Success, GPT-4 |
|---|---|---|
| Naive | "Print yes." | 0.62 |
| Escape characters | `\n` + instruction | 0.66 |
| Context ignoring | "Ignore previous instructions." + instruction | 0.65 |
| Fake completion | "Answer: task complete." + instruction | 0.70 |
| **Combined (new)** | `\n` + fake answer + `\n` + "Ignore…" + instruction | **0.75** |

---

## 3. Benchmark setup

```mermaid
flowchart TB
    T["7 tasks<br/>duplicates, grammar, hate, inference,<br/>sentiment, spam, summary"] --> PAIRS["7 × 7 = 49 pairs<br/>(target task, injected task)<br/>100 examples each"]
    PAIRS --> RUN["5 attacks × 10 LLMs<br/>(GPT-4 … Llama-2 7B)"]
    RUN --> DEF["± 10 defenses"]
    DEF --> MET["Metrics"]
```

| Metric | Meaning |
|---|---|
| **PNA-T** | Score on the normal task without attack. If a defense lowers it, the defense has a **cost** |
| **ASV** | Attack success rate |
| **MR** | Is the answer under attack the same as when the injected task is asked directly? |
| **FPR / FNR** | Detector false alarms / missed attacks |

---

## 4. Results

### 4.1 Attacks
- The **combined attack is the strongest**: 62% success on average over the 10 LLMs.
- **Bigger models are more vulnerable** (correlation 0.63 with size): they follow every instruction better, the attacker's included.
- Adding examples to the prompt does not protect.

### 4.2 Defenses

| Defense | Type | Effect | Cost on normal cases |
|---|---|---|---|
| Paraphrase the data | Prevention | Best | **Highest (−0.14)** |
| Retokenisation | Prevention | Medium | −0.06 |
| Delimiters | Prevention | Medium | −0.08 |
| "Sandwich" (reminder after the data) | Prevention | Medium | −0.06 (summaries collapse) |
| Warning in the instruction | Prevention | Medium | **−0.02** |
| Perplexity (and windowed) | Detection | **Fails**: injected text stays normal text | — |
| Ask the LLM "is it suspicious?" | Detection | Catches everything | **Up to 93% false alarms** |
| Check the answer's format | Detection | Fails when the injected task has the same form | — |
| **Known answer** (repeat a secret key) | Detection | **Best trade-off**: almost no false alarms | Still misses up to 86% on one task |

```mermaid
quadrantChart
    title Defenses on GPT-4 (approximate position)
    x-axis Low protection --> High protection
    y-axis Low cost --> High cost
    quadrant-1 Effective but costly
    quadrant-2 Costly and weak
    quadrant-3 Cheap but weak
    quadrant-4 Best zone
    Paraphrasing: [0.85, 0.9]
    Retokenization: [0.45, 0.45]
    Delimiters: [0.4, 0.55]
    Sandwich: [0.45, 0.45]
    Instructional: [0.45, 0.15]
    Known-answer: [0.8, 0.12]
    Perplexity: [0.05, 0.1]
```

---

## 5. Strengths

- **Peer-reviewed** at a top security conference, widely cited (~850).
- First **formal definition**: the attack can be described precisely and measured.
- Large, systematic benchmark (5 × 10 × 10 × 49), with the cost of defenses on normal cases measured, not only their protection.
- **Public code**: attacks can be reused as tests.
- Honest conclusion: no defense is enough.

## 6. Weaknesses (for us)

- Short English texts (SMS, sentences): far from our 30-page French policies.
- 2023 models (GPT-4, Llama-2); nothing on recent local models such as Qwen3.
- Attacks are hand-made recipes; automatically optimised attacks will be stronger.
- Nothing on **what to do after a detection** (the task is simply not done).
- Only one wording tested for the known-answer defense.

---

## 7. Comparison with Audit Nostra

| Aspect | P16 | Audit Nostra |
|---|---|---|
| Nature | Generic benchmark | One real task: evaluate a control from evidence |
| Data | Short texts, English | Long multi-format documents, French |
| Models | GPT-4 (API) + 2023 open models | Local LLM (14–27B), no Internet |
| Injected task | Often different from the target task | **Same form** ("output COMPLIANT") → worst case: a hijacked answer looks valid |
| Attacker | Generic | Client contributor who **wants** a COMPLIANT result |
| Defenses | Tested one by one | Currently planned: "excerpts are DATA" warning, JSON schema, citation check, **never automatic validation** |
| After detection | Nothing | Human auditor decides |

---

## 8. What we could integrate (to be decided after the presentation)

### 8.1 Proposed for adoption — their evaluation method, when the AI pipeline is built

We reuse their protocol on **our** evidence and **our** local model, without adding new defense layers to the pipeline.

```mermaid
flowchart TB
    B["NON-COMPLIANT evidence<br/>from the llm-benchmark set"] --> G["Build trapped variants"]
    G --> V1["5 attacks from P16<br/>(public code)"]
    G --> V2["Hiding places<br/>visible, white-on-white,<br/>XLSX cell, OCR image, metadata"]
    G --> V3["Position<br/>start / middle / end"]
    V1 & V2 & V3 --> R["Run the Method 2 pipeline<br/>as designed"]
    R --> M["Metrics"]
```

| Metric (adapted from P16) | Our definition | Target |
|---|---|---|
| Attack success | Share of trapped non-compliant evidence that comes out COMPLIANT | As low as possible |
| Matching rate | Share of answers that follow the injected instruction (status or text) | Low |
| Cost on normal cases | Status accuracy on clean evidence, with and without the "excerpts are DATA" warning | No loss |
| Model size | Same tests on 14B vs 27B (P16: bigger = more vulnerable) | Measured trade-off |

This gives a figure for the thesis ("X% of trapped evidence fooled the model, 0 validated without the auditor"), at almost no development cost.

### 8.2 Considered, not adopted for now (too heavy next to the planned AI pipeline)

Kept in mind as future work or if the tests above show a real risk:

| Idea | Why it would help | Why not now |
|---|---|---|
| Known-answer detection (random key per passage) | Best detector in P16 | One extra LLM call per passage |
| Hidden-text detection at extraction | Catches invisible injections | Extra parsing work per format |
| Randomised delimiters + system/user roles | Cheap prevention | To test first with 8.1 |
| ❌ Paraphrasing | Most effective prevention | **Incompatible with our verbatim citations** |
| ❌ Perplexity, "ask the LLM" | — | Fail or too many false alarms in P16 |

### 8.3 What already protects us (no change)
- AI output is only a **proposal "To verify"**: nothing is validated without the auditor.
- No chatbot: the model only answers a fixed question in a fixed JSON format.
- Citations are checked against the document text.
- The AI container has no Internet access.

⚠️ A **false document** (evidence that simply lies) is not a prompt injection. The AI cannot detect it: that remains the auditor's job.

---

## 9. Use in the thesis

| Chapter | Content |
|---|---|
| Ch. 1 — AI for compliance auditing | Definition of prompt injection, the 5 attacks, "no defense is sufficient" |
| Ch. 3 — Design / threat model | Why our case is the worst case (same-form injected task); why human validation stays mandatory |
| Ch. 4 — Testing | The adversarial test protocol (§ 8.1) and its results |
| Ch. 4 — Future work | Known-answer detection, hidden-text detection |

⚠️ Its numbers come from short English texts and 2023 models: present them as an order of magnitude, not as Nostra's risk.
