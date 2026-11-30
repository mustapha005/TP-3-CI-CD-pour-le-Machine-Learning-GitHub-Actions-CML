# Captures du TP3

Mustapha AARAB - 30 novembre 2026

Ces cinq captures sont intégrées au compte rendu PDF et à sa version Word.

## 1 Exécution locale

Vue du journal réellement produit par `python script.py` et de la figure originale
`conf_matrix.png`. La vue locale a été rendue dans un navigateur isolé pour la
capture ; les métriques et la figure proviennent du run Python, sans modification.
Python 3.11.15, profondeur 10, graine 45, durée locale 43,06 s.

![Journal et matrices du run local](screenshots/01-execution-locale.png)

Les mesures sont conservées dans [depth10.json](results/depth10.json), la figure dans
[depth10-conf-matrix.png](results/depth10-conf-matrix.png) et le journal dans
[local-run.md](results/local-run.md).

## 2 Dépôt GitHub

Le dépôt contient le dataset, le script, les dépendances et les règles d'exclusion.

![Fichiers du dépôt GitHub](screenshots/02-depot-github.png)

## 3 Exécution GitHub Actions

Le [run de référence](https://github.com/mustapha005/TP-3-CI-CD-pour-le-Machine-Learning-GitHub-Actions-CML/actions/runs/46412445689/job/141826527912)
a réussi en 46 s. Les étapes d'entraînement, de publication CML et d'archivage
sont terminées avec succès.

![Job Actions réussi](screenshots/03-github-actions.png)

## 4 Rapport CML sur main

Le [commentaire du commit 7aadc6a](https://github.com/mustapha005/TP-3-CI-CD-pour-le-Machine-Learning-GitHub-Actions-CML/commit/7aadc6a38d89b3a9d214c8e07f3c80af8a5d4eb0#commitcomment-212462962)
confirme les scores de référence. La capture est cadrée sur le commentaire réel.

![Commentaire CML de référence](screenshots/04-rapport-cml-main.png)

## 5 Rapport CML dans la pull request

Le [commentaire de la PR n° 1](https://github.com/mustapha005/TP-3-CI-CD-pour-le-Machine-Learning-GitHub-Actions-CML/pull/1#issuecomment-7277572410)
contient les scores de la profondeur 6. La PR est fermée sans fusion ; la décision
et le tableau comparatif sont conservés dans sa description.

![Rapport CML et PR fermée](screenshots/05-rapport-cml-pr.png)
