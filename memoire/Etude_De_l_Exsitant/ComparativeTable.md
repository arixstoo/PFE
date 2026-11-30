## 3. Comparative Matrix

| **Evaluation Criteria**                  | **CISO Assistant**                                                                                                                                                                                                                                                                                                   | **Eramba**                                                                                                                                                                                                                                       | **Vanta**                                                                                                                                                                                                                                       | **ServiceNow GRC** | **Prowler / OpenSCAP** | **Audit Nostra**                                        |
| ---------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ | ---------------------- | ------------------------------------------------------- |
| **Deployment Model**                     | Cloud / On-Premise <sup>[\[1\]](https://intuitem.gitbook.io/ciso-assistant/installation/deployment-methods/local) [\[2\]](https://intuitem.com/trial)</sup>                                                                                                                                                          | Cloud (Enterprise) / On-Premise (not fully offline) <sup>[\[12\]](https://www.eramba.org/get-community) [\[13\]](https://www.eramba.org/get-enterprise)</sup>                                                                                    | Cloud (SaaS) only <sup>[\[26\]](https://aws.amazon.com/marketplace/pp/prodview-5ophamrbfxt44) [\[27\]](https://www.vanta.com/products/grc)</sup>                                                                                                |                    |                        | SaaS / On-Prem                                          |
| **Specialization**                       | Governance, risk, and compliance platform <sup>[\[3\]](https://intuitem.gitbook.io/ciso-assistant)</sup>                                                                                                                                                                                                             | Governance, risk, and compliance platform <sup>[\[14\]](https://www.eramba.org/)</sup>                                                                                                                                                           | Security monitoring, risk management and compliance automation <sup>[\[28\]](https://www.vanta.com/)</sup>                                                                                                                                      |                    |                        | Audit Management & Compliance Automation                |
| **Multi-Tenancy**                        | Multi-domain using logical RBAC <sup>[\[4\]](https://intuitem.gitbook.io/ciso-assistant/concepts/foundations/domains)</sup>                                                                                                                                                                                          | None (one license per client); group-based visibility <sup>[\[15\]](https://discussions.eramba.org/t/question-deploy-eramba-as-saas-provider/3156) [\[16\]](https://www.eramba.org/learning/courses/78)</sup>                                    | Cloud SaaS + RBAC; Workspaces (one instance per business unit or subsidiary) <sup>[\[29\]](https://help.vanta.com/en/articles/11345360-getting-started-with-workspaces)</sup>                                                                   |                    |                        | Physical Silo + Entity RBAC                             |
| **Framework Decoupling & Extensibility** | Declarative extensible libraries <sup>[\[5\]](https://intuitem.gitbook.io/ciso-assistant/contributing/framework)</sup>                                                                                                                                                                                               | CSV-importable packages; custom fields (Enterprise) <sup>[\[17\]](https://www.eramba.org/learning/courses/87) [\[18\]](https://www.eramba.org/learning/courses/85)</sup>                                                                         | Custom frameworks via spreadsheet import or human-confirmed AI creation <sup>[\[30\]](https://help.vanta.com/en/articles/11345497-creating-custom-frameworks)</sup>                                                                             |                    |                        | Extensible & decoupled                                  |
| **Specific PCI DSS v4.0.1 Support**      | Native <sup>[\[6\]](https://github.com/intuitem/ciso-assistant-community/blob/fc607867f3a6de1710c52342919721e57ec01074/backend/library/libraries/pcidss-4_0.yaml)</sup>                                                                                                                                              | Importable CSV package <sup>[\[17\]](https://www.eramba.org/learning/courses/87)</sup>                                                                                                                                                           | Native <sup>[\[31\]](https://www.vanta.com/products/pci-dss) [\[32\]](https://help.vanta.com/en/articles/11345804-pci-4-0-frequently-asked-questions)</sup>                                                                                     |                    |                        | Native                                                  |
| **Specific GIE Monétique Support**       | None                                                                                                                                                                                                                                                                                                                 | None                                                                                                                                                                                                                                             | None                                                                                                                                                                                                                                            |                    |                        | Native                                                  |
| **Frameworks Cross-Mapping**             | Pre-defined & custom YAML mappings <sup>[\[7\]](https://intuitem.gitbook.io/ciso-assistant/concepts/catalog/mappings)</sup>                                                                                                                                                                                          | Manual via shared controls (mapping feature being decommissioned) <sup>[\[17\]](https://www.eramba.org/learning/courses/87) [\[19\]](https://www.eramba.org/learning/courses/28)</sup>                                                           | Pre-mapped evidence across frameworks, AI-suggested mapping <sup>[\[33\]](https://www.vanta.com/collection/grc/multi-framework-cross-mapping)</sup>                                                                                             |                    |                        | Configurable engine with automated coverage calculation |
| **Automated Evidence Collection**        | None (no native collectors)                                                                                                                                                                                                                                                                                          | No dedicated collectors identified; custom PHP scripts (Enterprise, experimental, max. 5) <sup>[\[20\]](https://www.eramba.org/learning/courses/77)</sup>                                                                                        | Hourly automated tests via integrations and API; manual upload otherwise <sup>[\[34\]](https://www.vanta.com/resources/automated-evidence-collection-for-compliance-all-you-need-to-know)</sup>                                                 |                    |                        | Dedicated optional Read-Only Collectors                 |
| **Local AI Evidence Analysis**           | Nascent local/general chatbot <sup>[\[8\]](https://github.com/intuitem/ciso-assistant-community/blob/fc607867f3a6de1710c52342919721e57ec01074/backend/chat/ARCHITECTURE.md) [\[9\]](https://github.com/intuitem/ciso-assistant-community/blob/fc607867f3a6de1710c52342919721e57ec01074/backend/chat/README.md)</sup> | None identified; read-only MCP for external LLMs (experimental) <sup>[\[21\]](https://www.eramba.org/learning/courses/91)</sup>                                                                                                                  | Cloud AI Agent reviews uploaded evidence against requirements; no local option documented <sup>[\[35\]](https://www.helpnetsecurity.com/2025/06/11/vanta-ai-agent/)</sup>                                                                       |                    |                        | Audit-oriented local automated workflow                 |
| **Automated Report Generation**          | Framework-level detailed report <sup>[\[10\]](https://intuitem.gitbook.io/ciso-assistant/features/framework-report)</sup>                                                                                                                                                                                            | Widget-based section/item PDF reports (Enterprise) <sup>[\[22\]](https://www.eramba.org/learning/courses/105)</sup>                                                                                                                              | Framework-filtered compliance report, scheduled sharing, gap assessment PDF <sup>[\[36\]](https://help.vanta.com/en/articles/11345500-vanta-reports) [\[37\]](https://help.vanta.com/en/articles/14998654-exporting-your-data-from-vanta)</sup> |                    |                        | Audit-level detailed report.                            |
| **Data/Campaign Exportability**          | Extensive (CSV, XLSX, DOCX, ...) <sup>[\[10\]](https://intuitem.gitbook.io/ciso-assistant/features/framework-report)</sup>                                                                                                                                                                                           | CSV / PDF views; JSON REST API (Enterprise) <sup>[\[23\]](https://www.eramba.org/learning/courses/86) [\[24\]](https://www.eramba.org/learning/courses/103)</sup>                                                                                | Per-section exports (CSV, XLSX, PDF, ZIP); no full export <sup>[\[37\]](https://help.vanta.com/en/articles/14998654-exporting-your-data-from-vanta)</sup>                                                                                       |                    |                        | Extensive (Tailored for MNA's needs)                    |
| **Metrics & KPIs**                       | Visualizations & Custom KPIs <sup>[\[11\]](https://intuitem.gitbook.io/ciso-assistant/features/metrics)</sup>                                                                                                                                                                                                        | 200+ built-in charts & status trends; no custom statuses in Community <sup>[\[22\]](https://www.eramba.org/learning/courses/105) [\[23\]](https://www.eramba.org/learning/courses/86) [\[25\]](https://www.eramba.org/learning/courses/38)</sup> | Dashboards and charts; custom KPIs <sup>[\[36\]](https://help.vanta.com/en/articles/11345500-vanta-reports)</sup>                                                                                                                |                    |                        | Comparative and pre-defined KPIs                        |

---
\[1\] https://intuitem.gitbook.io/ciso-assistant/installation/deployment-methods/local

\[2\] https://intuitem.com/trial

\[3\] https://intuitem.gitbook.io/ciso-assistant

\[4\] https://intuitem.gitbook.io/ciso-assistant/concepts/foundations/domains

\[5\] https://intuitem.gitbook.io/ciso-assistant/contributing/framework

\[6\] https://github.com/intuitem/ciso-assistant-community/blob/fc607867f3a6de1710c52342919721e57ec01074/backend/library/libraries/pcidss-4_0.yaml

\[7\] https://intuitem.gitbook.io/ciso-assistant/concepts/catalog/mappings

\[8\] https://github.com/intuitem/ciso-assistant-community/blob/fc607867f3a6de1710c52342919721e57ec01074/backend/chat/ARCHITECTURE.md

\[9\] https://github.com/intuitem/ciso-assistant-community/blob/fc607867f3a6de1710c52342919721e57ec01074/backend/chat/README.md

\[10\] https://intuitem.gitbook.io/ciso-assistant/features/framework-report

\[11\] https://intuitem.gitbook.io/ciso-assistant/features/metrics

\[12\] https://www.eramba.org/get-community

\[13\] https://www.eramba.org/get-enterprise

\[14\] https://www.eramba.org/

\[15\] https://discussions.eramba.org/t/question-deploy-eramba-as-saas-provider/3156

\[16\] https://www.eramba.org/learning/courses/78

\[17\] https://www.eramba.org/learning/courses/87

\[18\] https://www.eramba.org/learning/courses/85

\[19\] https://www.eramba.org/learning/courses/28

\[20\] https://www.eramba.org/learning/courses/77

\[21\] https://www.eramba.org/learning/courses/91

\[22\] https://www.eramba.org/learning/courses/105

\[23\] https://www.eramba.org/learning/courses/86

\[24\] https://www.eramba.org/learning/courses/103

\[25\] https://www.eramba.org/learning/courses/38

\[26\] https://aws.amazon.com/marketplace/pp/prodview-5ophamrbfxt44

\[27\] https://www.vanta.com/products/grc

\[28\] https://www.vanta.com/

\[29\] https://help.vanta.com/en/articles/11345360-getting-started-with-workspaces

\[30\] https://help.vanta.com/en/articles/11345497-creating-custom-frameworks

\[31\] https://www.vanta.com/products/pci-dss

\[32\] https://help.vanta.com/en/articles/11345804-pci-4-0-frequently-asked-questions

\[33\] https://www.vanta.com/collection/grc/multi-framework-cross-mapping

\[34\] https://www.vanta.com/resources/automated-evidence-collection-for-compliance-all-you-need-to-know

\[35\] https://www.helpnetsecurity.com/2025/06/11/vanta-ai-agent/

\[36\] https://help.vanta.com/en/articles/11345500-vanta-reports

\[37\] https://help.vanta.com/en/articles/14998654-exporting-your-data-from-vanta