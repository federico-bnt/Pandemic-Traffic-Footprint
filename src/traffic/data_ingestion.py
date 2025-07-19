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

    # Validate input folder exists
    if not os.path.exists(args.data_folder):
        raise FileNotFoundError(f"Input data folder not found: {args.data_folder}")

    os.makedirs(args.output_folder, exist_ok=True)
    
    for year in args.years:
        try:
            print(f"Ingesting data for year {year}...")
            df = load_yearly_data(year, args.data_folder)
            
            if df.empty:
                print(f"Warning: No data found for year {year}")
                continue
                
            output_file = os.path.join(args.output_folder, f"traffic_{year}.csv")
            df.to_csv(output_file, index=False)
            print(f"Successfully saved {len(df):,} records for year {year} to {output_file}")
            
        except Exception as e:
            print(f"Error processing year {year}: {e}")
            continue

if __name__ == "__main__":
    run_data_ingestion()