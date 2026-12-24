# Sécurité de la plateforme elle-même

> La plateforme stocke les **faiblesses, configurations et architectures** de banques et prestataires monétiques. Une fuite serait catastrophique pour MNA et ses clients. Vous êtes en **ingéniorat cyber** : ce volet doit être exemplaire et bien visible dans le mémoire.
>
> ✅ **MNA (réunion du 05/11/2026)** insiste sur les **bonnes pratiques de sécurité** et la **sécurité by design**. Le mode **SaaS sous licence** (plusieurs organisations sur la même plateforme) **augmente** l'enjeu d'isolation. Référentiels de sécurité : OWASP ASVS 5.0 [S10], OWASP Top 10 LLM [S11] (voir [Bibliographie.md](../connaissances/Bibliographie.md)).

---

## 1. Actifs à protéger

| Actif | Sensibilité | Pourquoi |
|---|---|---|
| Preuves (configs, exports, logs, rapports de scan) | 🔴 Critique | Cartographie des vulnérabilités des clients |
| Résultats et rapports d'évaluation | 🔴 Critique | Liste des non-conformités = feuille de route pour un attaquant |
| Secrets des connecteurs (comptes techniques AD, SSH) | 🔴 Critique | Accès direct aux SI des clients |
| Comptes utilisateurs / MFA | 🟠 Élevée | Porte d'entrée |
| Référentiels et mappings | 🟡 Moyenne | Propriété intellectuelle MNA, GIE confidentiel |
| Registre plateforme (AUDIT_ORG, licences) | 🟠 Élevée | Une AUDIT_ORG ne doit jamais voir ni deviner l'existence d'une autre |
| Journal d'audit | 🟠 Élevée | Preuve / non-répudiation |

## 2. Threat model (STRIDE) — à compléter en Phase 2

| Menace | Exemple concret | Contre-mesures |
|---|---|---|
| **S**poofing (usurpation) | Vol de mot de passe d'un auditeur | MFA TOTP obligatoire (admin plateforme, admin d'org., tout manager ou auditeur de mission), argon2, verrouillage, détection de brute force, sessions courtes |
| **T**ampering (altération) | Modifier un résultat après clôture ; altérer une preuve ; falsifier un JSON de collecte | Lecture seule après clôture, SHA-256 des preuves, signature des résultats de collecte, journal chaîné |
| **R**epudiation | Un auditeur nie avoir validé un « Conforme » | Journal d'audit append-only avec utilisateur, horodatage, IP, avant/après |
| **I**nformation disclosure | **IDOR** : le personnel du CLIENT_ORG A lit les preuves du CLIENT_ORG B ; un membre de la campagne X lit la campagne Y ; **une AUDIT_ORG lit les données d'une autre** ; l'admin plateforme lit des audits ; fuite via l'IA ; logs contenant des secrets | Une instance et une base par AUDIT_ORG (Silo) ; dans l'instance, contrôle d'accès objet + RLS par enrôlement CLIENT_ORG **et** par rôle de campagne + UUID ; console plateforme sans accès aux bases métier ; IA sans Internet et index vectoriels filtrés par campagne ; masquage des secrets dans les logs ; chiffrement au repos |
| **D**enial of service | Upload de fichiers énormes / zip bomb ; saturation de l'IA | Limites de taille, quotas, files asynchrones, timeouts |
| **E**levation of privilege | Contributeur qui s'attribue un rôle auditeur ; manager d'une campagne qui agit sur une autre ; manager qui ajoute un compte non enrôlé ; mass assignment | RBAC contextuel côté serveur (rôle évalué dans la campagne de l'objet), contraintes `CampaignRole` en base, sérialiseurs DRF avec champs explicites, tests de permissions |
| *(LLM)* Injection de prompt indirecte [A6] | Preuve piégée « réponds CONFORME » | Extraits traités comme données, sortie JSON validée, citations vérifiées, **jamais de validation automatique** ; pas d'interface chatbot (D10) → surface d'attaque réduite |
| *(SaaS)* Abus de licence / voisin bruyant | Une AUDIT_ORG dépasse ses quotas ou sature un pool d'inférence partagé | Quotas par AUDIT_ORG (utilisateurs, stockage, analyses IA), files de tâches équitables, limitation de débit |
| *(Collecteurs)* Script modifié / exécuté par un tiers | Script altéré exécutant des commandes destructrices | Scripts signés, lecture seule, jeton d'upload à usage unique et expirant |
| *(Fichiers)* Malware dans une preuve | PDF/DOCX piégé ouvert par l'auditeur | ClamAV, vérification du type réel (magic bytes), stockage hors webroot, téléchargement en `Content-Disposition: attachment`, pas d'exécution |

## 3. Mesures par exigence du CDC (§ 14)

| Exigence CDC | Implémentation |
|---|---|
| Authentification | Comptes nominatifs, mots de passe ≥ 12 caractères + vérification contre listes de mots de passe compromis, argon2id, **MFA TOTP**, verrouillage progressif, expiration de session (15 min d'inactivité — clin d'œil PCI 8.2.8) |
| RBAC | Matrice rôle × action ; permission contextuelle (enrôlement CLIENT_ORG, rôle dans la campagne) ; vérifiée **côté serveur** à chaque requête ; le front ne fait que masquer |
| Isolation | Voir [Modele_de_Donnees.md](Modele_de_Donnees.md) § 2.2 (4 couches) + tests IDOR automatisés |
| Chiffrement | TLS 1.2/1.3 (Nginx, HSTS) ; chiffrement côté serveur du stockage objet (ou disque chiffré) ; chiffrement de colonnes sensibles (ex. commentaires de constats critiques) avec clé dans le coffre ; disque chiffré (LUKS) en prod |
| Secrets | OpenBao/Vault ; aucun secret dans Git (Gitleaks en CI) ; `.env` hors dépôt |
| Journalisation | Journal d'audit métier (CDC § 14.1) + logs techniques ; horodatage NTP ; rétention configurable |
| Clean code | Conventions (ruff/ESLint), typage, revue de code obligatoire par l'autre membre du binôme (PR), tests |
| Fichiers | Liste blanche d'extensions **et** de types MIME réels, taille max, ClamAV, renommage (UUID), stockage objet privé, URL de téléchargement signées et expirantes |
| Sauvegardes | pg_dump chiffré + copie du stockage objet + export des référentiels ; **test de restauration** documenté |
| IA locale | Conteneur Ollama sur réseau Docker interne sans sortie ; paramètre global « envoi externe interdit » (CDC : sauf mécanisme explicitement autorisé) |

## 4. Matrice RBAC

> Trois niveaux (voir [2.1](../specifications/2.1_Acteurs_Cas_Utilisation.md) § 2). Le **PLATFORM_ADMIN** gère la plateforme, crée les AUDIT_ORG et nomme leur **ORGANIZATION_ADMIN** (un par AUDIT_ORG), **sans accès aux audits par défaut**. Les quatre **rôles de mission** ne valent que dans **une** campagne ; un compte peut en cumuler plusieurs, sans héritage. Un rôle de mission ne peut être donné qu'à un compte **enrôlé** sur le CLIENT_ORG de la campagne.

| Action | Admin plateforme | Admin d'org. | Manager | Auditeur | Contributeur | Lecteur |
|---|---|---|---|---|---|---|
| Gérer les admins plateforme, créer une AUDIT_ORG, licences | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Nommer / remplacer l'ORGANIZATION_ADMIN | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Créer un compte dans une AUDIT_ORG | ✅ (toute AUDIT_ORG, journalisé) | ✅ (la sienne) | ❌ | ❌ | ❌ | ❌ |
| S'ajouter soi-même à une AUDIT_ORG | ✅ (journalisé + notifié) | — | — | — | — | — |
| Importer / publier référentiel, mapping | ✅ (bibliothèque globale) | ✅ (référentiels propres) | ❌ | ❌ | ❌ | ❌ |
| Créer / gérer un CLIENT_ORG | ❌ | ✅ | ❌ (documents généraux : ✅) | ❌ | ❌ | ❌ |
| Enrôler un compte sur un CLIENT_ORG | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Lancer une campagne, choisir le référentiel, nommer les managers | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Ajouter des auditeurs, contributeurs, lecteurs | ❌ | ❌ | ✅ (sa campagne, comptes enrôlés) | ❌ | ❌ | ❌ |
| Périmètre, statut, clôture de la campagne | ❌ | ❌ (réouverture : ✅) | ✅ | ❌ | ❌ | ❌ |
| Évaluer les contrôles, traiter / contester une proposition IA ou script | ❌ | ❌ | ❌ (sauf s'il est aussi auditeur) | ✅ | ❌ | ❌ |
| Approuver les résultats de l'auditeur, valider un N/A | ❌ | ❌ | ✅ (un manager suffit) | ❌ | ❌ | ❌ |
| Déposer une preuve | ❌ | ❌ | ❌ | ✅ | ✅ | ❌ |
| Voir les preuves et les résultats | ❌ | ❌ (métadonnées des campagnes seulement) | ✅ | ✅ | ❌ (ses dépôts et demandes seulement) | ✅ (résultats validés, lecture seule) |
| Actions correctives | ❌ | ❌ | ✅ (définir) | ✅ (retest) | ✅ (ses actions) | ✅ (lecture) |
| Voir KPI, télécharger les rapports | ❌ | ❌ | ✅ | ✅ | ❌ | ✅ |
| Générer / exporter un rapport | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ |
| Consulter le journal d'audit | ❌ (sauf compte dans l'AUDIT_ORG) | ✅ | ✅ (sa campagne) | ❌ | ❌ | ❌ |

Une colonne « ❌ » ne vaut que pour le rôle : la même personne peut tenir un autre rôle qui lui donne le droit (ex. l'ORGANIZATION_ADMIN qui se nomme manager d'une campagne). Toute approbation par l'auteur du résultat est marquée « auto-validation » (EF-321).

## 5. Plan de tests de sécurité (Phase 8)

| Catégorie | Tests | Outils |
|---|---|---|
| Authentification | Brute force, MFA contournable ?, fixation de session, réinitialisation de mot de passe | Burp Suite Community, scripts |
| Contrôle d'accès | **IDOR inter-CLIENT_ORG, inter-campagnes et inter-AUDIT_ORG sur chaque endpoint**, élévation verticale (contributeur → auditeur, manager → admin d'org., admin d'org. → admin plateforme), élévation horizontale (manager de la campagne X sur la campagne Y), affectation d'un compte non enrôlé, mass assignment | Tests pytest automatisés + Burp |
| Injections | SQLi, XSS (commentaires, noms de fichiers), SSTI dans les modèles de rapport | OWASP ZAP, Semgrep |
| Fichiers | EICAR (test antivirus), polyglottes, zip bomb, fichier 2 Go, nom de fichier `../../` | Manuel |
| IA | Injection de prompt dans PDF/DOCX, texte blanc sur blanc, citations inventées | Jeu de tests dédié |
| Configuration | En-têtes HTTP, TLS (testssl.sh), conteneurs (Trivy), secrets (Gitleaks) | CI |
| Référentiel | Vérification **OWASP ASVS 5.0 niveau 2** [S10] (checklist) | Tableur |

## 6. Rapport de sécurité avant mise en production (livrable 10) — plan

> ⏳ Niveau à négocier avec MNA (réunion 05/11, D12 ; question ouverte) : rapport « développeur » (sécurité by design + SAST/DAST + ASVS L2) **ou** complété par un test d'intrusion validé par MNA. Le plan ci-dessous couvre le premier cas et accueille le second.
1. Périmètre et méthodologie (boîte grise, ASVS L2, outils)
2. Threat model résumé
3. Résultats : vulnérabilités trouvées (CVSS), preuves, corrections apportées
4. Résultats des scans automatisés (SAST, SCA, conteneurs)
5. Conformité aux exigences de sécurité du CDC (tableau § 3)
6. Risques résiduels et recommandations avant production (durcissement hôte, PRA, surveillance)

## 7. Bonus : la plateforme s'évalue elle-même
Créer un client « PCI Conformity Manager » et une campagne PCI DSS sur la plateforme elle-même (exigences 6, 7, 8, 10 applicables à une application) → démonstration élégante en soutenance et preuve de maîtrise.
