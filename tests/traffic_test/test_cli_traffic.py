"""
Unit tests for cli_traffic.py.

This script tests the main() function in cli_traffic.py by simulating
different CLI arguments for each command. It uses unittest and unittest.mock
to patch sys.argv and verify that the correct workflow functions are called.
"""

import unittest
from unittest.mock import patch, MagicMock
import os
from pathlib import Path
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))
from traffic.cli_traffic import main

class TestCliTraffic(unittest.TestCase):
    @patch("traffic.cli_traffic.run_data_ingestion")
    def test_ingest_command(self, mock_ingest):
        test_args = [
            "cli_traffic.py",
            "--base_dir", "/tmp/project",
            "ingest",
            "--years", "2018", "2019"
        ]
        with patch.object(sys, "argv", test_args):
            main()
            mock_ingest.assert_called_once()

    @patch("traffic.cli_traffic.run_preprocess")
    def test_preprocess_command(self, mock_preprocess):
        test_args = [
            "cli_traffic.py",
            "--base_dir", "/tmp/project",
            "preprocess",
            "--year", "2018"
        ]
        with patch.object(sys, "argv", test_args):
            main()
            mock_preprocess.assert_called_once()

    @patch("traffic.cli_traffic.run_quality_assessment")
    def test_quality_command(self, mock_quality):
        test_args = [
            "cli_traffic.py",
            "--base_dir", "/tmp/project",
            "quality",
            "--years", "2018", "2019"
        ]
        with patch.object(sys, "argv", test_args):
            main()
            mock_quality.assert_called_once()

    @patch("traffic.cli_traffic.run_analysis")
    def test_analyze_command(self, mock_analysis):
        test_args = [
            "cli_traffic.py",
            "--base_dir", "/tmp/project",
            "analyze",
            "--years", "2018", "2019", "2020"
        ]
        with patch.object(sys, "argv", test_args):
            main()
            mock_analysis.assert_called_once()

    @patch("traffic.cli_traffic.run_hourly_patterns")
    def test_hourly_command(self, mock_hourly):
        test_args = [
            "cli_traffic.py",
            "--base_dir", "/tmp/project",
            "hourly",
            "--years", "2018", "2019", "2020"
        ]
        with patch.object(sys, "argv", test_args):
            main()
            mock_hourly.assert_called_once()

    @patch("traffic.cli_traffic.run_visualization")
    def test_visualize_command(self, mock_visualize):
        test_args = [
            "cli_traffic.py",
            "--base_dir", "/tmp/project",
            "visualize",
            "--years", "2018", "2019", "2020"
        ]
        with patch.object(sys, "argv", test_args):
            main()
            mock_visualize.assert_called_once()

    def test_invalid_command(self):
        test_args = [
            "cli_traffic.py",
            "--base_dir", "/tmp/project",
            "invalidcmd"
        ]
        with patch.object(sys, "argv", test_args):
            with self.assertRaises(SystemExit):
                main()

if __name__ == "__main__":
    unittest.main()