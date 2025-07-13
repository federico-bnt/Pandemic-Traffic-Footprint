import sys
import os
import unittest
from unittest.mock import patch, MagicMock

# Ensure src/ is in the Python path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))

# Import CLI functions directly
from air_quality.cli_air import cmd_preprocess, cmd_analyze, cmd_visualize

class TestCliAir(unittest.TestCase):
    @patch('air_quality.cli_air.get_file_list')
    @patch('air_quality.cli_air.create_master_dataset')
    @patch('air_quality.cli_air.preprocess_data')
    def test_cmd_preprocess(self, mock_preprocess_data, mock_create_master_dataset, mock_get_file_list):
        # Setup mocks
        mock_get_file_list.return_value = ['file1.csv']
        mock_create_master_dataset.return_value = MagicMock()
        mock_preprocess_data.return_value = MagicMock()
        args = MagicMock(raw_data_dir='dummy_raw', processed_data_dir='dummy_processed')
        with patch('air_quality.cli_air.Path') as mock_path:
            cmd_preprocess(args)
        mock_get_file_list.assert_called_once()
        mock_create_master_dataset.assert_called_once()
        mock_preprocess_data.assert_called_once()

    @patch('air_quality.cli_air.get_file_list')
    @patch('air_quality.cli_air.create_master_dataset')
    @patch('air_quality.cli_air.preprocess_data')
    @patch('air_quality.cli_air.assess_data_quality')
    @patch('air_quality.cli_air.create_summary_statistics')
    @patch('air_quality.cli_air.generate_summary_report')
    def test_cmd_analyze(self, mock_generate_summary_report, mock_create_summary_statistics, mock_assess_data_quality,
                         mock_preprocess_data, mock_create_master_dataset, mock_get_file_list):
        mock_get_file_list.return_value = ['file1.csv']
        mock_create_master_dataset.return_value = MagicMock()
        mock_preprocess_data.return_value = MagicMock()
        mock_assess_data_quality.return_value = {}
        mock_create_summary_statistics.return_value = MagicMock()
        args = MagicMock(raw_data_dir='dummy_raw', results_dir='dummy_results')
        with patch('air_quality.cli_air.Path') as mock_path:
            cmd_analyze(args)
        mock_get_file_list.assert_called_once()
        mock_create_master_dataset.assert_called_once()
        mock_preprocess_data.assert_called_once()
        mock_assess_data_quality.assert_called_once()
        mock_create_summary_statistics.assert_called_once()
        mock_generate_summary_report.assert_called_once()

    @patch('air_quality.cli_air.get_file_list')
    @patch('air_quality.cli_air.create_master_dataset')
    @patch('air_quality.cli_air.preprocess_data')
    @patch('air_quality.cli_air.plot_pollutant_comparison')
    @patch('air_quality.cli_air.plot_seasonal_patterns')
    @patch('air_quality.cli_air.plot_hourly_patterns')
    @patch('air_quality.cli_air.analyze_correlations')
    def test_cmd_visualize(self, mock_analyze_correlations, mock_plot_hourly_patterns, mock_plot_seasonal_patterns,
                           mock_plot_pollutant_comparison, mock_preprocess_data, mock_create_master_dataset, mock_get_file_list):
        mock_get_file_list.return_value = ['file1.csv']
        mock_create_master_dataset.return_value = MagicMock()
        mock_preprocess_data.return_value = MagicMock()
        args = MagicMock(raw_data_dir='dummy_raw', output_dir='dummy_output')
        with patch('air_quality.cli_air.Path') as mock_path:
            cmd_visualize(args)
        mock_get_file_list.assert_called_once()
        mock_create_master_dataset.assert_called_once()
        mock_preprocess_data.assert_called_once()
        mock_plot_pollutant_comparison.assert_called_once()
        mock_plot_seasonal_patterns.assert_called_once()
        mock_plot_hourly_patterns.assert_called_once()
        mock_analyze_correlations.assert_called_once()

if __name__ == '__main__':
    unittest.main()