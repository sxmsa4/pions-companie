<div align="center">

# 🂡  LUDOTHÈQUE
# PIONS & COMPAGNIE

### Cahier des charges technique et fonctionnel

**Projet Python B2D · Need For School**

---

| CLIENT | DURÉE | TECHNOLOGIE | VERSION |
|:---:|:---:|:---:|:---:|
| Pions & Compagnie | 5 jours | Python 3.12+ | 1.0 |

</div>

---

## 01 · Présentation du projet

### Contexte

L'association **Pions & Compagnie**, située à Rouen, propose un service de prêt de jeux de société à ses adhérents.

Elle dispose actuellement d'un catalogue d'environ 150 jeux, de près de 300 adhérents et d'un historique de 3 500 emprunts depuis septembre 2025.

Les données sont issues de trois exports CSV provenant du logiciel de gestion de la ludothèque.

Cependant, plusieurs problèmes ont été identifiés :
- Des formats de données incohérents.
- Des champs incomplets ou vides.
- Des erreurs de saisie manuelle.
- Des doublons dans le catalogue.
- Des incohérences potentielles entre les différents fichiers.

L'association souhaite fiabiliser ses données et mieux comprendre les habitudes d'emprunt de ses adhérents avant d'envisager le développement d'un système de recommandation personnalisé.

### Objectif général

Développer un outil Python permettant d'auditer, nettoyer et analyser les données de la ludothèque, puis de proposer un premier système de recommandation de jeux.

L'application devra être simple à utiliser, réutilisable sur de nouveaux exports et suffisamment documentée pour être reprise par un autre développeur.

---

## 02 · Objectifs fonctionnels

Le projet repose sur cinq objectifs principaux.

### 2.1 — Audit des données

Identifier et quantifier les anomalies présentes dans les fichiers sources.

- Explorer les données et leurs différentes valeurs.
- Détecter les erreurs de format et de saisie.
- Identifier les doublons.
- Repérer les valeurs manquantes et incohérentes.
- Vérifier les relations entre les différents fichiers.
- Comptabiliser le nombre de lignes concernées par chaque anomalie.

**Livrable :** `AUDIT.md`

### 2.2 — Nettoyage des données

Corriger les anomalies identifiées afin de produire des données fiables et exploitables.

- Normaliser les formats et les valeurs.
- Corriger les incohérences lorsque cela est possible.
- Traiter les champs manquants.
- Identifier et fusionner les jeux en double.
- Préserver les relations entre jeux, adhérents et emprunts.
- Enregistrer chaque correction dans un journal.
- Documenter les règles de nettoyage appliquées.

Les fichiers CSV originaux devront rester inchangés.

**Livrables :** fichiers JSON nettoyés et `NETTOYAGE.md`

### 2.3 — Analyse statistique

Produire des indicateurs permettant à l'association de mieux comprendre son activité.

| Indicateur | Description |
|---|---|
| Top 10 des jeux | Classement des dix jeux les plus empruntés. |
| Popularité des catégories | Nombre d'emprunts par catégorie. |
| Notes moyennes | Moyenne des notes attribuées par catégorie. |
| Durée des emprunts | Durée moyenne des emprunts par catégorie. |
| Retards | Proportion des emprunts rendus en retard par catégorie. |
| Formules d'adhésion | Répartition en nombre et en pourcentage. |
| Évolution mensuelle | Nombre d'emprunts par mois. |
| Préférences par âge | Trois catégories les plus empruntées par tranche d'âge. |

Les indicateurs devront être calculés en Python natif, puis au moins trois d'entre eux seront reproduits avec pandas afin de vérifier la cohérence des résultats.

**Livrable :** `rapport.md`

### 2.4 — Système de recommandation

Développer un premier prototype de recommandation basé sur les habitudes d'emprunt des adhérents.

L'utilisateur saisit le nom d'un jeu et le programme propose cinq autres jeux fréquemment empruntés par les mêmes adhérents.

Le système devra :
- Rechercher un jeu sans tenir compte de la casse.
- Identifier les adhérents ayant emprunté ce jeu.
- Récupérer les autres jeux empruntés par ces adhérents.
- Calculer la fréquence d'apparition de chaque jeu.
- Classer les résultats par popularité.
- Afficher les cinq meilleures recommandations.
- Gérer le cas où le jeu recherché n'existe pas.

**Livrable :** `recommandation.py`

### 2.5 — Réutilisabilité et documentation

Garantir que le programme puisse être repris et utilisé facilement.

- Organisation du code en modules indépendants.
- Fonctions courtes et réutilisables.
- Documentation des traitements effectués.
- Gestion des erreurs.
- Génération automatique des rapports.
- Installation et exécution documentées.

---

## 03 · Données exploitées

Le programme utilisera trois fichiers CSV fournis par la cliente.

### 3.1 — `jeux.csv`

**Catalogue des jeux de société**

| Champ | Type attendu | Description |
|:---|:---:|:---|
| `jeu_id` | Entier | Identifiant unique du jeu |
| `nom` | Texte | Nom du jeu |
| `editeur` | Texte | Éditeur du jeu |
| `annee` | Année | Année de sortie sur 4 chiffres |
| `categories` | Texte | Une ou deux catégories séparées par `\|` |
| `age_min` | Entier | Âge minimum conseillé |
| `nb_joueurs` | Texte | Nombre minimum et maximum de joueurs |
| `duree_partie` | Entier | Durée d'une partie en minutes |
| `date_ajout` | Date | Date d'ajout au catalogue |

### 3.2 — `adherents.csv`

**Informations sur les adhérents**

| Champ | Type attendu | Description |
|:---|:---:|:---|
| `adherent_id` | Entier | Identifiant unique |
| `pseudo` | Texte | Pseudonyme unique |
| `age` | Entier | Âge de l'adhérent |
| `ville` | Texte | Ville de résidence |
| `formule` | Texte | Individuel, Famille ou Étudiant |
| `date_adhesion` | Date | Date d'adhésion |

### 3.3 — `emprunts.csv`

**Historique des emprunts**

| Champ | Type attendu | Description |
|:---|:---:|:---|
| `emprunt_id` | Entier | Identifiant unique de l'emprunt |
| `adherent_id` | Entier | Référence vers un adhérent |
| `jeu_id` | Entier | Référence vers un jeu |
| `date_emprunt` | Date | Date de l'emprunt |
| `date_retour` | Date ou vide | Date de retour du jeu |
| `note` | Entier ou vide | Note comprise entre 1 et 5 |

> **Format des dates :** `AAAA-MM-JJ`  
> **Encodage :** UTF-8  
> **Séparateur CSV :** virgule.

---

## 04 · Contraintes et règles de gestion

### 4.1 — Contraintes techniques

| Élément | Exigence |
|:---|:---|
| Langage | Python 3.12 ou supérieur |
| Interface | Ligne de commande (CLI) |
| Sources | Fichiers CSV |
| Données nettoyées | Fichiers JSON |
| Analyse initiale | Bibliothèque standard Python |
| Analyse avancée | pandas |
| Visualisation | matplotlib |
| Gestion de versions | Git |
| Documentation | Markdown |

**Progression imposée des bibliothèques :**

- Lundi au mercredi : bibliothèque standard Python uniquement.
- Jeudi après-midi : introduction de pandas et matplotlib.

### 4.2 — Règles de gestion

**Identifiants et relations**
- Chaque identifiant doit être unique dans son fichier.
- Chaque emprunt doit référencer un adhérent existant.
- Chaque emprunt doit référencer un jeu existant.
- Les relations entre les trois fichiers doivent être conservées.

**Catalogue**
- Les catégories doivent appartenir au référentiel fourni.
- Une ou deux catégories sont autorisées par jeu.
- Les doublons doivent être fusionnés sans perdre les emprunts associés.

**Emprunts**
- La durée normale d'un prêt est de 21 jours.
- Une date de retour vide indique un emprunt en cours.
- Une note vide indique que l'adhérent n'a pas évalué le jeu.
- Les notes doivent être comprises entre 1 et 5.

**Intégrité des données**
- Les fichiers CSV originaux ne doivent jamais être modifiés.
- Toute correction doit être réalisée par le programme.
- Chaque correction doit être documentée et comptabilisée.
- Les traitements doivent être reproductibles.

### 4.3 — Gestion des retards

Un emprunt est considéré comme en retard lorsque sa durée dépasse 21 jours.

Les emprunts non encore rendus devront être identifiés séparément afin de ne pas fausser les statistiques de durée moyenne et de retards.

La méthode de calcul retenue devra être explicitée dans le rapport final.

### 4.4 — Reproductibilité

Le processus de nettoyage devra être déterministe.

Deux exécutions successives sur les mêmes fichiers sources devront produire exactement les mêmes résultats.

Aucune modification manuelle des fichiers générés ne devra être nécessaire.

---

## 05 · Organisation technique

### 5.1 — Architecture logicielle

Le programme sera découpé en plusieurs modules afin de séparer les responsabilités.

| Fichier | Responsabilité |
|:---|:---|
| `echauffement.py` | Exercices préparatoires Python |
| `chargement.py` | Lecture et chargement des CSV |
| `audit.py` | Détection et comptabilisation des anomalies |
| `nettoyage.py` | Correction, normalisation et export JSON |
| `analyses.py` | Calcul des indicateurs en Python natif |
| `analyses_pandas.py` | Reproduction des analyses avec pandas |
| `recommandation.py` | Système de recommandation |
| `main.py` | Point d'entrée et menu principal |

### 5.2 — Arborescence du projet

```text
ludotheque-data/
│
├── README.md
├── CAHIER_DES_CHARGES.md
├── AUDIT.md
├── NETTOYAGE.md
├── requirements.txt
│
├── data/
│   ├── brut/
│   │   ├── jeux.csv
│   │   ├── adherents.csv
│   │   └── emprunts.csv
│   │
│   └── propre/
│       ├── jeux.json
│       ├── adherents.json
│       └── emprunts.json
│
├── echauffement.py
├── chargement.py
├── audit.py
├── nettoyage.py
├── analyses.py
├── analyses_pandas.py
├── recommandation.py
├── main.py
│
└── rapport.md
```

### 5.3 — Fonctionnement général

Le traitement des données suivra le processus suivant :

```text
       ┌──────────────────────────┐
       │      FICHIERS CSV        │
       │                          │
       │  jeux.csv                │
       │  adherents.csv           │
       │  emprunts.csv            │
       └────────────┬─────────────┘
                    │
                    ▼
       ┌──────────────────────────┐
       │      CHARGEMENT          │
       │                          │
       │  Lecture des données     │
       └────────────┬─────────────┘
                    │
                    ▼
       ┌──────────────────────────┐
       │         AUDIT            │
       │                          │
       │  Détection des anomalies │
       │  Comptabilisation        │
       └────────────┬─────────────┘
                    │
                    ▼
       ┌──────────────────────────┐
       │       NETTOYAGE          │
       │                          │
       │  Corrections             │
       │  Normalisation           │
       │  Fusion des doublons     │
       └────────────┬─────────────┘
                    │
                    ▼
       ┌──────────────────────────┐
       │      DONNÉES JSON        │
       │                          │
       │  jeux.json               │
       │  adherents.json          │
       │  emprunts.json           │
       └────────────┬─────────────┘
                    │
                    ▼
       ┌──────────────────────────┐
       │        ANALYSES          │
       │                          │
       │  Statistiques            │
       │  Indicateurs             │
       │  Graphiques              │
       └────────────┬─────────────┘
                    │
                    ▼
       ┌──────────────────────────┐
       │    RECOMMANDATIONS       │
       │                          │
       │  Suggestions de jeux     │
       └────────────┬─────────────┘
                    │
                    ▼
       ┌──────────────────────────┐
       │       RAPPORT FINAL      │
       │                          │
       │  rapport.md              │
       └──────────────────────────┘
```

---

## 06 · Livrables attendus

Le projet devra fournir les éléments suivants :

| Livrable | Description |
|:---|:---|
| `CAHIER_DES_CHARGES.md` | Présentation des besoins et spécifications |
| `AUDIT.md` | Rapport des anomalies détectées |
| `NETTOYAGE.md` | Documentation des règles de nettoyage |
| `jeux.json` | Catalogue nettoyé |
| `adherents.json` | Adhérents nettoyés |
| `emprunts.json` | Historique des emprunts nettoyé |
| `analyses.py` | Analyses en Python natif |
| `analyses_pandas.py` | Analyses avec pandas |
| `recommandation.py` | Système de recommandation |
| `rapport.md` | Rapport final généré automatiquement |
| `README.md` | Documentation d'installation et d'utilisation |
| `requirements.txt` | Liste des dépendances |

L'ensemble du code source sera fourni dans un dépôt Git organisé selon l'arborescence définie précédemment.

---

## 07 · Planning prévisionnel

Le projet sera réalisé sur cinq jours, avec une progression quotidienne.

| Jour | Travail réalisé | Résultat attendu |
|:---:|:---|:---|
| **Lundi** | Analyse du besoin, cahier des charges, installation et initialisation du projet. | Cahier des charges V1 et environnement opérationnel. |
| **Mardi** | Chargement, exploration et audit des données. | `chargement.py`, `audit.py` et `AUDIT.md`. |
| **Mercredi** | Nettoyage, normalisation et traitement des doublons. | Fichiers JSON propres et `NETTOYAGE.md`. |
| **Jeudi** | Analyses statistiques, recommandations et pandas. | Indicateurs, recommandations et graphique. |
| **Vendredi** | Finalisation, documentation et démonstration. | Programme opérationnel et rapport final. |

Chaque journée se terminera par un commit Git et un point d'avancement de 10 minutes.

---

## 08 · Validation et critères de réussite

Le projet sera considéré comme terminé lorsque les critères suivants seront satisfaits.

| Critère | Résultat attendu |
|:---|:---|
| Chargement | Les trois fichiers CSV sont correctement lus. |
| Audit | Au moins 10 types d'anomalies sont identifiés et quantifiés. |
| Nettoyage | Toutes les règles de correction sont justifiées et documentées. |
| Doublons | Les jeux en double sont fusionnés sans perte d'emprunts. |
| Reproductibilité | Le nettoyage produit des résultats identiques à chaque exécution. |
| Indicateurs | Les statistiques demandées sont correctement calculées. |
| Recommandation | Cinq suggestions cohérentes sont proposées. |
| pandas | Au moins trois indicateurs sont reproduits et vérifiés. |
| Visualisation | Au moins un graphique est généré. |
| Documentation | L'installation et l'utilisation sont expliquées. |
| Déploiement | Le projet fonctionne depuis un nouvel environnement. |
| Présentation | Chaque membre du binôme sait expliquer le fonctionnement du code. |



## 09 · Restitution finale

Une démonstration de 15 minutes sera réalisée le vendredi, suivie de 10 minutes de questions.

| Présentation | Durée |
|:---|:---:|
| Résultats de l'audit | 2 min |
| Règles de nettoyage et justifications | 4 min |
| Indicateurs et enseignements | 4 min |
| Démonstration du système de recommandation | 3 min |
| Limites et perspectives | 2 min |
| **TOTAL** | **15 min** |

Le dépôt Git devra être transmis à la cliente avant la démonstration.

Chaque membre du binôme devra être capable d'expliquer les différentes parties du programme.

---

<div align="center">

---

**PIONS & COMPAGNIE**

*Fiabiliser les données aujourd'hui pour mieux exploiter les usages de demain.*

Projet Python B2D · Need For School · Décembre 2026

**CAHIER DES CHARGES — VERSION 1.0**

</div>