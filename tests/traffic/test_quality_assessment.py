"""
Unit tests for quality_assessment.py module.
"""

import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))
from traffic.quality_assessment import run_quality_assessment

class TestQualityAssessment(unittest.TestCase):
    
    @patch('pandas.read_csv')
    @patch('os.path.exists')
    @patch('os.makedirs')
    @patch('argparse.ArgumentParser')
    def test_run_quality_assessment(self, mock_parser, mock_makedirs, mock_exists, mock_read_csv):
        """Test the run_quality_assessment function."""
        # Mock arguments
        mock_args = MagicMock()
        mock_args.years = [2018, 2019, 2020]
        mock_args.data_folder = '/test/data'
        mock_args.output_folder = '/test/output'
        mock_parser.return_value.parse_args.return_value = mock_args
        
        # Mock file existence
        mock_exists.return_value = True
        
        # Mock DataFrame with required columns for quality assessment
        mock_df = pd.DataFrame({
            'year': [2018, 2018, 2018], 
            'month': [1, 2, 3], 
            'hour': [1, 2, 3],
            'q_kfz_det_hr': [100, 200, 300],
            'v_kfz_det_hr': [50, 60, 70]
        })
        mock_read_csv.return_value = mock_df
        
        # Mock to_csv and other file operations
        with patch.object(pd.DataFrame, 'to_csv') as mock_to_csv, \
             patch('builtins.open', unittest.mock.mock_open()) as mock_open, \
             patch('traffic.quality_assessment.create_quality_plots') as mock_plots:
            
            run_quality_assessment()
            
            # Verify makedirs was called for both output and plot folders
            self.assertEqual(mock_makedirs.call_count, 2)
            mock_makedirs.assert_any_call('/test/output', exist_ok=True)
            
            # Verify read_csv was called for each year with correct file paths
            expected_calls = [
                unittest.mock.call('/test/data/traffic_2018_clean.csv'),
                unittest.mock.call('/test/data/traffic_2019_clean.csv'),
                unittest.mock.call('/test/data/traffic_2020_clean.csv')
            ]
            mock_read_csv.assert_has_calls(expected_calls)
            
            # Verify quality plots were created
            mock_plots.assert_called_once()
            
            # Verify to_csv was called (actual implementation saves multiple files)
            # The quality assessment saves quality_checked files for each year plus summary
            self.assertGreaterEqual(mock_to_csv.call_count, 4)  # At least 4 calls expected

if __name__ == '__main__':
    unittest.main()
