# Audit des données — Ludothèque

Périmètre analysé :
- `jeux.csv` (151 lignes)
- `adherents.csv` (300 lignes)
- `emprunts.csv` (3 477 lignes)

| Problème | Fichier | Nombre de lignes | Exemple |
| :--- | :--- | :--- | :--- |
| Catégories mal formatées (espaces, casse, `\|`, `,`, synonymes) | `jeux.csv` | 66 | `'Ambiance '`, `'AMBIANCE\|mots'`, `'Coop'` |
| Durée de partie contenant du texte | `jeux.csv` | 13 | `'15 min'` |
| Année invalide ou hors plage (`1900`–`2026`) | `jeux.csv` | 5 | Non précisé dans la sortie |
| Champs obligatoires vides (`jeu_id`, `nom`, `editeur`) | `jeux.csv` | 0 | — |
| Formule mal formatée (espaces ou casse) | `adherents.csv` | 15 | `'Individuel '`, `'INDIVIDUEL'`, `'individuel'` |
| Âge hors limites (`3`–`120`) | `adherents.csv` | 13 | `-3`, `999` |
| Ville mal formatée (espaces, casse, tirets) | `adherents.csv` | 12 | `'Rouen '`, `'SOTTEVILLE-LÈS-ROUEN'`, `'Mont Saint Aignan'` |
| Champs obligatoires vides (`adherent_id`, `pseudo`) | `adherents.csv` | 0 | — |
| Note manquante | `emprunts.csv` | 1 680 | Champ vide |
| Date de retour manquante | `emprunts.csv` | 310 | Champ vide |
| Identifiant vide | `emprunts.csv` | 0 | — |