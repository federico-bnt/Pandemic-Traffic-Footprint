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
    
    @patch('traffic.quality_assessment.load_yearly_data')
    @patch('os.makedirs')
    @patch('argparse.ArgumentParser')
    def test_run_quality_assessment(self, mock_parser, mock_makedirs, mock_load_yearly_data):
        """Test the run_quality_assessment function."""
        # Mock arguments
        mock_args = MagicMock()
        mock_args.years = [2018, 2019, 2020]
        mock_args.data_folder = '/test/data'
        mock_args.output_folder = '/test/output'
        mock_parser.return_value.parse_args.return_value = mock_args
        
        # Mock DataFrame
        mock_df = pd.DataFrame({'col1': [1, 2, 3], 'col2': [4, 5, 6]})
        mock_load_yearly_data.return_value = mock_df
        
        # Mock to_csv
        with patch.object(pd.DataFrame, 'to_csv') as mock_to_csv:
            run_quality_assessment()
            
            # Verify makedirs was called
            mock_makedirs.assert_called_once_with('/test/output', exist_ok=True)
            
            # Verify load_yearly_data was called for each year
            expected_calls = [
                unittest.mock.call(2018, '/test/data'),
                unittest.mock.call(2019, '/test/data'),
                unittest.mock.call(2020, '/test/data')
            ]
            mock_load_yearly_data.assert_has_calls(expected_calls)
            
            # Verify to_csv was called for each year
            self.assertEqual(mock_to_csv.call_count, 3)
            
            # Verify correct output file names
            expected_output_calls = [
                unittest.mock.call('/test/output/traffic_2018.csv', index=False),
                unittest.mock.call('/test/output/traffic_2019.csv', index=False),
                unittest.mock.call('/test/output/traffic_2020.csv', index=False)
            ]
            mock_to_csv.assert_has_calls(expected_output_calls)

if __name__ == '__main__':
    unittest.main()
