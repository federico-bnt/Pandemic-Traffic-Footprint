"""
Unit tests for hourly_patterns.py module.
"""

import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))
from traffic.hourly_patterns import run_hourly_patterns

class TestHourlyPatterns(unittest.TestCase):
    
    @patch('traffic.hourly_patterns.plot_hourly_patterns')
    @patch('traffic.hourly_patterns.prepare_hourly_data')
    @patch('pandas.read_csv')
    @patch('os.makedirs')
    @patch('argparse.ArgumentParser')
    def test_run_hourly_patterns(self, mock_parser, mock_makedirs, mock_read_csv, 
                                 mock_prepare_hourly_data, mock_plot_hourly_patterns):
        """Test the run_hourly_patterns function."""
        # Mock arguments
        mock_args = MagicMock()
        mock_args.inputs = ['/test/2018.csv', '/test/2021.csv', '/test/2024.csv']
        mock_args.years = [2018, 2021, 2024]
        mock_args.outdir = '/test/output'
        mock_parser.return_value.parse_args.return_value = mock_args
        
        # Mock DataFrames
        mock_df = pd.DataFrame({'col1': [1, 2, 3], 'col2': [4, 5, 6]})
        mock_read_csv.return_value = mock_df
        
        # Mock prepared data
        mock_prepared_df = pd.DataFrame({
            'hour': [1, 2, 3],
            'traffic': [100, 200, 300],
            'year': [2018, 2018, 2018]
        })
        mock_prepare_hourly_data.return_value = mock_prepared_df
        
        # Mock concat
        mock_concat_df = pd.DataFrame({
            'hour': [1, 2, 3, 1, 2, 3, 1, 2, 3],
            'traffic': [100, 200, 300, 110, 210, 310, 105, 205, 305],
            'year': [2018, 2018, 2018, 2021, 2021, 2021, 2024, 2024, 2024]
        })
        
        with patch('pandas.concat', return_value=mock_concat_df), \
             patch.object(pd.DataFrame, 'to_csv') as mock_to_csv:
            
            run_hourly_patterns()
            
            # Verify makedirs was called
            mock_makedirs.assert_called_once_with('/test/output', exist_ok=True)
            
            # Verify read_csv was called for each input file
            self.assertEqual(mock_read_csv.call_count, 3)
            
            # Verify prepare_hourly_data was called for each year
            expected_calls = [
                unittest.mock.call(mock_df, 2018),
                unittest.mock.call(mock_df, 2021),
                unittest.mock.call(mock_df, 2024)
            ]
            mock_prepare_hourly_data.assert_has_calls(expected_calls)
            
            # Verify to_csv was called
            mock_to_csv.assert_called_once_with('/test/output/traffic_hourly_patterns.csv', index=False)
            
            # Verify plot function was called
            mock_plot_hourly_patterns.assert_called_once_with(mock_concat_df, '/test/output')

if __name__ == '__main__':
    unittest.main()
