"""Générateur de données synthétiques réalistes de fréquentation.

Les données imitent la vie d'un lieu culturel : rythme hebdomadaire marqué
(creux du lundi, pic du samedi), saisonnalité annuelle, effet de la
température et journées d'événement (vernissage, nocturne, festival).
"""
import numpy as np
import pandas as pd

# Facteur multiplicatif par jour de semaine, lundi = 0 ... dimanche = 6.
FACTEUR_HEBDO = np.array([0.55, 0.70, 0.80, 0.90, 1.15, 1.60, 1.35])


def generer_donnees(jours: int = 730, graine: int = 42, base: float = 220.0) -> pd.DataFrame:
    """Retourne un DataFrame quotidien : date, frequentation, temperature, evenement."""
    rng = np.random.default_rng(graine)
    dates = pd.date_range("2024-01-01", periods=jours, freq="D")
    jour_semaine = dates.dayofweek.to_numpy()
    jour_annee = dates.dayofyear.to_numpy()

    temperature = 14.0 + 9.0 * np.sin(2 * np.pi * (jour_annee - 105) / 365.25) + rng.normal(0, 3, jours)
    saison = 1.0 + 0.25 * np.sin(2 * np.pi * (jour_annee - 100) / 365.25)
    effet_meteo = np.clip((temperature - 12.0) * 4.0, -40.0, 60.0)
    evenement = rng.random(jours) < 0.06
    facteur_evenement = np.where(evenement, 1.8, 1.0)

    frequentation = (base * FACTEUR_HEBDO[jour_semaine] * saison + effet_meteo) * facteur_evenement
    frequentation = frequentation + rng.normal(0, 18, jours)
    frequentation = np.clip(np.round(frequentation), 0, None).astype(int)

    return pd.DataFrame({
        "date": dates,
        "frequentation": frequentation,
        "temperature": np.round(temperature, 1),
        "evenement": evenement,
    })
