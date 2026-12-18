# Nettoyage des données 

Ce document décrit les règles appliquées par `nettoyage.py` pour produire les fichiers JSON propres dans `data/propre/` (`jeux.json`, `adherents.json`, `emprunts.json`) sans modifier les CSV bruts de `data/brut/`.

## Règles de nettoyage et de conversion

| Règle / Clé du journal | Fichier | Traitement appliqué | Justification | Décision cliente / Statut |
| :--- | :--- | :--- | :--- | :--- |
| `doublons_jeux_fusionnes` | `jeux.csv` | Fusionne les jeux ayant la même clé `(nom_normalise, annee)` en gardant le premier `jeu_id` | Évite les fiches en double | À confirmer avec Inès Garnier |
| `emprunts_rattaches_jeu_conserve` | `emprunts.csv` | Réécrit `jeu_id` vers l'identifiant du jeu conservé | Aucun historique d'emprunt perdu | Validé |
| `categories_normalisees` | `jeux.csv` | Unifie `,` et `\|`, nettoie espaces/casse, applique les synonymes (`Coop` → `Coopératif`, `Jeux de mots` → `Mots`) et dédoublonne en liste | Facilite les regroupements par catégorie | À vérifier avec le référentiel |
| `durees_converties` | `jeux.csv` | Retire `min` / `minute` / `minutes` et espaces, convertit en `int` | Uniformise la durée en minutes | Validé |
| `durees_invalides_a_none` | `jeux.csv` | Remplace les durées non convertibles par `None` | Évite les erreurs de typage | À vérifier |
| `annees_hors_plage_a_none` | `jeux.csv` | Met `annee` à `None` si hors `1900–2026` | Écarte les années aberrantes | À vérifier |
| `dates_ajout_invalides_a_none` | `jeux.csv` | Normalise en `AAAA-MM-JJ` ; met `None` si invalide | Format de date unique | Validé |
| `ages_invalides_a_none` | `adherents.csv` | Convertit en `int` si entre `3` et `120`, sinon `None` | Neutralise les âges aberrants (`-3`, `999`) | À confirmer avec Inès Garnier |
| `villes_normalisees` | `adherents.csv` | Nettoie les espaces multiples et applique `.title()` | Harmonise l'affichage des communes | À vérifier (tirets / particules) |
| `formules_normalisees` | `adherents.csv` | Nettoie les espaces et applique `.capitalize()` | Harmonise `Individuel`, `Famille`, `Étudiant` | Validé |
| `dates_adhesion_invalides_a_none` | `adherents.csv` | Normalise en `AAAA-MM-JJ` ; met `None` si invalide | Format de date homogène | Validé |
| `dates_retour_invalides_a_none` | `emprunts.csv` | Garde `None` si vide ; normalise en `AAAA-MM-JJ` ou met `None` si invalide | Distingue prêts non rendus et formats cassés | Validé |
| `notes_hors_bornes_ou_invalides_a_none` | `emprunts.csv` | Virgule → point ; garde `None` si vide ou hors `0–5` | Protège les moyennes (ex. `10.0`) | À confirmer avec Inès Garnier |

## Journal des corrections (résultat réel)

Volumes après exécution de `python nettoyage.py` :
- `data/propre/jeux.json` : 144 jeux
- `data/propre/adherents.json` : 300 adhérents
- `data/propre/emprunts.json` : 3 477 emprunts

Compteurs du journal (`Counter`) :
- `emprunts_rattaches_jeu_conserve` : 73
- `villes_normalisees` : 47
- `categories_normalisees` : 17
- `formules_normalisees` : 15
- `notes_hors_bornes_ou_invalides_a_none` : 13
- `durees_converties` : 9
- `doublons_jeux_fusionnes` : 7
- `ages_invalides_a_none` : 4
- `durees_invalides_a_none` : 3