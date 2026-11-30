# Sorties du run local

Mustapha AARAB | Python 3.11.15 | 30 novembre 2026

Commande : python script.py | max_depth = 10 | SEED = 45

Journal du run local (43,06 s) :

```text
RandomForestClassifier without-imbalance
F1-score of Training is: 68.86 %
F1-Score of Validation is: 57.45 %
----------------------------------------
RandomForestClassifier with-class-weights
F1-score of Training is: 78.61 %
F1-Score of Validation is: 62.35 %
----------------------------------------
RandomForestClassifier with-SMOTE
F1-score of Training is: 87.67 %
F1-Score of Validation is: 60.97 %
----------------------------------------
```

![Matrices de confusion du run local](depth10-conf-matrix.png)

7 990 observations pour l’entraînement, 1 998 pour la validation.
