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

Les exécutions locales et les rapports CML donnent les F1 suivants :

| Approche | Entraînement profondeur 10 | Validation profondeur 10 | Entraînement profondeur 6 | Validation profondeur 6 |
| --- | ---: | ---: | ---: | ---: |
| without-imbalance | 68,86 % | 57,45 % | 55,76 % | 52,63 % |
| with-class-weights | 78,61 % | **62,35 %** | 62,13 % | 59,82 % |
| with-SMOTE | 87,67 % | 60,97 % | 80,36 % | 59,90 % |

La [PR n° 1](https://github.com/mustapha005/TP-3-CI-CD-pour-le-Machine-Learning-GitHub-Actions-CML/pull/1)
est fermée sans fusion. La profondeur 6 réduit les écarts entre entraînement et
validation, mais diminue tous les F1 de validation. `main` conserve donc la
profondeur 10. La pondération des classes obtient le meilleur F1 de validation
sur ce découpage. Une validation croisée et un test final indépendant restent
nécessaires avant une utilisation en production.

- [Rapport PDF complété](docs/CompteRendu_TP3_AARAB_Mustapha.pdf)
- [Version Word modifiable](docs/CompteRendu_TP3_AARAB_Mustapha.docx)
- [Les cinq captures et leurs sources](docs/Captures.md)
- [Mesures exactes et provenance](docs/results/evidence.json)
- [CML de référence](https://github.com/mustapha005/TP-3-CI-CD-pour-le-Machine-Learning-GitHub-Actions-CML/commit/7aadc6a38d89b3a9d214c8e07f3c80af8a5d4eb0#commitcomment-212462962)
- [CML dans la PR](https://github.com/mustapha005/TP-3-CI-CD-pour-le-Machine-Learning-GitHub-Actions-CML/pull/1#issuecomment-7277572410)

Le [run de référence](https://github.com/mustapha005/TP-3-CI-CD-pour-le-Machine-Learning-GitHub-Actions-CML/actions/runs/46412445689)
a réussi en 46 s. L'étape d'installation et d'entraînement est la plus longue
(27 s). Le [run de la PR](https://github.com/mustapha005/TP-3-CI-CD-pour-le-Machine-Learning-GitHub-Actions-CML/actions/runs/46412718174)
a également réussi. Les résultats locaux utilisent Python 3.11.15 ; le runner
utilisait Python 3.11.18, avec les mêmes dépendances principales fixées.

![Pipeline GitHub Actions terminé](docs/screenshots/03-github-actions.png)

Les sorties à la racine restent ignorées par Git. Les fichiers dans `docs/results`
sont les instantanés des mesures documentées, conservés pour vérifier le rapport.

## Références

- [GitHub Actions](https://docs.github.com/en/actions)
- [CML comment](https://cml.dev/doc/ref/comment)
- [RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html)
- [SMOTE](https://imbalanced-learn.org/stable/references/generated/imblearn.over_sampling.SMOTE.html)
