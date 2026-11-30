| **Evaluation Criteria** | **CISO Assistant** | **Eramba** |
| --- | --- | --- |
| **Deployment Model** | Cloud / On-Premise <sup>[\[9\]](https://intuitem.gitbook.io/ciso-assistant/installation/deployment-methods/local)</sup> | Cloud (Enterprise) / On-Premise, not fully offline <sup>[\[11\]](https://www.eramba.org/get-community) [\[12\]](https://www.eramba.org/get-enterprise)</sup> |
| **Specialization** | Governance, risk, and compliance platform <sup>[\[8\]](https://intuitem.gitbook.io/ciso-assistant)</sup> | Governance, risk, and compliance platform <sup>[\[13\]](https://www.eramba.org/)</sup> |
| **Multi-Tenancy** | Multi-domain using logical RBAC <sup>[\[7\]](https://intuitem.gitbook.io/ciso-assistant/concepts/foundations/domains)</sup> | None (one license per organization); group-based record visibility <sup>[\[14\]](https://discussions.eramba.org/t/question-deploy-eramba-as-saas-provider/3156) [\[16\]](https://www.eramba.org/learning/courses/78)</sup> |
| **Asset Decoupling & Extensibility** | Declarative extensible libraries <sup>[\[10\]](https://intuitem.gitbook.io/ciso-assistant/contributing/framework)</sup> | CSV-importable packages; custom fields (Enterprise) <sup>[\[18\]](https://www.eramba.org/learning/courses/87) [\[17\]](https://www.eramba.org/learning/courses/85)</sup> |
| **Specific PCI DSS v4.0.1 Support** | Native <sup>[\[6\]](https://github.com/intuitem/ciso-assistant-community/blob/fc607867f3a6de1710c52342919721e57ec01074/backend/library/libraries/pcidss-4_0.yaml)</sup> | Importable official CSV package <sup>[\[18\]](https://www.eramba.org/learning/courses/87)</sup> |
| **Specific GIE Monétique Support** | None | None identified <sup>[\[18\]](https://www.eramba.org/learning/courses/87)</sup> |
| **Frameworks Cross-Mapping** | Pre-defined and extensible<sup>[\[4\]](https://intuitem.gitbook.io/ciso-assistant/concepts/catalog/mappings)</sup> | Manual, through shared controls; mapping feature being decommissioned <sup>[\[18\]](https://www.eramba.org/learning/courses/87) [\[19\]](https://www.eramba.org/learning/courses/28)</sup> |
| **Automated Compliance Scripts (Method 1)** | CLI / Webhooks | PHP scripts (Enterprise, experimental, 5 max.) <sup>[\[20\]](https://www.eramba.org/learning/courses/77)</sup> |
| **Local AI Evidence Analysis (Method 2)** | Nascent local chatbot <sup>[\[1\]](https://github.com/intuitem/ciso-assistant-community/blob/fc607867f3a6de1710c52342919721e57ec01074/backend/chat/ARCHITECTURE.md) [\[2\]](https://github.com/intuitem/ciso-assistant-community/blob/fc607867f3a6de1710c52342919721e57ec01074/backend/chat/README.md)</sup> | None identified; read-only MCP access for external LLMs (experimental) <sup>[\[21\]](https://www.eramba.org/learning/courses/91)</sup> |
| **Automated Report Generation** | Framework-level detailed report <sup>[\[5\]](https://intuitem.gitbook.io/ciso-assistant/features/framework-report)</sup> | Widget-based section and item reports, PDF (Enterprise) <sup>[\[22\]](https://www.eramba.org/learning/courses/105)</sup> <sup>[\[A\]](#instance-checks)</sup> |
| **Data/Campaign Exportability** | Extensive (CSV, XLSX, DOCX, ...) <sup>[\[5\]](https://intuitem.gitbook.io/ciso-assistant/features/framework-report)</sup> | CSV / PDF views; REST API in JSON (Enterprise) <sup>[\[23\]](https://www.eramba.org/learning/courses/86) [\[24\]](https://www.eramba.org/learning/courses/103)</sup> |
| **Metrics & KPIs** | Visualizations & Custom KPIs <sup>[\[3\]](https://intuitem.gitbook.io/ciso-assistant/features/metrics)</sup> | 200+ built-in charts, status-based trends; limited dashboard in Community <sup>[\[22\]](https://www.eramba.org/learning/courses/105) [\[23\]](https://www.eramba.org/learning/courses/86) [\[25\]](https://www.eramba.org/learning/courses/38)</sup> <sup>[\[B\]](#instance-checks)</sup> |

Eramba sources consulted on 30 November 2026. Unless an edition is stated, the capability is documented without an edition restriction.

## Evidence for the Eramba column

| Criterion | Source | Quote |
| --- | --- | --- |
| Deployment Model | [\[11\] eramba Community](https://www.eramba.org/get-community) | “Outbound access to support-v3.eramba.org. eramba cannot run fully offline.” |
| Deployment Model | [\[12\] eramba Enterprise](https://www.eramba.org/get-enterprise) | “Hosted by eramba in the EU or the US.” |
| Specialization | [\[13\] eramba home page](https://www.eramba.org/) | “eramba: Free, Open GRC and Compliance Software” |
| Multi-Tenancy | [\[14\] Forum: Deploy eramba as SaaS provider (2023)](https://discussions.eramba.org/t/question-deploy-eramba-as-saas-provider/3156) | “you would need to acquire one license per client.” |
| Multi-Tenancy | [\[16\] Access Management](https://www.eramba.org/learning/courses/78) | “By default, users can see only items assigned to their department groups, provided they have permission to access the module.” |
| Multi-Tenancy (license) | [\[15\] Terms and Conditions (Enterprise on-premises, V1.91, 25 Nov 2026)](https://www.eramba.org/terms-and-conditions) | “use the Software on behalf of or make it available to any third party (listed among prohibited uses)” |
| Extensibility | [\[18\] Compliance Management (package list)](https://www.eramba.org/learning/courses/87) | “Alternatively, create your own package and import it” |
| Extensibility | [\[17\] Customization](https://www.eramba.org/learning/courses/85) | “Customizations are available in both on-premise and cloud deployments, and are available in Enterprise only.” |
| PCI DSS v4.0.1 | [\[18\] Compliance Management (package list)](https://www.eramba.org/learning/courses/87) | “PCI DSS V4.0.1 (entry in the list of packages ready to download and import as CSV)” |
| PCI DSS v4.0.1 | [\[18\] Compliance Management (package list)](https://www.eramba.org/learning/courses/87) | “These packages are available in both Community and Enterprise editions.” |
| GIE Monétique | [\[18\] Compliance Management (package list)](https://www.eramba.org/learning/courses/87) | No quote. |
| Cross-Mapping | [\[18\] Compliance Management (package list)](https://www.eramba.org/learning/courses/87) | “trying to “map” one requirement to another (not to mention more than two) is not realistic.” |
| Cross-Mapping | [\[19\] GRC Templates](https://www.eramba.org/learning/courses/28) | “The Compliance Mapping feature is very limited and will be decommissioned. From release 3.31.0, new customers and those who have never used it will not have the feature available.” |
| Method 1 | [\[20\] Automations](https://www.eramba.org/learning/courses/77) | “Automations in eramba allow users to run custom PHP code directly within eramba.” |
| Method 1 | [\[20\] Automations](https://www.eramba.org/learning/courses/77) | “Each Enterprise installation is limited to a maximum of five automation scripts across all modules.” |
| Method 1 | [\[20\] Automations](https://www.eramba.org/learning/courses/77) | “While fully functional, this feature is still experimental.” |
| Method 2 | [\[21\] LLM & AI (MCP)](https://www.eramba.org/learning/courses/91) | “Eramba does not have an LLM Provider, is all managed by whatever LLM you use.” |
| Method 2 | [\[21\] LLM & AI (MCP)](https://www.eramba.org/learning/courses/91) | “Your LLM client will only be allowed to read data from Eramba, not write it.” |
| Reports | [\[22\] Graphical Reports](https://www.eramba.org/learning/courses/105) | “You can download reports in PDF format.” |
| Reports | [\[22\] Graphical Reports](https://www.eramba.org/learning/courses/105) | “Create your own report templates using widgets” |
| Export | [\[23\] User Interface: Views and Filters](https://www.eramba.org/learning/courses/86) | “Exporting to PDF/CSV” |
| Export | [\[24\] REST APIs](https://www.eramba.org/learning/courses/103) | “REST APIs are only available in the Enterprise edition, both on-premise and SaaS.” |
| Metrics & KPIs | [\[23\] User Interface: Views and Filters](https://www.eramba.org/learning/courses/86) | “eramba offers over 200 charts” |
| Metrics & KPIs | [\[22\] Graphical Reports](https://www.eramba.org/learning/courses/105) | “Every module in eramba allows you to display over-time charts based on your own defined status.” |
| Metrics & KPIs | [\[25\] Dynamic Status](https://www.eramba.org/learning/courses/38) | “Community includes predefined statuses, but you cannot create custom statuses or build your own status conditions.” |

<a id="instance-checks"></a>
