import unittest
import pandas as pd
import numpy as np
import tempfile
import os
import sys

# Ensure src/ is in the Python path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))

from air_quality.analysis import assess_data_quality, create_summary_statistics, generate_summary_report

class TestAnalysis(unittest.TestCase):
    def setUp(self):
        # Create a simple DataFrame for testing
        self.df = pd.DataFrame({
            'datetime': pd.date_range('2021-01-01', periods=4, freq='D'),
            'value': [10, np.nan, -5, 20],
            'pollutant': ['NO2', 'NO2', 'PM10', 'PM10'],
            'year': [2021, 2021, 2021, 2021],
            'pandemic_period': ['During pandemic']*4
        })

    def test_assess_data_quality(self):
        metrics = assess_data_quality(self.df)
        self.assertIn('total_records', metrics)
        self.assertIn('missing_values', metrics)
        self.assertIn('negative_values', metrics)
        self.assertIn('outliers', metrics)
        self.assertIn('pollutant_stats', metrics)
        self.assertEqual(metrics['total_records'], 4)
        self.assertEqual(metrics['missing_values'], 1)
        self.assertEqual(metrics['negative_values'], 1)

    def test_create_summary_statistics(self):
        stats = create_summary_statistics(self.df)
        self.assertIsInstance(stats, pd.DataFrame)
        self.assertIn('value_count', stats.columns)
        self.assertIn('value_mean', stats.columns)

    def test_generate_summary_report(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            report_path = os.path.join(tmpdir, 'report.md')
            metrics = assess_data_quality(self.df)
            generate_summary_report(self.df, metrics, report_path)
            self.assertTrue(os.path.exists(report_path))
            with open(report_path, 'r', encoding='utf-8') as f:
                content = f.read()
            self.assertIn('Air Quality Data Analysis Summary Report', content)

if __name__ == '__main__':
    unittest.main()