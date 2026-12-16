jeux = [
    {"nom": "Rires et gages", "editeur": "Éditions Sablier", "annee": 2019, "categorie": "Ambiance", "age_mini": 11, "nb_joueurs": "4-10", "duree": 90, "date_ajout": "2026-05-20"},
    {"nom": "Le Joker", "editeur": "Petit Pion", "annee": 2020, "categorie": "Cartes", "age_mini": 11, "nb_joueurs": "2-4", "duree": 25, "date_ajout": "2020-11-03"},
    {"nom": "Contrepèterie", "editeur": "Tours & Détours", "annee": 2011, "categorie": "Mots|Ambiance", "age_mini": 12, "nb_joueurs": "3-8", "duree": 15, "date_ajout": "29/07/2026"},
    {"nom": "Qui ment", "editeur": None, "annee": 2017, "categorie": "Ambiance", "age_mini": 11, "nb_joueurs": "4-12", "duree": 25, "date_ajout": "2020-10-07"},
    {"nom": "Les Bâtisseurs de ponts", "editeur": "Tours & Détours", "annee": 2019, "categorie": "Famille | Cartes", "age_mini": 7, "nb_joueurs": "2-6", "duree": 65, "date_ajout": "2019-09-14"},
]

print("Liste des jeux :")
for jeu in jeux[:5]:
    print(f"- {jeu['nom']}")

print("\nLes jeux avec une durée supérieure à 60 min :")
for jeu in jeux[:5]:
    if jeu["duree"] > 60:
        print(f"- {jeu['nom']} ({jeu['duree']} min)")

total = 0
for jeu in jeux[:5]:
    total += jeu["duree"]

moyenne = total / len(jeux[:5])
print(f"\nDurée moyenne d'une partie : {moyenne} minutes")

jeu_recent = jeux[0]["nom"]
annee_max = jeux[0]["annee"]

for jeu in jeux[:5]:
    if  annee_max < jeu["annee"]:
        annee_max = jeu["annee"]
        jeu_recent = jeu["nom"]

print(f"\nLe jeu le plus recent :")
print(f"- {jeu_recent} ({annee_max})")