"""Production du rapport Markdown et du graphique de backtest."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def ecrire_graphique(resultats: dict, chemin: str) -> None:
    test = resultats["test"]
    plt.figure(figsize=(10, 4))
    plt.plot(test["date"], test["frequentation"], label="Fréquentation réelle", linewidth=2)
    plt.plot(test["date"], resultats["pred_modele"], label="Prévision (régression)")
    plt.plot(test["date"], resultats["pred_naive"], label="Baseline saisonnière", linestyle="--")
    plt.title("Backtest de prévision de fréquentation")
    plt.xlabel("Date")
    plt.ylabel("Visiteurs / jour")
    plt.legend()
    plt.tight_layout()
    plt.savefig(chemin, dpi=120)
    plt.close()


def ecrire_rapport(resultats: dict, chemin: str, nom_graphique: str) -> None:
    lignes = [
        "# Rapport de prévision de fréquentation",
        "",
        f"Période de test : {resultats['test']['date'].min().date()} → {resultats['test']['date'].max().date()} "
        f"({len(resultats['test'])} jours).",
        "",
        "| Modèle | MAPE |",
        "|---|---|",
        f"| Régression (saisonnalités, météo, événements) | {resultats['mape_modele']:.1f} % |",
        f"| Baseline saisonnière (moyenne par jour de semaine) | {resultats['mape_naive']:.1f} % |",
        "",
        "Lecture : le MAPE mesure l'écart moyen entre prévision et fréquentation réelle. "
        "Un lieu culturel s'en sert pour dimensionner l'accueil, la billetterie et les équipes "
        "des jours de forte affluence, et pour repérer les journées d'événement qui portent la saison.",
        "",
        f"![Backtest]({nom_graphique})",
        "",
        "Méthode : données synthétiques réalistes générées par le toolkit (voir `frequentation/generation.py`), "
        "backtest chronologique, régression par moindres carrés.",
        "",
        "Syntropie — agence de production et d'ingénierie culturelle, Paris.",
    ]
    with open(chemin, "w", encoding="utf-8") as f:
        f.write("\n".join(lignes) + "\n")
