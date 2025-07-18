"""
Test runner script to run all unit tests for the traffic modules.
"""

import unittest
import sys
import os

# Add the tests directory to the path
sys.path.insert(0, os.path.dirname(__file__))

# Import all test modules
from test_data_ingestion import TestDataIngestion
from test_traffic_preprocessing import TestPreprocessing
from test_quality_assessment import TestQualityAssessment
from test_traffic_analysis import TestAnalysis
from test_hourly_patterns import TestHourlyPatterns
from test_traffic_visualization import TestVisualization
from test_cli_traffic import TestCliTraffic

if __name__ == '__main__':
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestDataIngestion))
    suite.addTests(loader.loadTestsFromTestCase(TestPreprocessing))
    suite.addTests(loader.loadTestsFromTestCase(TestQualityAssessment))
    suite.addTests(loader.loadTestsFromTestCase(TestAnalysis))
    suite.addTests(loader.loadTestsFromTestCase(TestHourlyPatterns))
    suite.addTests(loader.loadTestsFromTestCase(TestVisualization))
    suite.addTests(loader.loadTestsFromTestCase(TestCliTraffic))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Exit with proper code
    sys.exit(0 if result.wasSuccessful() else 1)
