# nombre de lignes, valeurs distinctes des catégories, des villes et des formules, minimum et
# maximum des âges, des durées de partie et des notes.

from chargement import adherents, emprunts, jeux


def valeurs_distinctes(lignes, colonne):
    uniques = set()
    for ligne in lignes:
        if ligne[colonne] != "":
            uniques.add(ligne[colonne])
    return uniques


def min_max(lignes, colonne, decimal=False):
    nombres = []
    for ligne in lignes:
        if ligne[colonne] != "":
            try:
                if decimal:
                    nombres.append(float(ligne[colonne]))
                else:
                    nombres.append(int(ligne[colonne]))
            except ValueError:
                pass
    return min(nombres), max(nombres)


# Nombre de lignes
print("Jeux :", len(jeux))
print("Adherents :", len(adherents))
print("Emprunts :", len(emprunts))
print("\n")

# Valeurs distinctes
print("Categories :", valeurs_distinctes(jeux, "categories"))
print ("\n")
print("Villes :", valeurs_distinctes(adherents, "ville"))
print("\n")
print("Formules :", valeurs_distinctes(adherents, "formule"))
print("\n")

# Min et max
print("Age :", min_max(adherents, "age"))
print("Duree partie :", min_max(jeux, "duree_partie"))
print("Note :", min_max(emprunts, "note", decimal=True))


#  compter chaque type de problème. trouver 10 types d'anomalies en comparant les fichiers.


def est_texte_vide(valeur):
    """Vérifie si une valeur est vide ou ne contient que des espaces."""
    return valeur.strip() == ""


def a_espaces_ou_mauvaise_casse(valeur):
    """Détecte des espaces en trop ou un texte tout en majuscules/minuscules."""
    texte_propre = valeur.strip()
    return (
        valeur != texte_propre
        or texte_propre.islower()
        or texte_propre.isupper()
    )


def est_nombre_dans_plage(valeur, minimum, maximum):
    """Vérifie si un texte est un entier compris entre minimum et maximum."""
    texte = valeur.strip()
    if not texte.isdigit():
        return False
    nombre = int(texte)
    return minimum <= nombre <= maximum


def auditer_jeux(lignes):
    """Compte les anomalies dans jeux.csv."""
    anomalies = {
        "identifiant_ou_texte_vide": 0,
        "annee_invalide": 0,
        "categories_mal_formatees": 0,
        "duree_avec_texte": 0,
    }

    for ligne in lignes:
        if (
            est_texte_vide(ligne["jeu_id"])
            or est_texte_vide(ligne["nom"])
            or est_texte_vide(ligne["editeur"])
        ):
            anomalies["identifiant_ou_texte_vide"] += 1

        if not est_nombre_dans_plage(ligne["annee"], 1900, 2026):
            anomalies["annee_invalide"] += 1

        categories = ligne["categories"]
        if (
            categories != categories.strip()
            or "|" in categories
            or "," in categories
        ):
            anomalies["categories_mal_formatees"] += 1

        duree = ligne["duree_partie"].strip()
        if duree != "" and not duree.isdigit():
            anomalies["duree_avec_texte"] += 1

    return anomalies


def auditer_adherents(lignes):
    """Compte les anomalies dans adherents.csv."""
    anomalies = {
        "identifiant_ou_pseudo_vide": 0,
        "age_hors_limites": 0,
        "ville_mal_formatee": 0,
        "formule_mal_formatee": 0,
    }

    for ligne in lignes:
        if est_texte_vide(ligne["adherent_id"]) or est_texte_vide(ligne["pseudo"]):
            anomalies["identifiant_ou_pseudo_vide"] += 1

        if not est_nombre_dans_plage(ligne["age"], 3, 120):
            anomalies["age_hors_limites"] += 1

        if a_espaces_ou_mauvaise_casse(ligne["ville"]):
            anomalies["ville_mal_formatee"] += 1

        if a_espaces_ou_mauvaise_casse(ligne["formule"]):
            anomalies["formule_mal_formatee"] += 1

    return anomalies


def auditer_emprunts(lignes):
    """Compte les anomalies dans emprunts.csv."""
    anomalies = {
        "identifiant_vide": 0,
        "date_retour_manquante": 0,
        "note_manquante": 0,
    }

    for ligne in lignes:
        if est_texte_vide(ligne["emprunt_id"]):
            anomalies["identifiant_vide"] += 1

        if est_texte_vide(ligne["date_retour"]):
            anomalies["date_retour_manquante"] += 1

        if est_texte_vide(ligne["note"]):
            anomalies["note_manquante"] += 1

    return anomalies


def afficher_audit(titre, resultats):
    """Affiche proprement le résumé d'un audit."""
    print(f"\n--- {titre} ---")
    for nom_anomalie, total in resultats.items():
        print(f"{nom_anomalie} : {total}")


if __name__ == "__main__":
    afficher_audit("Jeux", auditer_jeux(jeux))
    afficher_audit("Adhérents", auditer_adherents(adherents))
    afficher_audit("Emprunts", auditer_emprunts(emprunts))