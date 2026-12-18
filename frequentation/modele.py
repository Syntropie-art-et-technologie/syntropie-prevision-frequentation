"""Modèles de prévision : régression linéaire (numpy) et baseline saisonnière."""
import numpy as np
import pandas as pd


def construire_caracteristiques(df: pd.DataFrame) -> np.ndarray:
    """Matrice de caractéristiques : saisonnalités hebdomadaire et annuelle,
    température et indicateur d'événement."""
    jour_semaine = df["date"].dt.dayofweek.to_numpy()
    jour_annee = df["date"].dt.dayofyear.to_numpy(dtype=float)
    # Indicatrices par jour de semaine : le rythme d'un lieu culturel est
    # contrasté (creux du lundi, pic du samedi), une harmonique seule le lisse trop.
    indicatrices = np.zeros((len(df), 7))
    indicatrices[np.arange(len(df)), jour_semaine] = 1.0
    return np.column_stack([
        np.ones(len(df)),
        indicatrices,
        np.sin(2 * np.pi * jour_annee / 365.25), np.cos(2 * np.pi * jour_annee / 365.25),
        df["temperature"].to_numpy(dtype=float),
        df["evenement"].to_numpy(dtype=float),
    ])


class RegressionFrequentation:
    """Régression linéaire par moindres carrés, sans dépendance externe."""

    def __init__(self):
        self.coef_ = None

    def fit(self, df: pd.DataFrame) -> "RegressionFrequentation":
        x = construire_caracteristiques(df)
        y = df["frequentation"].to_numpy(dtype=float)
        self.coef_, *_ = np.linalg.lstsq(x, y, rcond=None)
        return self

    def predict(self, df: pd.DataFrame) -> np.ndarray:
        x = construire_caracteristiques(df)
        return np.clip(x @ self.coef_, 0, None)


def prediction_naive_saisonniere(train: pd.DataFrame, test: pd.DataFrame) -> np.ndarray:
    """Baseline : moyenne historique du même jour de semaine."""
    moyennes = train.groupby(train["date"].dt.dayofweek)["frequentation"].mean()
    globale = train["frequentation"].mean()
    return test["date"].dt.dayofweek.map(moyennes).fillna(globale).to_numpy(dtype=float)


def mape(y_vrai, y_pred) -> float:
    """Mean Absolute Percentage Error, en pourcentage."""
    y_vrai = np.asarray(y_vrai, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)
    return float(np.mean(np.abs(y_vrai - y_pred) / np.maximum(y_vrai, 1.0)) * 100.0)
