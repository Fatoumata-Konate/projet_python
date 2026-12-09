from traitement.lecture import lire_csv, explorer_donnees, nettoyer_donnees
from traitement.enrichissement import enrichir
from traitement.analyse import analyser
from traitement.export import exporter_resultats


def main():
    chemin_csv = "6_prospects.csv"

    # 1. Lecture et exploration des données brutes
    df = lire_csv(chemin_csv)
    infos = explorer_donnees(df)
    print(f"Dimensions initiales : {infos['dimensions']}")

    # 2. Nettoyage des données
    df_propre, rejets = nettoyer_donnees(df)

    # 3. Enrichissement via l'API BODACC (avec cache par SIREN)
    df_enrichi, appels_api = enrichir(df_propre)

    # 4. Analyse et classement des prospects
    resultats = analyser(df_enrichi)

    # 5. Export CSV / JSON et affichage du bilan final
    exporter_resultats(resultats, rejets, appels_api)


if _name_ == "_main_":
    main()
