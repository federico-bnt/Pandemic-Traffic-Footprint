"""
Unit tests for visualization.py module.
"""

import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))
from traffic.visualization import run_visualization

class TestVisualization(unittest.TestCase):
    
    @patch('traffic.visualization.plot_attribute_trend')
    @patch('matplotlib.pyplot.subplots')
    @patch('matplotlib.pyplot.sca')
    @patch('matplotlib.pyplot.tight_layout')
    @patch('matplotlib.pyplot.close')
    @patch('pandas.read_csv')
    @patch('os.makedirs')
    @patch('os.path.exists')
    @patch('argparse.ArgumentParser')
    def test_run_visualization(self, mock_parser, mock_exists, mock_makedirs, mock_read_csv,
                               mock_close, mock_tight_layout, mock_sca, 
                               mock_subplots, mock_plot_attribute_trend):
        """Test the run_visualization function."""
        # Mock arguments with proper traffic file naming convention
        mock_args = MagicMock()
        mock_args.inputs = ['/test/traffic_2018_clean.csv', '/test/traffic_2021_clean.csv', '/test/traffic_2024_clean.csv']
        mock_args.years = [2018, 2021, 2024]
        mock_args.outdir = '/test/output'
        mock_parser.return_value.parse_args.return_value = mock_args
        
        # Mock file existence
        mock_exists.return_value = True
        
        # Mock DataFrames
        mock_df = pd.DataFrame({
            'q_kfz_det_hr': [100, 200, 300],
            'v_kfz_det_hr': [60, 70, 80],
            'q_pkw_det_hr': [50, 100, 150],
            'v_pkw_det_hr': [65, 75, 85],
            'q_lkw_det_hr': [20, 40, 60],
            'v_lkw_det_hr': [55, 65, 75]
        })
        mock_read_csv.return_value = mock_df
        
        # Mock matplotlib objects
        mock_fig = MagicMock()
        mock_axes = [MagicMock(), MagicMock()]
        mock_subplots.return_value = (mock_fig, mock_axes)
        
        # Mock savefig
        mock_fig.savefig = MagicMock()
        
        run_visualization()
        
        # Verify makedirs was called
        mock_makedirs.assert_called_once_with('/test/output', exist_ok=True)
        
        # Verify read_csv was called for each input file
        self.assertEqual(mock_read_csv.call_count, 3)
        
        # Verify subplots was called for each attribute pair (3 pairs)
        self.assertEqual(mock_subplots.call_count, 3)
        
        # Verify plot_attribute_trend was called (2 times per attribute pair, 3 pairs = 6 calls)
        self.assertEqual(mock_plot_attribute_trend.call_count, 6)
        
        # Verify savefig was called for each plot
        self.assertEqual(mock_fig.savefig.call_count, 3)
        
        # Verify close was called for each plot
        self.assertEqual(mock_close.call_count, 3)
        
        # Verify tight_layout was called for each plot
        self.assertEqual(mock_tight_layout.call_count, 3)
        
        # Verify correct output file names
        expected_savefig_calls = [
            unittest.mock.call('/test/output/motor_vehicles_trend_speed.png'),
            unittest.mock.call('/test/output/PassengerCars_trend_speed.png'),
            unittest.mock.call('/test/output/TotalTrucks_trend_speed.png')
        ]
        mock_fig.savefig.assert_has_calls(expected_savefig_calls)

if __name__ == '__main__':
    unittest.main()
