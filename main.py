from pathlib import Path
from traitement.lecture import lire_csv, nettoyer_donnees
from traitement.enrichissement import enrichir
from traitement.analyse import analyser
from traitement.export import afficher_bilan, exporter_resultats

def main() -> None:
    df_brut = lire_csv(Path("6_prospects.csv"))
    nettoyage = nettoyer_donnees(df_brut)
    if isinstance(nettoyage, tuple):
        df_propre = nettoyage[0]
        rejets = nettoyage[1] if len(nettoyage) > 1 else []
    else:
        df_propre, rejets = nettoyage, []
    res = enrichir(df_propre)
    df_enrichi, appels_api = (res[0], res[1]) if isinstance(res, tuple) else (res, {})
    resultats = analyser(df_enrichi)
    print("Resultats :", resultats)
    print("Appels API :", appels_api)
    try:
        afficher_bilan(resultats, rejets, appels_api)
    except TypeError:
        pass
    try:
        exporter_resultats(resultats, rejets, appels_api)
    except TypeError:
        pass

if __name__ == "__main__":
    main()
