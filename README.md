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