from traitement.lecture import lire_csv, nettoyer_donnees
from traitement.enrichissement import enrichir
from traitement.analyse import analyser
from traitement.export import exporter_resultats

# 1) Lire et nettoyer le CSV
df = lire_csv("6_prospects.csv")
df_propre, rejets = nettoyer_donnees(df)

# 2) Interroger l'API BODACC
df_enrichi, appels_api = enrichir(df_propre)

# 3) Analyser (ta partie)
resultats = analyser(df_enrichi)

# 4) Afficher le bilan et créer les fichiers
exporter_resultats(resultats, rejets, appels_api)