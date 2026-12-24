# Modèle de données (proposition)

> Points délicats : **versioning immuable** des référentiels, **isolation à trois niveaux** (AUDIT_ORG → CLIENT_ORG → campagne), distinction **statut proposé / validé**, **historique**. Ce modèle couvre les 4 lots ; on implémente les tables au fil des sprints mais on les **conçoit toutes dès la Phase 3 (conception)**.
>
> **Mise à jour 24/12/2026 — hiérarchie et rôles :** le *tenant* est l'**AUDIT_ORG** (organisation d'audit), qui a **sa propre instance et sa propre base** (comptes + preuves) ; elle contient des **CLIENT_ORG** (organisations auditées : une seule, elle-même, en audit interne ; une par client pour un cabinet). Les comptes appartiennent à l'AUDIT_ORG, sont **enrôlés** sur des CLIENT_ORG (`ClientOrgMembership`) et reçoivent des **rôles de mission par campagne** (`CampaignRole`). Un registre central (plan de contrôle) ne contient que les AUDIT_ORG, leurs licences et les administrateurs de la plateforme. Voir les 4 cas dans [2.1](../specifications/2.1_Acteurs_Cas_Utilisation.md) § 1.
>
> *Mise à jour 09/11/2026 (D11) : licences et modules (`License`, `LicensedModule`). Pas d'import d'anciennes versions PCI (D8) : seules PCI DSS v4.0.1 et le GIE (basé sur PCI DSS 3.2) sont chargés.*

---

## 1. Diagramme de classes (simplifié)

```mermaid
classDiagram
    direction LR

    %% ---- Registre plateforme (plan de contrôle) ----
    class PlatformAdmin { id, email, mfa_secret, status }
    class AuditOrg {
      id, name, deployment "saas|on_prem"
      instance_url, db_name, storage_bucket
      organization_admin_email
      status "active|suspended"
    }
    class License {
      id, audit_org_id, plan
      start_date, end_date, max_users
      status "active|suspended|expired"
    }
    class LicensedModule { license_id, framework_id }
    AuditOrg "1" --> "*" License
    License "1" --> "*" LicensedModule

    %% ---- Base propre à chaque AUDIT_ORG ----
    class User {
      id, email (unique dans l'AUDIT_ORG)
      is_organization_admin (un seul vrai)
      is_external, created_by_platform_admin
      status, mfa_secret
    }
    class ClientOrgMembership {
      user_id, client_org_id
      granted_by, granted_at
    }
    User "1" --> "*" ClientOrgMembership

    class Framework {
      id, code "PCI-DSS | GIE | ..."
      name, publisher, description
      origin "global_library|own"
    }
    class FrameworkVersion {
      id, framework_id, version "4.0.1"
      status "draft|published|deprecated"
      published_at, source_document, checksum
    }
    class Domain {
      id, version_id, code, title, order
    }
    class Control {
      id, version_id, domain_id, parent_id
      ref "8.3.6", title, description
      evaluation_criteria
      applicability_rules (JSON)
      allowed_methods [AUTO, AI, MANUAL, NA]
      expected_evidence
      default_recommendation
      default_criticality
      automation_rule (JSON)
      testing_procedures, objective
    }
    Framework "1" --> "*" FrameworkVersion
    FrameworkVersion "1" --> "*" Domain
    Domain "1" --> "*" Control
    Control "0..1" --> "*" Control : parent

    class ClientOrg {
      id, name, legal_info, sector
      is_self (audit interne : l'AUDIT_ORG elle-même)
      status
    }
    ClientOrg "1" --> "*" ClientOrgMembership
    class Contact { id, client_org_id, name, role, email }
    class Asset { id, client_org_id, type, name, criticality, in_cde }
    ClientOrg "1" --> "*" Contact
    ClientOrg "1" --> "*" Asset

    class Campaign {
      id, client_org_id, name
      framework_version_id
      created_by (ORGANIZATION_ADMIN)
      mapping_set_id (nullable)
      status (8 états)
      start_date, end_date, scope_description
      closed_at, closed_by
      previous_campaign_id
    }
    class CampaignRole {
      campaign_id, user_id
      role "MISSION_MANAGER|MISSION_AUDITOR|MISSION_CONTRIBUTOR|MISSION_READER"
      assigned_by, assigned_at
    }
    class CampaignAsset { campaign_id, asset_id }
    ClientOrg "1" --> "*" Campaign
    Campaign "1" --> "*" CampaignRole
    User "1" --> "*" CampaignRole
    Campaign "1" --> "*" CampaignAsset
    Campaign --> FrameworkVersion

    class ControlAssessment {
      id, campaign_id, control_id
      applicable (bool), method
      proposed_status, proposed_by "script|ai|user"
      validated_status, validated_by, validated_at
      review_status "pending|approved|returned"
      reviewed_by (MISSION_MANAGER), reviewed_at
      review_comment, self_validated (bool)
      comment, finding_text, recommendation
      criticality
      na_reason, na_review_status
    }
    Campaign "1" --> "*" ControlAssessment
    ControlAssessment --> Control

    class AssessmentHistory {
      id, assessment_id, field, old, new, user_id, at
    }
    ControlAssessment "1" --> "*" AssessmentHistory

    class Evidence {
      id, client_org_id, campaign_id
      filename, mime_type, size, sha256
      storage_key, source "upload|collector"
      document_date, uploaded_by, uploaded_at
      status "to_analyze|validated|rejected|obsolete"
      av_scan_result
      reused_from_id (nullable)
    }
    class EvidenceLink { evidence_id, assessment_id }
    Evidence "*" -- "*" ControlAssessment : EvidenceLink

    class CollectorRun {
      id, campaign_id, collector, target
      mode "script|connector", status
      raw_sha256, data (JSON), collected_at, by
    }
    class RuleCheckResult {
      id, run_id, assessment_id, field
      observed, expected, operator, passed
    }
    CollectorRun "1" --> "*" RuleCheckResult
    RuleCheckResult --> ControlAssessment

    class AIAnalysis {
      id, evidence_id, assessment_id
      model, prompt_version
      proposed_status, justification
      citations (JSON), missing_elements
      confidence, duration_ms
      auditor_decision "accepted|modified|rejected|more_evidence"
    }
    Evidence "1" --> "*" AIAnalysis

    class Finding {
      id, campaign_id, assessment_id
      title, description, criticality, status
    }
    class ActionItem {
      id, finding_id, title, owner_contact_id
      due_date, status, closed_at
    }
    class Retest { id, action_id, result, date, by }
    ControlAssessment "1" --> "*" Finding
    Finding "1" --> "*" ActionItem
    ActionItem "1" --> "*" Retest

    class MappingSet {
      id, source_version_id, target_version_id
      version, status, validated_by, published_at
    }
    class MappingRule {
      id, mapping_set_id, target_control_id
      type "FULL|PARTIAL|MULTIPLE|NONE"
      rationale, conditions (JSON)
    }
    class MappingRuleSource { rule_id, source_control_id, required }
    MappingSet "1" --> "*" MappingRule
    MappingRule "1" --> "*" MappingRuleSource

    class CoverageResult {
      id, campaign_id, mapping_set_id
      target_control_id, indicator, rule_id, computed_at
    }
    Campaign "1" --> "*" CoverageResult

    class Report {
      id, campaign_id, format, template_version
      storage_key, sha256, generated_by, generated_at
    }
    Campaign "1" --> "*" Report

    class AuditLog {
      id, at, user_id, actor_kind "user|platform_admin"
      client_org_id, campaign_id
      action, object_type, object_id
      before (JSON), after (JSON), ip, user_agent
      prev_hash, hash
    }
```

## 2. Règles clés

### 2.1 Versioning immuable
- `FrameworkVersion.status = published` ⇒ **aucune modification** de ses `Domain` / `Control` (contrôle applicatif + trigger SQL optionnel). Toute évolution = **nouvelle version** (copie puis édition en `draft`).
- `Campaign.framework_version_id` est fixé à la création et **non modifiable** après « En cours ».
- Même logique pour `MappingSet`.
- Comparer deux campagnes sur deux versions différentes → table optionnelle `ControlEquivalence(old_control_id, new_control_id, type)` (ex. PCI v4.0.1 → future v5).
- Le GIE étant basé sur PCI DSS 3.2, le **MappingSet GIE ↔ PCI v4.0.1** peut stocker dans `rationale` la référence 3.2 d'origine et le lien vers le *Summary of Changes* [S2] — utile pour justifier chaque correspondance.

### 2.2 Isolation à trois niveaux et rôles
- **Niveau 1 — AUDIT_ORG (physique, modèle Silo)** : chaque AUDIT_ORG a sa **propre instance, sa propre base PostgreSQL et son propre stockage de preuves** ; aucune table n'est partagée, donc aucune colonne `audit_org_id` n'est nécessaire dans la base métier. Vendre en SaaS = créer une nouvelle instance. Le **registre plateforme** (`PlatformAdmin`, `AuditOrg`, `License`) est une base séparée qui ne contient aucune donnée d'audit. Les référentiels de la **bibliothèque globale** sont copiés dans les instances qui ont le **module sous licence** (`origin = global_library`).
- **Niveau 2 — CLIENT_ORG (applicatif)** : toutes les tables « client » portent `client_org_id` (directement ou via `campaign_id`). Un compte ne voit un CLIENT_ORG que s'il y est **enrôlé** (`ClientOrgMembership`, créé par l'ORGANIZATION_ADMIN).
- **Niveau 3 — Campagne (rôles)** : les droits sur une campagne viennent uniquement de `CampaignRole`. Un compte peut avoir **plusieurs lignes** (cumul de rôles, plusieurs campagnes) ; **aucun héritage** entre rôles.
- **Contraintes d'intégrité :**
  1. `CampaignRole` unique sur `(campaign_id, user_id, role)` ; insertion refusée si le compte n'a pas de `ClientOrgMembership` sur le `client_org_id` de la campagne ;
  2. une campagne garde toujours **au moins un** `MISSION_MANAGER` (vérifié à la création et à chaque retrait) ; seuls les MISSION_MANAGER sont nommés par l'ORGANIZATION_ADMIN, les autres rôles par un MISSION_MANAGER de la campagne ;
  3. retirer un `ClientOrgMembership` supprime les `CampaignRole` du compte dans les campagnes de ce CLIENT_ORG ;
  4. exactement un `User.is_organization_admin = true` par instance (index unique partiel) ;
  5. un compte créé par l'admin plateforme pour lui-même (`created_by_platform_admin`) est journalisé et notifié à l'ORGANIZATION_ADMIN.
- **Défense en profondeur** :
  1. Manager Django par défaut qui filtre sur les CLIENT_ORG où l'utilisateur est enrôlé et les campagnes où il a un rôle ;
  2. Vérification de permission objet dans chaque vue (DRF `has_object_permission`), selon le rôle tenu **dans la campagne de l'objet** ;
  3. **PostgreSQL Row-Level Security** [D1] avec `SET app.current_client_org_ids` et `app.current_campaign_ids` par requête ;
  4. Tests automatiques d'IDOR : pour chaque endpoint, un compte enrôlé sur le CLIENT_ORG A (ou sans rôle dans la campagne X) tente d'accéder à un objet du CLIENT_ORG B (ou de la campagne Y) → 404.
- Les identifiants exposés sont des **UUID** (non devinables), pas des entiers séquentiels.

### 2.3 Statut proposé, validé, approuvé
- `proposed_status` (script, IA ou saisie) et `validated_status` (décision du MISSION_AUDITOR).
- `review_status` : approbation par **au moins un** MISSION_MANAGER de la campagne (OU) ; `returned` renvoie le résultat à l'auditeur avec un commentaire. La campagne ne quitte « En validation » que si tous les résultats sont `approved`. `self_validated = true` quand l'approbateur est aussi l'auteur du résultat (cumul de rôles).
- Les KPI et le mapping n'utilisent **que** `validated_status` ; un contrôle avec proposition non validée compte comme « À vérifier ».
- Chaque changement → `AssessmentHistory` + `AuditLog`.

### 2.4 Clôture
- Passage à « Clôturée » ⇒ campagne en **lecture seule** (tous les objets liés), rapport final généré et **haché** (`Report.sha256`).

### 2.5 Journal d'audit infalsifiable (bonus apprécié)
- Table **append-only** (pas d'UPDATE/DELETE : droits SQL retirés au rôle applicatif).
- **Chaînage de hash** : `hash = SHA256(prev_hash + contenu)` → toute modification d'une ligne casse la chaîne ; commande de vérification d'intégrité.

## 3. Énumérations

| Enum | Valeurs |
|---|---|
| Statut campagne | DRAFT, PREPARATION, IN_PROGRESS, WAITING_EVIDENCE, VALIDATION, REMEDIATION, RETEST, CLOSED |
| Statut contrôle | COMPLIANT, PARTIAL, NON_COMPLIANT, TO_VERIFY, WAITING_EVIDENCE, NOT_ASSESSED, NA |
| Méthode | AUTO, AI, MANUAL, NA |
| Statut preuve | TO_ANALYZE, VALIDATED, REJECTED, OBSOLETE |
| Type mapping | FULL, PARTIAL, MULTIPLE, NONE |
| Indicateur couverture | COVERED, PARTIAL, NOT_COVERED, NOT_MAPPED, TO_VERIFY |
| Criticité | CRITICAL, HIGH, MEDIUM, LOW |
| Rôle plateforme | PLATFORM_ADMIN |
| Rôle d'AUDIT_ORG | ORGANIZATION_ADMIN (un par AUDIT_ORG) |
| Rôle de mission (par campagne) | MISSION_MANAGER, MISSION_AUDITOR, MISSION_CONTRIBUTOR, MISSION_READER |
| Déploiement d'une AUDIT_ORG | SAAS, ON_PREM |
| Revue d'un résultat | PENDING, APPROVED, RETURNED |
| Statut de licence | ACTIVE, SUSPENDED, EXPIRED |

## 4. Format d'import d'un référentiel (extrait)

```yaml
framework:
  code: PCI-DSS
  name: Payment Card Industry Data Security Standard
  publisher: PCI Security Standards Council
version:
  version: "4.0.1"
  source_document: "PCI-DSS-v4_0_1.pdf"
domains:
  - code: "8"
    title: "Identifier les utilisateurs et authentifier l'accès"
    controls:
      - ref: "8.3.6"
        parent: "8.3"
        title: "Exigences de longueur et de complexité des mots de passe"
        evaluation_criteria:
          - "Longueur minimale de 12 caractères (ou 8 si non supporté)"
          - "Caractères numériques et alphabétiques"
        applicability: { requires_asset_types: ["directory", "server", "application"] }
        allowed_methods: [AUTO, AI, MANUAL, NA]
        expected_evidence: ["Export de politique de mots de passe", "Paramètres GPO/FGPP"]
        default_recommendation: "Configurer une politique imposant au moins 12 caractères…"
        default_criticality: HIGH
        automation_rule:
          collector: ad.password_policy
          checks:
            - { field: min_password_length, op: ">=", value: 12 }
            - { field: complexity_enabled, op: "==", value: true }
```
→ Rédiger le **JSON Schema** correspondant pour valider les imports (🤖 Claude peut le générer).
