from collections import Counter, defaultdict
from datetime import date
import json
import os

DOSSIER_PROPRE = os.path.join("data", "propre")
DUREE_PRET_JOURS = 21


def charger_donnees_propres():
    """Charge jeux.json, adherents.json et emprunts.json."""
    with open(os.path.join(DOSSIER_PROPRE, "jeux.json"), encoding="utf-8") as f:
        jeux = json.load(f)
    with open(os.path.join(DOSSIER_PROPRE, "adherents.json"), encoding="utf-8") as f:
        adherents = json.load(f)
    with open(os.path.join(DOSSIER_PROPRE, "emprunts.json"), encoding="utf-8") as f:
        emprunts = json.load(f)
    return jeux, adherents, emprunts


def parse_date(texte):
    """Convertit 'AAAA-MM-JJ' en date ou retourne None."""
    if not texte:
        return None
    parties = texte.split("-")
    if len(parties) != 3:
        return None
    return date(int(parties[0]), int(parties[1]), int(parties[2]))


def tranche_age(age):
    """Classe un âge en tranche lisible."""
    if age is None:
        return "Inconnu"
    if age < 18:
        return "Mineurs (<18)"
    if age <= 35:
        return "18-35"
    if age <= 55:
        return "36-55"
    return "56+"


#  Top 10 des jeux
def top_10_jeux(jeux, emprunts):
    noms_jeux = {j["jeu_id"]: j["nom"] for j in jeux}
    compteur = Counter(e["jeu_id"] for e in emprunts)
    classement = sorted(compteur.items(), key=lambda x: x[1], reverse=True)[:10]
    return [(noms_jeux.get(jid, f"ID {jid}"), nb) for jid, nb in classement]


# Indicateurs par catégorie
def stats_par_categorie(jeux, emprunts):
    """
    Règle prêts non rendus (date_retour is None) :
    - Exclus du calcul de durée moyenne et du taux de retard (durée non encore connue).
    - Conservés dans le nombre d'emprunts et la note moyenne si notés.
    """
    jeux_par_id = {j["jeu_id"]: j for j in jeux}
    nb_emprunts = Counter()
    notes_par_cat = defaultdict(list)
    durees_par_cat = defaultdict(list)
    retards_par_cat = defaultdict(list)

    for e in emprunts:
        jeu = jeux_par_id.get(e["jeu_id"])
        if not jeu:
            continue
        categories = jeu.get("categories") or ["Non classé"]
        d_emprunt = parse_date(e.get("date_emprunt"))
        d_retour = parse_date(e.get("date_retour"))
        note = e.get("note")

        duree_jours = None
        if d_emprunt and d_retour:
            duree_jours = (d_retour - d_emprunt).days

        for cat in categories:
            nb_emprunts[cat] += 1
            if note is not None:
                notes_par_cat[cat].append(note)
            if duree_jours is not None:
                durees_par_cat[cat].append(duree_jours)
                retards_par_cat[cat].append(1 if duree_jours > DUREE_PRET_JOURS else 0)

    resultat = {}
    for cat, total in nb_emprunts.most_common():
        notes = notes_par_cat[cat]
        durees = durees_par_cat[cat]
        retards = retards_par_cat[cat]
        resultat[cat] = {
            "emprunts": total,
            "note_moyenne": round(sum(notes) / len(notes), 2) if notes else None,
            "duree_moyenne_jours": round(sum(durees) / len(durees), 1) if durees else None,
            "part_retard": round(sum(retards) / len(retards), 3) if retards else None,
        }
    return resultat


# Répartition des formules
def repartition_formules(adherents):
    total = len(adherents)
    compteur = Counter(a.get("formule") or "Non renseignée" for a in adherents)
    return {
        formule: {
            "nombre": nb,
            "pourcentage": round((nb / total) * 100, 1) if total else 0.0,
        }
        for formule, nb in compteur.most_common()
    }


# Emprunts par mois
def emprunts_par_mois(emprunts):
    compteur = Counter(
        e["date_emprunt"][:7] for e in emprunts if e.get("date_emprunt")
    )
    return dict(sorted(compteur.items()))


# Top 3 catégories par tranche d'âge
def top_categories_par_tranche_age(jeux, emprunts, adherents):
    jeux_par_id = {j["jeu_id"]: j for j in jeux}
    tranches_adherents = {
        a["adherent_id"]: tranche_age(a.get("age")) for a in adherents
    }
    compteurs = defaultdict(Counter)

    for e in emprunts:
        tranche = tranches_adherents.get(e["adherent_id"], "Inconnu")
        jeu = jeux_par_id.get(e["jeu_id"])
        if not jeu:
            continue
        for cat in jeu.get("categories") or ["Non classé"]:
            compteurs[tranche][cat] += 1

    return {
        tranche: cnt.most_common(3)
        for tranche, cnt in sorted(compteurs.items())
    }


if __name__ == "__main__":
    jeux, adherents, emprunts = charger_donnees_propres()

    print("=== Top 10 jeux ===")
    for rang, (nom, nb) in enumerate(top_10_jeux(jeux, emprunts), 1):
        print(f"{rang}. {nom} : {nb}")

    print("\n=== Formules d'adhésion ===")
    for formule, info in repartition_formules(adherents).items():
        print(f"{formule} : {info['nombre']} ({info['pourcentage']}%)")

    print("\n=== Emprunts par mois ===")
    for mois, nb in emprunts_par_mois(emprunts).items():
        print(f"{mois} : {nb}")

    print("\n=== Top 3 catégories par tranche d'âge ===")
    for tranche, tops in top_categories_par_tranche_age(jeux, emprunts, adherents).items():
        print(f"{tranche} : {tops}")