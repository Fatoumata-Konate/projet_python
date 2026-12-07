from lecture import lire_et_nettoyer
from enrichissement import enrichir_donnees
from analyse import analyser_donnees
from export import exporter_resultats


def main():
    df = lire_et_nettoyer()
    df_enrichi = enrichir_donnees(df)
    resultats = analyser_donnees(df_enrichi)
    bilan = exporter_resultats(resultats)
    print(bilan)


if __name__ == "__main__":
    main()
