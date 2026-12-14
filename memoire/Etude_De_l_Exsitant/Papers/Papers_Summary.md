# Research papers — what we take from each

Only the ideas we keep for Audit Nostra. Each paper's full file (summary, diagrams, strengths and weaknesses, comparison) is linked.

| # | Paper | Venue | What we take |
|---|---|---|---|
| P4 | Legal Compliance Automation with LLMs | IEEE RE 2024 | An LLM judgment on paragraph-level (or larger) passages |
| P5 | IntelliAudit | arXiv 2026 (preprint) | Symmetric escalation, status rules, auditor re-evaluation, normalised and embedded evidence |
| P9 | Windows Security-Configuration Guides | IEEE/ACM ASE 2020 | Justifies predefined commands for Method 1 |
| P13 | ALCE: Text with Citations | EMNLP 2023 | Keep k small |
| P16 | Prompt Injection Attacks and Defenses | USENIX Security 2024 | Risk bounded by design and measured with their protocol |

---

## P4: Rethinking Legal Compliance Automation: Opportunities with LLMs
- **Paper:** Hassani et al. · IEEE RE 2024 · https://arxiv.org/abs/2404.14356 · [full file](P04_Legal_Compliance_LLM.md)
- **An LLM instead of strict deterministic checks** for document evidence. Hand-written rules, similarity matching and classifiers cannot tell partial from full compliance, and they do not explain their decision. An LLM can do both.
- **Paragraph-level (or larger) passages, not single sentences.** With whole paragraphs the score rises by up to +40 points (GPT-4: 41% → 81%). For us, one passage is one section or paragraph together with its heading.

## P5: IntelliAudit: Using LLMs to Evaluate Audit Controls
- **Paper:** Wilson et al. · arXiv 2026 · https://arxiv.org/abs/2608.07688 · [full file](P05_IntelliAudit.md)
- **Idea:** AI agents decide whether the evidence for a control is sufficient. The output is a status, the cited evidence and an explanation, and a human reviews it.

**Paper's workflow.** Only adverse verdicts get a second opinion, so the system can only become more lenient. Yet 13 of the 15 human corrections were stricter.

```mermaid
flowchart LR
    A["Auditor"] -->|COMPLIANT| D1["Done"]
    A -->|"PARTIAL / NON_COMPLIANT"| DF["Defender"]
    DF -->|"agrees"| D2["Done"]
    DF -->|"disagrees"| J["Judge<br/>or INSUFFICIENT"]
    D1 & D2 & J --> H["Human feedback"] -->|"re-adjudication"| J
```

**Nostra's workflow with what we take (①–④):**

```mermaid
flowchart LR
    UP["Evidence<br/>PDF / DOCX / XLSX"] --> N["① Normalise + chunk<br/>keep file · page · row"]
    N --> E["① Embeddings<br/>BGE-M3 → pgvector"]
    E --> R["Top 3–5<br/>passages"]
    R --> A["Auditor"]
    A -->|"PARTIEL / NON_CONFORME"| DF["② Defender"]
    A -->|CONFORME| CH["② Challenger"]
    DF & CH -->|agree| S["③ Status rules"]
    DF & CH -->|disagree| J["② Judge<br/>or INSUFFISANT"]
    J --> S
    S --> V{"Auditor<br/>validates"}
    V -->|"④ re-evaluate<br/>+ comment"| J
    V -->|decision| L["Logged"]
```

- **① Normalisation + embeddings:** each document is cut into sections and each spreadsheet into rows, keeping the origin of every chunk so that a citation points to an exact page or row.
- **② Symmetric escalation:** every verdict is challenged, CONFORME included, because for PCI DSS a false CONFORME is the worst error. This costs 2 LLM calls per control, or 3 when the agents disagree.
- **③ Status rules:** only the Judge can return INSUFFISANT, the status must follow from the criteria, and missing evidence is always listed.
- **④ Re-evaluation:** the auditor's comment goes to the Judge, the old and new proposals are shown side by side, and the auditor decides.

## P9: Automated Implementation of Windows Security-Configuration Guides
- **Paper:** Stöckle et al. · ASE 2020 · https://arxiv.org/abs/2209.08936 · [full file](P09_Windows_Configuration_Guides.md)
- **Justifies predefined commands for Method 1, rather than automatic generation.** Even with a dedicated NLP pipeline, only 207 of 274 DISA rules could be checked automatically, and some official checks were wrong. A closed library of verified read-only commands is more reliable and easier to audit than commands generated from the text of the standard.

## P13: Enabling LLMs to Generate Text with Citations (ALCE)
- **Paper:** Gao et al. · EMNLP 2023 · https://arxiv.org/abs/2305.14627 · [full file](P13_ALCE_Citations.md)
- **Keep k small:** 3 to 5 good passages in the prompt work better than 20. Adding more passages does not give better citations.

## P16: Formalizing and Benchmarking Prompt Injection Attacks and Defenses
- **Paper:** Liu et al. · USENIX Security 2024 · https://arxiv.org/abs/2310.12815 · [full file](P16_Prompt_Injection.md)
- **No additional defenses stacked from P16.** In Nostra the impact of a successful injection is limited by design:
  - the model has no tools and no network access;
  - its output is constrained to a JSON schema;
  - its citations are checked against the document;
  - an auditor must validate every result.
- **The residual risk is measured, not assumed to be zero.** That risk is a misleading proposal, such as a false COMPLIANT with real but irrelevant citations. It is measured with P16's protocol: trapped evidence variants, attack success rate and the cost on normal cases.
- **Threats considered, and how the design answers them:**

| Threat | Answer in Nostra |
|---|---|
| Injection leading to arbitrary execution | No tools or function calls, no network. The output is forced into a fixed schema, so the damage is limited to the status and justification fields, which the auditor validates. The AI output never selects or triggers Method 1 commands. |
| Resource exhaustion on the AI pipeline (SaaS) | Per-client rate limit and file checks (type, size, page count, archive bombs). Plus a cap on output tokens, timeouts on AI tasks, and a per-client quota in the queue so that one client cannot block the shared GPU. |
| Cross-organisation data leak | Least privilege and per-client isolation with row-level security, applied to the evidence chunks and embeddings as well. Workers use a database role that cannot bypass RLS. Retrieval filters by client and by audit, so the prompt only ever contains that client's own evidence. |
| Falsified evidence | Not an attack on the AI. It is handled by the audit process: auditor sampling, interviews, and cross-checks with Method 1 technical results. A citation proves that a passage exists in the file, not that the file is authentic. |
| Text hidden in a document (white text, tiny font, metadata) | The AI reads text that the auditor does not see when opening the file. Each cited extract is shown on its page, and text that is not visible on the page is flagged. |
| Unsafe rendering of AI output | The output is plain text everywhere. In the web review screen it is escaped, with no Markdown or HTML rendering and a strict CSP. In the Excel report every AI-generated cell is written as text, so that a cell starting with `=`, `+`, `-` or `@` is never run as a formula. |
