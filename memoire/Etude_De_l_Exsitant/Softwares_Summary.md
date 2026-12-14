# Existing software — summary

Short version of the software study. Each tool's full comparison, with sources, is in its linked file. The combined matrix is in [ComparativeTable.md](ComparativeTable.md).

| Software | Type | Deployment | PCI DSS v4.0.1 | GIE Monétique | Technical collection | AI on evidence |
|---|---|---|---|---|---|---|
| CISO Assistant | Open-source GRC | Cloud / on-prem | Native | ❌ | ❌ None | Early chatbot, local possible |
| Eramba | Open-source GRC | Cloud / on-prem, not fully offline | CSV package | ❌ | PHP scripts (Enterprise, experimental, 5 max.) | ❌ None (MCP read access for external LLMs) |
| Vanta | Commercial SaaS | Cloud only | Native | ❌ | Hourly tests via integrations | Cloud AI agent |
| Drata | Commercial SaaS | Cloud only | Native | ❌ | Daily tests, read-only agent | Cloud AI summaries |
| Prowler | Open-source scanner | Cloud / on-prem | v4.0 technical checks | ❌ | Read-only cloud / SaaS / K8s API checks | Findings chatbot, Ollama possible |
| **Audit Nostra** | **Audit platform** | **SaaS / on-prem** | **Native** | **Native** | **Optional read-only collectors (Method 1)** | **Local, audit-oriented workflow (Method 2)** |

**What none of them does:** GIE Monétique support, and AI analysis of evidence that is local and built into the audit workflow (status + citations + auditor validation).

---

## CISO Assistant (intuitem)
- **Full file:** [CISO-Assistant.md](CISO-Assistant.md) · https://intuitem.com
- **The closest architectural peer:** Django / PostgreSQL / Docker, frameworks as declarative YAML libraries (PCI DSS v4 included), predefined and custom cross-mappings.
- **Multi-tenancy:** logical domains with RBAC.
- **Reports and KPIs:** detailed per-framework report, extensive exports (CSV, XLSX, DOCX), custom KPIs.
- **Limits:** no evidence collectors; the AI is a general-purpose chatbot that does not analyse evidence; AGPL-3.0 licence.
- **For Nostra:** a model for declarative, decoupled frameworks and cross-mapping. Our differences are technical collection, AI analysis of evidence and GIE Monétique.

## Eramba
- **Full file:** [ComparativeTable_Eramba.md](ComparativeTable_Eramba.md) · https://www.eramba.org
- **Classic self-hosted GRC:** internal controls, policies, audit trails; PCI DSS v4.0.1 as an importable CSV package (Community and Enterprise).
- **Not fully offline:** it needs outbound access to Eramba's support server.
- **No multi-tenancy:** one licence per client; the Enterprise licence forbids serving third parties.
- **Weak cross-mapping:** done by hand through shared controls; the mapping feature is being decommissioned.
- **Automation and AI:** at most 5 experimental PHP scripts (Enterprise); no built-in AI, only read-only MCP access for an external LLM.
- **Limits:** many features are Enterprise-only (REST API, custom fields, PDF reports).
- **For Nostra:** shows the gap in multi-client use, automated cross-mapping and evidence collection.

## Vanta
- **Full file:** [Vanta.md](Vanta.md) · https://www.vanta.com
- **Compliance automation, cloud only:** 400+ integrations, hourly automated tests, manual upload for everything else.
- **AI:** a cloud AI agent reviews uploaded evidence against requirements; no local option is documented.
- **Frameworks:** PCI DSS native; custom frameworks by spreadsheet import or AI creation confirmed by a human; evidence pre-mapped across frameworks.
- **Limits:** cloud only, which is incompatible with bank evidence under Algerian law 18-07; per-section exports, no full export.
- **For Nostra:** the reference for "AI reviews evidence + a human confirms", which we do locally.

## Drata
- **Full file:** [Drata.md](Drata.md) · https://drata.com
- **Continuous compliance, cloud only:** daily automated tests, a **read-only agent** on machines, custom JSON tests pushed by API.
- **Frameworks:** PCI DSS v4.0.1 native; shared controls with AI-suggested mapping; custom frameworks by CSV (paid add-on).
- **AI:** cloud AI for test summaries and vendor reviews, not for compliance decisions on evidence.
- **Multi-entity:** workspaces + RBAC, multi-account portal.
- **Limits:** cloud only; no bulk export without the API.
- **For Nostra:** confirms the read-only agent model for Method 1, and the pre-audit evidence package as a report idea.

## Prowler
- **Full file:** [Prowler.md](Prowler.md) · https://prowler.com
- **Technical scanner, open source:** read-only checks on cloud, SaaS and Kubernetes APIs; the same check is mapped to several frameworks (PCI DSS v4.0 among them).
- **Declarative frameworks:** JSON files that link checks to requirements.
- **Multi-tenancy:** isolated organisations + RBAC; an MSP console with one tenant per customer.
- **AI:** a chatbot over the findings, with local LLM support (Ollama).
- **Limits:** technical checks only, with no organisational evidence and no audit workflow.
- **For Nostra:** the closest benchmark for Method 1 (read-only checks mapped to requirements). The MSP model is close to our per-client isolation.
