# P9 — Automated Implementation of Windows-related Security-Configuration Guides

| | |
|---|---|
| **Authors** | P. Stöckle (TU Munich), B. Grobauer (Siemens), A. Pretschner (TU Munich) |
| **Published** | IEEE/ACM ASE 2020, pp. 598–610 — **peer-reviewed** |
| **Link** | https://doi.org/10.1145/3324884.3416540 · free: https://arxiv.org/abs/2209.08936 |
| **Code / data** | Step-by-step repositories `tum-i22/disa-windows-server-2016` and `-2019`; main code "planned" |
| **Read by** | Binôme, full text (HTML v1) |
| **Relevance** | 🟡 Supports a design choice of Method 1; its core is outside our scope |

---

## 1. In short

Hardening guides (CIS Benchmarks, DISA STIG) describe Windows settings in prose. The paper extracts the setting and its value from this text using hand-written language rules, checks them against Microsoft's catalogue of settings (ADMX), then **applies** them automatically (GPO, PowerShell, secedit, auditpol). Checking compliance is left to existing SCAP scanners.

---n

## 2. How it works (redrawn from the paper)

```mermaid
flowchart LR
    G["Guide text<br/>CIS / DISA STIG"] --> E["1. Extraction<br/>language patterns (NLTK)<br/>→ setting path + value"]
    K[("Knowledge base<br/>ADMX templates<br/>+ secedit / audit settings")] --> V
    E --> V["2. Verification<br/>path exists? value allowed?<br/>→ hints if not"]
    V -->|"error"| H["Human correction<br/>(with suggestions)"] --> V
    V -->|"OK"| L["3. Low-level mechanism<br/>registry / secedit / auditpol"]
    L --> C["4. Code<br/>JSON, GPO backup,<br/>PowerShell library"]
    C --> I["5. Apply / check / revert<br/>rule by rule"]
```

Example from the paper: the rule "Apply UAC restrictions to local accounts on network logons = Enabled" becomes the registry value `LocalAccountTokenFilterPolicy = 0`.

---

## 3. Results

| Measure (DISA Windows Server 2016, 274 rules) | Value |
|---|---|
| Rules that can be checked automatically | **207 / 274** (≈ 76%) |
| Rules that cannot (process, documentation…) | 67 / 274 (≈ 24%) |
| Automated after manual correction | **200 / 207** |
| Manual corrections needed | 27 rules |
| Time for the whole guide | ≈ 20 min (correction times are assumptions) |
| Correctness on 12 CIS guides (vs. official checks) | 97.6% overall (95–100% per guide) |

```mermaid
pie title DISA Windows Server 2016 — 274 rules
    "Automated after correction" : 200
    "Automatable, not automated" : 7
    "Not automatable" : 67
```

⚠️ The abstract's "83% without manual effort" has no clear base: the text also gives 63%, 90%, 96.6% and 97% depending on how rules are counted. Only cite 207/274 and 200/207.

---

## 4. Strengths

- Peer-reviewed, at a recognised software-engineering conference.
- Concrete link between a written rule and a technical setting (path, type, allowed value).
- Settings are checked against an official catalogue before use, and the tool suggests fixes for typos.
- Honest about limits: some official checks (OVAL) turn out to be **wrong**.
- Shows that even the most technical guide has about **24% of rules that cannot be automated**.

## 5. Weaknesses (for us)

- Its core is **NLP extraction + applying settings**. Our Method 1 uses **predefined, read-only** commands (decision taken during the internship). We extract nothing and change nothing.
- The extraction works **only** because CIS and DISA are written in a very repetitive style (the authors say so). PCI DSS is written in normal language and often leaves values to the organisation.
- Windows only.
- Figures that do not match between the abstract and the body.
- Cited about 15 times: low impact.

---

## 6. Comparison with Audit Nostra

| Aspect | P9 | Audit Nostra — Method 1 |
|---|---|---|
| Goal | **Apply** hardening settings | **Check** settings for an audit |
| Source of rules | Extracted automatically from the guide text | Written and reviewed by hand (closed library) |
| Access to the target | Write (GPO, registry) | **Read-only** |
| Scope | Windows | AD, Linux, Windows |
| Framework | CIS, DISA STIG | PCI DSS v4.0.1, GIE Monétique |
| Rule format | Setting path + value + mechanism | `field` + `op` + `value` on normalised collector output |
| Checking | Left to SCAP/OVAL scanners | It is our product |

---

## 7. What we could integrate (to be decided after the presentation)

The paper does **not** change our Method 1 design. It can support it in three ways:

```mermaid
flowchart TB
    P9["P9"] --> U1["1. Justify the closed library<br/>automatic extraction only works on<br/>repetitive guides; PCI DSS is not one"]
    P9 --> U2["2. 'Not automatable' flag<br/>~24% even in DISA → each control says<br/>explicitly if it goes to Method 2 or 3"]
    P9 --> U3["3. Test every rule<br/>official checks can be wrong →<br/>one compliant + one non-compliant lab machine"]
```

| Use | Concretely | Where |
|---|---|---|
| Justify predefined commands | One paragraph in the Method 1 design choice | Thesis Ch. 3 |
| "Not automatable" flag | A field in the framework format; feeds the table "Automatable / AI-assisted / Manual" | `connaissances/Methodes_Evaluation_et_IA_Locale.md` |
| Lab tests | Each command + rule tested on a compliant and a non-compliant machine before entering the library | Thesis Ch. 4 (tests) |

Related point (not from P9): PCI DSS 2.2.1 requires configuration standards consistent with industry hardening standards (CIS, NIST). When PCI DSS gives no value, our rules can take the value from a **CIS Benchmark**, and cite CIS directly.

---

## 8. Use in the thesis

| Chapter | Content |
|---|---|
| Ch. 3 — Design (Method 1) | Why a closed, hand-written library rather than automatic extraction |
| Ch. 4 — Testing | Rules tested on lab machines; "checks can be wrong" |

⚠️ Do not present it as the basis of our Method 1: a reader of the paper would see that we do neither NLP nor applying settings.
