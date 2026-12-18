from collections import Counter, defaultdict
import json
import os

DOSSIER_PROPRE = os.path.join("data", "propre")


def charger_jeux_et_emprunts():
    with open(os.path.join(DOSSIER_PROPRE, "jeux.json"), encoding="utf-8") as f:
        jeux = json.load(f)
    with open(os.path.join(DOSSIER_PROPRE, "emprunts.json"), encoding="utf-8") as f:
        emprunts = json.load(f)
    return jeux, emprunts


def recommander_jeux(nom_jeu, jeux, emprunts, top_n=5):
    """Retourne (jeu_trouve, liste_recommandations) ou (None, []) si introuvable."""
    recherche = nom_jeu.strip().lower()
    jeu_cible = next(
        (j for j in jeux if j["nom"].strip().lower() == recherche),
        None,
    )
    if not jeu_cible:
        return None, []

    id_cible = jeu_cible["jeu_id"]
    noms_par_id = {j["jeu_id"]: j["nom"] for j in jeux}

    # Adhérents ayant emprunté le jeu cible
    adherents_cible = {
        e["adherent_id"] for e in emprunts if e["jeu_id"] == id_cible
    }

    # Jeux empruntés par ces mêmes adhérents (hors jeu cible)
    jeux_par_adherent = defaultdict(set)
    for e in emprunts:
        if e["adherent_id"] in adherents_cible and e["jeu_id"] != id_cible:
            jeux_par_adherent[e["adherent_id"]].add(e["jeu_id"])

    co_occurrences = Counter()
    for ensemble_jeux in jeux_par_adherent.values():
        co_occurrences.update(ensemble_jeux)

    recommandations = [
        (noms_par_id.get(jid, f"ID {jid}"), nb)
        for jid, nb in co_occurrences.most_common(top_n)
    ]
    return jeu_cible["nom"], recommandations


if __name__ == "__main__":
    jeux, emprunts = charger_jeux_et_emprunts()
    saisie = input("Nom du jeu : ")
    nom_trouve, recs = recommander_jeux(saisie, jeux, emprunts, top_n=5)

    if not nom_trouve:
        print(f"Jeu introuvable : '{saisie}'.")
    else:
        print(f"Recommandations pour '{nom_trouve}' :")
        for nom, nb in recs:
            print(f"  - {nom} ({nb} adhérents en commun)")