"""CLI : génère les données, lance le backtest, écrit rapport et graphique.

Usage : python -m frequentation.cli --sortie sorties/demo
"""
import argparse
import os

from .generation import generer_donnees
from .backtest import backtest
from .rapport import ecrire_graphique, ecrire_rapport


def main() -> None:
    parser = argparse.ArgumentParser(description="Prévision de fréquentation pour lieux culturels")
    parser.add_argument("--jours", type=int, default=730, help="Jours d'historique synthétique")
    parser.add_argument("--horizon", type=int, default=28, help="Jours de la période de test")
    parser.add_argument("--graine", type=int, default=42, help="Graine aléatoire (reproductibilité)")
    parser.add_argument("--sortie", default="sorties/demo", help="Dossier de sortie")
    args = parser.parse_args()

    os.makedirs(args.sortie, exist_ok=True)
    df = generer_donnees(jours=args.jours, graine=args.graine)
    df.to_csv(os.path.join(args.sortie, "donnees.csv"), index=False)

    resultats = backtest(df, horizon=args.horizon)
    ecrire_graphique(resultats, os.path.join(args.sortie, "graphique.png"))
    ecrire_rapport(resultats, os.path.join(args.sortie, "rapport.md"), "graphique.png")

    print(f"MAPE régression : {resultats['mape_modele']:.1f} %")
    print(f"MAPE baseline   : {resultats['mape_naive']:.1f} %")
    print(f"Rapport écrit dans {args.sortie}/ (rapport.md, graphique.png, donnees.csv)")


if __name__ == "__main__":
    main()
