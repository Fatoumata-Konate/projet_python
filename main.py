from pathlib import Path

from traitement.lecture import lire_et_nettoyer  # adapter au nom exact de la fonction
from traitement.enrichissement import enrichir
from traitement.analyse import analyser
from traitement.export import exporter  # adapter au nom exact si présent


def main() -> None:
    chemin_csv = Path("6_prospects.csv")

    # 1. Lire et nettoyer le CSV
    df_propre = lire_et_nettoyer(chemin_csv)

    # 2. Ajouter les annonces
    df_enrichi, appels_api = enrichir(df_propre)

    # 3. Faire l'analyse
    resultats = analyser(df_enrichi)

    # 4. Exporter / afficher les résultats
    print("Appels API :", appels_api)
    print("Résultats :", resultats)
    # exporter(df_enrichi, resultats)  # décommenter si une fonction d'export existe


if _name_ == "_main_":
    main()
