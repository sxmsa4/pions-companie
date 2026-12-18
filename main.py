import os

from analyses import (
    charger_donnees_propres,
    emprunts_par_mois,
    repartition_formules,
    stats_par_categorie,
    top_10_jeux,
    top_categories_par_tranche_age,
)
from nettoyage import executer_nettoyage
from recommandation import recommander_jeux


def lancer_audit():
    """Exécute audit.py sans modifier le code existant."""
    print("\n--- Audit des données brutes ---")
    os.system("python audit.py")


def lancer_nettoyage():
    """Lance le nettoyage et affiche le journal des corrections."""
    print("\n--- Nettoyage des données ---")
    jeux_propres, adherents_propres, emprunts_propres, journal = executer_nettoyage()
    print(f"Jeux propres      : {len(jeux_propres)}")
    print(f"Adhérents propres : {len(adherents_propres)}")
    print(f"Emprunts propres  : {len(emprunts_propres)}")
    print("\nJournal des corrections :")
    for regle, nb in journal.most_common():
        print(f"  - {regle} : {nb}")


def afficher_chiffres_cles():
    """Affiche tous les indicateurs clés demandés par la cliente."""
    jeux, adherents, emprunts = charger_donnees_propres()

    print("\n=== Top 10 des jeux les plus empruntés ===")
    for rang, (nom, nb) in enumerate(top_10_jeux(jeux, emprunts), 1):
        print(f"  {rang}. {nom} : {nb} emprunts")

    print("\n=== Indicateurs par catégorie ===")
    for cat, stats in stats_par_categorie(jeux, emprunts).items():
        part_retard = (
            f"{round(stats['part_retard'] * 100, 1)}%"
            if stats["part_retard"] is not None
            else "N/A"
        )
        print(
            f"  - {cat} : {stats['emprunts']} emprunts | "
            f"note moy. {stats['note_moyenne']} | "
            f"durée moy. {stats['duree_moyenne_jours']} j | "
            f"retard {part_retard}"
        )

    print("\n=== Répartition des formules d'adhésion ===")
    for formule, info in repartition_formules(adherents).items():
        print(f"  - {formule} : {info['nombre']} ({info['pourcentage']}%)")

    print("\n=== Emprunts par mois ===")
    for mois, nb in emprunts_par_mois(emprunts).items():
        print(f"  - {mois} : {nb}")

    print("\n=== Top 3 catégories par tranche d'âge ===")
    for tranche, tops in top_categories_par_tranche_age(
        jeux, emprunts, adherents
    ).items():
        print(f"  - {tranche} : {tops}")


def lancer_recommandation():
    """Demande un nom de jeu et affiche 5 recommandations."""
    jeux, _, emprunts = charger_donnees_propres()
    saisie = input("\nNom du jeu : ")
    nom_trouve, recs = recommander_jeux(saisie, jeux, emprunts, top_n=5)

    if not nom_trouve:
        print(f"Jeu introuvable : '{saisie}'.")
        return

    print(f"\nRecommandations pour '{nom_trouve}' :")
    for nom, nb in recs:
        print(f"  - {nom} ({nb} adhérents en commun)")


def generer_rapport(chemin="rapport.md"):
    """Génère rapport.md avec tous les chiffres demandés par la cliente."""
    jeux, adherents, emprunts = charger_donnees_propres()

    lignes = [
        "# Rapport d'analyse — Ludothèque Pions & Compagnie",
        "",
        f"Périmètre nettoyé : **{len(jeux)}** jeux, **{len(adherents)}** adhérents, **{len(emprunts)}** emprunts.",
        "",
        "## 1. Top 10 des jeux les plus empruntés",
        "",
        "| Rang | Jeu | Emprunts |",
        "| :--- | :--- | :--- |",
    ]

    for rang, (nom, nb) in enumerate(top_10_jeux(jeux, emprunts), 1):
        lignes.append(f"| {rang} | {nom} | {nb} |")

    lignes += [
        "",
        "## 2. Indicateurs par catégorie",
        "",
        "> Règle sur les prêts non rendus (`date_retour` vide) : exclus du calcul de durée moyenne et du taux de retard, mais conservés dans le nombre d'emprunts et la note moyenne si notés.",
        "",
        "| Catégorie | Emprunts | Note moyenne | Durée moyenne (jours) | Part rendus en retard (>21 j) |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]

    for cat, stats in stats_par_categorie(jeux, emprunts).items():
        part_retard = (
            f"{round(stats['part_retard'] * 100, 1)}%"
            if stats["part_retard"] is not None
            else "N/A"
        )
        note = stats["note_moyenne"] if stats["note_moyenne"] is not None else "N/A"
        duree = (
            stats["duree_moyenne_jours"]
            if stats["duree_moyenne_jours"] is not None
            else "N/A"
        )
        lignes.append(f"| {cat} | {stats['emprunts']} | {note} | {duree} | {part_retard} |")

    lignes += [
        "",
        "## 3. Répartition des formules d'adhésion",
        "",
        "| Formule | Nombre | Pourcentage |",
        "| :--- | :--- | :--- |",
    ]

    for formule, info in repartition_formules(adherents).items():
        lignes.append(f"| {formule} | {info['nombre']} | {info['pourcentage']}% |")

    lignes += [
        "",
        "## 4. Évolution des emprunts par mois",
        "",
        "| Mois | Emprunts |",
        "| :--- | :--- |",
    ]

    for mois, nb in emprunts_par_mois(emprunts).items():
        lignes.append(f"| {mois} | {nb} |")

    lignes += [
        "",
        "## 5. Top 3 des catégories par tranche d'âge",
        "",
        "| Tranche d'âge | Top 3 catégories (nombre d'emprunts) |",
        "| :--- | :--- |",
    ]

    for tranche, tops in top_categories_par_tranche_age(
        jeux, emprunts, adherents
    ).items():
        resume = ", ".join(f"{cat} ({nb})" for cat, nb in tops)
        lignes.append(f"| {tranche} | {resume} |")

    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write("\n".join(lignes) + "\n")

    print(f"\nRapport généré : {chemin}")


def main():
    while True:
        print("\n=== Ludothèque Pions & Compagnie ===")
        print("1. Audit des données brutes")
        print("2. Nettoyage des données (génère data/propre/*.json)")
        print("3. Afficher les chiffres clés")
        print("4. Recommander 5 jeux similaires")
        print("5. Générer rapport.md")
        print("0. Quitter")

        choix = input("Votre choix : ").strip()

        if choix == "1":
            lancer_audit()
        elif choix == "2":
            lancer_nettoyage()
        elif choix == "3":
            afficher_chiffres_cles()
        elif choix == "4":
            lancer_recommandation()
        elif choix == "5":
            generer_rapport()
        elif choix == "0":
            print("À bientôt !")
            break
        else:
            print("Choix invalide, veuillez saisir un chiffre entre 0 et 5.")


if __name__ == "__main__":
    main()