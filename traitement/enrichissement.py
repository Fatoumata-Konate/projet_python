
import requests
from datetime import datetime

# Adresse de l'API 
URL_API = "https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/annonces-commerciales/records"

# Stocker les annonces deja recupérees
cache = {}


# Rechercher les annonces dune entreprise
def recherche_annonces(siren):

    # Verifier si le SIREN est deja dans le cache
    if siren in cache:
        return cache[siren]

    params = {
        "where": f'registre like "{siren}"',
        "limit": 20
    }

    try:
        reponse = requests.get(URL_API, params=params, timeout=5)

        # Verifier le statut de la reponse
        if reponse.status_code != 200:
            return None

        donnees = reponse.json()

        # Enregistrer le resultat dans le cache
        cache[siren] = donnees

        return donnees

    except requests.exceptions.RequestException:
        return None

    except ValueError:
        return None


# Verifier le SIREN
def verifier_siren(siren):
    return siren.isdigit() and len(siren) == 9


# Verifier le département
def verifier_departement(departement):
    return departement.isdigit() and len(departement) == 2


# Verifier le format de la date
def verifier_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# Tester les fonctions
if __name__ == "__main__":

    print("Test du SIREN :")
    print(verifier_siren("318470926"))
    print(verifier_siren("12345"))

    print("Test du département :")
    print(verifier_departement("75"))
    print(verifier_departement("750"))

    print("Test de la date :")
    print(verifier_date("2026-11-27"))
    print(verifier_date("2026-15-40"))

    print("Test de l'API :")
    resultat = recherche_annonces("318470926")
    print(resultat)

    print("Test du cache :")
    resultat2 = recherche_annonces("318470926")
    print(cache)
