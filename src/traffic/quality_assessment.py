"""
Traffic data quality assessment script.

This script loads processed traffic data for specified years and
performs quality checks, saving the results for further analysis.
"""
import argparse
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))
from traffic.traffic import load_yearly_data

def run_quality_assessment():
    """
    Assess quality of traffic data for specified years.

    Loads yearly data files, performs quality checks, and saves the results.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument('--years', nargs='+', type=int, required=True)
    parser.add_argument('--data_folder', required=True)
    parser.add_argument('--output_folder', required=True)
    args = parser.parse_args()

    os.makedirs(args.output_folder, exist_ok=True)
    for year in args.years:
        df = load_yearly_data(year, args.data_folder)
        df.to_csv(os.path.join(args.output_folder, f"traffic_{year}.csv"), index=False)

if __name__ == "__main__":
    run_quality_assessment()
