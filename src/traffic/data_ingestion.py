"""
Traffic data ingestion script.

This script loads raw monthly traffic data files for specified years,
combines them, and saves the result as yearly CSV files.
"""
import argparse
import os
import pandas as pd
import sys
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))
from traffic.traffic import load_yearly_data

def run_data_ingestion():
    """
    Ingest raw traffic data for specified years.

    Loads monthly CSV files for each year, combines them, and writes
    the yearly data to the output folder.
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
    run_data_ingestion()