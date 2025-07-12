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
    # Aliases for temporal columns
    if 'tag' in df.columns:
        df['day'] = df['tag']
    if 'stunde' in df.columns:
        df['hour'] = df['stunde']
    # Convert types and handle missing/infinite values
    for col in ['month', 'day', 'hour']:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    df = df.replace([np.inf, -np.inf], np.nan)
    df = df.dropna()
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

    df = pd.read_csv(args.input)
    df = preprocess(df)
    df.to_csv(args.output, index=False)

if __name__ == "__main__":
    run_preprocess()