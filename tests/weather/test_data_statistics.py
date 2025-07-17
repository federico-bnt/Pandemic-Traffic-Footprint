import sys
import os
import unittest
import pandas as pd
import numpy as np

# Ensure the module is in the Python path for imports
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(__file__), '../../src/weather')))

# Import functions to test
from data_statistics import (
    get_annual_stats,
    get_monthly_stats,
    get_season,
    add_season,
    get_seasonal_stats,
    get_monthly_differences,
    get_year_over_year_changes
)

class TestDataStatisticalAnalysis(unittest.TestCase):

    def setUp(self):
        """Set up test data for multiple tests."""
        self.test_data = {
            'year': [2018, 2018, 2021, 2021, 2024, 2024],
            'month': [1, 7, 1, 7, 1, 7],
            'covid_period': ['Pre-COVID (2018)', 'Pre-COVID (2018)',
                             'During COVID (2021)', 'During COVID (2021)',
                             'Post-COVID (2024)', 'Post-COVID (2024)'],
            'temperature': [10.5, 25.3, 8.2, 23.1, 12.1, 26.8],
            'humidity': [65, 45, 70, 40, 60, 50],
            'pressure': [1013, 1015, 1010, 1018, 1012, 1016]
        }
        self.df = pd.DataFrame(self.test_data)

    def test_get_annual_stats_success(self):
        # Test annual statistics calculation
        result = get_annual_stats(
            self.df,
            columns=['temperature', 'humidity'],
            groupby_cols=['year', 'covid_period']
        )

        # Verify result structure
        self.assertIsInstance(result, pd.DataFrame)
        self.assertEqual(len(result), 3)  # 3 years

        # Verify columns exist (multi-level columns)
        self.assertIn('temperature', result.columns.get_level_values(0))
        self.assertIn('humidity', result.columns.get_level_values(0))

        # Verify statistics types
        stats_types = result.columns.get_level_values(1).unique()
        expected_stats = ['mean', 'std', 'min', 'max']
        for stat in expected_stats:
            self.assertIn(stat, stats_types)

    def test_get_annual_stats_single_column(self):
        # Test with single column
        result = get_annual_stats(self.df, columns=['temperature'])

        # Verify single column results
        self.assertIn('temperature', result.columns.get_level_values(0))
        self.assertEqual(len(result.columns.get_level_values(0).unique()), 1)

    def test_get_annual_stats_custom_groupby(self):
        # Test with custom groupby columns
        result = get_annual_stats(
            self.df,
            columns=['temperature'],
            groupby_cols=['year']
        )

        # Verify grouping
        self.assertEqual(len(result), 3)  # 3 unique years
        self.assertIsInstance(result.index, pd.Index)

    def test_get_monthly_stats_success(self):
        # Test monthly statistics pivot
        result = get_monthly_stats(self.df, 'temperature')

        # Verify result structure
        self.assertIsInstance(result, pd.DataFrame)

        # Verify pivot structure
        self.assertEqual(result.index.name, 'month')
        self.assertIn(2018, result.columns)
        self.assertIn(2021, result.columns)
        self.assertIn(2024, result.columns)

    def test_get_monthly_stats_values(self):
        # Test specific values in monthly stats
        result = get_monthly_stats(self.df, 'temperature')

        # Check specific values (January and July for each year)
        self.assertEqual(result.loc[1, 2018], 10.5)  # January 2018
        self.assertEqual(result.loc[7, 2018], 25.3)  # July 2018
        self.assertEqual(result.loc[1, 2021], 8.2)   # January 2021

    def test_get_season_winter(self):
        # Test winter months
        winter_months = [12, 1, 2]
        for month in winter_months:
            result = get_season(month)
            self.assertEqual(result, 'Winter')

    def test_get_season_spring(self):
        # Test spring months
        spring_months = [3, 4, 5]
        for month in spring_months:
            result = get_season(month)
            self.assertEqual(result, 'Spring')

    def test_get_season_summer(self):
        # Test summer months
        summer_months = [6, 7, 8]
        for month in summer_months:
            result = get_season(month)
            self.assertEqual(result, 'Summer')

    def test_get_season_autumn(self):
        # Test autumn months
        autumn_months = [9, 10, 11]
        for month in autumn_months:
            result = get_season(month)
            self.assertEqual(result, 'Autumn')

    def test_add_season_success(self):
        # Test adding season column
        result = add_season(self.df)

        # Verify season column was added
        self.assertIn('season', result.columns)

        # Verify correct seasons
        expected_seasons = ['Winter', 'Summer',
                            'Winter', 'Summer', 'Winter', 'Summer']
        self.assertEqual(result['season'].tolist(), expected_seasons)

    def test_add_season_preserves_original(self):
        # Test that original DataFrame is not modified
        original_columns = self.df.columns.tolist()

        result = add_season(self.df)

        # Verify original DataFrame unchanged
        self.assertEqual(self.df.columns.tolist(), original_columns)
        self.assertNotIn('season', self.df.columns)

        # Verify result DataFrame has new column
        self.assertIn('season', result.columns)

    def test_get_seasonal_stats_success(self):
        # First add season column
        df_with_season = add_season(self.df)

        # Test seasonal statistics
        result = get_seasonal_stats(
            df_with_season, ['temperature', 'humidity'])

        # Verify result structure
        self.assertIsInstance(result, pd.DataFrame)
        self.assertIn('temperature', result.columns)
        self.assertIn('humidity', result.columns)

    def test_get_seasonal_stats_single_column(self):
        # Test with single column
        df_with_season = add_season(self.df)

        result = get_seasonal_stats(df_with_season, ['temperature'])

        # Verify single column results
        self.assertIn('temperature', result.columns)
        self.assertEqual(len(result.columns), 1)

    def test_get_monthly_differences_success(self):
        # Create test pivot table
        pivot_data = {
            2018: [10, 15, 20, 25, 30, 35, 40, 35, 30, 25, 20, 15],
            2021: [8, 13, 18, 23, 28, 33, 38, 33, 28, 23, 18, 13],
            2024: [12, 17, 22, 27, 32, 37, 42, 37, 32, 27, 22, 17]
        }
        pivot = pd.DataFrame(pivot_data, index=range(1, 13))

        # Test differences
        result = get_monthly_differences(pivot, 2018, 2021)

        # Verify result
        self.assertIsInstance(result, pd.Series)
        self.assertEqual(len(result), 12)  # 12 months

        # Check specific values
        self.assertEqual(result.iloc[0], -2)  # 8 - 10 = -2 for January

    def test_get_monthly_differences_same_year(self):
        # Test with same year (should return zeros)
        pivot_data = {2018: [10, 20, 30], 2021: [15, 25, 35]}
        pivot = pd.DataFrame(pivot_data, index=[1, 2, 3])

        result = get_monthly_differences(pivot, 2018, 2018)

        # All differences should be zero
        self.assertTrue(all(result == 0))

    def test_get_year_over_year_changes_success(self):
        # Test year-over-year changes calculation
        annual_avg_dict = {2018: 100, 2021: 80, 2024: 120}
        year_pairs = {
            '2018-2021': (2018, 2021),
            '2021-2024': (2021, 2024),
            '2018-2024': (2018, 2024)
        }

        result = get_year_over_year_changes(annual_avg_dict, year_pairs)

        # Verify result structure
        self.assertIsInstance(result, dict)
        self.assertEqual(len(result), 3)

        # Check specific calculations
        # 2018-2021: 80-100 = -20, (-20/100)*100 = -20%
        diff_2018_2021, pct_2018_2021 = result['2018-2021']
        self.assertEqual(diff_2018_2021, -20)
        self.assertEqual(pct_2018_2021, -20.0)

        # 2021-2024: 120-80 = 40, (40/80)*100 = 50%
        diff_2021_2024, pct_2021_2024 = result['2021-2024']
        self.assertEqual(diff_2021_2024, 40)
        self.assertEqual(pct_2021_2024, 50.0)

    def test_get_year_over_year_changes_zero_baseline(self):
        # Test when baseline year has zero value
        annual_avg_dict = {2018: 0, 2021: 50}
        year_pairs = {'2018-2021': (2018, 2021)}

        result = get_year_over_year_changes(annual_avg_dict, year_pairs)

        # Should handle division by zero
        diff, pct = result['2018-2021']
        self.assertEqual(diff, 50)
        self.assertEqual(pct, 0)  # Should return 0 when dividing by zero

    def test_get_year_over_year_changes_negative_values(self):
        # Test with negative values
        annual_avg_dict = {2018: -10, 2021: -5}
        year_pairs = {'2018-2021': (2018, 2021)}

        result = get_year_over_year_changes(annual_avg_dict, year_pairs)

        # Check calculation with negative baseline
        diff, pct = result['2018-2021']
        self.assertEqual(diff, 5)  # -5 - (-10) = 5
        self.assertEqual(pct, -50.0)  # (5 / -10) * 100 = -50%

    def test_get_annual_stats_empty_dataframe(self):
        # Test with empty DataFrame
        empty_df = pd.DataFrame(
            columns=['year', 'covid_period', 'temperature'])

        result = get_annual_stats(empty_df, ['temperature'])

        # Should return empty DataFrame but with correct structure
        self.assertIsInstance(result, pd.DataFrame)
        self.assertEqual(len(result), 0)

    def test_get_monthly_stats_single_year(self):
        # Test with data from single year
        single_year_data = {
            'year': [2018, 2018, 2018],
            'month': [1, 2, 3],
            'temperature': [10, 15, 20]
        }
        single_year_df = pd.DataFrame(single_year_data)

        result = get_monthly_stats(single_year_df, 'temperature')

        # Should work with single year
        self.assertIsInstance(result, pd.DataFrame)
        self.assertIn(2018, result.columns)


if __name__ == '__main__':
    unittest.main()
