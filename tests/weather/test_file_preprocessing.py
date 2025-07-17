
import sys
import os
import unittest
from unittest.mock import patch, MagicMock, mock_open
import pandas as pd

# Ensure the module is in the Python path for imports
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(__file__), '../../src/weather')))

# Import functions to test
from file_preprocessing import preprocess_weather_data, merge_csvs_on_column


class TestDataPreprocessing(unittest.TestCase):

    @patch('os.makedirs')
    @patch('pandas.read_csv')
    @patch('builtins.print')
    def test_preprocess_weather_data_success(self, mock_print, mock_read_csv, mock_makedirs):
        # Create a real DataFrame for testing
        test_data = {
            'MESS_DATUM': ['20180101', '20210101', '20240101', '20190101'],
            'TEMP': [10, 15, 20, 12],
            'HUMIDITY': [60, 65, 70, 62],
            'CONSTANT_COL': [1, 1, 1, 1]  # This should be removed
        }
        mock_df = pd.DataFrame(test_data)
        mock_read_csv.return_value = mock_df

        # Mock the to_csv method
        with patch.object(pd.DataFrame, 'to_csv') as mock_to_csv:
            preprocess_weather_data(
                input_path='dummy_input.csv',
                output_path='dummy_output.csv',
                selected_years=('2018', '2021', '2024')
            )

        # Verify calls
        mock_read_csv.assert_called_once_with(
            'dummy_input.csv', sep=';', skipinitialspace=True)
        mock_makedirs.assert_called_once()
        mock_to_csv.assert_called_once_with('dummy_output.csv', index=False)
        mock_print.assert_called_once_with("✅ Saved: dummy_output.csv")

    @patch('pandas.read_csv')
    def test_preprocess_weather_data_file_not_found(self, mock_read_csv):
        # Setup mock to raise FileNotFoundError
        mock_read_csv.side_effect = FileNotFoundError("File not found")

        # Test that FileNotFoundError is raised with custom message
        with self.assertRaises(FileNotFoundError) as context:
            preprocess_weather_data('nonexistent.csv', 'output.csv')

        self.assertIn("Input file not found: nonexistent.csv",
                      str(context.exception))

    @patch('pandas.read_csv')
    def test_preprocess_weather_data_parser_error(self, mock_read_csv):
        # Setup mock to raise ParserError
        mock_read_csv.side_effect = pd.errors.ParserError("Parse error")

        # Test that ValueError is raised with custom message
        with self.assertRaises(ValueError) as context:
            preprocess_weather_data('bad_file.csv', 'output.csv')

        self.assertIn("Failed to parse CSV file: bad_file.csv",
                      str(context.exception))

    @patch('pandas.read_csv')
    def test_preprocess_weather_data_missing_date_column(self, mock_read_csv):
        # Create DataFrame without date column
        test_data = {
            'TEMP': [10, 15, 20],
            'HUMIDITY': [60, 65, 70]
        }
        mock_df = pd.DataFrame(test_data)
        mock_read_csv.return_value = mock_df

        # Test that KeyError is raised
        with self.assertRaises(KeyError) as context:
            preprocess_weather_data('dummy_input.csv', 'dummy_output.csv')

        self.assertIn("Date column 'MESS_DATUM' not found in data",
                      str(context.exception))

    @patch('os.makedirs')
    @patch('pandas.read_csv')
    @patch('builtins.print')
    def test_preprocess_weather_data_with_column_mapping(self, mock_print, mock_read_csv, mock_makedirs):
        # Create a real DataFrame for testing
        test_data = {
            'MESS_DATUM': ['20180101', '20210101'],
            'OLD_NAME': [10, 15],
            'HUMIDITY': [60, 65]
        }
        mock_df = pd.DataFrame(test_data)
        mock_read_csv.return_value = mock_df

        column_mapping = {'OLD_NAME': 'NEW_NAME'}

        with patch.object(pd.DataFrame, 'to_csv') as mock_to_csv:
            preprocess_weather_data(
                'dummy_input.csv',
                'dummy_output.csv',
                column_mapping=column_mapping
            )

        # Verify the function completed successfully
        mock_to_csv.assert_called_once_with('dummy_output.csv', index=False)

    @patch('pandas.read_csv')
    def test_preprocess_weather_data_missing_column_for_mapping(self, mock_read_csv):
        # Create DataFrame without the column to be renamed
        test_data = {
            'MESS_DATUM': ['20180101'],
            'TEMP': [10]
        }
        mock_df = pd.DataFrame(test_data)
        mock_read_csv.return_value = mock_df

        column_mapping = {'NONEXISTENT_COL': 'NEW_NAME'}

        # Test that KeyError is raised for missing columns
        with self.assertRaises(KeyError) as context:
            preprocess_weather_data(
                'dummy_input.csv',
                'dummy_output.csv',
                column_mapping=column_mapping
            )

        self.assertIn("Columns to rename not found:", str(context.exception))

    @patch('pandas.read_csv')
    def test_merge_csvs_on_column_success(self, mock_read_csv):
        # Setup real DataFrames
        df1 = pd.DataFrame({'ID': [1, 2, 3], 'VALUE_A': [10, 20, 30]})
        df2 = pd.DataFrame({'ID': [1, 2, 3], 'VALUE_B': [100, 200, 300]})
        df3 = pd.DataFrame({'ID': [1, 2, 3], 'VALUE_C': [1000, 2000, 3000]})

        mock_read_csv.side_effect = [df1, df2, df3]

        # Call function
        result = merge_csvs_on_column(
            file_paths=['file1.csv', 'file2.csv', 'file3.csv'],
            on_column='ID',
            how='inner'
        )

        # Verify calls and result
        self.assertEqual(mock_read_csv.call_count, 3)
        self.assertIsInstance(result, pd.DataFrame)
        self.assertIn('ID', result.columns)

    def test_merge_csvs_on_column_insufficient_files(self):
        # Test with less than 2 files
        with self.assertRaises(ValueError) as context:
            merge_csvs_on_column(['file1.csv'], 'ID')

        self.assertIn("At least two CSV file paths must be provided",
                      str(context.exception))

    def test_merge_csvs_on_column_empty_list(self):
        # Test with empty list
        with self.assertRaises(ValueError) as context:
            merge_csvs_on_column([], 'ID')

        self.assertIn("At least two CSV file paths must be provided",
                      str(context.exception))

    @patch('pandas.read_csv')
    def test_merge_csvs_on_column_file_not_found(self, mock_read_csv):
        # Setup mock to raise FileNotFoundError for first file
        mock_read_csv.side_effect = FileNotFoundError("File not found")

        # Test that FileNotFoundError is raised with custom message
        with self.assertRaises(FileNotFoundError) as context:
            merge_csvs_on_column(['nonexistent1.csv', 'file2.csv'], 'ID')

        self.assertIn("File not found: nonexistent1.csv",
                      str(context.exception))

    @patch('pandas.read_csv')
    def test_merge_csvs_on_column_file_not_found_second_file(self, mock_read_csv):
        # Setup mock: first file succeeds, second file fails
        df1 = pd.DataFrame({'ID': [1, 2], 'VALUE_A': [10, 20]})
        mock_read_csv.side_effect = [df1, FileNotFoundError("File not found")]

        # Test that FileNotFoundError is raised for second file
        with self.assertRaises(FileNotFoundError) as context:
            merge_csvs_on_column(['file1.csv', 'nonexistent2.csv'], 'ID')

        self.assertIn("File not found: nonexistent2.csv",
                      str(context.exception))

    @patch('pandas.read_csv')
    def test_merge_csvs_on_column_missing_merge_column(self, mock_read_csv):
        # Setup DataFrames with missing merge column
        df1 = pd.DataFrame({'ID': [1, 2], 'VALUE_A': [10, 20]})
        df2 = pd.DataFrame({'DIFFERENT_ID': [1, 2], 'VALUE_B': [100, 200]})

        mock_read_csv.side_effect = [df1, df2]

        # Test that KeyError is raised for missing merge column
        with self.assertRaises(KeyError) as context:
            merge_csvs_on_column(['file1.csv', 'file2.csv'], 'ID')

        self.assertIn(
            "Merge column 'ID' missing in one of the files", str(context.exception))

    @patch('pandas.read_csv')
    def test_merge_csvs_on_column_read_error(self, mock_read_csv):
        # Setup mock to raise a general exception
        mock_read_csv.side_effect = Exception("General read error")

        # Test that RuntimeError is raised
        with self.assertRaises(RuntimeError) as context:
            merge_csvs_on_column(['file1.csv', 'file2.csv'], 'ID')

        self.assertIn("Error reading file file1.csv", str(context.exception))

    @patch('pandas.read_csv')
    def test_merge_csvs_on_column_read_error_second_file(self, mock_read_csv):
        # Setup mock: first file succeeds, second file has general error
        df1 = pd.DataFrame({'ID': [1, 2], 'VALUE_A': [10, 20]})
        mock_read_csv.side_effect = [df1, Exception("General read error")]

        # Test that RuntimeError is raised for second file
        with self.assertRaises(RuntimeError) as context:
            merge_csvs_on_column(['file1.csv', 'file2.csv'], 'ID')

        self.assertIn("Error reading file file2.csv", str(context.exception))


if __name__ == '__main__':
    unittest.main()
