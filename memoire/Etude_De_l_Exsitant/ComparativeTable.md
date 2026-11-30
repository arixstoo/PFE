## 3. Comparative Matrix

| **Evaluation Criteria**                  | **CISO Assistant**                                                                                                                                                                                                                                                                                                   | **Eramba**                                                                                                                                                                                                                                       | **Vanta**                                                                                                                                                                                                                                       | **Drata**                                                                                                                                                                                                                                                                                                                                                                                                                   | **ServiceNow GRC** | **Prowler / OpenSCAP** | **Audit Nostra**                                        |
| ---------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ | ---------------------- | ------------------------------------------------------- |
| **Deployment Model**                     | Cloud / On-Premise <sup>[\[1\]](https://intuitem.gitbook.io/ciso-assistant/installation/deployment-methods/local) [\[2\]](https://intuitem.com/trial)</sup>                                                                                                                                                          | Cloud (Enterprise) / On-Premise (not fully offline) <sup>[\[12\]](https://www.eramba.org/get-community) [\[13\]](https://www.eramba.org/get-enterprise)</sup>                                                                                    | Cloud (SaaS) only <sup>[\[26\]](https://aws.amazon.com/marketplace/pp/prodview-5ophamrbfxt44) [\[27\]](https://www.vanta.com/products/grc)</sup>                                                                                                | Cloud (SaaS); no on-premise option documented <sup>[\[38\]](https://aws.amazon.com/marketplace/pp/prodview-3xw4sjqv2pb22)</sup>                                                                                                                                                                                                                                                                                             |                    |                        | SaaS / On-Prem                                          |
| **Specialization**                       | Governance, risk, and compliance platform <sup>[\[3\]](https://intuitem.gitbook.io/ciso-assistant)</sup>                                                                                                                                                                                                             | Governance, risk, and compliance platform <sup>[\[14\]](https://www.eramba.org/)</sup>                                                                                                                                                           | Security monitoring, risk management and compliance automation <sup>[\[28\]](https://www.vanta.com/)</sup>                                                                                                                                      | Continuous control monitoring and compliance automation <sup>[\[38\]](https://aws.amazon.com/marketplace/pp/prodview-3xw4sjqv2pb22)</sup>                                                                                                                                                                                                                                                                                   |                    |                        | Audit Management & Compliance Automation                |
| **Multi-Tenancy**                        | Multi-domain using logical RBAC <sup>[\[4\]](https://intuitem.gitbook.io/ciso-assistant/concepts/foundations/domains)</sup>                                                                                                                                                                                          | None (one license per client); group-based visibility <sup>[\[15\]](https://discussions.eramba.org/t/question-deploy-eramba-as-saas-provider/3156) [\[16\]](https://www.eramba.org/learning/courses/78)</sup>                                    | Cloud SaaS + RBAC; Workspaces (one instance per business unit or subsidiary) <sup>[\[29\]](https://help.vanta.com/en/articles/11345360-getting-started-with-workspaces)</sup>                                                                   | Cloud SaaS + RBAC; Workspaces per business unit; multi-account portal for MSSPs (MIM) <sup>[\[39\]](https://help.drata.com/en/articles/8332694-rbac-workspace-manager-role) [\[40\]](https://help.drata.com/en/articles/17232884-understand-accounts-workspaces-and-mim) [\[41\]](https://help.drata.com/en/articles/9677750-mim-dashboard)</sup>                                                                           |                    |                        | Physical Silo + Entity RBAC                             |
| **Framework Decoupling & Extensibility** | Declarative extensible libraries <sup>[\[5\]](https://intuitem.gitbook.io/ciso-assistant/contributing/framework)</sup>                                                                                                                                                                                               | CSV-importable packages; custom fields (Enterprise) <sup>[\[17\]](https://www.eramba.org/learning/courses/87) [\[18\]](https://www.eramba.org/learning/courses/85)</sup>                                                                         | Custom frameworks via spreadsheet import or human-confirmed AI creation <sup>[\[30\]](https://help.vanta.com/en/articles/11345497-creating-custom-frameworks)</sup>                                                                             | Custom frameworks via CSV import (add-on) <sup>[\[42\]](https://help.drata.com/en/articles/6346623-custom-framework) [\[43\]](https://help.drata.com/en/articles/16630433-framework-mapping-agent-ai-assisted-control-mapping-for-custom-frameworks)</sup>                                                                                                                                                                  |                    |                        | Extensible & decoupled                                  |
| **Specific PCI DSS v4.0.1 Support**      | Native <sup>[\[6\]](https://github.com/intuitem/ciso-assistant-community/blob/fc607867f3a6de1710c52342919721e57ec01074/backend/library/libraries/pcidss-4_0.yaml)</sup>                                                                                                                                              | Importable CSV package <sup>[\[17\]](https://www.eramba.org/learning/courses/87)</sup>                                                                                                                                                           | Native <sup>[\[31\]](https://www.vanta.com/products/pci-dss) [\[32\]](https://help.vanta.com/en/articles/11345804-pci-4-0-frequently-asked-questions)</sup>                                                                                     | Native <sup>[\[44\]](https://help.drata.com/en/articles/11725681-pci-dss-v4-0-1-checklist) [\[45\]](https://help.drata.com/en/articles/10670101-pci-dss-v4-0-1-updates-what-you-need-to-know)</sup>                                                                                                                                                                                                                         |                    |                        | Native                                                  |
| **Specific GIE Monétique Support**       | None                                                                                                                                                                                                                                                                                                                 | None                                                                                                                                                                                                                                             | None                                                                                                                                                                                                                                            | None identified                                                                                                                                                                                                                                                                                                                                                                                                             |                    |                        | Native                                                  |
| **Frameworks Cross-Mapping**             | Pre-defined & custom YAML mappings <sup>[\[7\]](https://intuitem.gitbook.io/ciso-assistant/concepts/catalog/mappings)</sup>                                                                                                                                                                                          | Manual via shared controls (mapping feature being decommissioned) <sup>[\[17\]](https://www.eramba.org/learning/courses/87) [\[19\]](https://www.eramba.org/learning/courses/28)</sup>                                                           | Pre-mapped evidence across frameworks, AI-suggested mapping <sup>[\[33\]](https://www.vanta.com/collection/grc/multi-framework-cross-mapping)</sup>                                                                                             | Shared controls cross-mapped across frameworks; AI-suggested mapping for custom frameworks <sup>[\[46\]](https://help.drata.com/en/articles/11095971-the-drata-control-framework-requirement-relationship) [\[43\]](https://help.drata.com/en/articles/16630433-framework-mapping-agent-ai-assisted-control-mapping-for-custom-frameworks)</sup>                                                                            |                    |                        | Configurable engine with automated coverage calculation |
| **Automated Evidence Collection**        | None                                                                                                                                                                                                                                                                                                                 | No dedicated collectors identified; custom PHP scripts (Enterprise, experimental, max. 5) <sup>[\[20\]](https://www.eramba.org/learning/courses/77)</sup>                                                                                        | Hourly automated tests via integrations and API; manual upload otherwise <sup>[\[34\]](https://www.vanta.com/resources/automated-evidence-collection-for-compliance-all-you-need-to-know)</sup>                                                 | Daily automated tests via integrations; read-only device agent; customer-built JSON push for on-premise systems (Advanced / Enterprise) <sup>[\[47\]](https://help.drata.com/en/articles/13392191-manage-tests-in-monitoring-page) [\[48\]](https://help.drata.com/en/articles/4742932-how-does-the-drata-agent-work) [\[49\]](https://help.drata.com/en/articles/11995676-part-1-custom-connections-and-tests)</sup>       |                    |                        | Dedicated optional Read-Only Collectors                 |
| **Local AI Evidence Analysis**           | Nascent local/general chatbot <sup>[\[8\]](https://github.com/intuitem/ciso-assistant-community/blob/fc607867f3a6de1710c52342919721e57ec01074/backend/chat/ARCHITECTURE.md) [\[9\]](https://github.com/intuitem/ciso-assistant-community/blob/fc607867f3a6de1710c52342919721e57ec01074/backend/chat/README.md)</sup> | None identified; read-only MCP for external LLMs (experimental) <sup>[\[21\]](https://www.eramba.org/learning/courses/91)</sup>                                                                                                                  | Cloud AI Agent reviews uploaded evidence against requirements <sup>[\[35\]](https://www.helpnetsecurity.com/2025/06/11/vanta-ai-agent/)</sup>                                                                                                   | Cloud AI limited to custom test failure summaries and vendor document review; no local option documented <sup>[\[50\]](https://help.drata.com/en/articles/13394100-enable-ai-summaries-for-tests) [\[51\]](https://help.drata.com/en/articles/16880358-conducting-a-security-review) [\[52\]](https://help.drata.com/en/articles/14628390-drata-ai-technical-security-details)</sup>                                        |                    |                        | Audit-oriented local automated workflow                 |
| **Automated Report Generation**          | Framework-level detailed report <sup>[\[10\]](https://intuitem.gitbook.io/ciso-assistant/features/framework-report)</sup>                                                                                                                                                                                            | Widget-based section/item PDF reports (Enterprise) <sup>[\[22\]](https://www.eramba.org/learning/courses/105)</sup>                                                                                                                              | Framework-filtered compliance report, scheduled sharing, gap assessment PDF <sup>[\[36\]](https://help.vanta.com/en/articles/11345500-vanta-reports) [\[37\]](https://help.vanta.com/en/articles/14998654-exporting-your-data-from-vanta)</sup> | Vendor review report, risk report template (manual completion), pre-audit package; no audit report generation identified <sup>[\[51\]](https://help.drata.com/en/articles/16880358-conducting-a-security-review) [\[53\]](https://help.drata.com/en/articles/13355387-risk-management-in-drata-an-overview) [\[54\]](https://help.drata.com/en/articles/14324952-pre-audit-evidence-packages-in-drata-new-experience)</sup> |                    |                        | Audit-level detailed report.                            |
| **Data/Campaign Exportability**          | Extensive (CSV, XLSX, DOCX, ...) <sup>[\[10\]](https://intuitem.gitbook.io/ciso-assistant/features/framework-report)</sup>                                                                                                                                                                                           | CSV / PDF views; JSON REST API (Enterprise) <sup>[\[23\]](https://www.eramba.org/learning/courses/86) [\[24\]](https://www.eramba.org/learning/courses/103)</sup>                                                                                | Per-section exports (CSV, XLSX, PDF, ZIP) <sup>[\[37\]](https://help.vanta.com/en/articles/14998654-exporting-your-data-from-vanta)</sup>                                                                                                       | Per-section exports (CSV, PDF, TXT, ZIP); no single bulk export without API access <sup>[\[55\]](https://help.drata.com/en/articles/13464187-manually-export-evidence-data-from-drata) [\[56\]](https://help.drata.com/en/articles/12739202-using-the-drata-evidence-package-and-manifest-file) [\[57\]](https://help.drata.com/en/articles/13381891-export-control-to-requirement-mappings)</sup>                          |                    |                        | Extensive (Tailored for MNA's needs)                    |
| **Metrics & KPIs**                       | Visualizations & Custom KPIs <sup>[\[11\]](https://intuitem.gitbook.io/ciso-assistant/features/metrics)</sup>                                                                                                                                                                                                        | 200+ built-in charts & status trends; no custom statuses in Community <sup>[\[22\]](https://www.eramba.org/learning/courses/105) [\[23\]](https://www.eramba.org/learning/courses/86) [\[25\]](https://www.eramba.org/learning/courses/38)</sup> | Dashboards and charts <sup>[\[36\]](https://help.vanta.com/en/articles/11345500-vanta-reports)</sup>                                                                                                                                            | Readiness per framework, 7-day failing-test trend, multi-account dashboard (MIM) <sup>[\[58\]](https://help.drata.com/en/articles/13259515-dashboard-overview) [\[41\]](https://help.drata.com/en/articles/9677750-mim-dashboard)</sup>                                                                                                                                                                                     |                    |                        | Comparative and pre-defined KPIs                        |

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

\[38\] https://aws.amazon.com/marketplace/pp/prodview-3xw4sjqv2pb22

\[39\] https://help.drata.com/en/articles/8332694-rbac-workspace-manager-role

\[40\] https://help.drata.com/en/articles/17232884-understand-accounts-workspaces-and-mim

\[41\] https://help.drata.com/en/articles/9677750-mim-dashboard

\[42\] https://help.drata.com/en/articles/6346623-custom-framework

\[43\] https://help.drata.com/en/articles/16630433-framework-mapping-agent-ai-assisted-control-mapping-for-custom-frameworks

\[44\] https://help.drata.com/en/articles/11725681-pci-dss-v4-0-1-checklist

\[45\] https://help.drata.com/en/articles/10670101-pci-dss-v4-0-1-updates-what-you-need-to-know

\[46\] https://help.drata.com/en/articles/11095971-the-drata-control-framework-requirement-relationship

\[47\] https://help.drata.com/en/articles/13392191-manage-tests-in-monitoring-page

\[48\] https://help.drata.com/en/articles/4742932-how-does-the-drata-agent-work

\[49\] https://help.drata.com/en/articles/11995676-part-1-custom-connections-and-tests

\[50\] https://help.drata.com/en/articles/13394100-enable-ai-summaries-for-tests

\[51\] https://help.drata.com/en/articles/16880358-conducting-a-security-review

\[52\] https://help.drata.com/en/articles/14628390-drata-ai-technical-security-details

\[53\] https://help.drata.com/en/articles/13355387-risk-management-in-drata-an-overview

\[54\] https://help.drata.com/en/articles/14324952-pre-audit-evidence-packages-in-drata-new-experience

\[55\] https://help.drata.com/en/articles/13464187-manually-export-evidence-data-from-drata

\[56\] https://help.drata.com/en/articles/12739202-using-the-drata-evidence-package-and-manifest-file

\[57\] https://help.drata.com/en/articles/13381891-export-control-to-requirement-mappings

\[58\] https://help.drata.com/en/articles/13259515-dashboard-overview
