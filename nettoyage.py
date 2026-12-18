from collections import Counter
from datetime import datetime
import json
import os

from chargement import adherents, emprunts, jeux

#  configuration et constantes
DOSSIER_SORTIE = os.path.join("data", "propre")

SYNONYMES_CATEGORIES = {
    "coop": "Coopératif",
    "coopératifs": "Coopératif",
    "jeux de mots": "Mots",
}


# fonctions de conversion
def convertir_duree(valeur):
    """Convertit une durée en minutes (int) ou retourne None si invalide."""
    if not valeur:
        return None
    texte = valeur.strip().lower()
    texte = (
        texte.replace("minutes", "")
        .replace("minute", "")
        .replace("min", "")
        .strip()
    )
    if not texte.isdigit():
        return None
    return int(texte)


def convertir_date(valeur):
    """Normalise une date au format AAAA-MM-JJ ou retourne None si invalide."""
    if not valeur:
        return None
    texte = valeur.strip()
    formats = ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y")
    for fmt in formats:
        try:
            return datetime.strptime(texte, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


def convertir_categories(valeur):
    """Transforme une chaîne de catégories en liste propre et normalisée."""
    if not valeur:
        return []
    texte = valeur.replace(",", "|")
    morceaux = texte.split("|")

    categories = []
    for morceau in morceaux:
        propre = " ".join(morceau.strip().split()).capitalize()
        if not propre:
            continue
        propre = SYNONYMES_CATEGORIES.get(propre.lower(), propre)
        if propre not in categories:
            categories.append(propre)
    return categories


def convertir_age(valeur):
    """Convertit un âge en int si réaliste (3 à 120), sinon None."""
    if not valeur:
        return None
    texte = valeur.strip()
    try:
        age = int(texte)
    except ValueError:
        return None
    if 3 <= age <= 120:
        return age
    return None


def convertir_note(valeur):
    """Convertit une note sur 1-5 (float ou int) ou retourne None si invalide."""
    if not valeur:
        return None
    texte = valeur.strip().replace(",", ".")
    try:
        note = float(texte)
    except ValueError:
        return None
    if 0 <= note <= 5:
        return note
    return None


def nettoyer_texte_propre(valeur):
    """Nettoie les espaces multiples et les espaces en début/fin."""
    if not valeur:
        return ""
    return " ".join(valeur.strip().split())


# export JSON
def sauvegarder_json(chemin, donnees):
    """Écrit une liste de dictionnaires au format JSON (UTF-8)."""
    dossier = os.path.dirname(chemin)
    if dossier:
        os.makedirs(dossier, exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, indent=2, ensure_ascii=False)


# nettoyage par fichier
def nettoyer_jeux(lignes, journal):
    """Nettoie jeux.csv et fusionne les doublons en conservant la correspondance d'ID."""
    jeux_propres = []
    vus = {}
    correspondance_ids = {}

    for ligne in lignes:
        jeu_id = int(ligne["jeu_id"].strip())
        nom = nettoyer_texte_propre(ligne["nom"])
        editeur = nettoyer_texte_propre(ligne["editeur"])
        annee_brute = ligne["annee"].strip()
        cle = (nom.lower(), annee_brute)

        if cle in vus:
            id_conserve = vus[cle]
            correspondance_ids[jeu_id] = id_conserve
            journal["doublons_jeux_fusionnes"] += 1
            continue

        vus[cle] = jeu_id
        correspondance_ids[jeu_id] = jeu_id

        annee = int(annee_brute) if annee_brute.isdigit() else None
        if annee is not None and not (1900 <= annee <= 2026):
            annee = None
            journal["annees_hors_plage_a_none"] += 1

        categories_brutes = ligne["categories"].strip()
        categories = convertir_categories(categories_brutes)
        if categories_brutes and "|".join(categories) != categories_brutes:
            journal["categories_normalisees"] += 1

        duree_brute = ligne["duree_partie"].strip()
        duree = convertir_duree(duree_brute)
        if duree_brute and duree is None:
            journal["durees_invalides_a_none"] += 1
        elif duree_brute and str(duree) != duree_brute:
            journal["durees_converties"] += 1

        date_brute = ligne["date_ajout"].strip()
        date_ajout = convertir_date(date_brute)
        if date_brute and date_ajout is None:
            journal["dates_ajout_invalides_a_none"] += 1

        age_min_brute = ligne["age_min"].strip()
        age_min = int(age_min_brute) if age_min_brute.isdigit() else None

        jeux_propres.append({
            "jeu_id": jeu_id,
            "nom": nom,
            "editeur": editeur,
            "annee": annee,
            "categories": categories,
            "age_min": age_min,
            "nb_joueurs": ligne["nb_joueurs"].strip(),
            "duree_partie": duree,
            "date_ajout": date_ajout,
        })

    return jeux_propres, correspondance_ids


def nettoyer_adherents(lignes, journal):
    """Nettoie adherents.csv en normalisant âge, ville, formule et date."""
    adherents_propres = []

    for ligne in lignes:
        age_brut = ligne["age"].strip()
        age = convertir_age(age_brut)
        if age_brut and age is None:
            journal["ages_invalides_a_none"] += 1

        ville_brute = ligne["ville"]
        ville = nettoyer_texte_propre(ville_brute).title()
        if ville_brute.strip() and ville != ville_brute:
            journal["villes_normalisees"] += 1

        formule_brute = ligne["formule"]
        formule = nettoyer_texte_propre(formule_brute).capitalize()
        if formule_brute.strip() and formule != formule_brute:
            journal["formules_normalisees"] += 1

        date_brute = ligne["date_adhesion"].strip()
        date_adhesion = convertir_date(date_brute)
        if date_brute and date_adhesion is None:
            journal["dates_adhesion_invalides_a_none"] += 1

        adherents_propres.append({
            "adherent_id": int(ligne["adherent_id"].strip()),
            "pseudo": nettoyer_texte_propre(ligne["pseudo"]),
            "age": age,
            "ville": ville,
            "formule": formule,
            "date_adhesion": date_adhesion,
        })

    return adherents_propres


def nettoyer_emprunts(lignes, correspondance_ids, journal):
    """Nettoie emprunts.csv et rattache les emprunts des jeux fusionnés."""
    emprunts_propres = []

    for ligne in lignes:
        jeu_id = int(ligne["jeu_id"].strip())
        if jeu_id in correspondance_ids and correspondance_ids[jeu_id] != jeu_id:
            jeu_id = correspondance_ids[jeu_id]
            journal["emprunts_rattaches_jeu_conserve"] += 1

        date_emprunt_brute = ligne["date_emprunt"].strip()
        date_emprunt = convertir_date(date_emprunt_brute)

        date_retour_brute = ligne["date_retour"].strip()
        date_retour = convertir_date(date_retour_brute) if date_retour_brute else None
        if date_retour_brute and date_retour is None:
            journal["dates_retour_invalides_a_none"] += 1

        note_brute = ligne["note"].strip()
        note = convertir_note(note_brute) if note_brute else None
        if note_brute and note is None:
            journal["notes_hors_bornes_ou_invalides_a_none"] += 1

        emprunts_propres.append({
            "emprunt_id": int(ligne["emprunt_id"].strip()),
            "adherent_id": int(ligne["adherent_id"].strip()),
            "jeu_id": jeu_id,
            "date_emprunt": date_emprunt,
            "date_retour": date_retour,
            "note": note,
        })

    return emprunts_propres


# exécution
def executer_nettoyage():
    """Lance le nettoyage complet et renvoie les données propres + le journal."""
    journal = Counter()

    jeux_propres, correspondance_ids = nettoyer_jeux(jeux, journal)
    adherents_propres = nettoyer_adherents(adherents, journal)
    emprunts_propres = nettoyer_emprunts(emprunts, correspondance_ids, journal)

    sauvegarder_json(os.path.join(DOSSIER_SORTIE, "jeux.json"), jeux_propres)
    sauvegarder_json(os.path.join(DOSSIER_SORTIE, "adherents.json"), adherents_propres)
    sauvegarder_json(os.path.join(DOSSIER_SORTIE, "emprunts.json"), emprunts_propres)

    return jeux_propres, adherents_propres, emprunts_propres, journal


if __name__ == "__main__":
    jeux_propres, adherents_propres, emprunts_propres, journal = executer_nettoyage()

    print(f"Jeux propres     : {len(jeux_propres)}")
    print(f"Adhérents propres : {len(adherents_propres)}")
    print(f"Emprunts propres  : {len(emprunts_propres)}")
    print("\nJournal des corrections :")
    for regle, nb in journal.most_common():
        print(f"  - {regle} : {nb}")