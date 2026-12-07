# Articles de recherche proposés : 20 lectures pour le PFE

> **But :** proposer 20 articles à lire avant de décider lesquels garder dans le mémoire. Aucun ne figure déjà dans [Bibliographie.md](Bibliographie.md) ([A1] à [A14]).
>
> **Vérification (30/11/2026) :** titre, auteurs et publication contrôlés (Crossref, arXiv, OpenAlex ou site de l'éditeur). Les descriptions s'appuient sur les **résumés** (et sur des extraits du texte pour P3 ; **P5 a été lu en entier le 07/12/2026**), pas sur une lecture intégrale. **Lire l'article avant d'en citer un chiffre.** Les rubriques « Comment l'utiliser » sont nos propositions, pas des conclusions des auteurs.
>
> **Citations :** nombre OpenAlex au 30/11/2026, arrondi. C'est un indice de poids, pas de qualité : un article de 2026 n'a pas encore eu le temps d'être cité.
>
> **Priorité :** 🔴 à lire en premier · 🟠 important · 🟡 utile pour justifier un choix précis

## Vue d'ensemble

| # | Article | Publié dans | Citations | Sert à | Priorité |
|---|---|---|---|---|---|
| P1 | Security Certification in Payment Card Industry | ACM CCS 2019 | ~50 | Problématique PCI DSS | 🔴 |
| P2 | Trust is Good, Control is Better | IEEE Trans. on Cloud Computing 2018 | ~145 | Audit continu | 🟠 |
| P3 | A Frame of Reference for Research of Integrated GRC | IFIP CMS 2010 | ~165 | Définition de la GRC | 🟡 |
| P4 | Rethinking Legal Compliance Automation | IEEE RE 2024 | ~80 | Méthode 2 | 🔴 |
| P5 | IntelliAudit | arXiv 2026 (prépublication) | 0 | Méthode 2 | 🔴 |
| P6 | AMOE | DBSec 2023 | ~10 | Analyse des politiques | 🟠 |
| P7 | The Amplifier Effect | IEEE CSR 2026 | 0 | Moteur de mapping | 🔴 |
| P8 | Automated Compliance Mapping in Cloud Security | Procedia Computer Science 2026 | 0 | Moteur de mapping | 🔴 |
| P9 | Automated Implementation of Windows-related Guides | IEEE/ACM ASE 2020 | ~15 | Méthode 1 | 🟡 |
| P10 | Lost in the Middle | TACL 2024 | ~7 300 | Justifier le RAG | 🔴 |
| P11 | HNSW | IEEE TPAMI 2020 | ~3 900 | Index pgvector | 🟡 |
| P12 | RAGAs | EACL 2024 (démo) | ~2 100 | Évaluer le RAG | 🟠 |
| P13 | Generate Text with Citations (ALCE) | EMNLP 2023 | ~1 200 | Citations vérifiées | 🔴 |
| P14 | Semantic Entropy | Nature 2024 | ~2 700 | Score de confiance | 🔴 |
| P15 | AWQ | MLSys 2024 (Best Paper) | ~1 400 | LLM sur notre GPU | 🟠 |
| P16 | Formalizing and Benchmarking Prompt Injection | USENIX Security 2024 | ~850 | Sécurité de l'IA | 🔴 |
| P17 | Text Embeddings Reveal (Almost) As Much As Text | EMNLP 2023 | ~400 | Protection des embeddings | 🟠 |
| P18 | Tamper-Evident Logging | USENIX Security 2009 | ~325 | Journal d'audit | 🟠 |
| P19 | Role-Based Access Control Models | IEEE Computer 1996 | ~6 900 | RBAC | 🟡 |
| P20 | To Trust or to Think | PACM HCI (CSCW) 2021 | ~2 300 | Validation par l'auditeur | 🔴 |

---

## A. PCI DSS, audit et GRC

### P1. Security Certification in Payment Card Industry: Testbeds, Measurements, and Recommendations 🔴
- **Publication :** S. Rahaman, G. Wang, D. Yao, *ACM CCS 2019*, p. 481-498
- **Lien :** https://doi.org/10.1145/3319535.3363195 · PDF libre : https://arxiv.org/abs/2002.02855
- **Sujet :** mesure de la certification PCI DSS en pratique. Aucun des 6 scanners PCI testés ne respecte entièrement les consignes, et 86 % des 1 203 sites e-commerce analysés ont au moins une violation qui aurait dû les disqualifier.
- **Ce qu'on apprend :** l'écart entre la norme et son application, et les limites d'un contrôle uniquement automatisé.
- **Comment l'utiliser :** problématique et motivation du mémoire ; argument pour combiner collecte, preuves et jugement de l'auditeur. L'étude porte sur l'e-commerce : ne pas généraliser aux banques.

### P2. Trust is Good, Control is Better: Creating Secure Clouds by Continuous Auditing 🟠
- **Publication :** S. Lins, S. Schneider, A. Sunyaev, *IEEE Transactions on Cloud Computing*, vol. 6, n° 3, p. 890-903, 2018
- **Lien :** https://doi.org/10.1109/tcc.2016.2522411
- **Sujet :** architecture conceptuelle d'audit continu, construite à partir de la littérature, d'entretiens et d'ateliers avec des praticiens.
- **Ce qu'on apprend :** les composants d'un audit continu, et pourquoi la plupart des méthodes existantes ne conviennent pas à un auditeur **tiers**, ce qui est la position de MNA.
- **Comment l'utiliser :** comparer ses composants à notre architecture ; complète [A13] pour les campagnes répétées et la Méthode 1.

### P3. A Frame of Reference for Research of Integrated Governance, Risk and Compliance (GRC) 🟡
- **Publication :** N. Racz, E. Weippl, A. Seufert, *IFIP CMS 2010*, LNCS, p. 106-117
- **Lien :** https://doi.org/10.1007/978-3-642-13241-4_11 · PDF libre : https://inria.hal.science/hal-01056386
- **Sujet :** définition scientifique de la GRC, tirée de la littérature puis évaluée par une enquête auprès de 131 répondants.
- **Ce qu'on apprend :** une définition citable et un cadre reliant stratégie, processus, technologie et personnes.
- **Comment l'utiliser :** définition du chapitre 1 ; situer Audit Nostra par rapport aux outils GRC comparés.

---

## B. IA pour la vérification de conformité (Méthode 2)

### P4. Rethinking Legal Compliance Automation: Opportunities with Large Language Models 🔴
- **Publication :** S. Hassani, M. Sabetzadeh, D. Amyot, J. Liao, *IEEE RE 2024*, p. 432-440
- **Lien :** https://doi.org/10.1109/re59067.2024.00051 · PDF libre : https://arxiv.org/abs/2404.14356
- **Sujet :** vérification de conformité par LLM (accords de traitement de données face au RGPD).
- **Ce qu'on apprend :** analyser un contexte plus large que la phrase, et produire une décision **avec explication et justification** plutôt qu'une simple classification.
- **Comment l'utiliser :** justifier notre découpage en passages et notre sortie « statut + justification ». Les auteurs présentent leurs résultats comme préliminaires.

### P5. IntelliAudit: Using Large Language Models to Evaluate Audit Controls 🔴
- **Publication :** A. Wilson, S. Moradi Sabet, D. Shakimov *et al.*, arXiv:2608.07688, août 2026 (**prépublication, pas encore évaluée par les pairs à notre connaissance**)
- **Lien :** https://arxiv.org/abs/2608.07688
- **Sujet :** évaluation de preuves d'audit par LLM et recherche documentaire, sur 14 contrôles ISO 27001 et 4 organisations simulées, avec des auditeurs. **Le travail le plus proche du nôtre dans cette liste.**
- **Ce qu'on apprend :** trois rôles (Auditor, Defender, Judge) ; des statuts comme `PARTIAL`, `NON_COMPLIANT` et `INSUFFICIENT_EVIDENCE`, très proches des nôtres ; les auditeurs ont dû corriger des recommandations trop permissives.
- **Comment l'utiliser :** comparer notre pipeline ; s'inspirer du protocole d'évaluation et de la construction des preuves synthétiques. Marquer notre différence : PCI DSS et GIE, IA locale, mapping.
- **Retenu par le binôme (07/12/2026) :** l'escalade entre agents, rendue **symétrique** (un Contradicteur conteste aussi les verdicts CONFORME), les 4 statuts avec INSUFFISANT réservé au Juge, et le réexamen à la demande de l'auditeur → [Pipeline_IA_Methode2.md](../conception/Pipeline_IA_Methode2.md). Bibliographie : [A15]. Attention, l'article utilise un LLM dans le cloud (Claude Sonnet 4.6) et ne publie aucune exactitude : seulement des notes d'auditeurs sur 5.

### P6. AMOE: A Tool to Automatically Extract and Assess Organizational Evidence for Continuous Cloud Audit 🟠
- **Publication :** F. Deimling, M. Fazzolari, *DBSec 2023*, LNCS, p. 369-385
- **Lien :** https://doi.org/10.1007/978-3-031-37586-6_22 · PDF libre : https://arxiv.org/abs/2307.16541
- **Sujet :** extraction de preuves **organisationnelles** dans des politiques de sécurité, par question-réponse (NLP).
- **Ce qu'on apprend :** interroger un document de politique par des questions ; la bonne réponse est retrouvée pour plus de la moitié des métriques testées.
- **Comment l'utiliser :** point de comparaison pour notre RAG ; idée de formuler chaque critère PCI 12.x comme une question de recherche.

---

## C. Mapping entre référentiels

### P7. The Amplifier Effect: Human-Factor Risks of AI-Suggested Correlation and Auto-Propagation in Multi-Framework GRC Self-Assessment 🔴
- **Publication :** N. Kekatos, M. Ioannou, M. Korgiala-Karyda, A. Lekidis, T. Nianios, *IEEE CSR 2026*, p. 859-864
- **Lien :** https://doi.org/10.1109/csr69374.2026.11759994 · PDF libre : https://arxiv.org/abs/2610.07866
- **Sujet :** risque de propager automatiquement une réponse entre référentiels : une seule évaluation trop optimiste se réplique en « preuve » pour plusieurs d'entre eux.
- **Ce qu'on apprend :** un cadre de notation à six dimensions, appliqué à treize outils (évaluation de conception, pas une étude empirique).
- **Comment l'utiliser :** **justifier nos règles prudentes** (seuls les statuts validés comptent, « couverture estimée », jamais d'évaluation directe par mapping) ; noter Audit Nostra avec ce cadre.

### P8. Automated Compliance Mapping in Cloud Security with Domain-Adapted Sentence Transformers 🔴
- **Publication :** J. Bianchi, L. Petrillo, F. Martinelli, M. Petrocchi, *Procedia Computer Science*, vol. 292, p. 4976-4985, 2026
- **Lien :** https://doi.org/10.1016/j.procs.2026.10.068 · PDF libre : https://arxiv.org/abs/2607.06364
- **Sujet :** rapprocher des contrôles de référentiels différents par embeddings adaptés au domaine (3 499 paires, étendues jusqu'à 13 996).
- **Ce qu'on apprend :** les modèles adaptés au domaine battent leurs versions génériques ; nDCG@10 de 0,870 entre standards.
- **Comment l'utiliser :** **suggérer** des correspondances PCI DSS ↔ GIE avec BGE-M3, que MNA valide ; reprendre nDCG@10 comme métrique. Leurs données (cinq standards européens) diffèrent des nôtres.

---

## D. Collecte technique (Méthode 1)

### P9. Automated Implementation of Windows-related Security-Configuration Guides 🟡
- **Publication :** P. Stöckle, B. Grobauer, A. Pretschner, *IEEE/ACM ASE 2020*, p. 598-610
- **Lien :** https://doi.org/10.1145/3324884.3416540 · PDF libre : https://arxiv.org/abs/2209.08936
- **Sujet :** extraire par NLP (règles écrites à la main) le réglage et la valeur décrits dans les guides CIS et DISA STIG pour Windows, les vérifier contre le catalogue ADMX, puis les **appliquer** (GPO, PowerShell, secedit, auditpol). La vérification de conformité est laissée à SCAP/OVAL.
- **Ce qu'on apprend :** sur le guide DISA Windows Server 2016, seules **207 règles sur 274** sont automatisables (environ 24 % ne le sont pas) ; **200 sur 207** sont automatisées après correction manuelle. Les auteurs reconnaissent que leur NLP ne marche que parce que CIS et DISA sont rédigés de façon très répétitive. Certaines vérifications OVAL officielles sont elles-mêmes fausses.
- **⚠️ Chiffres :** les « 83 % sans effort manuel » du résumé n'ont pas de base claire (le texte donne aussi 63 %, 90 %, 96,6 % et 97 % selon la façon de compter). Citer seulement 207/274 et 200/207.
- **Décision du binôme (07/12/2026) :** le cœur de l'article (NLP + application des réglages) **ne s'applique pas** : notre Méthode 1 utilise des commandes **prédéfinies** (décision du stage), en **lecture seule**, sur PCI DSS rédigé en langage normal. On le garde en 🟡 pour trois usages seulement :
  1. **Justifier la bibliothèque fermée** de commandes : l'extraction automatique n'est fiable que sur des guides très répétitifs, ce que PCI DSS n'est pas.
  2. **Ordre de grandeur** : même le guide le plus technique a ~24 % de règles non automatisables → appuie le tableau « Automatisable / IA / Manuel » et un drapeau explicite « non automatisable ».
  3. **Tests** : une vérification peut être fausse → tester chaque commande et chaque règle sur une machine de lab conforme et une non conforme.
- **À ne pas faire :** le présenter comme la base de notre Méthode 1. Pour les valeurs attendues des réglages (PCI DSS 2.2.1 renvoie aux standards de durcissement), citer directement les **benchmarks CIS**, pas P9.

---

## E. RAG, LLM local et fiabilité

### P10. Lost in the Middle: How Language Models Use Long Contexts 🔴
- **Publication :** N. F. Liu, K. Lin, J. Hewitt *et al.*, *TACL*, vol. 12, p. 157-173, 2024
- **Lien :** https://doi.org/10.1162/tacl_a_00638 · PDF libre : https://arxiv.org/abs/2307.03172
- **Sujet :** les LLM exploitent mal une information placée au milieu d'un long contexte.
- **Ce qu'on apprend :** la position des passages dans le prompt change la qualité de la réponse.
- **Comment l'utiliser :** appuyer le choix du RAG contre le « contexte complet », en complément de notre benchmark ; placer les meilleurs passages au début ou à la fin, et mesurer l'effet.

### P11. Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs 🟡
- **Publication :** Y. A. Malkov, D. A. Yashunin, *IEEE TPAMI*, vol. 42, n° 4, p. 824-836, 2020
- **Lien :** https://doi.org/10.1109/tpami.2018.2889473 · PDF libre : https://arxiv.org/abs/1603.09320
- **Sujet :** algorithme HNSW de recherche approximative de plus proches voisins.
- **Ce qu'on apprend :** le fonctionnement de l'index et son compromis entre vitesse et rappel.
- **Comment l'utiliser :** justifier l'index HNSW de pgvector et régler `m`, `ef_construction` et `ef_search` ; comparer à une recherche exacte si le volume par client est petit.

### P12. RAGAs: Automated Evaluation of Retrieval Augmented Generation 🟠
- **Publication :** S. Es, J. James, L. Espinosa Anke, S. Schockaert, *EACL 2024 (System Demonstrations)*, p. 150-158
- **Lien :** https://doi.org/10.18653/v1/2024.eacl-demo.16
- **Sujet :** métriques d'évaluation d'un RAG sans annotation humaine de référence.
- **Ce qu'on apprend :** évaluer séparément la recherche, la fidélité aux passages et la réponse.
- **Comment l'utiliser :** compléter l'exactitude et le F1 dans llm-benchmark. Si un LLM sert de juge, qu'il soit **local**, et garder notre vérité terrain comme référence.

### P13. Enabling Large Language Models to Generate Text with Citations (ALCE) 🔴
- **Publication :** T. Gao, H. Yen, J. Yu, D. Chen, *EMNLP 2023*, p. 6465-6488
- **Lien :** https://doi.org/10.18653/v1/2023.emnlp-main.398 · PDF libre : https://arxiv.org/abs/2305.14627
- **Sujet :** benchmark des citations produites par des LLM ; sur le jeu ELI5, même les meilleurs modèles manquent d'un support complet dans 50 % des cas.
- **Ce qu'on apprend :** mesurer la qualité d'une citation séparément de l'exactitude de la réponse.
- **Comment l'utiliser :** **aller plus loin que « l'extrait existe »** : vérifier aussi qu'il **soutient** la conclusion. Métrique à ajouter à notre évaluation.

### P14. Detecting Hallucinations in Large Language Models Using Semantic Entropy 🔴
- **Publication :** S. Farquhar, J. Kossen, L. Kuhn, Y. Gal, *Nature*, vol. 630, p. 625-630, 2024
- **Lien :** https://doi.org/10.1038/s41586-024-07421-0
- **Sujet :** détecter une partie des hallucinations (les confabulations) en mesurant l'incertitude au niveau du **sens** des réponses.
- **Ce qu'on apprend :** une même idée pouvant s'écrire de plusieurs façons, on mesure la dispersion du sens plutôt que celle des mots.
- **Comment l'utiliser :** renforcer le score de confiance, dont 30 % repose sur l'auto-confiance du modèle : relancer N fois et comparer les réponses. Le coût GPU est multiplié, donc à réserver aux cas douteux. Ne couvre pas toutes les erreurs.

### P15. AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration 🟠
- **Publication :** J. Lin, J. Tang, H. Tang *et al.*, *MLSys 2024* (**Best Paper Award**)
- **Lien :** https://proceedings.mlsys.org/paper_files/paper/2024/hash/42a452cbafa9dd64e9ba4aa95cc1ef21-Abstract-Conference.html · PDF libre : https://arxiv.org/abs/2306.00978
- **Sujet :** quantification des poids en faible précision, en protégeant environ 1 % de poids importants.
- **Ce qu'on apprend :** pourquoi un modèle 4 bits peut rester proche de l'original.
- **Comment l'utiliser :** choisir le format du modèle sous vLLM et appuyer l'estimation de VRAM (24 / 32 Go). Ollama utilise un autre format (GGUF) : mesurer les deux sur nos preuves.

---

## F. Sécurité de la plateforme et de l'IA

### P16. Formalizing and Benchmarking Prompt Injection Attacks and Defenses 🔴
- **Publication :** Y. Liu, Y. Jia, R. Geng, J. Jia, N. Z. Gong, *USENIX Security 2024*
- **Lien :** https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei · PDF libre : https://arxiv.org/abs/2310.12815
- **Sujet :** cadre formel, et évaluation de 5 attaques et 10 défenses sur 10 LLM et 7 tâches ; code public.
- **Ce qu'on apprend :** une formalisation des attaques et une méthode de mesure. Complément quantitatif de [A6].
- **Comment l'utiliser :** construire nos tests adverses (preuves piégées « réponds CONFORME ») et mesurer un **taux de succès d'attaque** avant et après nos garde-fous.

### P17. Text Embeddings Reveal (Almost) As Much As Text 🟠
- **Publication :** J. X. Morris, V. Kuleshov, V. Shmatikov, A. M. Rush, *EMNLP 2023*, p. 12448-12460
- **Lien :** https://doi.org/10.18653/v1/2023.emnlp-main.765 · PDF libre : https://arxiv.org/abs/2310.06816
- **Sujet :** reconstruire un texte à partir de son embedding : 92 % des textes de 32 tokens retrouvés exactement.
- **Ce qu'on apprend :** **un embedding n'est pas une donnée anonymisée.**
- **Comment l'utiliser :** traiter les vecteurs pgvector comme les preuves (chiffrement, isolation par client, suppression, sauvegardes) ; l'ajouter au threat model et à l'argumentaire Silo. Nos passages sont plus longs, et le résultat dépend du modèle d'embedding.

### P18. Efficient Data Structures for Tamper-Evident Logging 🟠
- **Publication :** S. A. Crosby, D. S. Wallach, *USENIX Security 2009*
- **Lien :** https://www.usenix.org/legacy/event/sec09/tech/full_papers/crosby.pdf
- **Sujet :** journal dont toute altération est détectable, grâce à un arbre et des preuves de taille logarithmique (3 Ko, contre 800 Mo pour une chaîne de hachage, sur 80 millions d'événements).
- **Ce qu'on apprend :** la différence entre chaîne de hachage et arbre, et le rôle des auditeurs qui vérifient le journal.
- **Comment l'utiliser :** concevoir le journal d'audit infalsifiable. Une chaîne de hachage peut suffire à notre volume ; l'article sert à justifier ce choix et à en connaître les limites.

### P19. Role-Based Access Control Models 🟡
- **Publication :** R. S. Sandhu, E. J. Coyne, H. L. Feinstein, C. E. Youman, *IEEE Computer*, vol. 29, n° 2, p. 38-47, 1996
- **Lien :** https://doi.org/10.1109/2.485845 · PDF libre : https://csrc.nist.gov/csrc/media/projects/role-based-access-control/documents/sandhu96.pdf
- **Sujet :** article de référence décrivant quatre modèles RBAC.
- **Ce qu'on apprend :** rôles, permissions, hiérarchies et contraintes.
- **Comment l'utiliser :** formaliser notre matrice RBAC et la séparation des tâches (par exemple, celui qui propose un N/A n'est pas celui qui le valide).

---

## G. L'auditeur face à l'IA

### P20. To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making 🔴
- **Publication :** Z. Buçinca, M. B. Malaya, K. Z. Gajos, *Proceedings of the ACM on Human-Computer Interaction*, vol. 5, CSCW1, 2021
- **Lien :** https://doi.org/10.1145/3449287 · PDF libre : https://arxiv.org/abs/2102.09692
- **Sujet :** expérience (N = 199). On suit souvent une IA même quand elle a tort, et **ajouter des explications ne semble pas suffire** à l'éviter.
- **Ce qu'on apprend :** obliger l'utilisateur à réfléchir réduit la sur-confiance, mais ces interfaces sont moins appréciées.
- **Comment l'utiliser :** concevoir l'écran de validation, par exemple demander l'avis de l'auditeur **avant** d'afficher celui de l'IA, ou rendre obligatoire l'ouverture des citations. La validation humaine n'est une garantie que si l'interface l'encourage.

---

## Par où commencer

1. **Le cœur du sujet :** P5, P4, P7, P8
2. **La fiabilité de l'IA :** P10, P13, P14, P20
3. **La problématique et la sécurité :** P1, P16
4. **Le reste**, selon le chapitre à rédiger

## Décision du binôme

| # | Lu par | Garder ? | Chapitre du mémoire | Notes |
|---|---|---|---|---|
| P1 | | | | |
| P2 | | | | |
| P3 | | | | |
| P4 | | | | |
| P5 | Binôme | ✅ Oui → [A15] | Ch. 1 (IA pour l'audit), Ch. 3 (conception du module IA) | Retenu : agents + escalade symétrique, statuts, réexamen par l'auditeur |
| P6 | | | | |
| P7 | | | | |
| P8 | | | | |
| P9 | Binôme | ✅ Oui (🟡) → [A16] | Ch. 3 (choix de la Méthode 1), Ch. 4 (tests) | Seulement pour justifier les commandes prédéfinies, l'ordre de grandeur non automatisable et les tests sur lab |
| P10 | | | | |
| P11 | | | | |
| P12 | | | | |
| P13 | | | | |
| P14 | | | | |
| P15 | | | | |
| P16 | | | | |
| P17 | | | | |
| P18 | | | | |
| P19 | | | | |
| P20 | | | | |
