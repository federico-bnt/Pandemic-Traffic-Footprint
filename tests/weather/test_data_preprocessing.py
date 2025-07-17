

import sys
import os
import unittest
from unittest.mock import patch
import pandas as pd
import numpy as np

# Ensure the module is in the Python path for imports
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(__file__), '../../src/weather')))

# Import functions to test
from data_preprocessing import clean_dataframe, label_covid_period, add_covid_period

class TestDataStatistics(unittest.TestCase):

    def test_clean_dataframe_success(self):
        # Create test DataFrame
        test_data = {
            'MEASUREMENT_DATE': ['2018010112', '2021050614', '2024120823'],
            'TEMP': [15.5, -999, 22.3],
            'HUMIDITY': [60, 70, -999],
            'PRESSURE': [1013, 1015, 1012]
        }
        df = pd.DataFrame(test_data)

        # Call function
        result = clean_dataframe(
            df,
            date_column='MEASUREMENT_DATE',
            date_format='%Y%m%d%H',
            columns_to_clean=['TEMP', 'HUMIDITY'],
            missing_value=-999,
            fill_value=0
        )

        # Verify datetime columns were added
        self.assertIn('datetime', result.columns)
        self.assertIn('year', result.columns)
        self.assertIn('month', result.columns)
        self.assertIn('day', result.columns)
        self.assertIn('hour', result.columns)

        # Verify datetime parsing
        expected_years = [2018, 2021, 2024]
        self.assertEqual(result['year'].tolist(), expected_years)

        # Verify missing values were replaced
        # -999 should be replaced with 0
        self.assertEqual(result['TEMP'].iloc[1], 0)
        # -999 should be replaced with 0
        self.assertEqual(result['HUMIDITY'].iloc[2], 0)

        # Verify non-cleaned columns remain unchanged
        self.assertEqual(result['PRESSURE'].iloc[0], 1013)

    def test_clean_dataframe_no_columns_to_clean(self):
        # Test when columns_to_clean is None
        test_data = {
            'MEASUREMENT_DATE': ['2018010112', '2021050614'],
            'TEMP': [15.5, -999]
        }
        df = pd.DataFrame(test_data)

        result = clean_dataframe(
            df,
            date_column='MEASUREMENT_DATE',
            columns_to_clean=None
        )

        # Verify datetime columns were added
        self.assertIn('datetime', result.columns)
        self.assertIn('year', result.columns)

        # Verify original data unchanged when no cleaning specified
        self.assertEqual(result['TEMP'].iloc[1], -999)

    def test_clean_dataframe_custom_parameters(self):
        # Test with custom missing_value and fill_value
        test_data = {
            'DATE_COL': ['2020010112', '2020020614'],
            'VALUE': [10, -888],
            'OTHER': [20, 30]
        }
        df = pd.DataFrame(test_data)

        result = clean_dataframe(
            df,
            date_column='DATE_COL',
            date_format='%Y%m%d%H',
            columns_to_clean=['VALUE'],
            missing_value=-888,
            fill_value=99
        )

        # Verify custom fill value was used
        self.assertEqual(result['VALUE'].iloc[1], 99)

        # Verify other columns unchanged
        self.assertEqual(result['OTHER'].iloc[1], 30)

    def test_clean_dataframe_datetime_extraction(self):
        # Test datetime feature extraction
        test_data = {
            'MEASUREMENT_DATE': ['2023051423']  # May 14, 2023, 23:00
        }
        df = pd.DataFrame(test_data)

        result = clean_dataframe(df, date_format='%Y%m%d%H')

        # Verify extracted datetime features
        self.assertEqual(result['year'].iloc[0], 2023)
        self.assertEqual(result['month'].iloc[0], 5)
        self.assertEqual(result['day'].iloc[0], 14)
        self.assertEqual(result['hour'].iloc[0], 23)

    def test_clean_dataframe_preserves_original(self):
        # Test that original DataFrame is not modified
        test_data = {
            'MEASUREMENT_DATE': ['2018010112'],
            'TEMP': [-999]
        }
        original_df = pd.DataFrame(test_data)
        original_temp = original_df['TEMP'].iloc[0]

        result = clean_dataframe(
            original_df,
            columns_to_clean=['TEMP'],
            missing_value=-999,
            fill_value=0
        )

        # Verify original DataFrame unchanged
        self.assertEqual(original_df['TEMP'].iloc[0], original_temp)
        # Verify result DataFrame was cleaned
        self.assertEqual(result['TEMP'].iloc[0], 0)

    def test_label_covid_period_2018(self):
        # Test Pre-COVID period
        result = label_covid_period(2018)
        self.assertEqual(result, 'Pre-COVID (2018)')

    def test_label_covid_period_2021(self):
        # Test During COVID period
        result = label_covid_period(2021)
        self.assertEqual(result, 'During COVID (2021)')

    def test_label_covid_period_2024(self):
        # Test Post-COVID period
        result = label_covid_period(2024)
        self.assertEqual(result, 'Post-COVID (2024)')

    def test_label_covid_period_other_years(self):
        # Test other years
        test_years = [2017, 2019, 2020, 2022, 2023, 2025]
        for year in test_years:
            result = label_covid_period(year)
            self.assertEqual(result, 'Other')

    def test_add_covid_period_success(self):
        # Test adding COVID period column
        test_data = {
            'year': [2018, 2021, 2024, 2020],
            'value': [10, 20, 30, 40]
        }
        df = pd.DataFrame(test_data)

        result = add_covid_period(df)

        # Verify COVID period column was added
        self.assertIn('covid_period', result.columns)

        # Verify correct labels
        expected_labels = [
            'Pre-COVID (2018)',
            'During COVID (2021)',
            'Post-COVID (2024)',
            'Other'
        ]
        self.assertEqual(result['covid_period'].tolist(), expected_labels)

    def test_add_covid_period_preserves_original(self):
        # Test that original DataFrame is not modified
        test_data = {
            'year': [2018, 2021],
            'value': [10, 20]
        }
        original_df = pd.DataFrame(test_data)
        original_columns = original_df.columns.tolist()

        result = add_covid_period(original_df)

        # Verify original DataFrame unchanged
        self.assertEqual(original_df.columns.tolist(), original_columns)
        self.assertNotIn('covid_period', original_df.columns)

        # Verify result DataFrame has new column
        self.assertIn('covid_period', result.columns)

    def test_add_covid_period_empty_dataframe(self):
        # Test with empty DataFrame
        df = pd.DataFrame({'year': []})

        result = add_covid_period(df)

        # Verify column was added even for empty DataFrame
        self.assertIn('covid_period', result.columns)
        self.assertEqual(len(result), 0)

    def test_clean_dataframe_multiple_missing_values(self):
        # Test cleaning multiple missing values in same column
        test_data = {
            'MEASUREMENT_DATE': ['2018010112', '2018010113', '2018010114'],
            'TEMP': [15.5, -999, -999],
            'HUMIDITY': [-999, 70, -999]
        }
        df = pd.DataFrame(test_data)

        result = clean_dataframe(
            df,
            columns_to_clean=['TEMP', 'HUMIDITY'],
            missing_value=-999,
            fill_value=0
        )

        # Verify all missing values were replaced
        self.assertNotIn(-999, result['TEMP'].values)
        self.assertNotIn(-999, result['HUMIDITY'].values)

        # Verify correct fill values
        self.assertEqual(result['TEMP'].iloc[1], 0)
        self.assertEqual(result['TEMP'].iloc[2], 0)
        self.assertEqual(result['HUMIDITY'].iloc[0], 0)
        self.assertEqual(result['HUMIDITY'].iloc[2], 0)

    @patch('pandas.to_datetime')
    def test_clean_dataframe_datetime_parsing_error(self, mock_to_datetime):
        # Test when datetime parsing fails
        mock_to_datetime.side_effect = ValueError("Unable to parse datetime")

        test_data = {
            'MEASUREMENT_DATE': ['invalid_date'],
            'TEMP': [15.5]
        }
        df = pd.DataFrame(test_data)

        # Test that ValueError is raised
        with self.assertRaises(ValueError):
            clean_dataframe(df)


if __name__ == '__main__':
    unittest.main()
