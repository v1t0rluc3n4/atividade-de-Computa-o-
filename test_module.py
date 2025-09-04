# test_module.py
# Minimal tests ensuring functions run and return matplotlib figures.
import unittest
import matplotlib
matplotlib.use("Agg")  # Ensure headless
from matplotlib.figure import Figure
import pandas as pd

import medical_data_visualizer as mdv


class MedicalDataVisualizerTestCase(unittest.TestCase):
    def test_overweight_column_exists(self):
        self.assertIn("overweight", mdv.df.columns, "Missing 'overweight' column.")

    def test_normalization(self):
        # cholesterol and gluc must be binary 0/1
        self.assertTrue(set(mdv.df["cholesterol"].unique()).issubset({0,1}))
        self.assertTrue(set(mdv.df["gluc"].unique()).issubset({0,1}))

    def test_draw_cat_plot_returns_figure(self):
        fig = mdv.draw_cat_plot()
        self.assertIsInstance(fig, Figure)

    def test_draw_heat_map_returns_figure(self):
        fig = mdv.draw_heat_map()
        self.assertIsInstance(fig, Figure)


if __name__ == "__main__":
    unittest.main()
