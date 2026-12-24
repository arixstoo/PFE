# Architecture technique (proposition)

> Mise à jour du 09/11/2026 après la réunion du 05/11 ([CR](../organisation/Comptes_Rendus/CR_2026-11-05_Reunion_lancement.md)) :
> - **Stack libre** (D5) : décision par **Rostom** avant le 16/11 → comparatif détaillé et références dans [Choix_Technologiques.md](Choix_Technologiques.md). Le tableau du § 2 reprend la recommandation ; **l'architecture logique ne dépend pas de la stack**.
> - **Mise à jour 24/12/2026 — hiérarchie :** PLATFORM_ADMIN → AUDIT_ORG (une instance et une base par AUDIT_ORG) → CLIENT_ORG → campagne → rôles de mission. Les anciens « modes A / B » deviennent **4 cas** : SaaS ou on-premise × audit interne ou cabinet d'audit → § 1 et § 6, et [2.1](../specifications/2.1_Acteurs_Cas_Utilisation.md) § 1.
> - Dimensionnement du serveur : [Estimation_Ressources_VPS.md](Estimation_Ressources_VPS.md).

---

## 1. Principes directeurs

1. **Un seul code, quatre cas** : le même paquet Docker sert une **instance par AUDIT_ORG** (modèle Silo), hébergée par MNA (**SaaS**) ou chez l'acheteur (**on-premise**), pour un **audit interne** (un seul CLIENT_ORG : elle-même) ou un **cabinet d'audit** (un CLIENT_ORG par client) [D2], [D3], [A14].
2. **On-premise possible** : tout tourne en conteneurs Docker, **sans dépendance Internet** à l'exécution (pas de CDN, pas d'API cloud, modèles IA pré-téléchargés).
3. **Référentiels = données** : rien de spécifique à PCI ou GIE dans le code (CDC § 6).
4. **Sécurité by design** (exigée par MNA, D12) : isolation stricte (instance par AUDIT_ORG, enrôlement par CLIENT_ORG, rôles par campagne), RBAC côté serveur, journal d'audit, secrets en coffre (CDC § 14).
5. **Asynchrone pour le lourd** : IA, collectes, génération de rapports → files de tâches (CDC § 15).
6. **Simplicité** : un « monolithe modulaire » + quelques services techniques, **pas de microservices** (inutile pour un PFE et plus dur à sécuriser).

## 2. Stack recommandée (résumé — détail et justification dans [Choix_Technologiques.md](Choix_Technologiques.md))

| Couche | Choix proposé | Pourquoi | Alternative |
|---|---|---|---|
| Back-end | **Python 3.12 + Django 5 + Django REST Framework** | ORM robuste, migrations, admin intégré, auth/permissions matures, écosystème sécurité ; Python = langage idéal pour l'IA, les collecteurs et les rapports ; même stack que CISO Assistant | FastAPI (plus léger, mais plus à construire : auth, admin) |
| Front-end | **React + TypeScript + Vite** + bibliothèque UI (shadcn/ui ou MUI) + TanStack Query + Recharts | Très répandu, beaucoup de ressources | Vue 3 / SvelteKit |
| Base de données | **PostgreSQL 16** + **pgvector** | Fiable, JSONB pour règles/données de collecte, RLS pour l'isolation, vecteurs pour le RAG dans la même base | — |
| Files de tâches | **Celery + Redis** | Standard Python | Dramatiq, RQ |
| Stockage des preuves | **API S3** (`django-storages`) → **SeaweedFS** (Apache 2.0) ou FS chiffré au MVP | On-prem, séparation fichiers/BDD ; ⚠️ MinIO CE est en mode maintenance depuis fin 2025 [G2] | Garage (AGPL), S3 de l'hébergeur |
| Antivirus | **ClamAV** (clamd) [D5] | Open source, scan à l'upload — ⏳ sous réserve : MNA fournit-elle un antivirus ? | Antivirus fourni par MNA |
| Coffre de secrets | **OpenBao** [D6] (MPL 2.0 ; Vault est passé sous licence BSL en 2023, gênant pour un produit vendu) | Secrets des connecteurs, clés de chiffrement (CDC § 14 Secrets) | Chiffrement applicatif avec clé maîtresse (plus simple, moins bien) |
| IA locale | **Ollama** (dev) — **vLLM** en production GPU / SaaS [A8], [G1] | API locale compatible OpenAI ; sortie = statut + justification (pas de chatbot, D10) | llama.cpp server (CPU) |
| Extraction documents | **Docling** (MIT) [A11] + python-docx + openpyxl ; Tesseract (OCR) | Local ; ⚠️ PyMuPDF est AGPL [D9] | pypdf, pdfplumber |
| Rapports | **WeasyPrint** (PDF depuis HTML/Jinja2), **docxtpl** (Word depuis modèle MNA), **openpyxl** (Excel) | Modèles éditables par MNA sans recompiler | LibreOffice headless |
| Authentification | Django auth + **django-otp** (TOTP) + argon2 ; **Keycloak** (OIDC/SSO par organisation) en Should pour le SaaS | MFA exigée pour rôles sensibles | — |
| Reverse proxy | **Nginx** (TLS 1.2/1.3, en-têtes de sécurité, limite de taille d'upload) | Standard | Traefik, Caddy |
| Commandes de collecte (Lot 2 allégé, D9) | PowerShell, Bash — **bibliothèque fermée de commandes en lecture seule** | Natif sur les cibles | Connecteur distant (perspective) |
| Qualité / CI | ruff, mypy, pytest, ESLint, Vitest, Playwright, Semgrep, Bandit, pip-audit, npm audit, Gitleaks, Trivy | — | — |
| Observabilité (bonus) | Logs JSON + Grafana Loki / Prometheus | — | — |

## 3. Vue en composants

```mermaid
flowchart TB
    subgraph Users[Utilisateurs]
        U1[ORGANIZATION_ADMIN / MISSION_MANAGER / MISSION_AUDITOR<br/>cabinet ou équipe conformité interne]
        U2[MISSION_CONTRIBUTOR<br/>personnel du CLIENT_ORG]
        U3[MISSION_READER]
    end

    U1 & U2 & U3 -->|HTTPS| NGINX[Nginx<br/>TLS, en-têtes, WAF léger]

    subgraph App[Plateforme - réseau Docker interne]
        NGINX --> FE[Front React<br/>fichiers statiques]
        NGINX --> API[API Django / DRF<br/>modules métier]
        API --> PG[(PostgreSQL<br/>+ pgvector + RLS)]
        API --> REDIS[(Redis)]
        API --> MINIO[(Stockage objet S3<br/>preuves, rapports)]
        API --> BAO[OpenBao<br/>secrets]
        REDIS --> W1[Worker Celery<br/>collectes + règles]
        REDIS --> W2[Worker Celery<br/>IA + extraction]
        REDIS --> W3[Worker Celery<br/>rapports]
        W2 --> OLLAMA[Ollama<br/>LLM + embeddings<br/>SANS accès Internet]
        API --> CLAM[ClamAV]
        W1 --> BAO
    end

    W1 -->|LDAPS / WinRM HTTPS / SSH<br/>compte lecture seule| TARGETS[Systèmes cibles<br/>AD, Windows, Linux, pfSense...]
    U2 -.->|upload JSON signé<br/>script autonome| NGINX
```

## 4. Modules applicatifs (monolithe modulaire Django)

| App Django | Responsabilité | Lot |
|---|---|---|
| `platform` | **Registre plateforme** (base séparée) : PLATFORM_ADMIN, AUDIT_ORG et leurs instances, licences, modules activés (PCI, GIE…), quotas | 1 |
| `accounts` | Comptes de l'AUDIT_ORG, ORGANIZATION_ADMIN, MFA, sessions, enrôlements CLIENT_ORG, rôles de mission par campagne | 1 |
| `tenancy` | CLIENT_ORG, contacts, actifs, isolation par enrôlement et par campagne (middleware + managers + RLS) | 1 |
| `frameworks` | Référentiels, versions, domaines, contrôles, import/export, règles d'automatisation | 1 (+2) |
| `campaigns` | Campagnes, machine à états, périmètre, applicabilité, équipe de mission, approbation des résultats par un manager | 1 |
| `assessments` | Évaluations par contrôle (4 méthodes), statut proposé/validé, historique | 1 |
| `evidence` | Preuves, métadonnées, hash, antivirus, stockage, réutilisation, obsolescence | 1 |
| `findings` | Non-conformités, recommandations, actions correctives, retests | 1 |
| `kpi` | Calcul des indicateurs, comparaisons historiques | 1 |
| `reporting` | Génération PDF/Word/Excel/CSV/JSON, modèles | 1 |
| `audit_log` | Journal d'audit append-only | 1 |
| `collectors` | Bibliothèque de commandes fixes, exécutions, résultats normalisés, moteur de règles | 2 (allégé) |
| `ai` | Pipeline d'extraction, RAG, appel LLM, propositions, évaluation | 3 |
| `mapping` | MappingSets, règles, calcul de couverture | 4 (modèle dès Lot 1) |

## 5. Flux clés (séquences)

### 5.1 Évaluation par script autonome
```mermaid
sequenceDiagram
    actor Aud as Auditeur
    actor Cli as Contributeur (CLIENT_ORG)
    participant API
    participant W as Worker règles
    Aud->>API: Demande collecte AD (campagne X)
    API-->>Cli: Notification + script signé + jeton à usage unique
    Cli->>Cli: Exécute le script sur un poste du domaine
    Cli->>API: Upload résultat JSON (jeton)
    API->>API: Vérifie jeton, hash, signature, schéma
    API->>W: Tâche "évaluer règles"
    W->>API: Statuts proposés (observé/attendu) → "À vérifier"
    Aud->>API: Valide / modifie
    API->>API: Journal d'audit
```

### 5.2 Analyse IA d'une preuve
```mermaid
sequenceDiagram
    actor U as Contributeur / Auditeur
    participant API
    participant AV as ClamAV
    participant S as Stockage S3
    participant W as Worker IA
    participant L as Ollama
    U->>API: Upload preuve (contrôles liés)
    API->>AV: Scan
    AV-->>API: OK
    API->>S: Stockage chiffré + SHA-256
    API->>W: Tâche "analyser"
    W->>W: Extraction + découpage + embeddings
    W->>L: Prompt (critères + extraits)
    L-->>W: JSON
    W->>W: Validation schéma + vérif. citations + confiance
    W->>API: Proposition (À vérifier)
    API-->>U: Notification
```

## 6. Déploiement

### 6.1 Les quatre cas (hiérarchie du 24/12/2026)

![Les 4 cas](../specifications/uml/Cas_Deploiement_4.png)

| Cas | Hébergement | PLATFORM_ADMIN | CLIENT_ORG | Exemple |
|---|---|---|---|---|
| ① SaaS · audit interne | Instance hébergée par MNA | MNA (éditeur) | Un : l'entreprise elle-même | Établissement de paiement sans équipe d'hébergement |
| ② SaaS · cabinet d'audit | Instance hébergée par MNA | MNA (éditeur) | Un par client du cabinet | Petit cabinet d'audit |
| ③ On-prem · audit interne | Instance chez l'acheteur | DSI de l'acheteur | Un : elle-même | Banque exigeante (souveraineté, loi 18-07 [S12]) |
| ④ On-prem · cabinet d'audit | Instance chez le cabinet | IT du cabinet | Un par client | MNA pour ses propres missions |

Dans tous les cas, **une AUDIT_ORG = une instance complète** (front, API, PostgreSQL, stockage, workers, IA) : l'isolation entre AUDIT_ORG est physique ; dans l'instance, elle est applicative (enrôlement CLIENT_ORG + rôle de campagne + RLS). Vendre en SaaS = créer une nouvelle instance depuis la console plateforme.

### 6.2 Environnements
- **Dev** : `docker compose up` sur vos PC (profil sans GPU, petit modèle).
- **Démo / pré-prod** : le **VPS** demandé à MNA (voir [Estimation_Ressources_VPS.md](Estimation_Ressources_VPS.md) : minimum 8 vCPU, 48 Go RAM, 512 Go SSD, GPU 24 Go ; confortable 12 vCPU, 64 Go RAM, 512 Go SSD, GPU 32 Go — le GPU est indispensable d'après le benchmark).
- **Livrable « scripts de déploiement »** : `docker-compose.prod.yml`, `.env.example`, script d'initialisation (création de l'AUDIT_ORG et de son ORGANIZATION_ADMIN, import des référentiels), sauvegarde/restauration (pg_dump + stockage objet + export référentiels), guide de durcissement.
- **Réseaux Docker** : `frontend` (nginx ↔ api) et `backend` interne (`internal: true`) pour BDD, Redis, stockage, LLM → **le LLM n'a aucune route vers Internet** (preuve de l'exigence « IA locale »).

## 7. Structure du dépôt proposée
```
pci-conformity-manager/
├── backend/                 # Django
│   ├── config/              # settings (base, dev, prod)
│   ├── apps/
│   │   ├── accounts/ tenancy/ frameworks/ campaigns/ assessments/
│   │   ├── evidence/ findings/ kpi/ reporting/ audit_log/
│   │   └── collectors/ ai/ mapping/
│   └── tests/
├── frontend/                # React + TS
├── collectors/              # scripts autonomes livrés aux clients
│   ├── windows/  (PowerShell)
│   └── linux/    (bash/python)
├── frameworks-data/         # référentiels & mappings importables (JSON/YAML)
│   ├── pci-dss-4.0.1/
│   ├── gie-fictif-0.1/
│   └── mappings/
├── deploy/                  # docker-compose, nginx, scripts
├── docs/                    # architecture, API, admin, utilisateur
└── .github/workflows/       # CI
```

## 8. Décisions à documenter (ADR — Architecture Decision Records)
Écrire 1 page par décision (contexte, options, décision, conséquences) — très apprécié du jury :
1. Django vs FastAPI
2. Monolithe modulaire vs microservices
3. Stratégie multi-tenant : silo par AUDIT_ORG (retenu) vs pool + RLS vs schéma par organisation ; isolation applicative des CLIENT_ORG
4. Mode de collecte (commandes fixes en script autonome vs connecteur vs agent) — allégé (D9)
5. Choix du LLM et du runtime
6. Format des référentiels (JSON maison inspiré OSCAL vs OSCAL natif)
7. Stockage des preuves (SeaweedFS vs FS chiffré ; abandon de MinIO)
8. Gestion des licences et des modules (SaaS)
