# Backlog produit — user stories, critères d'acceptation, MoSCoW

> **Phase 2 — Analyse & spécifications**, tâche 2.3 du [plan](../02_Plan_Roadmap.md). Troisième chapitre de la SFD.
> **Entrées :** [2.1 — Acteurs et cas d'utilisation](../specifications/2.1_Acteurs_Cas_Utilisation.md), [2.2 — Exigences fonctionnelles](../specifications/2.2_Exigences_Fonctionnelles.md), réponses MNA du 21/12/2026.
> Version 3 — 24/12/2026 — hiérarchie PLATFORM_ADMIN → AUDIT_ORG → CLIENT_ORG → campagne et rôles de mission (US-159 à US-162 et US-407 ajoutées). Version 2 — 21/12/2026 (la version 1 du 09/11/2026 précédait les spécifications) — à valider en réunion d'avancement (tâche 2.8).

---

## 1. Conventions

- **Format :** *En tant que [rôle], je veux [action] afin de [bénéfice].*
- **Rôles :** Admin plateforme (`PLATFORM_ADMIN`), Admin d'org. (`ORGANIZATION_ADMIN`, un par AUDIT_ORG), et les rôles de mission, valables dans une seule campagne : Resp. de mission (`MISSION_MANAGER`), Auditeur (`MISSION_AUDITOR`), Contributeur (`MISSION_CONTRIBUTOR`), Lecteur (`MISSION_READER`) — voir 2.1 § 2. AUDIT_ORG = organisation d'audit (instance et base dédiées), CLIENT_ORG = organisation auditée.
- **Priorité MoSCoW :** **M** = Must (MVP), **S** = Should, **C** = Could. Elle reprend celle des EF couvertes.
- **Points :** suite de Fibonacci (1, 2, 3, 5, 8, 13), effort relatif du binôme.
- **Critères d'acceptation :** conditions vérifiables, séparées par « · » ; chacune devient au moins un test. Les EF citées font foi pour le détail.
- **Traçabilité :** colonne **EF** (exigences couvertes, sans le préfixe « EF- ») et colonne **UC** (cas d'utilisation).
- **Sprint cible** (voir [roadmap](../02_Plan_Roadmap.md) § 3) : **S1** à **S3** = Lot 1 (socle), **L2** = Lot 2 (commandes fixes), **L3** = Lot 3 (IA locale), **L4** = Lot 4 (mapping).
- Les numéros de la version 1 sont conservés ; un numéro supprimé n'est jamais réutilisé.

### Définition de « terminé » (pour toute story)
Critères d'acceptation couverts par des tests automatisés · contrôle d'accès vérifié côté serveur, avec un test d'accès refusé (rôle absent dans la campagne, CLIENT_ORG non enrôlé, autre AUDIT_ORG) · actions sensibles journalisées (EF-118) · code relu par l'autre membre du binôme · démontrable en réunion d'avancement.

## 2. Backlog par epic

### EPIC 1 — Comptes, enrôlements et journal d'audit (M1)

| ID | User story | Prio | Pts | Critères d'acceptation | EF | UC | Sprint |
|---|---|---|---|---|---|---|---|
| US-101 | En tant qu'utilisateur, je veux me connecter avec mon mot de passe et un code TOTP afin que mon compte ne soit pas utilisable avec un mot de passe volé | M | 5 | TOTP exigé pour admin plateforme, admin d'org. et tout compte manager ou auditeur d'au moins une campagne · compte verrouillé après 5 échecs consécutifs (paramétrable) · succès et échecs journalisés | 111, 112, 118 | 1.1 | S1 |
| US-106 | En tant qu'utilisateur, je veux changer mon mot de passe et enrôler ou réinitialiser mon TOTP afin de garder la maîtrise de mon compte | M | 2 | Ancien mot de passe demandé pour le changement · réinitialisation du TOTP journalisée | 113 | 1.2 | S1 |
| US-102 | En tant qu'admin d'org., je veux créer, modifier et désactiver les comptes de mon AUDIT_ORG afin de contrôler qui peut se connecter | M | 3 | Aucun rôle de mission attaché au compte (attribué par campagne) · une adresse e-mail = un compte, unique dans l'AUDIT_ORG · compte marquable « externe » · un compte désactivé ne peut plus se connecter · création au-delà du quota de la licence refusée | 106, 109, 110 | 1.5 | S1 |
| US-160 | En tant qu'admin d'org., je veux enrôler un compte sur un ou plusieurs CLIENT_ORG afin qu'il puisse recevoir des rôles dans leurs campagnes | M | 3 | Enrôlement sur plusieurs CLIENT_ORG possible · retrait de l'enrôlement ⇒ rôles retirés dans toutes les campagnes de ce CLIENT_ORG · un compte non enrôlé ne voit pas le CLIENT_ORG (« introuvable ») · journalisé | 126, 115 | 1.11 | S1 |
| US-104 | En tant qu'admin d'org., je veux consulter le journal d'audit filtrable et l'exporter afin de reconstituer qui a fait quoi | M | 5 | Tous les événements de EF-118 présents · chaque entrée a date, auteur, AUDIT_ORG, action, objet, valeurs avant / après · filtres période, utilisateur, CLIENT_ORG, action · export CSV | 118, 119, 121 | 1.8 | S1 |
| US-107 | En tant qu'admin d'org., je veux qu'aucune entrée du journal ne puisse être modifiée ni supprimée afin qu'il fasse foi | M | 2 | Aucune fonction de modification ou de suppression, y compris pour un administrateur · tentative directe en base refusée au compte applicatif | 120 | 1.8 | S1 |
| US-105 | En tant qu'admin d'org., je veux vérifier l'intégrité du journal afin de détecter une altération | C | 5 | Entrées chaînées par hachage · la vérification désigne la première entrée altérée | 122 | 1.9 | S3 |

### EPIC 1bis — Plateforme, organisations d'audit et licences (M1)

| ID | User story | Prio | Pts | Critères d'acceptation | EF | UC | Sprint |
|---|---|---|---|---|---|---|---|
| US-151 | En tant qu'admin plateforme, je veux créer une AUDIT_ORG et nommer son administrateur afin de livrer une nouvelle instance (vente SaaS ou installation on-premise) | M | 5 | Nouvelle instance avec sa propre base et son propre stockage · exactement un ORGANIZATION_ADMIN, remplaçable par l'admin plateforme · l'administrateur reçoit une invitation · l'AUDIT_ORG démarre vide | 101, 123, 127 | 1.3 | S1 |
| US-152 | En tant qu'admin plateforme, je veux attribuer une licence (dates, nombre d'utilisateurs, modules) afin de vendre la plateforme par module | M | 5 | Référentiel d'un module non licencié invisible et non sélectionnable · licence expirée ou suspendue ⇒ lecture seule (consultation et export uniquement) · quota d'utilisateurs appliqué (US-102) | 103, 104, 105, 106 | 1.4 | S1 |
| US-154 | En tant qu'utilisateur, je ne dois jamais voir ni deviner l'existence d'une autre AUDIT_ORG, d'un CLIENT_ORG où je ne suis pas enrôlé ou d'une campagne où je n'ai pas de rôle, afin que les données de chaque client restent confidentielles | M | 5 | Test automatisé sur chaque endpoint : un objet d'une autre AUDIT_ORG, d'un CLIENT_ORG non enrôlé ou d'une campagne sans rôle renvoie « introuvable » · identifiants non devinables (UUID) · autorisation évaluée côté serveur à chaque requête | 102, 114, 115 | 1.3 | S1 |
| US-155 | En tant qu'admin plateforme, je veux gérer AUDIT_ORG et licences sans accès par défaut au contenu des audits, afin de respecter la séparation des tâches | M | 3 | Depuis la console plateforme, toute requête sur CLIENT_ORG, campagnes, preuves, résultats ou rapports est refusée · test automatisé | 107 | 1.3, 1.4 | S1 |
| US-159 | En tant qu'admin plateforme, je veux créer un compte dans n'importe quelle AUDIT_ORG afin de la démarrer ou de dépanner son administrateur | M | 2 | Compte créé dans la base de l'AUDIT_ORG visée · journalisé dans le journal de cette AUDIT_ORG | 124 | 1.5 | S1 |
| US-161 | En tant qu'admin plateforme, je veux m'ajouter moi-même à une AUDIT_ORG afin d'intervenir à sa demande | S | 3 | Action journalisée dans l'AUDIT_ORG et notifiée à son ORGANIZATION_ADMIN · aucun droit sur les données sans enrôlement et rôle de mission | 125 | 1.12 | S3 |
| US-162 | En tant qu'admin plateforme, je veux gérer les autres administrateurs de la plateforme afin d'éviter un compte unique | M | 2 | Création, désactivation, liste · TOTP obligatoire · journalisé | 128, 111 | 1.13 | S1 |
| US-158 | En tant qu'admin d'org., je veux paramétrer la politique de mots de passe et le modèle de rapport de mon AUDIT_ORG afin d'appliquer mes propres règles et ma charte | S | 3 | Longueur et complexité minimales paramétrables · modèle Word de l'organisation utilisé par US-902 | 116 | 1.6 | S3 |
| US-156 | En tant qu'admin d'org., je veux brancher l'annuaire de mon entreprise (SSO OIDC) afin que mes collaborateurs utilisent leur compte habituel | C | 8 | Connexion OIDC fonctionnelle avec un fournisseur de test · rôles toujours attribués dans la plateforme | 117 | 1.7 | — |


### EPIC 2 — Organisations auditées, CLIENT_ORG (M3)

| ID | User story | Prio | Pts | Critères d'acceptation | EF | UC | Sprint |
|---|---|---|---|---|---|---|---|
| US-201 | En tant qu'admin d'org., je veux créer et tenir à jour la fiche d'un CLIENT_ORG afin de centraliser ses informations (en audit interne : l'organisation elle-même) | M | 5 | Champs de EF-301 · actifs avec type, nom, criticité et appartenance au CDE · archivage sans perte des campagnes | 301, 302 | 3.1 | S1 |
| US-202 | En tant que membre d'une mission ou admin d'org., je veux voir la liste des campagnes d'un CLIENT_ORG afin de suivre son historique | M | 2 | Nom, référentiel et version, dates, statut · tri par date et par statut · seules les campagnes où j'ai un rôle · l'admin d'org. voit les métadonnées de toutes, pas leur contenu | 317, 320 | 3.9 | S2 |
| US-204 | En tant que resp. de mission, je veux stocker des documents généraux du CLIENT_ORG (PSSI, organigramme…) afin de les réutiliser d'une campagne à l'autre | S | 3 | Réutilisables dans une campagne seulement après validation par un auditeur | 303 | 3.2 | S3 |


### EPIC 3 — Référentiels et versions (M2)

| ID | User story | Prio | Pts | Critères d'acceptation | EF | UC | Sprint |
|---|---|---|---|---|---|---|---|
| US-301 | En tant qu'admin plateforme ou admin d'org., je veux importer un référentiel (JSON, YAML, Excel) afin d'ajouter un cadre sans modifier le code | M | 8 | Fichier validé par le schéma défini en 3.4 · fichier non conforme rejeté entièrement avec un rapport d'erreurs (élément, champ) · tous les champs de EF-203 · réimport du même fichier sans doublon · aucun redéploiement | 201, 202, 203, 204 | 2.1 | S1 |
| US-306 | En tant qu'admin d'org., je veux importer un référentiel propre à mon AUDIT_ORG afin d'auditer selon un cadre interne | M | 3 | Visible uniquement dans mon AUDIT_ORG · un référentiel de la bibliothèque globale est visible des seules AUDIT_ORG ayant le module | 209 | 2.1 | S1 |
| US-307 | En tant qu'auditeur, je veux disposer de PCI DSS v4.0.1 et du référentiel GIE dès l'installation afin d'auditer sans préparation | M | 5 | Les deux référentiels importés et publiés · aucune version antérieure de PCI DSS · texte du GIE jamais versionné dans Git (D7) · GIE importé dès sa réception de MNA | 211 | 2.1 | S1 |
| US-302 | En tant qu'admin plateforme ou admin d'org., je veux publier ou déprécier une version afin de contrôler ce qui est utilisable | M | 3 | Version publiée non modifiable (toute modification refusée) · version dépréciée non proposée à la création d'une campagne, mais consultable | 205, 206, 207 | 2.2 | S1 |
| US-303 | En tant qu'auditeur, je veux parcourir et rechercher dans un référentiel afin de trouver vite un contrôle | M | 3 | Navigation par domaine · recherche par identifiant ou mot-clé | 210 | 2.4 | S1 |
| US-304 | En tant qu'admin plateforme ou admin d'org., je veux créer une version à partir d'une existante et voir les différences afin de gérer une nouvelle édition | S | 5 | Copie en brouillon · liste des contrôles ajoutés, retirés, modifiés | 208 | 2.3 | S3 |
| US-305 | En tant qu'admin plateforme, je veux exporter un référentiel afin de le réutiliser ailleurs | C | 2 | Export JSON ou YAML réimportable sans erreur | 217 | 2.8 | — |

### EPIC 4 — Campagnes (M3)

| ID | User story | Prio | Pts | Critères d'acceptation | EF | UC | Sprint |
|---|---|---|---|---|---|---|---|
| US-401 | En tant qu'admin d'org., je veux lancer une campagne dans un CLIENT_ORG et nommer ses responsables de mission afin de démarrer une évaluation | M | 5 | Champs obligatoires de EF-304 · au moins un manager, choisi parmi les comptes enrôlés sur le CLIENT_ORG ; plusieurs possibles ; ajout ou retrait ultérieur sans jamais tomber à zéro · seules les versions publiées des modules licenciés sont proposées · nombre illimité de campagnes par CLIENT_ORG · version figée dès « En cours » | 304, 305, 306, 318 | 3.3 | S2 |
| US-103 | En tant que resp. de mission, je veux ajouter à ma campagne des comptes enrôlés comme auditeur, contributeur ou lecteur afin que chacun n'accède qu'à ses missions | M | 3 | Seuls les comptes enrôlés sur le CLIENT_ORG sont proposés, les autres refusés · plusieurs rôles possibles pour un même compte · le rôle ne vaut que dans cette campagne · un utilisateur sans rôle reçoit « introuvable » · le retrait prend effet immédiatement | 307, 115, 129 | 3.4 | S2 |
| US-403 | En tant que resp. de mission, je veux définir le périmètre et obtenir les contrôles applicables afin de n'évaluer que ce qui concerne le CLIENT_ORG | M | 5 | Liste calculée par les règles d'applicabilité du référentiel · ajout ou retrait manuel avec justification obligatoire · ajustement journalisé | 308, 309 | 3.5 | S2 |
| US-402 | En tant que resp. de mission, je veux faire évoluer le statut de la campagne afin de piloter son avancement | M | 5 | 8 statuts · seules les transitions du diagramme d'états, toute autre refusée · sortie de « En validation » refusée tant qu'un N/A n'est pas validé ou qu'un résultat n'est pas approuvé par un manager · changement journalisé | 310, 311, 411, 319 | 3.6 | S2 |
| US-407 | En tant que resp. de mission, je veux approuver ou renvoyer les résultats des auditeurs afin que la campagne n'avance que sur des résultats revus | M | 5 | Approbation d'un seul manager suffisante (OU) · renvoi avec commentaire obligatoire, le résultat retourne à l'auditeur · approbation par l'auteur du résultat marquée « auto-validation » (EF-321) · décisions journalisées | 319, 321 | 3.11 | S2 |
| US-404 | En tant que resp. de mission, je veux clôturer une campagne afin de figer ses résultats | M | 5 | Résultats, preuves, non-conformités et rapports en lecture seule · rapport final généré et son empreinte SHA-256 enregistrée · comptes externes désactivés, sauf rôle dans une autre campagne ouverte · clôture refusée si une non-conformité élevée ou critique est ouverte (EF-607, à valider par MNA) | 312, 313, 314, 607 | 3.7 | S3 |
| US-406 | En tant qu'admin d'org., je veux rouvrir une campagne clôturée afin de corriger une erreur constatée après la clôture | M | 3 | Réservé à l'admin d'org. · justification obligatoire · réouverture journalisée · ancien rapport final et son empreinte conservés · statut de reprise à confirmer avec MNA | 315 | 3.10 | S3 |
| US-405 | En tant qu'admin d'org., je veux créer la campagne N+1 à partir de N afin de ne pas tout ressaisir | S | 5 | Périmètre, managers et équipe recopiés · preuves et N/A de N proposés au statut « à revalider » | 316 | 3.8 | S3 |

### EPIC 5 — Évaluation des contrôles (M4)

| ID | User story | Prio | Pts | Critères d'acceptation | EF | UC | Sprint |
|---|---|---|---|---|---|---|---|
| US-501 | En tant qu'auditeur, je veux naviguer CLIENT_ORG → campagne → domaine → contrôle → preuve → résultat afin de m'orienter dans une campagne de plusieurs centaines de contrôles | M | 5 | Fil d'Ariane · avancement affiché par domaine · 7 statuts de contrôle, « Non évalué » au départ | 401, 402 | 4.1 | S2 |
| US-502 | En tant qu'auditeur, je veux évaluer un contrôle manuellement afin de traiter les contrôles non automatisables (entretien, observation) | M | 5 | Méthode limitée à celles autorisées par le contrôle · réponse, commentaire, preuves, constat, recommandation · Partiellement conforme ou Non conforme refusé sans commentaire | 405, 406, 407 | 4.2 | S2 |
| US-503 | En tant qu'auditeur, je veux déclarer un contrôle non applicable afin de l'exclure avec une justification | M | 3 | Motif et commentaire obligatoires · évaluateur et date enregistrés automatiquement · statut « N/A proposé » jusqu'à décision du resp. de mission | 408, 409 | 4.3 | S2 |
| US-504 | En tant que resp. de mission, je veux valider ou refuser chaque N/A afin d'éviter les exclusions abusives | M | 3 | Décision journalisée · refus ⇒ contrôle validé « Non conforme » avec le motif en commentaire, et non-conformité créée (US-701) | 409, 410 | 4.4 | S2 |
| US-505 | En tant qu'auditeur, je veux voir l'historique d'un contrôle afin de savoir qui a décidé quoi | M | 3 | Auteur, date, ancien et nouveau statut, méthode, commentaire pour chaque changement | 418 | 4.9 | S2 |
| US-506 | En tant qu'auditeur, je veux qu'un contrôle soit évalué à partir d'une commande fixe afin de ne pas vérifier à la main un paramètre technique | M | 5 | Moteur de règles : comparaison valeur observée / critère · proposition « À vérifier » avec valeurs observée et attendue et horodatage · commandes Active Directory et Linux | 413, 415 | 4.5 | L2 |
| US-507 | En tant que contributeur, je veux télécharger et exécuter le script de collecte puis déposer son résultat afin de fournir les preuves techniques sans donner d'accès à mon SI | M | 5 | Script en lecture seule, limité à la liste blanche des contrôles de la campagne · résultat JSON haché, lié à un jeton à usage unique · jeton ou empreinte invalide ⇒ résultat rejeté | 412, 414 | 4.6 | L2 |
| US-513 | En tant qu'auditeur, je veux accepter, modifier ou rejeter une proposition automatique afin de garder la décision finale | M | 3 | Aucun statut validé sans action explicite de l'auditeur · modification ou rejet impossible sans commentaire · statut proposé et statut validé tous deux conservés | 403, 404, 416 | 4.7 | L2 |
| US-508 | En tant qu'auditeur, je veux valider en lot les propositions automatiques conformes afin de gagner du temps | S | 3 | Validation de plusieurs propositions « Conforme » sélectionnées en une action · une entrée de journal par contrôle | 417 | 4.8 | L2 |
| US-511 | En tant qu'auditeur, je veux documenter un contrôle compensatoire afin de refléter une alternative acceptée | C | 3 | Contrainte, objectif, contrôle mis en place, validation | 419 | 4.10 | — |

*US-512 (évaluation sur un échantillon d'actifs) passe en « Won't » : aucune exigence ne la demande.*

### EPIC 6 — Preuves (M5)

| ID | User story | Prio | Pts | Critères d'acceptation | EF | UC | Sprint |
|---|---|---|---|---|---|---|---|
| US-601 | En tant que contributeur ou auditeur, je veux déposer une preuve afin de la centraliser dans la campagne | M | 8 | Formats de EF-504 · type réel, taille (maximum paramétrable, au moins 3 Go) et antivirus vérifiés, rejet sinon · empreinte SHA-256 · stockage chiffré · métadonnées de EF-507 | 504, 505, 506, 507 | 5.2 | S2 |
| US-610 | En tant qu'auditeur, je veux qu'un remplacement de preuve garde l'ancienne version afin de ne rien perdre | M | 2 | Ancienne version et son empreinte consultables · remplacement journalisé | 508 | 5.2 | S2 |
| US-602 | En tant qu'auditeur, je veux demander une preuve à un contributeur afin d'obtenir ce qui manque | M | 3 | Demande liée à un ou plusieurs contrôles, avec destinataire et échéance · contrôles passés « En attente de preuve » · contributeur notifié | 501 | 5.1 | S2 |
| US-608 | En tant que contributeur, je veux voir mes demandes de preuve et mes actions afin de savoir ce que j'ai à fournir | M | 3 | Mes demandes avec statut et échéance · aucun accès aux statuts des contrôles, aux résultats ni aux rapports (test automatisé) | 502, 503 | 5.11 | S2 |
| US-603 | En tant qu'auditeur, je veux changer le statut d'une preuve afin d'indiquer si elle est recevable | M | 2 | Statuts : à analyser, validée, rejetée, obsolète · changement réservé aux auditeurs | 519 | 5.8 | S2 |
| US-604 | En tant qu'auditeur, je veux être alerté des preuves trop anciennes afin de ne pas conclure sur une preuve périmée | S | 3 | Seuil d'âge paramétrable par type de preuve · signalement quotidien | 521 | 5.10 | S3 |
| US-605 | En tant qu'auditeur, je veux réutiliser une preuve d'une campagne précédente afin d'éviter une nouvelle demande | S | 3 | Proposée au statut « à revalider » · inutilisable dans un résultat validé avant revalidation | 520 | 5.9 | S3 |

### EPIC 6bis — Analyse des preuves par IA locale (M5)

Epic prioritaire du Lot 3 : lire les preuves et les relier aux contrôles est la tâche la plus coûteuse pour les auditeurs (CR du 23/11/2026).

| ID | User story | Prio | Pts | Critères d'acceptation | EF | UC | Sprint |
|---|---|---|---|---|---|---|---|
| US-606 | En tant qu'auditeur, je veux qu'à chaque dépôt la plateforme lise la preuve et propose les contrôles auxquels elle se rapporte, afin de ne plus lire et classer chaque document moi-même | M | 13 | Texte extrait en tâche de fond avec numéros de page ou de section · liens proposés avec une justification courte, au statut « proposé » · aucun envoi vers un service externe · seules les données de l'AUDIT_ORG et de la campagne propriétaires sont utilisées (test avec deux campagnes) | 509, 510, 515, 516 | 5.3, 5.4 | L3 |
| US-607 | En tant qu'auditeur, je veux confirmer, retirer ou ajouter des liens preuve ↔ contrôle afin de corriger la proposition | M | 3 | Une preuve peut être liée à plusieurs contrôles · chaque décision journalisée | 511 | 5.5 | L3 |
| US-509 | En tant qu'auditeur, je veux une proposition de statut justifiée pour chaque lien confirmé afin de n'avoir qu'à vérifier | M | 13 | Statut parmi Conforme, Partiellement conforme, Non conforme · justification, critères satisfaits et non satisfaits, citations (page, extrait), éléments manquants · score de confiance affiché à part · citation introuvable dans la preuve ⇒ proposition écartée et signalée · aucune interface conversationnelle | 512, 513, 514, 517 | 5.6 | L3 |
| US-510 | En tant qu'auditeur, je veux accepter, modifier, rejeter une proposition IA ou demander un complément afin de garder la décision finale | M | 5 | Mêmes règles que US-513 · « demander un complément » crée une demande de preuve (US-602) · décision journalisée | 404, 518 | 5.7 | L3 |
| US-514 | En tant qu'auditeur, je veux demander une réévaluation d'une proposition IA en expliquant ce qui ne va pas, afin d'obtenir un second avis | S | 5 | Commentaire obligatoire · ancienne et nouvelle propositions affichées côte à côte · décision finale à l'auditeur · demande et réponse journalisées | 522 | 5.7 | L3 |

### EPIC 7 — Remédiation (M6)

| ID | User story | Prio | Pts | Critères d'acceptation | EF | UC | Sprint |
|---|---|---|---|---|---|---|---|
| US-701 | En tant qu'auditeur, je veux qu'un contrôle validé non conforme ou partiel crée une non-conformité afin qu'aucun écart ne soit oublié | M | 3 | Création automatique au moment de la validation · constat repris · criticité sur 4 niveaux (faible, moyenne, élevée, critique), échelle paramétrable | 601, 602 | 6.1 | S3 |
| US-702 | En tant que resp. de mission, je veux définir des actions correctives afin d'organiser la correction | M | 3 | Une ou plusieurs actions par non-conformité · description, responsable, échéance | 603 | 6.2 | S3 |
| US-703 | En tant que contributeur, je veux mettre à jour mes actions et joindre une preuve de correction afin de signaler ce qui est fait | M | 3 | Seulement les actions qui me sont affectées · preuve contrôlée comme en US-601 | 604 | 6.3 | S3 |
| US-704 | En tant qu'auditeur, je veux réaliser un retest afin de clôturer ou non la non-conformité | M | 3 | Retest concluant ⇒ non-conformité clôturée · non concluant ⇒ elle reste ouverte et repart en remédiation | 606 | 6.4, 6.5 | S3 |
| US-705 | En tant que lecteur, je veux suivre le plan d'action et voir les actions en retard afin de relancer les responsables | M | 3 | Action non terminée à échéance marquée « en retard » chaque jour et son responsable notifié · plan complet pour le lecteur et le resp. de mission, limité à ses actions pour le contributeur | 605, 608 | 6.6, 6.7 | S3 |

### EPIC 8 — KPI et historique (M7)

| ID | User story | Prio | Pts | Critères d'acceptation | EF | UC | Sprint |
|---|---|---|---|---|---|---|---|
| US-801 | En tant que lecteur, je veux un tableau de bord par campagne afin de connaître l'état de conformité d'un coup d'œil | M | 8 | Tous les indicateurs de EF-701 · calcul sur les seuls statuts validés · formules de EF-703 (à valider par MNA), pondération du partiel paramétrable | 701, 702, 703 | 7.1 | S3 |
| US-802 | En tant que lecteur, je veux comparer la campagne avec la précédente afin de mesurer les progrès | M | 5 | Évolution globale et par domaine · si les versions diffèrent, contrôles sans correspondance signalés « non comparables » | 704 | 7.2 | S3 |
| US-803 | En tant que lecteur ou resp. de mission, je veux une vue consolidée des campagnes où j'ai un rôle afin de comparer les niveaux | C | 5 | KPI principaux de chaque campagne sur un écran, plusieurs CLIENT_ORG possibles | 718 | 7.9 | — |

### EPIC 9 — Reporting (M7)

| ID | User story | Prio | Pts | Critères d'acceptation | EF | UC | Sprint |
|---|---|---|---|---|---|---|---|
| US-901 | En tant qu'auditeur, je veux générer le rapport détaillé en PDF afin de le remettre | M | 8 | Les 12 sections du CDC § 13.1 · rapport conservé avec empreinte SHA-256, date et auteur · génération journalisée | 712, 715 | 7.5 | S3 |
| US-902 | En tant qu'auditeur, je veux le rapport en Word afin de le retoucher avant envoi | M | 5 | Même contenu que le PDF · modèle Word de l'AUDIT_ORG (US-158), modèle par défaut sinon | 712 | 7.5 | S3 |
| US-903 | En tant qu'auditeur, je veux exporter résultats et plan d'action en Excel afin de les retravailler | M | 3 | Un onglet résultats, un onglet plan d'action | 713 | 7.5 | S3 |
| US-906 | En tant que lecteur, je veux télécharger les rapports des campagnes de mon périmètre afin de les consulter | M | 2 | Seulement les campagnes de mon périmètre · téléchargement journalisé | 717 | 7.8 | S3 |
| US-904 | En tant qu'intégrateur, je veux exporter les résultats en CSV et JSON afin de les exploiter dans un autre outil | S | 2 | Fichiers relisibles par un tableur et un parseur JSON standard | 714 | 7.7 | S3 |
| US-905 | En tant qu'auditeur, je veux une synthèse exécutive pré-rédigée par l'IA locale afin de gagner du temps de rédaction | C | 5 | Marquée « brouillon IA » · modifiable avant export | 716 | 7.6 | L3 |

### EPIC 10 — Mapping et couverture croisée (M2, M7)

| ID | User story | Prio | Pts | Critères d'acceptation | EF | UC | Sprint |
|---|---|---|---|---|---|---|---|
| US-1001 | En tant qu'admin plateforme ou admin d'org., je veux importer et éditer un ensemble de mappings versionné afin de relier deux référentiels | M | 8 | Correspondances N–N · type (complet, partiel, multiple, aucun) et justification non vide · ensemble publié non modifiable · import et export JSON ou Excel | 212, 213, 214, 215 | 2.5, 2.6 | L4 |
| US-1002 | En tant qu'auditeur, je veux calculer la couverture estimée de l'autre référentiel afin de ne pas vérifier deux fois la même chose | M | 8 | 5 indicateurs (Couvert, Partiellement couvert, Non couvert, Non mappé, À vérifier) · un test par règle de EF-706 à EF-709 (scénarios T1 à T11) · calcul dans les deux sens · statuts validés uniquement | 702, 705, 706, 707, 708, 709, 711 | 7.3 | L4 |
| US-1003 | En tant que lecteur, je veux voir la couverture croisée afin de connaître la conformité probable à l'autre référentiel | M | 5 | Mention « couverture estimée » à l'écran, dans le rapport et dans l'export · les statuts du référentiel cible ne changent jamais | 710 | 7.4 | L4 |
| US-1004 | En tant qu'auditeur, je veux que le rapport contienne la couverture croisée afin de la remettre au client | M | 3 | Section 11 du rapport remplie, mention « estimée » | 710, 712 | 7.5 | L4 |
| US-1005 | En tant qu'auditeur, je veux voir les preuves déjà liées aux contrôles sources d'un contrôle mappé afin de les réutiliser | S | 5 | Preuves des contrôles sources proposées sur le contrôle cible · réutilisation soumise à validation | 719 | 7.3 | L4 |
| US-1006 | En tant qu'admin plateforme, je veux des correspondances suggérées par similarité afin d'accélérer la construction du mapping | C | 8 | Statut « suggestion » · jamais publiées sans validation humaine | 216 | 2.7 | — |


