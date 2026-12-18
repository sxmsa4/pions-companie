import csv


def lire_csv(chemin, delimiteur=","):
    """Lit un fichier CSV et renvoie une liste de dictionnaires

    Args:
        chemin: chemin vers le fichier CSV à lire
        delimiteur: séparateur de colonnes

    Returns:
        Une liste de dictionnaires, un par ligne
    """


    with open(chemin, mode="r", encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter=delimiteur)
        return list(lecteur)


jeux = lire_csv("data/brut/jeux.csv")
adherents = lire_csv("data/brut/adherents.csv")
emprunts = lire_csv("data/brut/emprunts.csv")

