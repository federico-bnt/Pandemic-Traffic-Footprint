"""
Traffic hourly patterns analysis script.

This script extracts and visualizes hourly traffic patterns across three years.
"""
import argparse
import pandas as pd
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))
from traffic.traffic import prepare_hourly_data, plot_hourly_patterns

def run_hourly_patterns():
    """
    Analyze and visualize hourly traffic patterns.

    Loads cleaned data for three years, processes hourly patterns,
    saves the combined data, and generates plots.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument('--inputs', nargs=3, required=True)
    parser.add_argument('--years', nargs=3, type=int, required=True)
    parser.add_argument('--outdir', required=True)
    parser.add_argument('--plotdir', required=False, default=None)
    args = parser.parse_args()

    # Use plotdir if provided, otherwise use outdir
    plot_output_dir = args.plotdir if args.plotdir else args.outdir

    # Validate input files exist
    for input_file in args.inputs:
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Input file not found: {input_file}")

    try:
        print(f"Processing hourly patterns for years: {args.years}")
        dfs = []
        
        for f, y in zip(args.inputs, args.years):
            print(f"Loading data for year {y}...")
            df = pd.read_csv(f)
            processed = prepare_hourly_data(df, y)
            if not processed.empty:
                dfs.append(processed)
                print(f"Processed {len(processed)} records for year {y}")
            else:
                print(f"Warning: No data processed for year {y}")
        
        if not dfs:
            raise ValueError("No data was successfully processed from any input files")
            
        processed_df = pd.concat(dfs, ignore_index=True)
        print(f"Combined {len(processed_df)} total records")
        
        os.makedirs(args.outdir, exist_ok=True)
        os.makedirs(plot_output_dir, exist_ok=True)
        
        # Save combined data
        output_file = os.path.join(args.outdir, "traffic_hourly_patterns.csv")
        processed_df.to_csv(output_file, index=False)
        print(f"Saved hourly patterns data to {output_file}")
        
        # Generate plots
        print("Generating hourly patterns plots...")
        plot_hourly_patterns(processed_df, plot_output_dir)
        print("Hourly patterns analysis completed successfully")
        
    except Exception as e:
        print(f"Error during hourly patterns analysis: {e}")
        raise

if __name__ == "__main__":
    run_hourly_patterns()