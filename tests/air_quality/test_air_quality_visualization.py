import unittest
import pandas as pd
import numpy as np
import tempfile
from pathlib import Path
import os
import sys

# Ensure src/ is in the Python path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))

from air_quality.visualization import plot_pollutant_comparison, plot_seasonal_patterns, plot_hourly_patterns, analyze_correlations

class TestVisualization(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({
            'datetime': pd.date_range('2021-01-01', periods=24, freq='H'),
            'value': np.random.rand(24)*100,
            'pollutant': ['NO2']*24,
            'year': [2021]*24,
            'month': [1]*24,
            'hour': list(range(24)),
            'pandemic_period': ['During pandemic']*24
        })
        self.output_dir = Path(tempfile.mkdtemp())

    def tearDown(self):
        # Remove created files and directory
        for f in self.output_dir.iterdir():
            f.unlink()
        self.output_dir.rmdir()

    def test_plot_pollutant_comparison(self):
        plot_pollutant_comparison(self.df, self.output_dir)
        self.assertTrue((self.output_dir / 'pollutant_comparison_boxplots.png').exists())

    def test_plot_seasonal_patterns(self):
        plot_seasonal_patterns(self.df, self.output_dir)
        self.assertTrue((self.output_dir / 'seasonal_patterns.png').exists())

    def test_plot_hourly_patterns(self):
        plot_hourly_patterns(self.df, self.output_dir)
        self.assertTrue((self.output_dir / 'hourly_patterns.png').exists())

    def test_analyze_correlations(self):
        analyze_correlations(self.df, self.output_dir)
        self.assertTrue((self.output_dir / 'pollutant_correlations.png').exists())
        self.assertTrue((self.output_dir / 'correlation_matrix.csv').exists())

if __name__ == '__main__':
    unittest.main()