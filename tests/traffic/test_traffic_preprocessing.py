"""
Unit tests for preprocessing.py module.
"""

import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
import numpy as np
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))
from traffic.preprocessing import preprocess, run_preprocess

class TestPreprocessing(unittest.TestCase):
    
    def test_preprocess_column_renaming(self):
        """Test that columns are renamed correctly."""
        df = pd.DataFrame({
            'tag': ['01.01.2018', '02.01.2018', '03.01.2018'],
            'stunde': [10, 11, 12],
            'month': [1, 1, 1]
        })
        
        result = preprocess(df)
        
        self.assertIn('day', result.columns)
        self.assertIn('hour', result.columns)
        
    def test_preprocess_type_conversion(self):
        """Test that numeric columns are converted correctly."""
        df = pd.DataFrame({
            'tag': ['10.01.2018', '11.01.2018', '12.01.2018'],
            'stunde': ['1', '2', '3'],
            'month': ['1', '2', '3'],
            'q_kfz_det_hr': ['100', '200', '300'],
            'v_kfz_det_hr': ['75.5', '80.0', '85.5']
        })
        
        result = preprocess(df)
        
        self.assertTrue(pd.api.types.is_numeric_dtype(result['month']))
        self.assertTrue(pd.api.types.is_numeric_dtype(result['day']))
        self.assertTrue(pd.api.types.is_numeric_dtype(result['hour']))
        self.assertTrue(pd.api.types.is_numeric_dtype(result['q_kfz_det_hr']))
        self.assertTrue(pd.api.types.is_numeric_dtype(result['v_kfz_det_hr']))
        
    def test_preprocess_handles_infinite_values(self):
        """Test that infinite values are handled correctly."""
        df = pd.DataFrame({
            'tag': ['01.01.2018', '02.01.2018', '03.01.2018'],
            'stunde': [1, 2, 3],
            'month': [1, 2, 3],
            'year': [2018, 2018, 2018],
            'value': [1.0, np.inf, -np.inf]
        })
        
        result = preprocess(df)
        
        # Should replace infinite values with NaN but keep the rows
        # since essential columns (year, month, day, hour) are not NaN
        self.assertEqual(len(result), 3)
        self.assertEqual(result['value'].iloc[0], 1.0)
        self.assertTrue(pd.isna(result['value'].iloc[1]))
        self.assertTrue(pd.isna(result['value'].iloc[2]))
        
    def test_preprocess_drops_na_values(self):
        """Test that NA values are dropped."""
        df = pd.DataFrame({
            'month': [1, 2, np.nan],
            'value': [1.0, 2.0, 3.0]
        })
        
        result = preprocess(df)
        
        # Should remove rows with NA values
        self.assertEqual(len(result), 2)
        
    def test_preprocess_no_temporal_columns(self):
        """Test preprocessing when temporal columns are not present."""
        df = pd.DataFrame({
            'value1': [1, 2, 3],
            'value2': [4, 5, 6]
        })
        
        result = preprocess(df)
        
        # Should return the same dataframe structure
        self.assertEqual(len(result), 3)
        self.assertEqual(list(result.columns), ['value1', 'value2'])
        
    @patch('pandas.read_csv')
    @patch('os.path.exists')
    @patch('os.makedirs')
    @patch('argparse.ArgumentParser')
    def test_run_preprocess(self, mock_parser, mock_makedirs, mock_exists, mock_read_csv):
        """Test the run_preprocess function."""
        # Mock arguments
        mock_args = MagicMock()
        mock_args.input = '/test/input.csv'
        mock_args.output = '/test/output.csv'
        mock_parser.return_value.parse_args.return_value = mock_args
        
        # Mock file existence
        mock_exists.return_value = True
        
        # Mock DataFrame
        mock_df = pd.DataFrame({'month': [1, 2, 3], 'value': [1, 2, 3]})
        mock_read_csv.return_value = mock_df
        
        # Mock to_csv
        with patch.object(pd.DataFrame, 'to_csv') as mock_to_csv:
            run_preprocess()
            
            mock_read_csv.assert_called_once_with('/test/input.csv')
            mock_to_csv.assert_called_once_with('/test/output.csv', index=False)

if __name__ == '__main__':
    unittest.main()
