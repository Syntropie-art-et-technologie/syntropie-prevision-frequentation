# Tâches pour les intelligences artificielles

Chaque tâche est autonome : elle se réalise dans ce dépôt, sans contexte extérieur. Un changement livré garde les tests verts (`python -m unittest discover -s tests -v`) et coche la case de la tâche.

- [ ] **T1 — Brancher un fichier réel.** Ajouter une option `--csv CHEMIN` à la CLI qui charge un fichier de billetterie aux colonnes `date, frequentation, temperature, evenement` au lieu des données synthétiques. Critère d'acceptation : la CLI produit rapport et graphique depuis un CSV d'exemple ajouté dans `exemples/`, et un test couvre le chargement.
- [ ] **T2 — Intervalles de prévision.** Ajouter au modèle une bande d'incertitude (résidus du train, quantiles 10/90) dessinée sur le graphique. Critère : le graphique montre la bande, le rapport cite la couverture observée sur le test, un test vérifie que la bande contient la médiane des prédictions.
- [ ] **T3 — Comparer un troisième modèle.** Ajouter une moyenne mobile pondérée par jour de semaine comme second baseline et l'inclure au tableau du rapport. Critère : le tableau compare trois modèles, un test vérifie le calcul sur une série jouet connue.
- [ ] **T4 — Export hebdomadaire.** Ajouter au rapport une section qui agrège prévisions et réel par semaine. Critère : la section existe, ses totaux égalent la somme des jours, un test le vérifie.
- [ ] **T5 — Journal des événements.** Permettre un fichier `--evenements` listant des dates nommées (vernissage, nocturne) qui force l'indicateur d'événement. Critère : un exemple documenté dans le README, un test vérifie l'effet sur la génération du rapport.
