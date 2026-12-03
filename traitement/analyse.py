import numpy as np
import pandas as pd

# Limite entre annonce "récente" et "ancienne" : 2 ans (730 jours) avant la date de contact.
SEUIL_RECENT_JOURS = 730

RECENTE = "annonce récente"
ANCIENNE = "annonce ancienne"
SANS = "sans annonce"


def classer_prospects(df, seuil_jours=SEUIL_RECENT_JOURS):
    """Q4 : ajoute une colonne 'categorie' (récente / ancienne / sans annonce)."""
    df = df.copy()

    # Nombre de jours entre la dernière annonce et la date de contact
    df["delai_jours"] = (df["date_contact"] - df["date_derniere_annonce"]).dt.days

    def choisir_categorie(ligne):
        if pd.isna(ligne["date_derniere_annonce"]):
            return SANS                       # aucune annonce : cas le plus fréquent
        if abs(ligne["delai_jours"]) <= seuil_jours:

            return RECENTE
        return ANCIENNE

    df["categorie"] = df.apply(choisir_categorie, axis=1)
    return df


def compter_par_segment_et_categorie(df):
    """Q5 : nombre de prospects par segment et par catégorie (deux niveaux)."""
    tableau = df.groupby(["segment", "categorie"]).size().unstack(fill_value=0)
    # On s'assure que les 3 catégories apparaissent, même si l'une vaut 0 partout
    tableau = tableau.reindex(columns=[RECENTE, ANCIENNE, SANS], fill_value=0)
    return tableau


def calculer_delais(df):
    """Q6 (NumPy) : délai moyen et médian en jours entre contact et dernière annonce.
    Les prospects sans annonce sont exclus (ils n'ont pas de délai)."""
    delais = np.abs(df["delai_jours"].dropna().to_numpy())

    if len(delais) == 0:                      # aucun prospect avec annonce
        return {"nb_prospects": 0, "delai_moyen": None, "delai_median": None}

    return {
        "nb_prospects": int(len(delais)),
        "delai_moyen": round(float(np.mean(delais)), 1),
        "delai_median": float(np.median(delais)),
    }


def departements_sans_annonce(df, top=5):
    """Q7 : départements qui ont le plus de prospects sans annonce."""
    sans = df[df["categorie"] == SANS]
    return sans["departement"].value_counts().head(top)


def analyser(df):
    """Lance toute l'analyse et renvoie les résultats dans un dictionnaire."""
    df_classe = classer_prospects(df)
    return {
        "df": df_classe,
        "nb_par_categorie": df_classe["categorie"].value_counts(),
        "segment_categorie": compter_par_segment_et_categorie(df_classe),
        "delais": calculer_delais(df_classe),
        "departements_sans_annonce": departements_sans_annonce(df_classe),
    }


if __name__ == "__main__":
    # Petit test avec des données inventées (en attendant le module 2)
    exemple = pd.DataFrame({
        "siren": ["111111111", "222222222", "333333333", "444444444", "555555555"],
        "departement": ["69", "75", "69", "13", "69"],
        "segment": ["industrie", "commerce", "industrie", "commerce", "sante"],
        "date_contact": ["2026-01-22", "2026-02-05", "2026-03-10", "2026-04-01", "2026-05-02"],
        "date_derniere_annonce": ["2025-06-10", None, "2019-03-01", None, None],
    })
    exemple["date_contact"] = pd.to_datetime(exemple["date_contact"])
    exemple["date_derniere_annonce"] = pd.to_datetime(exemple["date_derniere_annonce"])

    resultats = analyser(exemple)

    print(resultats["df"][["siren", "segment", "delai_jours", "categorie"]], "\n")
    print("Prospects par catégorie :\n", resultats["nb_par_categorie"], "\n")
    print("Par segment et catégorie :\n", resultats["segment_categorie"], "\n")
    print("Délais (jours) :", resultats["delais"], "\n")
    print("Départements avec le plus de prospects sans annonce :\n",
          resultats["departements_sans_annonce"])
