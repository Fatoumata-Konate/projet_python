import json
from pathlib import Path


# Exporter les prospects en CSV
def exporter_csv(df, chemin="resultats/prospects.csv"):
    Path(chemin).parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(chemin, index=False, encoding="utf-8")

    print(f"Fichier CSV créé : {chemin}")


# Exporter les résultats en JSON
def exporter_json(resultats, chemin="resultats/bilan.json"):
    Path(chemin).parent.mkdir(parents=True, exist_ok=True)

    donnees = {
        "prospects": json.loads(
            resultats["df"].to_json(
                orient="records",
                date_format="iso",
                force_ascii=False
            )
        ),
        "nb_par_categorie":
            resultats["nb_par_categorie"].to_dict(),

        "segment_categorie":
            resultats["segment_categorie"].to_dict(
                orient="index"
            ),

        "delais":
            resultats["delais"],

        "departements_sans_annonce":
            resultats["departements_sans_annonce"].to_dict()
    }

    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(
            donnees,
            fichier,
            ensure_ascii=False,
            indent=4
        )

    print(f"Fichier JSON créé : {chemin}")


# Afficher le bilan dans la console
def afficher_bilan(resultats, rejets, appels_api):
    print("\n========== BILAN FINAL ==========")

    print("Prospects valides :", len(resultats["df"]))
    print("Lignes rejetées :", sum(rejets.values()))
    print("Nombre d'appels API :", appels_api)

    print("\nProspects par catégorie :")
    print(resultats["nb_par_categorie"])

    print("\nProspects par segment et catégorie :")
    print(resultats["segment_categorie"])

    print("\nDélais en jours :")
    print("Moyenne :", resultats["delais"]["delai_moyen"])
    print("Médiane :", resultats["delais"]["delai_median"])

    print("\nDépartements sans annonce :")
    print(resultats["departements_sans_annonce"])

    print("\n=================================")


# Lancer tous les exports
def exporter_resultats(resultats, rejets, appels_api):
    exporter_csv(resultats["df"])
    exporter_json(resultats)
    afficher_bilan(resultats, rejets, appels_api)
