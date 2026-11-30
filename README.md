# TP 3 - CI/CD pour le Machine Learning avec GitHub Actions et CML

**Auteur : Mustapha AARAB**  
Module MLOps - Master SDIA - ENSET Mohammedia - Pr. Soufiane HAMIDA  
Année universitaire 2026-2027

[![churn-cml](https://github.com/mustapha005/TP-3-CI-CD-pour-le-Machine-Learning-GitHub-Actions-CML/actions/workflows/cml-churn.yaml/badge.svg)](https://github.com/mustapha005/TP-3-CI-CD-pour-le-Machine-Learning-GitHub-Actions-CML/actions/workflows/cml-churn.yaml)

Ce TP automatise l'entraînement de trois forêts aléatoires pour prédire le départ
des clients d'une banque. À chaque push, GitHub Actions produit les scores F1 et
les matrices de confusion, puis CML publie les métriques sur le commit ou la pull
request associée.

## Exécution locale

Python 3.11 est utilisé en local et en CI. Les versions des dépendances sont fixées
dans `requirements.txt`.

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python script.py
```

Sous Linux ou macOS, créer l'environnement avec `python3.11 -m venv .venv` puis
l'activer avec `source .venv/bin/activate`.

## Protocole

- Suppression des identifiants `RowNumber`, `CustomerId` et `Surname`.
- Filtrage `Age <= 80`, séparation stratifiée 80/20, graine 45.
- Imputation, standardisation et encodage ajustés uniquement sur l'entraînement.
- RandomForest avec 300 arbres et `max_depth=10` : sans correction, avec poids
  de classes, puis avec SMOTE (`sampling_strategy=0.7`).
- Le même jeu de validation sert aux trois approches. SMOTE ne touche jamais
  la validation. Le F1 d'entraînement SMOTE porte sur les données rééchantillonnées.

`metrics.txt` conserve le format de l'énoncé : quatre lignes par modèle.
`conf_matrix.png` regroupe les trois matrices. `metrics.json` ajoute les résultats
exacts, les effectifs et l'empreinte SHA-256 du dataset pour vérifier les mesures.
Ces sorties sont ignorées par Git et régénérées à chaque exécution.

## Pipeline

Le workflow [cml-churn.yaml](.github/workflows/cml-churn.yaml) utilise Python 3.11,
installe les dépendances, entraîne les modèles et appelle
`cml comment create report.md`. `GITHUB_TOKEN` est fourni par GitHub Actions ;
aucun jeton personnel n'est nécessaire. Les permissions sont limitées à
`contents: write` et `pull-requests: write` pour les commentaires CML.

Le commentaire contient uniquement les métriques. La figure reste consultable
en local et dans l'artefact `churn-results-<sha>` conservé 30 jours par Actions,
avec `metrics.txt`, `metrics.json` et `report.md`. Les modèles ne sont pas sérialisés.

## Expérimentation et compte rendu

L'expérience compare `max_depth=6` à la référence `max_depth=10` dans une pull
request. La décision sera fondée sur les rapports CML obtenus sur GitHub.
Le compte rendu complété et les captures seront ajoutés dans `docs/` après
vérification du pipeline.

## Références

- [GitHub Actions](https://docs.github.com/en/actions)
- [CML comment](https://cml.dev/doc/ref/comment)
- [RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html)
- [SMOTE](https://imbalanced-learn.org/stable/references/generated/imblearn.over_sampling.SMOTE.html)
