# P5 — IntelliAudit: Using Large Language Models to Evaluate Audit Controls

| | |
|---|---|
| **Authors** | A. Wilson, S. Moradi Sabet, D. Shakimov, P. Shahrivar, M. R. Bagheri, D. Konenkamp, M. A. Tayebi (Simon Fraser University, Amirkabir University, TELUS, Coca-Cola) |
| **Published** | arXiv:2608.07688, August 2026 — **preprint, not peer-reviewed** |
| **Link** | https://arxiv.org/abs/2608.07688 |
| **Code / data** | "Supplementary archive" mentioned, no public link |
| **Read by** | Binôme + Rahim (draft with the paper's figures), full text (HTML v1) |
| **Relevance** | 🔴 The closest academic work to our Method 2 (AI evidence analysis) |

---

## 1. In short

IntelliAudit uses an LLM to decide whether a set of audit evidence (policies, records, PDFs, spreadsheets) is **sufficient** to satisfy an ISO 27001 control. It outputs a status, the cited evidence, a justification and remediation advice. Three agents (Auditor, Defender, Judge) review each other only when needed. Six practising auditors rated the results.

---

## 2. How it works (redrawn from the paper)

### 2.1 Evidence indexing and adaptive search (paper's Figure 2)

```mermaid
flowchart TB
    subgraph OFF["Offline indexing"]
        EV["Organisational evidence<br/>DOC / PDF / TXT / XLSX"] --> EX["Extract, normalise & chunk<br/>with source lineage"]
        EX --> X1["Excel MCP<br/>row-level search"]
        EX --> X2["Document MCP<br/>chunk-level search"]
        EX --> X3["Semantic vector store<br/>ChromaDB"]
    end
    subgraph ON["Online adaptive search"]
        ROLE["Auditor / Defender / Judge"] --> CR["Control r_j + agent role"]
        CR --> S1["1. Plan evidence query"]
        S1 --> S2["2. Retrieve from three indexes<br/>(≤ 15 each, threshold 0.35)"]
        S2 --> S3["3. Hybrid merge + deduplication"]
        S3 --> S4["4. Evaluate coverage"]
        S4 -.->|"follow-up query"| S1
        S4 -->|stop| BUN["Evidence bundle<br/>content, score, provenance"]
    end
    X1 & X2 & X3 -.-> S2
```

Each agent runs this loop (up to 4 rounds for the Auditor, 3 for the others). The LLM is Claude Sonnet 4.6; embeddings are OpenAI `text-embedding-3-small`.

### 2.2 Assessment workflow (paper's Figure 1)

```mermaid
flowchart LR
    subgraph AU["Auditor — primary assessment"]
        A1["Plan → Search → Dedup → Evaluate"] --> A2["Status y_A<br/>+ explanation + evidence"]
        A2 --> A3{"Compliant?"}
    end
    subgraph DE["Defender — search for mitigating evidence"]
        D1["Plan → Search → Dedup → Evaluate"] --> D2["Status y_D<br/>+ explanation + evidence"]
        D2 --> D3{"y_D ≠ y_A ?"}
    end
    subgraph JU["Judge — independent adjudication"]
        J1["Plan → Search → Dedup → Evaluate"] --> J2["SYNTHESIZE<br/>final status, explanation, evidence"]
    end
    A3 -->|yes| DONE1["Done"]
    A3 -->|no| D1
    D3 -->|no| DONE2["Done"]
    D3 -->|yes| J1
    DONE1 & DONE2 & J2 --> HF["Human feedback<br/>clarifications, corrections,<br/>additional context, scope issues"]
    HF -->|"re-adjudication"| J1
```

### 2.3 Statuses

| Status | Meaning | Who can give it |
|---|---|---|
| COMPLIANT | All criteria supported | Auditor, Defender, Judge |
| PARTIAL | Some criteria supported, others not | Auditor, Defender, Judge |
| NON_COMPLIANT | Evidence shows the control is not met | Auditor, Defender, Judge |
| INSUFFICIENT_EVIDENCE | Cannot conclude (abstention) | **Judge only** |

---

## 3. Evaluation and results

- **Data:** 4 simulated organisations × 12 assessment units (14 ISO 27001 controls) = 48 cases. Documents are partly synthetic, and each case is set up as compliant, semi-compliant or non-compliant.
- **Raters:** group A = 6 practising auditors (27 reviews); group B = people preparing for an audit (301 ratings). Scale 1–5.

| Measure | Mean (SD) |
|---|---|
| Understanding of the control | 3.92 (0.83) |
| Factual accuracy | 3.75 (1.04) |
| Evidence sufficiency | **3.20** (1.32) — weakest point |
| Usefulness | 3.84 (1.10) |

```mermaid
flowchart LR
    subgraph J["Judge (5 of 48 cases)"]
        J1["3 status changes"] --> J2["3 / 3 stricter"]
    end
    subgraph H["Human feedback (27 reviews)"]
        H1["15 status changes"] --> H2["13 / 15 stricter<br/>9 started COMPLIANT<br/>none ended COMPLIANT"]
    end
```

**Failure modes reported:** too narrow assumptions about the required evidence (e.g. demanding a RACI matrix), conclusions drawn from part of a spreadsheet, evidence attached to the wrong control, statuses that were too permissive.

---

## 4. Strengths

- The research problem is the same as ours: **is the evidence sufficient?**, with an output of status + justification + citations, and the human decides.
- Clear formalisation: status, cited evidence bundle and explanation, plus 3 traceability rules (every claim is cited, missing evidence is stated, the status follows from the explanation).
- **INSUFFICIENT_EVIDENCE** is a real abstention, separate from NON_COMPLIANT.
- Agents are escalated selectively, so the extra cost stays small (Judge used in 10% of cases).
- Real auditors were involved in the evaluation.
- Its failure modes give us ready-made test cases.

## 5. Weaknesses

- **Preprint**, not peer-reviewed.
- **Cloud LLM and embeddings** (Claude, OpenAI). For bank evidence this is not acceptable for us (confidentiality, Algerian law 18-07).
- **No ground truth**: no accuracy, no F1, no confusion matrix. Only 1–5 ratings.
- Judge results rest on **5 hand-picked cases**.
- Only the Defender reviews again, and only adverse findings. The system can only be corrected **towards leniency**, while its observed errors were too lenient.
- No prompts, no timing or cost figures, no code.
- ISO 27001 only. Other frameworks (PCI DSS is cited) are claimed to work but were not tested.

---

## 6. Comparison with Audit Nostra

| Aspect | IntelliAudit | Audit Nostra (planned) |
|---|---|---|
| Framework | ISO 27001, 14 controls | PCI DSS v4.0.1 + GIE Monétique, ~300 controls, cross-mapping |
| LLM | Claude Sonnet 4.6 (API) | Local LLM (Ollama / vLLM), no Internet |
| Embeddings | OpenAI (cloud) | BGE-M3 (local) + pgvector |
| Retrieval | Semantic + lexical, iterative | Semantic, single pass |
| Agents | Auditor → Defender → Judge | Single LLM call |
| Statuses | C / P / NC / INSUFFICIENT | CONFORME / PARTIEL / NON_CONFORME / INSUFFISANT |
| Output checks | Rules stated, not enforced in code | JSON schema + citation check + confidence score |
| Human role | Feedback sent to the Judge | Accept / modify / reject / ask for evidence |
| Technical collection | None | Method 1 (predefined read-only commands) |
| Evaluation | Human ratings only | Ground truth (llm-benchmark): accuracy, F1, **false-COMPLIANT rate** |

---

## 7. What we could integrate (to be decided after the presentation)

### Option A — Symmetric agent escalation
A second agent challenges **every** first verdict: a Defender for adverse ones (as in the paper), and a **Challenger** (our addition) for COMPLIANT ones. A Judge decides only when the two disagree.

```mermaid
flowchart TB
    START["Control + retrieved passages"] --> AUD["🔍 Auditor<br/>C / P / NC"]
    AUD -->|"PARTIAL or NON_COMPLIANT"| DEF["🛡️ Defender<br/>compensating evidence?"]
    AUD -->|"COMPLIANT"| CHA["⚠️ Challenger<br/>anything missing?"]
    DEF --> CMP{"Same status?"}
    CHA --> CMP
    CMP -->|yes| MERGE["Merge evidence + rationales"]
    CMP -->|no| JUD["⚖️ Judge<br/>decides or INSUFFICIENT"]
    MERGE --> OUT["Existing checks → proposal 'To verify'"]
    JUD --> OUT
```

Why: the paper's own corrections were all stricter, and for PCI DSS a **false COMPLIANT** is the worst error. Cost: 2 LLM calls per control, 3 when the agents disagree (to measure on our GPU).

### Option B — Status rules
- INSUFFICIENT is given **by the Judge only**, so the model cannot abstain out of convenience.
- The status must follow from the criteria. The platform checks this and sends inconsistent answers back to the model.
- Missing evidence is always listed, never counted as compliant.

```mermaid
flowchart LR
    C["CONFORME<br/>all criteria met and cited"]
    P["PARTIEL<br/>some met, others not or unknown"]
    NC["NON CONFORME<br/>at least one criterion clearly not met"]
    I["INSUFFISANT<br/>cannot conclude — Judge only"] --> R["Pre-filled evidence request"]
```

### Option C — Re-evaluation requested by the auditor

```mermaid
sequenceDiagram
    participant A as Auditor
    participant P as Platform
    participant J as Judge (AI)
    P->>A: Proposal COMPLIANT + citations
    A->>P: "Re-evaluate: no plan test in 2026"
    P->>J: Proposal + evidence + comment
    J-->>P: New proposal PARTIAL
    P->>A: Old and new side by side
    A->>P: Final decision
    P->>P: Log: before, comment, after, decision
```

The auditor keeps the final say. The log shows how often re-evaluations change the status, and in which direction.

### Other ideas noted (lower priority)
- Hybrid search (semantic + full-text PostgreSQL), run in several rounds with a limited number of searches.
- Spreadsheets indexed row by row (file, sheet, row).
- Prerequisites between controls (no evaluation if the prerequisite fails).
- Evaluation with MNA auditors on a 1–5 scale, added to our ground-truth metrics.

### Impact if adopted

| Document | Change |
|---|---|
| `connaissances/Methodes_Evaluation_et_IA_Locale.md` | Agents in the Method 2 pipeline, INSUFFISANT reserved to the Judge |
| `conception/Architecture_Technique.md` | AI analysis sequence with the agents |
| `conception/Modele_de_Donnees.md` | `AIAnalysis`: agents called, Judge used, feedback, parent analysis |
| `conception/Backlog_User_Stories.md` | New story "re-evaluate with comment" |
| `connaissances/Bibliographie.md` | New reference |

---

## 8. Use in the thesis

| Chapter | Content |
|---|---|
| Ch. 1 — AI for compliance auditing | Closest related work: what it does, its results, its limits (cloud LLM, no ground truth) |
| Ch. 2 — Existing solutions | "Academic prototypes" next to the commercial tools |
| Ch. 3 — Design | Statuses, agents, re-evaluation (if adopted) |
| Ch. 4 — Testing | Comparison of our ground-truth metrics with its human ratings |

⚠️ Always cite it as a **preprint**. Its figures are 1–5 ratings, not accuracy.
