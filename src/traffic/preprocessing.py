"""
Traffic data preprocessing script.

This script cleans and preprocesses raw traffic data, handling missing values,
type conversions, and column renaming for downstream analysis.
"""
import argparse
import pandas as pd
import numpy as np
import os

def preprocess(df):
    """
    Preprocess a traffic DataFrame.

    Cleans the DataFrame by renaming columns, converting types,
    and removing missing or infinite values.

    Parameters
    ----------
    df : pandas.DataFrame
        Raw traffic data.

    Returns
    -------
    pandas.DataFrame
        Cleaned traffic data.
    """
    # Aliases for temporal columns and handle date parsing
    if 'tag' in df.columns:
        # Extract day from date string (tag is in format "01.01.2018")
        df['day'] = pd.to_datetime(df['tag'], format='%d.%m.%Y').dt.day
    if 'stunde' in df.columns:
        df['hour'] = df['stunde']
    
    # Convert numeric columns and handle missing/infinite values
    numeric_cols = ['month', 'hour', 'q_kfz_det_hr', 'v_kfz_det_hr', 'q_pkw_det_hr', 'v_pkw_det_hr', 'q_lkw_det_hr', 'v_lkw_det_hr']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Replace infinite values with NaN and remove rows with critical missing values
    df = df.replace([np.inf, -np.inf], np.nan)
    
    # Only drop rows where essential columns are NaN
    essential_cols = ['year', 'month', 'day', 'hour']
    df = df.dropna(subset=[col for col in essential_cols if col in df.columns])
    
    return df

def run_preprocess():
    """
    Run preprocessing on a traffic data file.

    Loads the input CSV, applies preprocessing, and saves the cleaned data.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()

    # Validate input file exists
    if not os.path.exists(args.input):
        raise FileNotFoundError(f"Input file not found: {args.input}")
    
    # Create output directory if it doesn't exist
    output_dir = os.path.dirname(args.output)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    
    try:
        print(f"Loading data from {args.input}...")
        df = pd.read_csv(args.input)
        print(f"Original data shape: {df.shape}")
        
        print("Applying preprocessing...")
        df_clean = preprocess(df)
        print(f"Cleaned data shape: {df_clean.shape}")
        
        print(f"Saving cleaned data to {args.output}...")
        df_clean.to_csv(args.output, index=False)
        print("Preprocessing completed successfully.")
        
    except Exception as e:
        print(f"Error during preprocessing: {e}")
        raise

if __name__ == "__main__":
    run_preprocess()