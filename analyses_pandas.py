import os
import matplotlib.pyplot as plt
import pandas as pd

DOSSIER_PROPRE = os.path.join("data", "propre")
DUREE_PRET_JOURS = 21


def main():
    jeux = pd.read_json(os.path.join(DOSSIER_PROPRE, "jeux.json"))
    adherents = pd.read_json(os.path.join(DOSSIER_PROPRE, "adherents.json"))
    emprunts = pd.read_json(os.path.join(DOSSIER_PROPRE, "emprunts.json"))

    # Top 10 des jeux
    top10 = (
        emprunts.merge(jeux[["jeu_id", "nom"]], on="jeu_id", how="left")
        .groupby("nom", dropna=False)
        .size()
        .sort_values(ascending=False)
        .head(10)
    )
    print("=== [pandas] Top 10 jeux ===")
    print(top10)

    #  Répartition des formules
    formules = adherents["formule"].fillna("Non renseignée").value_counts()
    print("\n=== [pandas] Formules ===")
    print(formules)

    #  Emprunts par mois
    emprunts["mois"] = pd.to_datetime(emprunts["date_emprunt"]).dt.to_period("M").astype(str)
    par_mois = emprunts.groupby("mois").size().sort_index()
    print("\n=== [pandas] Emprunts par mois ===")
    print(par_mois)

    # Graphique matplotlib (emprunts par mois)
    plt.figure(figsize=(10, 4))
    par_mois.plot(kind="bar")
    plt.title("Évolution des emprunts par mois")
    plt.xlabel("Mois")
    plt.ylabel("Nombre d'emprunts")
    plt.tight_layout()
    plt.savefig("emprunts_par_mois.png")
    print("\nGraphique enregistré : emprunts_par_mois.png")


if __name__ == "__main__":
    main()