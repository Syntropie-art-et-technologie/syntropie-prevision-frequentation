import unittest

import numpy as np

from frequentation.generation import generer_donnees
from frequentation.modele import RegressionFrequentation, mape
from frequentation.backtest import backtest


class TestGeneration(unittest.TestCase):
    def test_deterministe(self):
        a = generer_donnees(jours=90, graine=3)
        b = generer_donnees(jours=90, graine=3)
        self.assertTrue(a.equals(b))

    def test_structure(self):
        df = generer_donnees(jours=60)
        self.assertEqual(len(df), 60)
        for colonne in ["date", "frequentation", "temperature", "evenement"]:
            self.assertIn(colonne, df.columns)
        self.assertTrue((df["frequentation"] >= 0).all())


class TestMape(unittest.TestCase):
    def test_prediction_parfaite(self):
        self.assertEqual(mape([100, 200], [100, 200]), 0.0)

    def test_erreur_connue(self):
        self.assertAlmostEqual(mape([100], [110]), 10.0)


class TestBacktest(unittest.TestCase):
    def test_modele_sous_seuil(self):
        df = generer_donnees(jours=730, graine=42)
        resultats = backtest(df, horizon=28)
        self.assertLess(resultats["mape_modele"], 30.0)
        self.assertLessEqual(resultats["mape_modele"], resultats["mape_naive"] + 5.0)
        self.assertEqual(len(resultats["pred_modele"]), 28)


if __name__ == "__main__":
    unittest.main()
