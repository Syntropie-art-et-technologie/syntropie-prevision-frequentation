# Rapport de prévision de fréquentation

Période de test : 2025-12-03 → 2025-12-30 (28 jours).

| Modèle | MAPE |
|---|---|
| Régression (saisonnalités, météo, événements) | 19.7 % |
| Baseline saisonnière (moyenne par jour de semaine) | 78.4 % |

Lecture : le MAPE mesure l'écart moyen entre prévision et fréquentation réelle. Un lieu culturel s'en sert pour dimensionner l'accueil, la billetterie et les équipes des jours de forte affluence, et pour repérer les journées d'événement qui portent la saison.

![Backtest](graphique.png)

Méthode : données synthétiques réalistes générées par le toolkit (voir `frequentation/generation.py`), backtest chronologique, régression par moindres carrés.

Syntropie — agence de production et d'ingénierie culturelle, Paris.
