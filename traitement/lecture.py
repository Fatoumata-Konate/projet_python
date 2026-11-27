import pandas as pd

def lire_csv(chemin):
    df = pd.read_csv(chemin, dtype=str)
    return df



def explorer_donnees(df):
    informations =  {
        "premieres_lignes": df.head().to_string(),
        "dimensions": df.shape,
        "colonnes": df.columns,
        "types": df.dtypes,
        "valeurs_manquantes": df.isna().sum()
    }
    return informations

if __name__ == "__main__":
    df = lire_csv("6_prospects.csv")

    informations = explorer_donnees(df)

    for cle , valeur in informations.items():
        print(f"\n{cle}:")
        print(valeur)

