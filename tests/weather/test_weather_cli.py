import sys
import os
import unittest
from unittest.mock import patch, MagicMock

# Ensure the CLI module is in the Python path for imports
sys.path.insert(0, os.path.abspath(
    os.path.join(os.path.dirname(__file__), '../../src/weather')))

# Import CLI functions directly
from cli import (
    run_all,
    run_preprocessing,
    run_air_analysis,
    run_precipitation_analysis,
    run_wind_analysis
)


class TestWeatherCli(unittest.TestCase):

    @patch('cli.run_complete_weather_analysis')
    @patch('cli.load_and_clean_data')
    @patch('cli.create_all_visualizations')
    @patch('cli.ensure_dirs')
    def test_run_all(self, mock_ensure_dirs, mock_create_all_visualizations,
                     mock_load_and_clean_data, mock_run_complete_weather_analysis):
        # Setup mocks
        mock_run_complete_weather_analysis.return_value = {
            'metadata': {'processed_file': 'dummy_file.csv'}
        }
        mock_load_and_clean_data.return_value = MagicMock()

        args = MagicMock(
            raw_dir='dummy_raw',
            processed_dir='dummy_processed',
            results_dir='dummy_results',
            years=[2018, 2021, 2024]
        )

        run_all(args)

        mock_ensure_dirs.assert_called_once()
        mock_run_complete_weather_analysis.assert_called_once_with(
            raw_data_dir='dummy_raw',
            processed_data_dir='dummy_processed',
            results_dir='dummy_results',
            years=[2018, 2021, 2024]
        )
        mock_load_and_clean_data.assert_called_once()
        mock_create_all_visualizations.assert_called_once()

    @patch('cli.preprocess_weather_files')
    @patch('cli.ensure_dirs')
    def test_run_preprocessing(self, mock_ensure_dirs, mock_preprocess_weather_files):
        # Setup mocks
        mock_preprocess_weather_files.return_value = 'merged_file.csv'

        args = MagicMock(
            raw_dir='dummy_raw',
            processed_dir='dummy_processed',
            years=[2018, 2021, 2024]
        )

        run_preprocessing(args)

        mock_ensure_dirs.assert_called_once_with('dummy_processed')
        mock_preprocess_weather_files.assert_called_once_with(
            raw_data_dir='dummy_raw',
            processed_data_dir='dummy_processed',
            years=[2018, 2021, 2024]
        )

    @patch('cli.load_and_clean_data')
    @patch('cli.analyze_air_temperature_humidity')
    @patch('cli.plot_annual_air_analysis')
    @patch('cli.plot_monthly_air_trends')
    @patch('cli.plot_air_anomaly_analysis')
    @patch('cli.plot_2021_temperature_rolling_anomalies')
    @patch('cli.ensure_dirs')
    @patch('os.path.exists')
    def test_run_air_analysis(self, mock_exists, mock_ensure_dirs,
                              mock_plot_2021_temperature_rolling_anomalies,
                              mock_plot_air_anomaly_analysis, mock_plot_monthly_air_trends,
                              mock_plot_annual_air_analysis, mock_analyze_air_temperature_humidity,
                              mock_load_and_clean_data):
        # Setup mocks
        mock_exists.return_value = True
        mock_load_and_clean_data.return_value = MagicMock()
        mock_analyze_air_temperature_humidity.return_value = {
            'monthly_temp': MagicMock(),
            'monthly_humidity': MagicMock(),
            'anomaly_results': MagicMock()
        }

        args = MagicMock(
            processed_dir='dummy_processed',
            results_dir='dummy_results',
            years=[2018, 2021, 2024]
        )

        run_air_analysis(args)

        mock_ensure_dirs.assert_called_once()
        mock_load_and_clean_data.assert_called_once()
        mock_analyze_air_temperature_humidity.assert_called_once()
        mock_plot_annual_air_analysis.assert_called_once()
        mock_plot_monthly_air_trends.assert_called_once()
        mock_plot_air_anomaly_analysis.assert_called_once()
        mock_plot_2021_temperature_rolling_anomalies.assert_called_once()

    @patch('cli.load_and_clean_data')
    @patch('cli.analyze_precipitation')
    @patch('cli.plot_precipitation_analysis')
    @patch('cli.plot_precipitation_anomalies')
    @patch('cli.ensure_dirs')
    @patch('os.path.exists')
    def test_run_precipitation_analysis(self, mock_exists, mock_ensure_dirs,
                                        mock_plot_precipitation_anomalies,
                                        mock_plot_precipitation_analysis,
                                        mock_analyze_precipitation,
                                        mock_load_and_clean_data):
        # Setup mocks
        mock_exists.return_value = True
        mock_load_and_clean_data.return_value = MagicMock()
        mock_analyze_precipitation.return_value = {
            'monthly_precip': MagicMock(),
            'daily_precip': MagicMock(),
            'anomaly_results': MagicMock()
        }

        args = MagicMock(
            processed_dir='dummy_processed',
            results_dir='dummy_results',
            years=[2018, 2021, 2024]
        )

        run_precipitation_analysis(args)

        mock_ensure_dirs.assert_called_once()
        mock_load_and_clean_data.assert_called_once()
        mock_analyze_precipitation.assert_called_once()
        mock_plot_precipitation_analysis.assert_called_once()
        mock_plot_precipitation_anomalies.assert_called_once()

    @patch('cli.load_and_clean_data')
    @patch('cli.analyze_wind_speed')
    @patch('cli.plot_wind_speed_analysis')
    @patch('cli.plot_wind_speed_anomalies')
    @patch('cli.ensure_dirs')
    @patch('os.path.exists')
    def test_run_wind_analysis(self, mock_exists, mock_ensure_dirs,
                               mock_plot_wind_speed_anomalies,
                               mock_plot_wind_speed_analysis,
                               mock_analyze_wind_speed,
                               mock_load_and_clean_data):
        # Setup mocks
        mock_exists.return_value = True
        mock_load_and_clean_data.return_value = MagicMock()
        mock_analyze_wind_speed.return_value = {
            'monthly_wind_speed': MagicMock(),
            'wind_categories_pct': MagicMock(),
            'daily_wind_speed': MagicMock(),
            'anomaly_results': MagicMock()
        }

        args = MagicMock(
            processed_dir='dummy_processed',
            results_dir='dummy_results',
            years=[2018, 2021, 2024]
        )

        run_wind_analysis(args)

        mock_ensure_dirs.assert_called_once()
        mock_load_and_clean_data.assert_called_once()
        mock_analyze_wind_speed.assert_called_once()
        mock_plot_wind_speed_analysis.assert_called_once()
        mock_plot_wind_speed_anomalies.assert_called_once()

    @patch('os.path.exists')
    @patch('builtins.print')
    def test_run_air_analysis_missing_data_file(self, mock_print, mock_exists):
        # Test when data file doesn't exist
        mock_exists.return_value = False

        args = MagicMock(
            processed_dir='dummy_processed',
            results_dir='dummy_results',
            years=[2018, 2021, 2024]
        )

        run_air_analysis(args)

        # Check that the error messages were printed (with flexible path matching)
        print_calls = [call[0][0] for call in mock_print.call_args_list]

        # Check if any print call contains the expected error message parts
        data_file_error_found = any(
            "❌ Data file not found:" in call and "merged_weather_data.csv" in call for call in print_calls)
        preprocessing_message_found = any(
            "Run preprocessing first!" in call for call in print_calls)

        self.assertTrue(data_file_error_found,
                        f"Expected data file error message not found in: {print_calls}")
        self.assertTrue(preprocessing_message_found,
                        f"Expected preprocessing message not found in: {print_calls}")

    @patch('os.path.exists')
    @patch('builtins.print')
    def test_run_precipitation_analysis_missing_data_file(self, mock_print, mock_exists):
        # Test when data file doesn't exist
        mock_exists.return_value = False

        args = MagicMock(
            processed_dir='dummy_processed',
            results_dir='dummy_results',
            years=[2018, 2021, 2024]
        )

        run_precipitation_analysis(args)

        # Check that the error messages were printed (with flexible path matching)
        print_calls = [call[0][0] for call in mock_print.call_args_list]

        # Check if any print call contains the expected error message parts
        data_file_error_found = any(
            "❌ Data file not found:" in call and "merged_weather_data.csv" in call for call in print_calls)
        preprocessing_message_found = any(
            "Run preprocessing first!" in call for call in print_calls)

        self.assertTrue(data_file_error_found,
                        f"Expected data file error message not found in: {print_calls}")
        self.assertTrue(preprocessing_message_found,
                        f"Expected preprocessing message not found in: {print_calls}")

    @patch('os.path.exists')
    @patch('builtins.print')
    def test_run_wind_analysis_missing_data_file(self, mock_print, mock_exists):
        # Test when data file doesn't exist
        mock_exists.return_value = False

        args = MagicMock(
            processed_dir='dummy_processed',
            results_dir='dummy_results',
            years=[2018, 2021, 2024]
        )

        run_wind_analysis(args)

        # Check that the error messages were printed (with flexible path matching)
        print_calls = [call[0][0] for call in mock_print.call_args_list]

        # Check if any print call contains the expected error message parts
        data_file_error_found = any(
            "❌ Data file not found:" in call and "merged_weather_data.csv" in call for call in print_calls)
        preprocessing_message_found = any(
            "Run preprocessing first!" in call for call in print_calls)

        self.assertTrue(data_file_error_found,
                        f"Expected data file error message not found in: {print_calls}")
        self.assertTrue(preprocessing_message_found,
                        f"Expected preprocessing message not found in: {print_calls}")


if __name__ == '__main__':
    unittest.main()
    