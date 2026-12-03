import requests
import pandas as pd

# Adresse de l'API BODACC
URL_API = "https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/annonces-commerciales/records"


# Appeler l'API pour un SIREN
# Renvoie les donnees JSON, ou None si l'appel ne marche pas
def recherche_annonces(siren):
    params = {
        "where": f'registre like "{siren}"',
        "order_by": "dateparution desc",  # les annonces les plus recentes en premier
        "limit": 20
    }

    try:
        reponse = requests.get(URL_API, params=params, timeout=5)
    except requests.exceptions.RequestException:
        return None

    # On verifie le statut avant de lire le JSON
    if reponse.status_code != 200:
        return None

    try:
        return reponse.json()
    except ValueError:
        return None


# Garder les info utiles
def resumer_annonces(donnees):
    # L'appel a echoue
    if donnees is None:
        return {"statut_api": "erreur", "nb_annonces": None,
                "date_derniere_annonce": None, "type_derniere_annonce": None}

    annonces = donnees.get("results", [])

    # L'API a repondu mais aucune annonce trouvee (normal, les SIREN sont fictifs)
    if len(annonces) == 0:
        return {"statut_api": "sans_annonce", "nb_annonces": 0,
                "date_derniere_annonce": None, "type_derniere_annonce": None}

    # Chercher l'annonce la plus recente
    derniere = annonces[0]
    for annonce in annonces:
        if annonce.get("dateparution", "") > derniere.get("dateparution", ""):
            derniere = annonce

    return {"statut_api": "avec_annonce",
            "nb_annonces": donnees.get("total_count", len(annonces)),
            "date_derniere_annonce": derniere.get("dateparution"),
            "type_derniere_annonce": derniere.get("familleavis_lib")}


# Interroger chaque SIREN une seule fois
# Les reponses sont rangees dans un dictionnaire {siren: infos}
def interroger_sirens(sirens):
    cache = {}

    for siren in sirens:
        if siren not in cache:
            donnees = recherche_annonces(siren)
            cache[siren] = resumer_annonces(donnees)

    return cache


# Ajouter les colonnes de l'API au tableau nettoye par Sirine
def enrichir(df_propre):
    # On prend chaque SIREN une seule fois
    sirens_distincts = df_propre["siren"].unique()
    cache = interroger_sirens(sirens_distincts)

    # Nombre d'appels = nombre de SIREN dans le cache
    appels_api = len(cache)

    # Transformer le cache en tableau : une ligne par SIREN
    lignes = []
    for siren, infos in cache.items():
        ligne = {"siren": siren}
        ligne.update(infos)
        lignes.append(ligne)
    df_api = pd.DataFrame(lignes)

    # Coller les infos de l'API a chaque prospect grace au SIREN
    df_enrichi = df_propre.merge(df_api, on="siren", how="left")

    # Convertir la date pour pouvoir calculer des delais dans analyse.py
    df_enrichi["date_derniere_annonce"] = pd.to_datetime(
        df_enrichi["date_derniere_annonce"], errors="coerce"
    )

    return df_enrichi, appels_api


# Tests du module
if __name__ == "__main__":
    print("Test d'un appel :")
    print(resumer_annonces(recherche_annonces("318470926")))

    print("\nTest d'une reponse vide :")
    print(resumer_annonces({"total_count": 0, "results": []}))

    print("\nTest d'un appel qui echoue :")
    print(resumer_annonces(None))

    print("\nTest du cache :")
    cache = interroger_sirens(["318470926", "318470926", "626918586"])
    print(len(cache), "SIREN dans le cache (au lieu de 3 appels)")
