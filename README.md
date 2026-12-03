# projet_python
## Lecture et nettoyage des données

Le module `traitement/lecture.py` assure la lecture, l'exploration et le nettoyage du fichier `6_prospects.csv` à l'aide de la bibliothèque pandas.

### Fonctions développées

- `lire_csv(chemin)` : charge le fichier CSV en conservant les données sous forme de texte.
- `explorer_donnees(df)` : récupère les dimensions, les colonnes, les types et les valeurs manquantes.
- `nettoyer_donnees(df)` : nettoie les données et renvoie le DataFrame propre ainsi que le dictionnaire des rejets.

### Choix de nettoyage

Les traitements sont effectués dans l'ordre suivant :

1. Suppression des espaces inutiles et harmonisation des textes en minuscules.
2. Suppression des lignes contenant au moins un champ vide.
3. Validation des SIREN sur neuf chiffres.
4. Validation des départements sur deux chiffres.
5. Conversion des dates de contact et suppression des dates non convertibles.
6. Suppression des doublons.

Les SIREN et les départements sont conservés sous forme de texte afin de préserver les éventuels zéros initiaux.

Les dates sont converties au type datetime pour faciliter les futurs calculs de délais.

Les doublons sont identifiés en comparant les six colonnes afin de conserver les différents contacts d'une même entreprise.

Le nettoyage est effectué progressivement pour éviter de comptabiliser plusieurs fois une même ligne rejetée.

### Résultats du nettoyage

| Indicateur | Nombre |
|---|---:|
| Lignes initiales | 303 |
| Champs vides | 8 |
| SIREN invalides | 4 |
| Départements invalides | 2 |
| Dates invalides | 3 |
| Doublons | 7 |
| Total des rejets | 24 |
| Lignes retenues | 279 |
| Taux de rejet | 7,92 % |

Après nettoyage, aucune valeur manquante ni aucun doublon ne subsiste.

### Test du module

Le module peut être testé indépendamment avec la commande :

`python traitement/lecture.py`



## Enrichissement avec l'API BODACC

Le module `traitement/enrichissement.py` utilise l'API BODACC pour savoir si les entreprises du fichier ont des annonces légales.

### Fonctions

- `recherche_annonces(siren)` : appelle l'API pour un SIREN et renvoie la réponse ou None si ça ne marche pas.
- `resumer_annonces(donnees)` : garde seulement les infos utiles de la réponse.
- `interroger_sirens(sirens)` : appelle l'API une seule fois par SIREN et garde les réponses dans un dictionnaire.
- `enrichir(df_propre)` : ajoute les infos de l'API au tableau nettoyé et renvoie le nombre d'appels.

### Choix

- On appelle pas l'API pour chaque ligne,on prend d'abord les SIREN distincts donc on fait 42 appels au lieu de 279.
- Les réponses sont gardées dans un dictionnaire pour ne pas rappeler un SIREN déjà fait.
- On vérifie le status_code avant de lire le json et on met un timeout de 5 secondes.
- On distingue 3 cas: avec_annonce, sans_annonce (normal car les SIREN sont fictifs) et erreur si l'appel ne marche pas.
- Les annonces sont triées de la plus récente à la plus ancienne pour être sûr d'avoir la dernière.

### Colonnes ajoutées

`statut_api`, `nb_annonces`, `date_derniere_annonce` et `type_derniere_annonce`.

la date est au même format que date_contact pour pouvoir calculer les délais facilement.

### Résultats

Sur les 279 prospects il y a 42 SIREN différents donc 42 appels à l'API.

X prospects ont une annonce, Y n'en ont pas et Z sont en erreur.

### Test du module

`python traitement/enrichissement.py`
