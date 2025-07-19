"""
Unit tests for analysis.py module.
"""

import unittest
from unittest.mock import patch, MagicMock, mock_open
import pandas as pd
import csv
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))
from traffic.analysis import run_analysis

class TestAnalysis(unittest.TestCase):
    
    @patch('pandas.read_csv')
    @patch('argparse.ArgumentParser')
    @patch('os.makedirs')
    @patch('os.path.exists')
    def test_run_analysis(self, mock_exists, mock_makedirs, mock_parser, mock_read_csv):
        """Test the run_analysis function."""
        # Mock arguments with proper traffic file naming convention
        mock_args = MagicMock()
        mock_args.inputs = ['/test/traffic_2018_clean.csv', '/test/traffic_2021_clean.csv', '/test/traffic_2024_clean.csv']
        mock_args.output = '/test/output/analysis.csv'
        mock_parser.return_value.parse_args.return_value = mock_args
        
        # Mock file existence
        mock_exists.return_value = True
        mock_parser.return_value.parse_args.return_value = mock_args
        
        # Mock DataFrames with test data
        mock_df1 = pd.DataFrame({
            'q_kfz_det_hr': [100, 200, 300],
            'q_pkw_det_hr': [50, 100, 150],
            'q_lkw_det_hr': [20, 40, 60],
            'v_kfz_det_hr': [60, 70, 80],
            'v_pkw_det_hr': [65, 75, 85],
            'v_lkw_det_hr': [55, 65, 75]
        })
        
        mock_df2 = pd.DataFrame({
            'q_kfz_det_hr': [120, 240, 360],
            'q_pkw_det_hr': [60, 120, 180],
            'q_lkw_det_hr': [24, 48, 72],
            'v_kfz_det_hr': [62, 72, 82],
            'v_pkw_det_hr': [67, 77, 87],
            'v_lkw_det_hr': [57, 67, 77]
        })
        
        mock_df3 = pd.DataFrame({
            'q_kfz_det_hr': [110, 220, 330],
            'q_pkw_det_hr': [55, 110, 165],
            'q_lkw_det_hr': [22, 44, 66],
            'v_kfz_det_hr': [61, 71, 81],
            'v_pkw_det_hr': [66, 76, 86],
            'v_lkw_det_hr': [56, 66, 76]
        })
        
        mock_read_csv.side_effect = [mock_df1, mock_df2, mock_df3]
        
        # Mock open and csv.writer
        mock_file = mock_open()
        mock_writer = MagicMock()
        
        with patch('builtins.open', mock_file), \
             patch('csv.writer', return_value=mock_writer):
            
            run_analysis()
            
            # Verify makedirs was called
            mock_makedirs.assert_called_once_with('/test/output', exist_ok=True)
            
            # Verify read_csv was called for each input file
            expected_calls = [
                unittest.mock.call('/test/traffic_2018_clean.csv'),
                unittest.mock.call('/test/traffic_2021_clean.csv'),
                unittest.mock.call('/test/traffic_2024_clean.csv')
            ]
            mock_read_csv.assert_has_calls(expected_calls)
            
            # Verify file was opened
            mock_file.assert_called_once_with('/test/output/analysis.csv', 'w', newline='')
            
            # Verify CSV writer was used
            mock_writer.writerow.assert_called_once_with(["Attribute", "2018_vs_2021", "2021_vs_2024"])
            mock_writer.writerows.assert_called_once()
            
    @patch('pandas.read_csv')
    @patch('argparse.ArgumentParser')
    @patch('os.makedirs')
    @patch('os.path.exists')
    def test_run_analysis_division_by_zero(self, mock_exists, mock_makedirs, mock_parser, mock_read_csv):
        """Test the run_analysis function with zero values."""
        # Mock arguments with proper traffic file naming convention
        mock_args = MagicMock()
        mock_args.inputs = ['/test/traffic_2018_clean.csv', '/test/traffic_2021_clean.csv', '/test/traffic_2024_clean.csv']
        mock_args.output = '/test/output/analysis.csv'
        mock_parser.return_value.parse_args.return_value = mock_args
        
        # Mock file existence
        mock_exists.return_value = True
        
        # Mock DataFrames with zero values
        mock_df1 = pd.DataFrame({
            'q_kfz_det_hr': [0, 0, 0],
            'q_pkw_det_hr': [0, 0, 0],
            'q_lkw_det_hr': [0, 0, 0],
            'v_kfz_det_hr': [0, 0, 0],
            'v_pkw_det_hr': [0, 0, 0],
            'v_lkw_det_hr': [0, 0, 0]
        })
        
        mock_df2 = pd.DataFrame({
            'q_kfz_det_hr': [100, 200, 300],
            'q_pkw_det_hr': [50, 100, 150],
            'q_lkw_det_hr': [20, 40, 60],
            'v_kfz_det_hr': [60, 70, 80],
            'v_pkw_det_hr': [65, 75, 85],
            'v_lkw_det_hr': [55, 65, 75]
        })
        
        mock_df3 = pd.DataFrame({
            'q_kfz_det_hr': [110, 220, 330],
            'q_pkw_det_hr': [55, 110, 165],
            'q_lkw_det_hr': [22, 44, 66],
            'v_kfz_det_hr': [61, 71, 81],
            'v_pkw_det_hr': [66, 76, 86],
            'v_lkw_det_hr': [56, 66, 76]
        })
        
        mock_read_csv.side_effect = [mock_df1, mock_df2, mock_df3]
        
        # Mock open and csv.writer
        mock_file = mock_open()
        mock_writer = MagicMock()
        
        with patch('builtins.open', mock_file), \
             patch('csv.writer', return_value=mock_writer):
            
            # Should not raise an exception
            run_analysis()
            
            # Verify the function completed without errors
            mock_writer.writerow.assert_called_once()
            mock_writer.writerows.assert_called_once()

if __name__ == '__main__':
    unittest.main()
