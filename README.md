# Prévision de fréquentation pour lieux culturels

Un toolkit Python de Syntropie pour prévoir la fréquentation quotidienne d'un lieu culturel — musée, centre d'art, salle de spectacle — à partir de ses rythmes propres : saisonnalité hebdomadaire et annuelle, météo, journées d'événement.

## Français

### Ce que fait le toolkit

- **Génère** des données synthétiques réalistes de fréquentation (deux ans de vie d'un lieu, reproductibles par graine aléatoire).
- **Prévoit** avec une régression linéaire par moindres carrés (numpy) qui apprend les saisonnalités, l'effet température et l'effet événement ; une baseline saisonnière sert de point de comparaison permanent.
- **Évalue** par backtest chronologique : le modèle s'entraîne sur le passé et se mesure sur les 28 derniers jours, en MAPE.
- **Restitue** un rapport Markdown et un graphique PNG qu'une direction de lieu lit en deux minutes.

### Démarrage

```bash
pip install -r requirements.txt
python -m frequentation.cli --sortie sorties/demo
python -m unittest discover -s tests -v
```

Sorties dans `sorties/demo/` : `donnees.csv`, `rapport.md`, `graphique.png`.

### Qui porte ce dépôt

- **Brendon Silva**, data scientist senior associé de Syntropie (Rio de Janeiro) : prévision de séries temporelles et machine learning en production — sa pratique de la prévision de demande (erreur réduite de 4 % à 0,8 % sur des séries de télémétrie) fonde la méthode de ce toolkit.
- **Jackson Cardoso Leite**, fondateur de Syntropie (Paris) : production culturelle et recherche-création — il traduit la prévision en décisions de lieu : accueil, billetterie, équipes, calendriers d'événements.
- **Syntropie**, agence de production et d'ingénierie culturelle, Paris : ce dépôt est une pièce de son laboratoire public et de son offre de tableaux de bord vivants pour les institutions culturelles.

### Usage pour un lieu culturel

Branché sur les données réelles d'un lieu (billetterie, comptages, réservations), le même pipeline dimensionne les journées de forte affluence, compare les scénarios d'événements et alimente un tableau de bord de pilotage. Les données synthétiques servent la démonstration et la formation des équipes.

### Compétences mobilisées

Chaque module de ce dépôt prolonge une expérience professionnelle documentée de Brendon Silva — prévision GPL chez Avvale / Supergasbras (erreur réduite de 4 % à 0,8 %), ingénierie de variables temporelles à l'Instituto Atlântico, pipelines et tableaux de bord au Centro de Operações Rio, formation à UNIFEL / SalvadorTech. Le détail, module par module : voir `COMPETENCES-BRENDON.md`.

## English

### What the toolkit does

- **Generates** realistic synthetic attendance data (two years in the life of a venue, reproducible by seed).
- **Forecasts** with an ordinary-least-squares linear regression (numpy) that learns weekly and annual seasonality, temperature effect and event effect; a seasonal baseline provides a permanent comparison point.
- **Evaluates** by chronological backtesting: the model trains on the past and is measured on the last 28 days, in MAPE.
- **Reports** a Markdown report and a PNG chart that a venue director reads in two minutes.

### Quick start

```bash
pip install -r requirements.txt
python -m frequentation.cli --sortie sorties/demo
python -m unittest discover -s tests -v
```

### Who carries this repository

- **Brendon Silva**, senior data scientist associated with Syntropie (Rio de Janeiro): time-series forecasting and machine learning in production — his demand-forecasting practice (error cut from 4% to 0.8% on telemetry series) grounds this toolkit's method.
- **Jackson Cardoso Leite**, founder of Syntropie (Paris): cultural production and research-creation — he turns forecasts into venue decisions: front-of-house, ticketing, staffing, event calendars.
- **Syntropie**, cultural production and engineering agency, Paris: this repository is part of its public laboratory and of its living-dashboard offer for cultural institutions.

Licence MIT — voir `LICENSE`. Contributions : voir `CONTRIBUTING.md`. Tâches pour les IA : voir `TACHES-IA.md`.
