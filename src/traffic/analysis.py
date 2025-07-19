"""
Traffic data analysis script.

This script compares key traffic attributes across three years,
computes percentage changes, and outputs a summary CSV.
"""
import argparse
import pandas as pd
import csv
import os

def run_analysis():
    """
    Analyze traffic data across three years.

    Loads cleaned data for three years, computes attribute changes,
    and writes the results to a CSV file.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument('--inputs', nargs=3, required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()

    # Extract years from input filenames instead of hardcoding
    years = []
    for input_file in args.inputs:
        # Extract year from filename like "traffic_2018_clean.csv"
        filename = os.path.basename(input_file)
        parts = filename.split('_')
        
        # Handle different filename formats gracefully
        if len(parts) >= 2 and parts[1].isdigit():
            year_str = parts[1]  # Get "2018" from "traffic_2018_clean.csv"
        else:
            # Fallback: try to extract any 4-digit number from filename
            import re
            year_match = re.search(r'(\d{4})', filename)
            if year_match:
                year_str = year_match.group(1)
            else:
                # Final fallback: use a default or raise error
                raise ValueError(f"Could not extract year from filename: {filename}")
        
        years.append(int(year_str))
    
    years.sort()  # Ensure chronological order
    
    # Validate input files exist
    for input_file in args.inputs:
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Input file not found: {input_file}")
    
    try:
        print(f"Loading data for years: {years}")
        dfs = [pd.read_csv(f) for f in args.inputs]
        print("Data loaded successfully")
        
        # Ensure all dataframes have required columns
        required_attrs = ['q_kfz_det_hr', 'q_pkw_det_hr', 'q_lkw_det_hr',
                         'v_kfz_det_hr', 'v_pkw_det_hr', 'v_lkw_det_hr']
        
        for i, df in enumerate(dfs):
            missing_cols = [col for col in required_attrs if col not in df.columns]
            if missing_cols:
                print(f"Warning: Missing columns in year {years[i]}: {missing_cols}")
        
        attrs = [attr for attr in required_attrs if all(attr in df.columns for df in dfs)]
        print(f"Analyzing attributes: {attrs}")
        
    except Exception as e:
        print(f"Error loading data: {e}")
        raise
    
    attrs = ['q_kfz_det_hr', 'q_pkw_det_hr', 'q_lkw_det_hr',
             'v_kfz_det_hr', 'v_pkw_det_hr', 'v_lkw_det_hr']
    results = []
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    
    try:
        for i, attr in enumerate(attrs):
            if all(attr in df.columns for df in dfs):
                vals = [df[attr].sum() for df in dfs]
                changes = [
                    (vals[1] - vals[0]) / vals[0] * 100 if vals[0] else 0,
                    (vals[2] - vals[1]) / vals[1] * 100 if vals[1] else 0
                ]
                results.append([attr, f"{changes[0]:.2f}", f"{changes[1]:.2f}"])
                print(f"Analyzed {attr}: {years[0]}→{years[1]}: {changes[0]:.2f}%, {years[1]}→{years[2]}: {changes[1]:.2f}%")
            else:
                print(f"Skipping {attr} - not available in all datasets")
        
        # Write results
        with open(args.output, "w", newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Attribute", f"{years[0]}_vs_{years[1]}", f"{years[1]}_vs_{years[2]}"])
            writer.writerows(results)
        
        print(f"Analysis completed. Results saved to {args.output}")
        
    except Exception as e:
        print(f"Error during analysis: {e}")
        raise

if __name__ == "__main__":
    run_analysis()
