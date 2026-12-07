# Méthode 2 : agents IA, statuts et retour de l'auditeur

> **But :** décrire, sans code, comment l'IA locale arrive à une proposition de statut pour un contrôle, et comment l'auditeur peut la faire réexaminer.
> **Source :** ce que le binôme a retenu de **P5 IntelliAudit** [A15] (Wilson *et al.*, arXiv:2608.07688, 2026, prépublication) après lecture intégrale. Le reste du pipeline (extraction, recherche, vérification des citations, score de confiance) reste celui de [Methodes_Evaluation_et_IA_Locale.md](../connaissances/Methodes_Evaluation_et_IA_Locale.md) § Méthode 2.
> **Principe inchangé :** l'IA **propose**, l'auditeur **décide**. Aucune proposition n'est validée automatiquement.

---

## 1. Les agents et l'escalade symétrique

Au lieu d'un seul appel au LLM, la proposition passe par plusieurs **rôles**, tous joués par le même LLM local avec des consignes différentes. Un second avis n'est demandé que pour contester le premier, et un arbitre seulement en cas de désaccord.

### 1.1 Logique

```mermaid
flowchart TB
    START["Contrôle + passages retrouvés"] --> AUD["🔍 Auditeur<br/>propose C / P / NC"]
    AUD -->|"PARTIEL ou NON CONFORME"| DEF["🛡️ Défenseur<br/>cherche des mesures compensatoires"]
    AUD -->|"CONFORME"| CHA["⚠️ Contradicteur<br/>cherche ce qui manque"]
    DEF --> CMP{"Même statut<br/>que l'Auditeur ?"}
    CHA --> CMP
    CMP -->|oui| MERGE["Fusion des preuves<br/>et des justifications"]
    CMP -->|non| JUD["⚖️ Juge<br/>tranche ou répond INSUFFISANT"]
    MERGE --> OUT["Vérifications automatiques<br/>puis proposition à l'auditeur"]
    JUD --> OUT
```

### 1.2 Rôles

| Agent | Déclenché quand | Rôle | Peut répondre INSUFFISANT ? |
|---|---|---|---|
| **Auditeur** | Toujours | Première évaluation, critère par critère, avec citations | Non |
| **Défenseur** | Verdict défavorable | Vérifie qu'aucune preuve compensatoire n'a été oubliée | Non |
| **Contradicteur** *(notre ajout)* | Verdict CONFORME | Vérifie qu'aucun critère n'est accepté sans preuve | Non |
| **Juge** | Désaccord, ou retour de l'auditeur humain (§ 3) | Arbitre entre les deux argumentations | **Oui, seul** |

### 1.3 Pourquoi un Contradicteur ?

Dans IntelliAudit, seul un verdict défavorable est réexaminé : le système ne peut être corrigé que **vers la clémence**. Or ses propres résultats montrent que les erreurs allaient dans l'autre sens :

```mermaid
flowchart LR
    subgraph P5["Corrections observées dans IntelliAudit"]
        J1["Juge : 3 changements"] --> J2["3 / 3 plus sévères"]
        H1["Retours humains : 15 changements"] --> H2["13 / 15 plus sévères<br/>9 partaient de CONFORME<br/>aucun ne finit CONFORME"]
    end
    P5 --> C["➜ Le vrai risque = faux CONFORME<br/>➜ c'est le verdict CONFORME qu'il faut contester"]
```

Pour un audit PCI DSS, un **faux CONFORME** est l'erreur la plus grave. Notre escalade conteste donc aussi les verdicts favorables.

### 1.4 Coût

| Cas | Appels LLM par contrôle |
|---|---|
| Un seul appel (conception initiale) | 1 |
| Accord entre l'Auditeur et le second agent | 2 |
| Désaccord, donc Juge | 3 |

À mesurer dans le benchmark GPU (llm-benchmark). Si c'est trop lent : réserver le Contradicteur aux contrôles critiques ou aux verdicts très confiants. Le désaccord entre agents sert aussi de signal d'incertitude : il fait baisser le score de confiance.

---

## 2. Les statuts proposés par l'IA

```mermaid
flowchart LR
    C["CONFORME<br/>tous les critères satisfaits<br/>et cités"]
    P["PARTIEL<br/>certains critères satisfaits,<br/>d'autres non ou indéterminés"]
    NC["NON CONFORME<br/>au moins un critère<br/>clairement non satisfait"]
    I["INSUFFISANT<br/>impossible de conclure<br/>— Juge uniquement"]
    I --> R["Demande de preuve<br/>pré-remplie"]
```

- **INSUFFISANT** est une **abstention** (« je ne peux pas conclure »), à distinguer de NON CONFORME (« les preuves montrent un écart »). Le réserver au Juge évite que le modèle s'abstienne par facilité dès le premier passage.
- Le statut **découle des critères** : pas de CONFORME si un critère n'est pas satisfait, pas de NON CONFORME sans critère explicitement non satisfait. La plateforme le vérifie automatiquement et renvoie au modèle une réponse incohérente.
- Une preuve **absente** n'est jamais comptée comme conforme : elle est listée dans les éléments manquants.
- Côté plateforme, toute proposition reste **« À vérifier »** jusqu'à la décision de l'auditeur. INSUFFISANT donne « À vérifier » ou « En attente de preuve » ([Modele_de_Donnees.md](Modele_de_Donnees.md) § énumérations).

---

## 3. Le retour de l'auditeur

L'auditeur garde **toujours** le dernier mot (accepter, modifier, rejeter, demander une preuve). IntelliAudit ajoute une option utile : demander à l'IA de **réexaminer** sa proposition avec un commentaire. Ce commentaire va au Juge ; il ne remplace pas le statut.

```mermaid
sequenceDiagram
    participant A as Auditeur
    participant P as Plateforme
    participant J as Juge (IA)
    P->>A: Proposition CONFORME + citations
    A->>P: « Réévaluer : aucun test du plan en 2026 »
    P->>J: Proposition + preuves + commentaire
    J-->>P: Nouvelle proposition PARTIEL
    P->>A: Ancienne et nouvelle côte à côte
    A->>P: Décision finale (accepter / modifier / rejeter)
    P->>P: Journal : avant, commentaire, après, décision
```

Le journal permet de mesurer en production, comme IntelliAudit : combien de réexamens changent le statut, dans quel sens, et à partir de quel statut. Si la plupart vont vers plus de sévérité, l'IA est trop permissive et les consignes doivent être revues.
