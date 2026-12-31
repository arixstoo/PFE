# KPIs
The application will have 3 levels of KPIs & Statistics:
- **1. Organization-Level KPIs:** Shows total compliance of an organization (CLIENT_ORG) according to the latest audit it conducted in each standard (when available), goal is to use cross-framework mapping to identify weakpoints.
- **2. Standard-Level KPIs:** Comparative analysis between latest audit and the audits before it (in the same standard), goal is to measure improvement and change in the same standard, does not need to use cross-framework mapping.
- **3. Mission-Level KPIs:** Absolute (Non-Comparative) analysis of given audit, goal is to allow observers to analyze audit mission's results.

Notes:
- We mostly care about `2.` and `3.`, since the current version of Audit Nostra will only have PCI-DSS and GIE-Monétique (not a lot of cross-mapping).
- For `3.`, it is mostly easy stuff, like basic reporting stuff. While for `2.` we just compare values, so it is not hard too.
- Although we mostly care about `2.` and `3.`, we should still prepare something quick and light for `1.`, since we have PCI-DSS x GIE-Monétique mapping.

# Importing Audits
Another feature suggested by Nour is to add importing foreign Audit reports onto Audit Nostra, the main goal is to make use of functionality `2.` of `# KPIs`.

The importing will be static or kinda hardcoded, like we take an excel spreadsheet with a predefined format (we pick the format) and throw it into history of Audit Nostra, flagging it as "FOREIGN_MISSION" or something similar.
