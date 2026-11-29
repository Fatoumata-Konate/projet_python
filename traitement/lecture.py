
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
        # Les SIREN et departements sont des identifiants, pas des quantites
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

    # Verifier que les SIREN contiennent exactement 9 chiffres
    siren_invalides = (df_propre["siren"].str.len() != 9) | (~df_propre["siren"].str.isdigit())

    # Compter les rejets
    rejets["siren_invalide"]= int(siren_invalides.sum())

    #supprimer les siren invalides
    df_propre = df_propre[~siren_invalides]

    #verifier la validite des departements
    departements_invalides = (df_propre["departement"].str.len() != 2) | (~df_propre["departement"].str.isdigit())

    #compter les rejets 
    rejets["departement_invalide"] = int(departements_invalides.sum())

    #supprimer les departements invalides
    df_propre = df_propre[~departements_invalides]

    # Convertir la colonne en dates
    df_propre["date_contact"] = pd.to_datetime(
        df_propre["date_contact"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    # Detecter les dates invalides
    dates_invalides = df_propre["date_contact"].isna()

    # Compter les rejets
    rejets["date_invalide"] = int(dates_invalides.sum())

    # Supprimer les dates invalides
    df_propre = df_propre[~dates_invalides]

    # Detecter les lignes identiques
    doublons = df_propre.duplicated()

    # Compter les doublons
    rejets["doublon"] = int(doublons.sum())

    # Supprimer les doublons
    df_propre = df_propre[~doublons]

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

    # Verifier les types des colonnes apres nettoyage
    print("\nTypes apres nettoyage :")
    print(df_propre.dtypes)

    # Calculer le nombre total de rejets
    total_rejets = sum(rejets.values())
    print("\nNombre total de rejets :", total_rejets)

    # Calculer le taux de rejet
    if len(df) > 0: 
        taux_rejet = total_rejets / len(df) * 100
    else:
        taux_rejet = 0

    print(f"Taux de rejet : {taux_rejet:.2f} %")
 
    # Verifier les doublons restants
    print("Doublons restants :", df_propre.duplicated().sum())

    # Verifier la coherence du bilan
    print("Bilan coherent :", len(df) == len(df_propre) + total_rejets)
