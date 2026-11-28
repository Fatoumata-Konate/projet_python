
import pandas as pd


# Lire le CSV en conservant les valeurs en texte
def lire_csv(chemin):
    return pd.read_csv(chemin, dtype=str)


# Recuperer les informations sur les donnees brutes
def explorer_donnees(df):
    return {
        "premieres_lignes": df.head().to_string(),
        "dimensions": df.shape,
        "colonnes": df.columns,
        "types": df.dtypes,
        "valeurs_manquantes": df.isna().sum(),
        "colonnes_a_convertir_en_numerique": []
    }


# Nettoyer les donnees sans modifier le tableau original
def nettoyer_donnees(df):
    df_propre = df.copy()
    rejets = {}

    # Supprimer les espaces et harmoniser la casse
    for colonne in df_propre.columns:
        df_propre[colonne] = df_propre[colonne].str.strip().str.lower()

    # Remplacer les chaines vides
    df_propre = df_propre.replace("", pd.NA)

    # Detecter les lignes contenant des champs vides
    lignes_vides = df_propre.isna().any(axis=1)

    # Compter les rejets
    rejets["champ_vide"] = int(lignes_vides.sum())

    # Conserver uniquement les lignes valides
    df_propre = df_propre[~lignes_vides]
    

    return df_propre, rejets


# Tests du module
if __name__ == "__main__":
    df = lire_csv("6_prospects.csv")

    # Tester l'exploration
    informations = explorer_donnees(df)

    for cle, valeur in informations.items():
        print(f"\n{cle}:")
        print(valeur)

    # Tester le nettoyage
    df_propre , rejets = nettoyer_donnees(df)

    print("\nAvant nettoyage :")
    print(df.head())

    print("\nApres nettoyage :")
    print(df_propre.head())

     # Afficher le bilan du nettoyage
    print("\nNombre de lignes lues :", len(df))
    print("Nombre de lignes retenues :", len(df_propre))
    print("Rejets par motif :", rejets)

    # Verifier les valeurs manquantes restantes
    print("\nValeurs manquantes apres nettoyage :")
    print(df_propre.isna().sum())
