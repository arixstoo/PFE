# Organization and role flow

## Organization hierarchy and data isolation

Each `AUDIT_ORG` is a separately provisioned Audit Nostra instance with its own database for user accounts, campaigns, and evidence. Each `AUDIT_ORG` has one `ORGANIZATION_ADMIN` and can contain multiple `CLIENT_ORG`s. Every evidence item belongs to a campaign, and every campaign belongs to one `CLIENT_ORG`.

An audit firm will usually create one `CLIENT_ORG` for each client it audits. An organization using Audit Nostra for internal audits can create one `CLIENT_ORG` for itself. Any `AUDIT_ORG` can create multiple `CLIENT_ORG`s, regardless of whether it is an audit firm or an organization auditing itself.

For SaaS, provisioning a customer means creating a separate `AUDIT_ORG` instance. The same hierarchy applies to on-premise deployments.

## Roles

- `Platform Administrator` (`PLATFORM_ADMIN`): manages platform settings and `AUDIT_ORG` instances, assigns each instance its `ORGANIZATION_ADMIN`, and can create accounts in any `AUDIT_ORG` to bootstrap it. Has no access to audit data by default. If they add themselves to an `AUDIT_ORG`, that access must be explicit.
- `Organization Admin` (`ORGANIZATION_ADMIN`): manages user accounts and their organization-level permissions, creates `CLIENT_ORG`s, and starts audit missions in those organizations. When starting a mission, selects its standard and assigns at least one `Mission Manager` (`MISSION_MANAGER`). The diagram provisionally assigns foreign audit imports to this role because the KPI/import note does not specify who may import; imported data is stored as a `FOREIGN_MISSION` for standard-level comparisons.
- `Mission Manager` (`MISSION_MANAGER`): adds already-enrolled users to a mission and assigns mission roles, including `MISSION_AUDITOR`, `MISSION_CONTRIBUTOR`, and `MISSION_OBSERVER`. Reviews and validates final results from auditors. At least one manager assigned to the mission must validate the results before the mission can advance.
- `Mission Auditor` (`MISSION_AUDITOR`): evaluates controls using one of the four defined methods, reviews and can reject or override AI output, and submits results for manager validation. An auditor does not approve their own final results through the manager validation flow unless they also hold the manager role and act in that capacity.
- `Mission Contributor` (`MISSION_CONTRIBUTOR`): submits evidence to missions they are assigned to. The role does not include evaluating controls or validating results.
- `Mission Observer` (`MISSION_OBSERVER`): has read-only access to the mission status and results, including mission-level KPIs, so they can review the outcome.
- `Organization Member`: the inheritable organization-wide role for every account in an `AUDIT_ORG`. It grants visibility of organization-level and standard-level KPI levels across that account's own `AUDIT_ORG`. It never grants access across `AUDIT_ORG` boundaries.

## Assignment and access rules

- A user account belongs to one `AUDIT_ORG` and can be enrolled in multiple `CLIENT_ORG`s within it.
- Every account in an `AUDIT_ORG` inherits `Organization Member`; users do not receive this as a separate campaign assignment. `PLATFORM_ADMIN` is outside this inheritance unless explicitly added to an `AUDIT_ORG`.
- The `ORGANIZATION_ADMIN` enrolls accounts into `CLIENT_ORG`s. The `MISSION_MANAGER` can add only already-enrolled accounts to that organization's missions.
- Mission roles apply only to the mission where they are assigned. A user can hold more than one role in the same or different missions.
- Mission roles govern mission actions; they do not narrow the inherited organization-wide KPI visibility of `Organization Member`.
- A mission has at least one `MISSION_MANAGER`; if it has several, approval by any one manager is sufficient (logical OR).
- The `MISSION_AUDITOR` evaluates and submits results. A `MISSION_MANAGER` validates them before the mission advances.

## KPI and foreign-audit flow

- Organization-level KPIs show each `CLIENT_ORG`'s latest available audit for each standard and can use cross-framework mapping to highlight gaps. All `Organization Member`s in the owning `AUDIT_ORG` can observe them.
- Standard-level KPIs compare audits of the same standard over time. An imported `FOREIGN_MISSION` can be included in this history when its spreadsheet follows the agreed import format. All `Organization Member`s in the owning `AUDIT_ORG` can observe them.
- Mission-level KPIs summarize a mission without comparing it to other audits. All `Organization Member`s in the owning `AUDIT_ORG` can observe them. `MISSION_OBSERVER` additionally identifies a user with read-only access to the mission status and results.
- Foreign audit import is a static history import, not a live mission workflow. The spreadsheet format, validation rules, and treatment of incomplete or untrusted imported data still need to be specified.
