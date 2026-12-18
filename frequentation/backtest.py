"""Backtesting chronologique : entraînement sur le passé, évaluation sur l'avenir."""
import pandas as pd

from .modele import RegressionFrequentation, prediction_naive_saisonniere, mape


def backtest(df: pd.DataFrame, horizon: int = 28) -> dict:
    """Découpe les `horizon` derniers jours comme période de test."""
    train, test = df.iloc[:-horizon], df.iloc[-horizon:]
    modele = RegressionFrequentation().fit(train)
    pred_modele = modele.predict(test)
    pred_naive = prediction_naive_saisonniere(train, test)
    return {
        "train": train, "test": test,
        "pred_modele": pred_modele, "pred_naive": pred_naive,
        "mape_modele": mape(test["frequentation"], pred_modele),
        "mape_naive": mape(test["frequentation"], pred_naive),
    }
